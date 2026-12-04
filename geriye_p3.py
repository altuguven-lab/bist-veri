#!/usr/bin/env python3
"""GERIYE DONUK TEST: P3 faktor portfoyu (kalite + deger, makro hisse orani) - 02.12.2026, paket69.
SALT OLCUM, KESIF NITELIGINDE, TAVSIYE DEGILDIR. Emir uretmez. Kurallar ON_KAYIT_GERIYE_P3.md'de.

Her ayin son islem gunu kapanisinda YALNIZ o gun bilinen veriyle (KAP aciklama tarihi; yoksa donem sonu + 60/70 gun)
P3 secimi ve hisse orani yeniden kurulur; ertesi gun acilisinda dengelenir (portfoy_kiyas.p3).
Secim kodu canli kodla aynidir (faktor_portfoy.secim); hisse orani formulu ayni sabitlerle burada uygulanir.

Girdi : data/temel/ham_*.json, data/kap_finansal_rapor_tarihleri.json, data/makro_akim_reel.json (aylik politika faizi ve
        12 ay TUFE beklentisi), yfinance (hisse, XU030, USDTRY).
Cikti : data/geriye_p3/sonuc.json, sonuc.md, secimler_<evren>.json, nav_<evren>.csv
"""
import datetime as dt
import json
import os
import sys

import numpy as np
import pandas as pd

import faktor_portfoy as fp
import portfoy_kiyas as pk
from temel_carpan_gozlem import GECIKME, kalite, seri, ttm_ve_ozkaynak

ON_KAYIT = "ON_KAYIT_GERIYE_P3.md"
CIKTI = "data/geriye_p3"
BAS = "2021-06-30"                 # ilk secim (ay sonu); 2020/03 sonrasi tablolarla normalize F/K icin 3 yil sonu karin ilki 2020/12
ALT_DONEMLER = (("2021-07-01", "2023-12-31", "negatif reel faiz donemi"), ("2024-01-01", "2026-12-31", "sikilasma donemi"))
HEDEF_PUAN = 20.0                  # Altug'un hedefi: faizin 20 puan ustu (ayrica %20 nispi olarak da raporlanir)
BANKALAR = {"AKBNK", "YKBNK", "GARAN", "ISCTR", "HALKB", "VAKBN", "TSKB", "ALBRK", "SKBNK", "QNBTR"}


# ------------------------------------------------------------------ nokta-zaman temel veri
def kap_tarihleri():
    out = {}
    try:
        for k in json.load(open("data/kap_finansal_rapor_tarihleri.json", encoding="utf-8")).get("kayitlar") or []:
            z = (k.get("yayin_yerel") or "")[:10]
            if k.get("sembol") and k.get("donem") and z:
                a = (k["sembol"], k["donem"])
                out[a] = min(out.get(a, z), z)
    except Exception:
        pass
    return out


EK_GECIKME_GUN = 0                 # 03.12 (paket77): kullanilabilirlik tarihine eklenen gun (duzeltme/gecikme duyarliligi); canli 0


def ham_yol(sembol):
    """03.12 (paket77): TEMEL_DIZIN ortam degiskeni (orn. data/temel_genis, commit edilmeyen uzun gecmisli veri) varsa once
    oradan, yoksa data/temel'den. Canli calismada TEMEL_DIZIN tanimsizdir -> davranis degismez."""
    for d in (os.environ.get("TEMEL_DIZIN"), "data/temel"):
        if d and os.path.exists(f"{d}/ham_{sembol}.json"):
            return f"{d}/ham_{sembol}.json"
    return f"data/temel/ham_{sembol}.json"


def temel_listeler(sembol, kapt):
    """[(tarih, donem, ttm, oz)] TL ve USD; kullanilabilirlik tarihi KAP aciklamasi (varsa), yoksa donem sonu + GECIKME."""
    try:
        ham = json.load(open(ham_yol(sembol), encoding="utf-8"))
    except Exception:
        return None
    tl, us = ttm_ve_ozkaynak(ham, "TRY"), ttm_ve_ozkaynak(ham, "USD")
    for L in (tl, us):
        for x in L:
            k = kapt.get((sembol, x["donem"]))
            if k:
                x["tarih"] = dt.date.fromisoformat(k)
                x["kaynak"] = "KAP"
            if EK_GECIKME_GUN:
                x["tarih"] = x["tarih"] + dt.timedelta(days=EK_GECIKME_GUN)
        L.sort(key=lambda x: x["donem"])
    sermaye = seri(ham, "TRY", "2OA")
    if not sermaye:
        return None
    return {"tl": tl, "usd": us, "adet": sermaye[max(sermaye)]}


def son_gecerli(L, anahtar):
    for x in reversed(L):
        if x[anahtar] is not None:
            return x[anahtar]
    return None


def olcu_pit(b, d, fiyat, usd):
    """d gununde bilinen veriyle faktor_portfoy'un kullandigi alanlar (temel_carpan_gozlem.ek_olcular ile ayni tanimlar)."""
    tl = [x for x in b["tl"] if x["tarih"] <= d]
    us = [x for x in b["usd"] if x["tarih"] <= d]
    if not tl or not us or not fiyat or not usd:
        return None
    mc = fiyat * b["adet"]
    mcu = mc / usd
    ttm_tl = son_gecerli(tl, "ttm")
    kg = 100.0 * ttm_tl / mc if ttm_tl and ttm_tl > 0 else None
    ttm_l = [x for x in us if x["ttm"] is not None]
    oz_l = [x for x in us if x["oz"] is not None]
    roe = None
    if ttm_l and oz_l:
        oz_son = oz_l[-1]["oz"]
        oz_once = next((x["oz"] for x in reversed(oz_l[:-1]) if x["donem"][:4] == str(int(oz_l[-1]["donem"][:4]) - 1)
                        and x["donem"][5:] == oz_l[-1]["donem"][5:]), None)
        ort = (oz_son + oz_once) / 2 if oz_once else oz_son
        if ort > 0:
            roe = 100.0 * ttm_l[-1]["ttm"] / ort
    pd_usd = mcu / oz_l[-1]["oz"] if oz_l and oz_l[-1]["oz"] and oz_l[-1]["oz"] > 0 else None
    yillik = [x["ttm"] for x in us if x["donem"].endswith("/12") and x["ttm"] is not None][-3:]
    norm = mcu / (sum(yillik) / 3) if len(yillik) == 3 and sum(yillik) > 0 else None
    k_kar, k_oz = kalite({"usd": us})
    return {"ek_olculer": {"roe_usd": None if roe is None else round(roe, 2),
                           "pddd_roe": round(pd_usd / (roe / 100.0), 2) if (pd_usd and roe and roe > 0) else None,
                           "norm_fk_usd": None if norm is None else round(norm, 2),
                           "kazanc_getirisi": None if kg is None else round(kg, 2)},
            "kalite_kar_usd": bool(k_kar), "kalite_ozkaynak_usd": bool(k_oz),
            "son_bilanco": max(x["donem"] for x in tl)}


# ------------------------------------------------------------------ makro
def aylik_seri(kod):
    g = ((json.load(open("data/makro_akim_reel.json", encoding="utf-8")).get("seriler") or {}).get(kod) or {}).get("gozlem") or []
    out = {}
    for x in g:
        y, m = x["tarih"].split("-")
        out[(int(y), int(m))] = float(x["deger"])
    return out


def ay_degeri(s, d):
    """d gununde bilinen son aylik deger (anket ayin ortasinda aciklanir: d ayinin degeri yalniz ay sonunda kullanilir)."""
    anahtarlar = sorted(k for k in s if k <= (d.year, d.month))
    return s[anahtarlar[-1]] if anahtarlar else None


def evds_parcali(seri, bas, bit, anahtar, gun=300):
    """03.12 (paket77b) HATA DUZELTMESI: EVDS tek istekte en fazla ~1000 gozlem donduruyor ve bu durumda en SON gozlemleri veriyor.
    2020-09'dan bugune gunluk TP.APIFON4 (~1550 gozlem) bu yuzden 2023-02'den basliyordu; 2021-06..2023-01 arasinda reel faiz
    bulunamadi ve hisse orani kurali o 20 ayda prim yerine sabit 0,5 tabanla calisti (paket69 geriye_p3, paket74 geriye_test,
    paket77 asama 1-3). Cozum: araligi en fazla `gun` gunluk parcalar hâlinde cekmek."""
    from makro_akim_reel import cek
    out, b = [], bas
    while b <= bit:
        e = min(bit, b + dt.timedelta(days=gun))
        out += cek(seri, b, e, anahtar)
        b = e + dt.timedelta(days=1)
    return out


def fonlama_aylik(bas=dt.date(2020, 9, 1)):
    """Canli kuralla ayni reel faiz tanimi icin TCMB agirlikli ortalama fonlama maliyeti (TP.APIFON4), ay sonu degeri.
    EVDS anahtari (TCMB_EVDS_API_KEY) yoksa ya da cekilemezse None -> aylik politika faizi (BIS) yedegi kullanilir.
    03.12 (paket77): bas parametresi (bagimsiz donem 2016-2021 icin); varsayilan degismedi."""
    anahtar = os.environ.get("TCMB_EVDS_API_KEY")
    if not anahtar:
        return None
    try:
        g = evds_parcali("TP.APIFON4", bas, dt.date.today(), anahtar)
    except Exception as e:
        print(f"UYARI: fonlama maliyeti cekilemedi ({type(e).__name__}); BIS politika faizi kullanilacak", file=sys.stderr)
        return None
    out = {}
    for x in g:
        try:
            gg, aa, yy = x["tarih"].split("-")
            out[(int(yy), int(aa))] = float(x["deger"])        # sirali geldigi icin ayin son degeri kalir
        except Exception:
            continue
    return out or None


def faiz_kararlari():
    """portfoy_kiyas.faiz_serisi formatinda: aylik politika faizi (BIS serisi, 2020-09'dan) + tcmb_ppk karar gecmisi."""
    k = {}
    for (y, m), v in aylik_seri("politika_faizi_bis_pct").items():
        k[f"{y}-{m:02d}-01"] = {"politika_faizi": v}
    try:
        for t, x in json.load(open("data/tcmb_ppk.json", encoding="utf-8"))["kararlar"].items():
            k[t] = {"politika_faizi": x.get("politika_faizi")}
    except Exception:
        pass
    return k


# ------------------------------------------------------------------ simulasyon yardimcilari
def endeks_oranli(xu, takvim, gf, bas, son, oranlar):
    """Hisse orani kuralini XU030'a uygular (secim etkisi yok): ay sonu oran, ertesi gun acilisinda."""
    pk.faiz_kontrol(gf, bas, son)
    c, o = xu["Close"].reindex(takvim), xu["Open"].reindex(takvim)
    hedef = {}
    for d, w in oranlar.items():
        j = int(takvim.searchsorted(pd.Timestamp(d), side="right"))
        if j < len(takvim):
            hedef[j] = w
    nakit, adet, nav = 1.0, 0.0, []
    for i in range(bas, son + 1):
        if i in hedef:
            f = o.iat[i] if np.isfinite(o.iat[i]) else c.iat[i - 1]
            deger = nakit + adet * f
            fark = hedef[i] * deger - adet * f
            nakit -= fark + abs(fark) * pk.YON_MALIYET
            adet = hedef[i] * deger / f
        nav.append(nakit + adet * c.iat[i])
        nakit *= 1 + gf.iat[i]
    return pd.Series(nav, index=takvim[bas:son + 1])


def nakit_nav(gf, takvim, bas, son):
    pk.faiz_kontrol(gf, bas, son)
    return pd.Series(np.cumprod(np.r_[1.0, (1 + gf.iloc[bas:son]).values]), index=takvim[bas:son + 1])


def ozet(nav, nakit):
    o = pk.olcu(nav)
    r = nav.resample("ME").last()
    r12 = (r / r.shift(12) - 1).dropna() * 100
    n12 = (nakit.resample("ME").last() / nakit.resample("ME").last().shift(12) - 1).dropna() * 100
    yil = len(nav) / 252
    nak_y = ((nakit.iat[-1] / nakit.iat[0]) ** (1 / yil) - 1) * 100 if yil > 0 else None
    o.update({"nakit_yillik_pct": None if nak_y is None else round(nak_y, 2),
              "fark_nakit_puan": None if nak_y is None else round(o.get("yillik_pct", 0) - nak_y, 2),
              "hedef_puan_tuttu": None if nak_y is None else bool(o.get("yillik_pct", -1e9) >= nak_y + HEDEF_PUAN),
              "hedef_nispi_tuttu": None if nak_y is None else bool(o.get("yillik_pct", -1e9) >= nak_y * 1.2),
              "negatif_12ay_pay_pct": round(float((r12 < 0).mean() * 100), 1) if len(r12) else None,
              "nakitten_kotu_12ay_pay_pct": round(float((r12.values < n12.reindex(r12.index).values).mean() * 100), 1) if len(r12) else None,
              "en_kotu_12ay_pct": round(float(r12.min()), 2) if len(r12) else None,
              "negatif_ay_pay_pct": round(float((r.pct_change().dropna() < 0).mean() * 100), 1)})
    o.pop("aylik_pct", None)
    return o


# ------------------------------------------------------------------ ana akis
def kos(evren_adi, semboller, sektor, C, O, xu, usd, gf, takvim, kapt, plasebo_n):
    temel = {s: temel_listeler(s, kapt) for s in semboller}
    temel = {s: b for s, b in temel.items() if b}
    ev = [s for s in semboller if s in temel and s in C.columns]
    tufe = aylik_seri("tufe_beklenti_12ay_pct")
    fon = fonlama_aylik()
    pf = fon or aylik_seri("politika_faizi_bis_pct")
    reel_kaynak = "TCMB ort. fonlama maliyeti (TP.APIFON4) - 12 ay TUFE beklentisi" if fon else \
        "YEDEK: aylik politika faizi (BIS) - 12 ay TUFE beklentisi (canli kuraldan farkli tanim)"
    sig = fp.ewma_vol(xu["Close"].dropna())
    pen = sig[(sig.index >= fp.HEDEF_PENCERE[0]) & (sig.index <= fp.HEDEF_PENCERE[1])]
    hedef_sig = float(pen.median())
    ay_sonlari = [g for g in pd.Series(takvim, index=takvim).groupby(takvim.to_period("M")).max() if g >= pd.Timestamp(BAS)]
    ay_sonlari = ay_sonlari[:-1] if ay_sonlari and ay_sonlari[-1] == takvim[-1] else ay_sonlari   # son (tamamlanmamis) ay haric
    secimler, oranlar, kayit = [], {}, []
    for g in ay_sonlari:
        d = g.date()
        u = usd.loc[:g].dropna()
        kur = float(u.iat[-1]) if len(u) else None
        T = {}
        for s in ev:
            c = C[s].loc[:g].dropna()
            if not len(c):
                continue
            m = olcu_pit(temel[s], d, float(c.iat[-1]), kur)
            if m:
                T[s] = m
        kg = [v["ek_olculer"]["kazanc_getirisi"] for v in T.values() if v["ek_olculer"]["kazanc_getirisi"] is not None]
        p_, t_ = ay_degeri(pf, d), ay_degeri(tufe, d)
        reel = (p_ - t_) if (p_ is not None and t_ is not None) else None
        prim = (float(np.median(kg)) - reel) if (kg and reel is not None) else None
        taban = min(fp.ORAN_MAKS, max(fp.ORAN_MIN, fp.PRIM_TABAN + fp.PRIM_EGIM * prim)) if prim is not None else 0.5
        sg = float(sig.loc[:g].iat[-1])
        oran = taban * min(1.0, hedef_sig / sg)
        if len(T) < fp.N_HISSE:            # 02.12 (paket70): yeterli nokta-zaman veri yoksa o ay secim yapilmaz (kayda gecer)
            kayit.append({"tarih": str(d), "atlandi": f"temel kapsama {len(T)} < {fp.N_HISSE}"})
            continue
        Pg = C[[s for s in T]].loc[:g]
        _, sec, _ = fp.secim(T, list(T), Pg, sektor)
        secimler.append({"fiyat_tarihi": str(d), "secilen": sec, "agirlik_hisse_basi": oran / max(1, len(sec))})
        oranlar[str(d)] = oran
        kayit.append({"tarih": str(d), "secilen": sec, "hisse_orani": round(oran, 3), "prim": None if prim is None else round(prim, 2),
                      "medyan_kg": None if not kg else round(float(np.median(kg)), 2), "reel_faiz": reel, "sigma": round(sg, 4),
                      "temel_kapsama": len(T)})
    bas = int(takvim.searchsorted(pd.Timestamp(secimler[0]["fiyat_tarihi"])))
    son = len(takvim) - 1
    tam = [{**k, "agirlik_hisse_basi": 1.0 / max(1, len(k["secilen"]))} for k in secimler]
    navs = {"P3": pk.p3(secimler, C, O, takvim, gf, bas, son)[0],
            "P3_tam_yatirim": pk.p3(tam, C, O, takvim, gf, bas, son)[0],
            "Oran_kurali_XU030": endeks_oranli(xu, takvim, gf, bas, son, oranlar),
            "XU030": pk.p0(xu.reindex(takvim), bas, son),
            "Nakit": nakit_nav(gf, takvim, bas, son)}
    nak = navs["Nakit"]
    sonuc = {"evren": evren_adi, "sembol": len(ev), "ay": len(secimler), "bas": secimler[0]["fiyat_tarihi"], "reel_faiz_kaynagi": reel_kaynak,
             "son": str(takvim[son].date()), "hedef_sigma": round(hedef_sig, 4),
             "olcu": {k: ozet(v, nak) for k, v in navs.items()},
             "alt_donem": {}, "plasebo": {}}
    for a, b, ad in ALT_DONEMLER:
        sonuc["alt_donem"][ad] = {}
        for k, v in navs.items():
            w = v.loc[a:b]
            if len(w) > 20:
                sonuc["alt_donem"][ad][k] = ozet(w / w.iat[0], nak.loc[a:b] / nak.loc[a:b].iat[0])
    if plasebo_n:
        sonuc["plasebo"]["P3"] = pk.p3_plasebo(secimler, C[ev], O[ev], takvim, gf, bas, son, sektor, navs["P3"], n=plasebo_n)
        sonuc["plasebo"]["P3_tam_yatirim"] = pk.p3_plasebo(tam, C[ev], O[ev], takvim, gf, bas, son, sektor, navs["P3_tam_yatirim"], n=plasebo_n)
    fark = (navs["P3"].pct_change() - navs["Nakit"].pct_change()).dropna() * 100
    from h_testleri import newey_west
    sonuc["gunluk_fark_nakit"] = newey_west(list(fark.values), 10)
    sonuc["yorum"] = yorum(sonuc)
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(kayit, open(f"{CIKTI}/secimler_{evren_adi}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    pd.DataFrame(navs).to_csv(f"{CIKTI}/nav_{evren_adi}.csv")
    return sonuc


def yorum(s):
    """ON_KAYIT_GERIYE_P3.md 'Yorum kurallari' (onceden yazildi; baglayici degil)."""
    o, pl = s["olcu"], s["plasebo"]
    p_tam = (pl.get("P3_tam_yatirim") or {}).get("p")
    nakitten_iyi = (o["P3"].get("fark_nakit_puan") or -1) > 0
    alt_iyi = all((v.get("P3") or {}).get("fark_nakit_puan", -1) > 0 for v in s["alt_donem"].values())
    if p_tam is not None and p_tam > 0.5 or not nakitten_iyi:
        return "KIRMIZI"
    if p_tam is not None and p_tam < 0.10 and alt_iyi:
        return "YESIL"
    return "SARI"


def md(sonuc_tum):
    L = [f"# Geriye dönük test: P3 faktör portföyü ({sonuc_tum['uretim_utc'][:16]} UTC)", "",
         f"Ön kayıt `{sonuc_tum['on_kayit_sha256'][:16]}`. Keşif niteliğinde, bağlayıcı değildir. Salt ölçüm, tavsiye değildir.", ""]
    for ev, s in sonuc_tum["evrenler"].items():
        if not isinstance(s, dict) or "olcu" not in s:
            L += [f"## Evren {ev}: {s}", ""]
            continue
        L += [f"## Evren {ev} ({s['sembol']} hisse, {s['ay']} ay, {s['bas']} → {s['son']}) — yorum: **{s['yorum']}**", "",
              f"Reel faiz: {s.get('reel_faiz_kaynagi')}. Nakit getirisi: politika faizi, günlük bileşik, fon gideri yok.", "",
              "| Portföy | Toplam % | Yıllık % | Nakit yıllık % | Fark (puan) | Vol % | Maks düşüş % | Negatif 12 ay payı % | Nakitten kötü 12 ay % | En kötü 12 ay % | Hedef (+20 puan) | Hedef (%20 nispi) |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for k, o in s["olcu"].items():
            L.append(f"| {k} | {o.get('toplam_pct')} | {o.get('yillik_pct')} | {o.get('nakit_yillik_pct')} | {o.get('fark_nakit_puan')} | "
                     f"{o.get('yillik_vol_pct')} | {o.get('maks_dusus_pct')} | {o.get('negatif_12ay_pay_pct')} | {o.get('nakitten_kotu_12ay_pay_pct')} | "
                     f"{o.get('en_kotu_12ay_pct')} | {o.get('hedef_puan_tuttu')} | {o.get('hedef_nispi_tuttu')} |")
        L.append("")
        for ad, d in s["alt_donem"].items():
            L.append(f"- {ad}: " + "; ".join(f"{k} yıllık %{v.get('yillik_pct')} (nakit %{v.get('nakit_yillik_pct')}, düşüş %{v.get('maks_dusus_pct')})"
                                              for k, v in d.items()))
        for k, v in s["plasebo"].items():
            L.append(f"- Plasebo {k}: gerçek %{v['gercek_toplam_pct']} | plasebo medyan %{v['plasebo_medyan_pct']} "
                     f"(%5–%95: {v['plasebo_p5_pct']} / {v['plasebo_p95_pct']}) | p={v['p']} (n={v['n']})")
        L.append(f"- P3 − nakit günlük fark: {s['gunluk_fark_nakit']}")
        L.append("")
    L += ["Gözlem amaçlıdır, tavsiye değildir.", ""]
    return "\n".join(L)


def main():
    from alarm_karne import SEKTOR
    from h_testleri import _cek, evren_oku, panel_kur, sha256
    sha = sha256(ON_KAYIT)
    if not sha:
        raise SystemExit(f"{ON_KAYIT} yok")
    plasebo_n = int(os.environ.get("PLASEBO_N", pk.PLASEBO_SIM))
    kapt = kap_tarihleri()
    xu = _cek("XU030", False)
    import yfinance as yf
    u = yf.download("USDTRY=X", start="2020-06-01", progress=False, auto_adjust=False)["Close"]
    usd = (u.iloc[:, 0] if hasattr(u, "columns") else u)
    usd.index = pd.to_datetime(usd.index).tz_localize(None).normalize()
    takvim = xu.index
    gf = pk.gun_faiz(takvim, pk.faiz_serisi(takvim, faiz_kararlari()))
    sonuc = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "on_kayit_sha256": sha,
             "git_sha": os.environ.get("GITHUB_SHA"), "kap_tarihli_donem": len(kapt), "evrenler": {}}
    sem32, fb = evren_oku()
    sem100 = sorted({f[4:-5] for f in os.listdir("data/temel") if f.startswith("ham_") and f.endswith(".json")})   # 02.12 (paket70): "ham_" 4 karakter
    for ad, sem in (("E32", sem32), ("E100", sem100)):
        try:
            C, O, _, hata = panel_kur(sem, fb if ad == "E32" else {}, adj=False)
            C, O = C.reindex(takvim), O.reindex(takvim)
            sek = {s: SEKTOR.get(s, "Banka" if s in BANKALAR else "_" + s) for s in sem}
            sonuc["evrenler"][ad] = kos(ad, sem, sek, C, O, xu, usd, gf, takvim, kapt, plasebo_n)
            sonuc["evrenler"][ad]["fiyat_hatasi"] = hata
        except Exception as e:
            sonuc["evrenler"][ad] = f"HATA: {type(e).__name__}: {e}"
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(sonuc, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write(md(sonuc))
    print(md(sonuc))


if __name__ == "__main__":
    main()
