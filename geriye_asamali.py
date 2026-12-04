#!/usr/bin/env python3
"""ASAMALI GERIYE TEST (03.12.2026, paket77; 77b: EVDS 1000 gozlem siniri duzeltmesi). SALT OLCUM, KESIF, TAVSIYE DEGILDIR. Kurallar ON_KAYIT_ASAMALI.md'de.
Hicbir portfoy kuralini (P3, P5-P8) DEGISTIRMEZ; yalniz gercek para kararina bilgi verir.

ASAMA=1  Tam sistem, nokta-zaman evren (2021-06 -> son ay)
         1A P3 (XU030 ve XU100 o gunku uyeleri) ve P6/P5, hisse orani + nakit ("sistem") ve %100 hisse ("tam")
         1B XU030 karsisinda: gunluk fark Newey-West t (P6 tam - XU030; P6 sistem - ayni oranla XU030)
         1C Hisse orani kuralinin degeri (XU030 uzerinde, secim yok): sabit oran, yalniz oynaklik, yalniz prim, blok permutasyon plasebo
         1D Maliyet: tek yon %0,125 (temel) / %0,25 / %0,50 ve yillik devir
         1E Gecikme/duzeltme: kullanilabilirlik +91 gun; git gecmisinde ayni donem degerinin degisip degismedigi
ASAMA=2  Olculmemis literatur faktorleri (nokta-zaman BIST 100 uygun evren, 10 hisse, %100, aylik)
         F1 Deger (defter/piyasa, yuksek)  F2 Yatirim (toplam varlik yillik buyume, dusuk)  F3 MAX (son 21 gunun en yuksek 5 gunluk
         getiri ortalamasi, dusuk). Duz ve buyukluk eslesmeli plasebo, ucte bir fark (NW t), piyasa/SMB/HML alfasi, DSR, XU030 kiyasi.
ASAMA=3  Bagimsiz donem 2016-06 -> 2021-05: P3, P6, P5, hisse orani kurali ve F1-F3 DEGISTIRILMEDEN.
Cikti: data/geriye_asamali/asama<N>/sonuc.json, sonuc.md, nav.csv, secimler.json
"""
import datetime as dt
import json
import os
import subprocess

import numpy as np
import pandas as pd

import faktor_portfoy as fp
import geriye_p3 as g
import portfoy_kiyas as pk
import test_portfoyleri as tp
from geriye_saglamlik import aylik, blok_bootstrap, dsr, duz_plasebo, esles_plasebo, hacim_paneli, ols_nw

ON_KAYIT = "ON_KAYIT_ASAMALI.md"
CIKTI = "data/geriye_asamali"
DENEME_SAYISI = 45                     # 40 (ON_KAYIT_SAGLAMLIK) + oran ayristirma 2 + F1-F3
MALIYETLER = (0.00125, 0.0025, 0.005)  # tek yon
EK_GECIKME = 91
ORAN_BLOK = 3                          # ay, oran permutasyon plasebosu
MIN_UYGUN = 30                         # P6/F secimi icin ay basina en az uygun hisse
MIN_E30 = 10                           # hisse orani ve P3 (XU030) icin en az temel verili uye
MIN_KAPSAMA = 60.0                     # asama 3: aylik medyan temel veri kapsamasi (% BIST 100 uyesi) alt siniri
MAKS_ATLANAN = 0.25                    # asama 3: atlanan ay payi ust siniri
SOZLESME_FIYAT_HATASI = 0.10          # 04.12 (paket79): evrenin %10'undan fazlasinin fiyati yoksa veri sozlesmesi ihlali
DONEM = {1: ("2021-06-30", None), 2: ("2021-06-30", None), 3: ("2016-06-30", "2021-05-31")}
ALT3 = (("2016-07-01", "2018-12-31", "2016-2018"), ("2019-01-01", "2021-06-30", "2019-2021"))
VARLIK_KOD = ("1BL", "1Z")             # Is Yatirim: XI_29 toplam varliklar / UFRS (banka) aktif toplami; yoksa ada gore


# ------------------------------------------------------------------ saf yardimcilar (testli)
def uyeler(uyelik, d, endeks):
    anah = sorted(k for k in uyelik if not k.startswith("ONCESI") and k <= str(d))
    if anah:
        return list(uyelik[anah[-1]].get(endeks, []))
    onc = [k for k in uyelik if k.startswith("ONCESI")]
    return list(uyelik[onc[0]].get(endeks, [])) if onc else []


def oran_bilesen(prim, sigma, hedef_sig):
    """P3 hisse orani kurali (faktor_portfoy sabitleri): taban(prim) x min(1, hedef/sigma). (taban, vol_carpan, oran)"""
    taban = min(fp.ORAN_MAKS, max(fp.ORAN_MIN, fp.PRIM_TABAN + fp.PRIM_EGIM * prim)) if prim is not None else 0.5
    vc = min(1.0, hedef_sig / sigma) if sigma and sigma > 0 else 1.0
    return taban, vc, taban * vc


def blok_permutasyon(degerler, blok, rng):
    """Aylik oran dizisini blok blok karistirir (ortalama maruziyet ayni, zamanlama rastgele)."""
    b = [list(degerler[i:i + blok]) for i in range(0, len(degerler), blok)]
    sira = rng.permutation(len(b))
    return [x for j in sira for x in b[j]]


def max5(kapanis, gun, pencere=21, k=5, min_gozlem=15):
    c = kapanis.loc[:gun].dropna().tail(pencere + 1)
    r = c.pct_change().dropna()
    if len(r) < min_gozlem:
        return None
    return float(r.sort_values(ascending=False).head(k).mean())


def _tr_upper(s):
    return (s or "").replace("i", "İ").replace("ı", "I").upper()


def varlik_kodu(kalemler):
    for k in VARLIK_KOD:
        if k in kalemler:
            return k
    for k, v in kalemler.items():
        ad = _tr_upper(v.get("ad")).strip()
        if ad.startswith("TOPLAM VARLIK") or ad.startswith("AKTİF TOPLAM") or ad.startswith("TOPLAM AKTİF") or ad == "VARLIKLAR TOPLAMI":
            return k
    return None


def buyume_pit(ham, sembol, d, kapt, ek=0):
    """F2: toplam varligin yillik buyumesi (TL), d gununde bilinen son donem (KAP tarihi; yoksa donem sonu + gecikme + ek)."""
    from h4_bilanco_surprizi import GECIKME
    from temel_carpan_gozlem import seri
    kal = ((ham.get("TRY") or {}).get("kalemler") or {})
    kod = varlik_kodu(kal)
    if not kod:
        return None
    a = seri(ham, "TRY", kod)
    best = None
    for (y, p) in sorted(a):
        k = kapt.get((sembol, f"{y}/{p:02d}"))
        bil = dt.date.fromisoformat(k) if k else \
            (pd.Timestamp(year=y, month=p, day=1) + pd.offsets.MonthEnd(0) + pd.Timedelta(days=GECIKME[p])).date()
        if bil + dt.timedelta(days=ek) <= d:
            best = (y, p)
    if not best:
        return None
    y, p = best
    a0 = a.get((y - 1, p))
    return (a[best] / a0 - 1) if (a0 and a0 > 0 and a[best] is not None) else None


def tercile_fark(skor, ret, yon=1):
    """Ucte bir fark: yon=1 ise ust - alt, yon=-1 ise alt - ust (beklenen yon pozitif)."""
    x = pd.concat([pd.Series(skor, dtype=float), pd.Series(ret, dtype=float)], axis=1, keys=["s", "r"]).dropna()
    if len(x) < 9:
        return None
    ust, alt = x["s"] >= x["s"].quantile(2 / 3), x["s"] <= x["s"].quantile(1 / 3)
    return float((x["r"][ust].mean() - x["r"][alt].mean()) * yon)


def duzeltme_karsilastir(eski, yeni, kodlar=("3Z", "2O"), esik=0.01, borsa="TRY"):
    """Ayni (kalem, donem) icin eski ve yeni ham degerleri: (karsilastirilan, %1'den fazla degisen, ornek, sifira donen)."""
    n, deg, sif, ornek = 0, 0, 0, []
    for kod in kodlar:
        e = (((eski.get(borsa) or {}).get("kalemler") or {}).get(kod) or {}).get("v") or {}
        y = (((yeni.get(borsa) or {}).get("kalemler") or {}).get(kod) or {}).get("v") or {}
        for donem in set(e) & set(y):
            try:
                a, b = float(e[donem]), float(y[donem])
            except (TypeError, ValueError):
                continue
            n += 1
            if abs(b - a) > esik * max(abs(a), 1.0):
                deg += 1
                sif += (b == 0 and a != 0)
                if len(ornek) < 5:
                    ornek.append({"kalem": kod, "donem": donem, "eski": a, "yeni": b})
    return n, deg, ornek, sif


def ozet_p(top, gtop):
    top = np.asarray(top, dtype=float)
    return {"n": len(top), "gercek_toplam_pct": round(float(gtop), 2), "plasebo_medyan_pct": round(float(np.median(top)), 2),
            "plasebo_p5_pct": round(float(np.percentile(top, 5)), 2), "plasebo_p95_pct": round(float(np.percentile(top, 95)), 2),
            "p": round(float((top >= gtop).mean()), 4)}


def nw(a, b, lag=10):
    from h_testleri import newey_west
    f = (a.pct_change() - b.pct_change()).dropna() * 100
    return newey_west(list(f.values), lag)


def nw_aylik(a, b, lag=2):
    from h_testleri import newey_west
    f = (aylik(a) - aylik(b)).dropna()
    return newey_west(list(f.values), lag)


# ------------------------------------------------------------------ yorumlar (ON_KAYIT_ASAMALI.md; onceden yazildi, baglayici degil)
def yorum1(s):
    o, ad, pl = s["olcu"], s["alt_donem"], s["plasebo"]
    sik = (ad.get("sikilasma donemi") or {}).get("P6_sistem") or {}
    k = {"P6_sistem_nakitten_iyi": (o["P6_sistem"].get("fark_nakit_puan") or -1) > 0,
         "sikilasmada_nakitten_iyi": (sik.get("fark_nakit_puan") or -1) > 0,
         "secim_XU030a_katki_t>1.65": (s["xu030_kiyas"]["P6_sistem-Oran_kurali_XU030"].get("t") or 0) > 1.65,
         "maliyet_0.25_sonrasi_nakitten_iyi": (s["maliyet"].get("P6_sistem@0.0025", {}).get("fark_nakit_puan") or -1) > 0,
         "oran_plasebo_p<0.10": (pl.get("oran_permutasyon") or {}).get("p", 1) < 0.10}
    k = {kk: bool(v) for kk, v in k.items()}
    oran_iyi = bool((o["Oran_kurali_XU030"].get("fark_nakit_puan") or -1) > 0)
    if all(k.values()):
        sonuc = "SISTEM_DESTEKLI"
    elif k["secim_XU030a_katki_t>1.65"] and k["P6_sistem_nakitten_iyi"]:
        sonuc = "SECIM_KATKILI_NAKIT_RISKI"
    elif k["oran_plasebo_p<0.10"] and oran_iyi:
        sonuc = "ENDEKS_YETER"
    else:
        sonuc = "NAKIT"
    return {"kosullar": k, "oran_kurali_nakitten_iyi": oran_iyi, "sonuc": sonuc}


def yorum2(s):
    out = {}
    for f in ("F1", "F2", "F3"):
        pl, oz = s["plasebo"], s["ozel"].get(f, {})
        k = {"duz_p<0.05": (pl.get(f + "_duz") or {}).get("p", 1) < 0.05,
             "buyukluk_eslesmeli_p<0.05": (pl.get(f + "_eslesmeli") or {}).get("p", 1) < 0.05,
             "ucte_bir_fark_t>2": (oz.get("ucte_bir_fark") or {}).get("t", 0) > 2.0,
             "dsr>0.95": ((oz.get("dsr") or {}).get("dsr") or 0) > 0.95}
        k = {kk: bool(v) for kk, v in k.items()}
        n = sum(k.values())
        out[f] = {"kosullar": k, "sonuc": "ADAY" if n == 4 else ("ZAYIF_ADAY" if n >= 2 else "YOK")}
    return out


def yorum3(s):
    if s.get("veri_yetersiz"):
        return {"sonuc": "VERI_YETERSIZ", "neden": s["veri_yetersiz"]}
    out, pl = {}, s["plasebo"]
    for k in ("P6", "P3_E30", "F1", "F2", "F3"):
        a = (pl.get(k + "_tam_duz") or {}).get("p", 1) < 0.05
        b = (s["evren_fark"].get(k) or {}).get("t", 0) > 1.65
        out[k] = "BAGIMSIZ_TEYIT" if (a and b) else ("KISMI" if (a or b) else "TEYIT_YOK")
    oi = (s["olcu"]["Oran_kurali_XU030"].get("fark_nakit_puan") or -1) > 0 and (pl.get("oran_permutasyon") or {}).get("p", 1) < 0.10
    out["Oran_kurali"] = "BAGIMSIZ_TEYIT" if oi else "TEYIT_YOK"
    return {"sonuc": out}


# ------------------------------------------------------------------ veri
def evds_aylik(kod, bas):
    anahtar = os.environ.get("TCMB_EVDS_API_KEY")
    if not anahtar:
        return None
    out = {}
    for x in g.evds_parcali(kod, bas, dt.date.today(), anahtar):
        p = x["tarih"].split("-")
        try:
            if len(p) == 2:
                out[(int(p[0]), int(p[1]))] = float(x["deger"])
            elif len(p) == 3:
                out[(int(p[2]), int(p[1]))] = float(x["deger"])       # gunluk: ayin son degeri kalir
        except ValueError:
            continue
    return out or None


def evds_gunluk_kararlar(bas, bit):
    """Bagimsiz donem nakit getirisi: TCMB ort. fonlama maliyeti (TP.APIFON4) gunluk -> faiz_serisi bicimi."""
    anahtar = os.environ.get("TCMB_EVDS_API_KEY")
    if not anahtar:
        return {}
    k = {}
    for x in g.evds_parcali("TP.APIFON4", bas, bit, anahtar):
        try:
            gg, aa, yy = x["tarih"].split("-")
            k[f"{yy}-{aa}-{gg}"] = {"politika_faizi": float(x["deger"])}
        except ValueError:
            continue
    return k


def baglam(asama):
    from alarm_karne import SEKTOR
    from h_testleri import _cek, panel_kur
    bas, bit = DONEM[asama]
    kapt = g.kap_tarihleri()
    uyelik = json.load(open("data/endeks_uyelik/donemsel.json", encoding="utf-8"))["uyelik"]
    xu = _cek("XU030", False)
    takvim = xu.index
    import yfinance as yf
    u = yf.download("USDTRY=X", start="2012-01-01", progress=False, auto_adjust=False)["Close"]
    usd = u.iloc[:, 0] if hasattr(u, "columns") else u
    usd.index = pd.to_datetime(usd.index).tz_localize(None).normalize()
    kararlar = g.faiz_kararlari()
    if asama == 3:
        kararlar = {**evds_gunluk_kararlar(dt.date(2015, 12, 1), dt.date(2020, 9, 30)),
                    **{t: v for t, v in kararlar.items() if t >= "2020-10-01"}}
    gf = pk.gun_faiz(takvim, pk.faiz_serisi(takvim, kararlar))
    ay_sonlari = [x for x in pd.Series(takvim, index=takvim).groupby(takvim.to_period("M")).max()
                  if x >= pd.Timestamp(bas) and (bit is None or x <= pd.Timestamp(bit))]
    if bit is None and ay_sonlari and ay_sonlari[-1] == takvim[-1]:
        ay_sonlari = ay_sonlari[:-1]
    tum = sorted({s for x in ay_sonlari for e in ("XU100", "XU030") for s in uyeler(uyelik, x.date(), e)}
                 | (set(tp.liste("config/bist100_uyeler.txt")) if asama != 3 else set()))
    C, O, _, hata = panel_kur(tum, {}, adj=False)
    C, O = C.reindex(takvim), O.reindex(takvim)
    if asama == 3:
        tufe = evds_aylik("TP.BEK.S01.E.U", dt.date(2015, 6, 1)) or {}
        pf = evds_aylik("TP.APIFON4", dt.date(2015, 6, 1)) or {}
        reel_kaynak = "EVDS: TP.APIFON4 - TP.BEK.S01.E.U" if (tufe and pf) else "YOK"
    else:
        tufe = g.aylik_seri("tufe_beklenti_12ay_pct")
        fon = g.fonlama_aylik()
        pf = fon or g.aylik_seri("politika_faizi_bis_pct")
        reel_kaynak = "fonlama (TP.APIFON4)" if fon else "YEDEK: politika faizi (BIS)"
    sig = fp.ewma_vol(xu["Close"].dropna())
    pen = sig[(sig.index >= fp.HEDEF_PENCERE[0]) & (sig.index <= fp.HEDEF_PENCERE[1])]
    s100 = tp.sektor100()
    return {"asama": asama, "kapt": kapt, "uyelik": uyelik, "xu": xu, "takvim": takvim, "usd": usd, "gf": gf, "ay_sonlari": ay_sonlari,
            "tum": tum, "C": C, "O": O, "fiyat_hatasi": len(hata), "tufe": tufe, "pf": pf, "reel_kaynak": reel_kaynak, "sig": sig,
            "hedef_sig": float(pen.median()),
            "sek3": {s: SEKTOR.get(s) or s100.get(s) or ("Banka" if s in g.BANKALAR else "_" + s) for s in tum},
            "sek6": {s: s100.get(s) or SEKTOR.get(s) or ("Banka" if s in g.BANKALAR else "_" + s) for s in tum}}


def aylik_tablo(cx, ek=0, hacim=None):
    """Her ay sonu: hisse orani bilesenleri ve butun secimler (yalniz o gun bilinen veriyle)."""
    g.EK_GECIKME_GUN = ek
    onb = {}
    eski = g.temel_listeler

    def tl_(s, k_):
        if s not in onb:
            onb[s] = eski(s, k_)
        return onb[s]
    g.temel_listeler = tl_
    hamc = {}
    C, kapt = cx["C"], cx["kapt"]
    aylar, atlanan = [], []
    try:
        for gun in cx["ay_sonlari"]:
            d, ds = gun.date(), str(gun.date())
            uu = cx["usd"].loc[:gun].dropna()
            kur = float(uu.iat[-1]) if len(uu) else None
            e30 = [s for s in uyeler(cx["uyelik"], d, "XU030") if s in C.columns]
            e100 = [s for s in uyeler(cx["uyelik"], d, "XU100") if s in C.columns]
            fiyat = {s: float(C[s].loc[:gun].dropna().iat[-1]) for s in set(e30) | set(e100) if len(C[s].loc[:gun].dropna())}
            T = tp.temel_tablo(sorted(fiyat), d, fiyat, kur, kapt)
            T30 = {s: T[s] for s in e30 if s in T}
            kg = [v["ek_olculer"]["kazanc_getirisi"] for v in T30.values() if v["ek_olculer"]["kazanc_getirisi"] is not None]
            p_, t_ = g.ay_degeri(cx["pf"], d), g.ay_degeri(cx["tufe"], d)
            reel = (p_ - t_) if (p_ is not None and t_ is not None) else None
            prim = (float(np.median(kg)) - reel) if (kg and reel is not None) else None
            taban, vc, oran = oran_bilesen(prim, float(cx["sig"].loc[:gun].iat[-1]), cx["hedef_sig"])
            uygun, _ = tp.uygun_evren(e100, T, hacim=None, d=d)
            rec = {"ds": ds, "taban": taban, "vc": vc, "oran": oran, "prim": prim, "e30_temel": len(T30), "e100": len(e100),
                   "uygun": uygun, "e30_liste": list(T30), "kapsama_pct": round(100 * len([s for s in e100 if s in T]) / max(1, len(e100)), 1)}
            if len(T30) < MIN_E30 or len(uygun) < MIN_UYGUN:
                atlanan.append({"tarih": ds, "e30_temel": len(T30), "uygun": len(uygun)})
                aylar.append({**rec, "atlandi": True})
                continue
            Pg = C.loc[:gun]
            rec["P3_E30"] = fp.secim(T30, list(T30), Pg[list(T30)], cx["sek3"])[1]
            T100 = {s: T[s] for s in e100 if s in T}
            rec["P3_E100"] = fp.secim(T100, list(T100), Pg[list(T100)], cx["sek3"])[1]
            df, K, Dg = tp.kalite_deger(T, uygun)
            s6 = pd.concat([K, Dg, tp.yuzdelik(df["S"])], axis=1).mean(axis=1, skipna=False)
            rec["P6"], rec["P5"] = tp.sec(s6, cx["sek6"]), tp.sec(df["S"], cx["sek6"])
            if hacim is not None:
                hr = hacim.loc[:gun].tail(20).mean().reindex(uygun).rank(pct=True)
                rec["P6_lik25"] = tp.sec(s6.where(hr >= 0.75), cx["sek6"])
            mc = {s: fiyat[s] * onb[s]["adet"] for s in uygun if onb.get(s)}
            bm = {s: (T[s].get("oz_tl") or np.nan) / mc[s] for s in uygun if s in mc}
            ag, mx = {}, {}
            for s in uygun:
                if s not in hamc:
                    try:
                        hamc[s] = json.load(open(g.ham_yol(s), encoding="utf-8"))
                    except Exception:
                        hamc[s] = None
                ag[s] = buyume_pit(hamc[s], s, d, kapt, ek) if hamc[s] else None
                mx[s] = max5(C[s], gun)
            olc = {"bm": pd.Series(bm, dtype=float), "ag": pd.Series(ag, dtype=float), "mx": pd.Series(mx, dtype=float)}
            rec["F1"] = tp.sec(olc["bm"].where(olc["bm"] > 0), cx["sek6"])
            # ON_KAYIT: toplam varlik buyumesi en az MIN_UYGUN hissede yoksa F2 o ay secim yapmaz (nakit)
            rec["F2"] = tp.sec(-olc["ag"], cx["sek6"]) if olc["ag"].notna().sum() >= MIN_UYGUN else []
            rec["F3"] = tp.sec(-olc["mx"], cx["sek6"])
            rec["mc"], rec["olc"] = mc, {k: v.dropna().to_dict() for k, v in olc.items()}
            rec["varlik_kapsama"] = int(olc["ag"].notna().sum())
            aylar.append(rec)
    finally:
        g.temel_listeler = eski
        g.EK_GECIKME_GUN = 0
    return aylar, atlanan


def kayitlar(aylar, ad, agirlik):
    """agirlik: 'sistem' (oran/n) ya da 'tam' (1/n)."""
    out = []
    for r in aylar:
        if r.get("atlandi") or not r.get(ad):
            continue
        n = len(r[ad])
        out.append({"fiyat_tarihi": r["ds"], "secilen": r[ad], "agirlik_hisse_basi": (r["oran"] if agirlik == "sistem" else 1.0) / max(1, n)})
    return out


def oran_nav(cx, aylar, bas, son, alan="oran", sabit=None):
    o = {}
    ort_taban = np.mean([r["taban"] for r in aylar if not r.get("atlandi")])
    for r in aylar:
        if r.get("atlandi"):
            continue
        if sabit is not None:
            o[r["ds"]] = sabit
        elif alan == "yalniz_vol":
            o[r["ds"]] = ort_taban * r["vc"]
        elif alan == "yalniz_prim":
            o[r["ds"]] = r["taban"]
        else:
            o[r["ds"]] = r["oran"]
    return g.endeks_oranli(cx["xu"], cx["takvim"], cx["gf"], bas, son, o), o


def oran_plasebo(cx, oranlar, bas, son, gercek, n, tohum=20261206):
    rng = np.random.default_rng(tohum)
    d, v = list(oranlar), list(oranlar.values())
    top = []
    for _ in range(n):
        nav = g.endeks_oranli(cx["xu"], cx["takvim"], cx["gf"], bas, son, dict(zip(d, blok_permutasyon(v, ORAN_BLOK, rng))))
        top.append((nav.iat[-1] / nav.iat[0] - 1) * 100)
    return ozet_p(top, (gercek.iat[-1] / gercek.iat[0] - 1) * 100)


def faktor_serisi(cx, aylar):
    """Piyasa, SMB, HML (nokta-zaman uygun evren, esit agirlik) ve F1-F3 ucte bir farklari; bir sonraki ay getirisi."""
    C, out = cx["C"], []
    gecerli = [r for r in aylar if not r.get("atlandi")]
    for i, r in enumerate(gecerli[:-1]):
        g1, g2 = pd.Timestamp(r["ds"]), pd.Timestamp(gecerli[i + 1]["ds"])
        u = r["uygun"]
        ret = (C.loc[g2, u] / C.loc[g1, u] - 1) * 100
        mc = pd.Series(r["mc"], dtype=float).reindex(u)
        bm = pd.Series(r["olc"]["bm"], dtype=float).reindex(u)
        kucuk, buyuk = mc <= mc.quantile(1 / 3), mc >= mc.quantile(2 / 3)
        out.append({"ay": g2.strftime("%Y-%m"), "piyasa": float(ret.mean()), "SMB": float(ret[kucuk].mean() - ret[buyuk].mean()),
                    "HML": tercile_fark(bm, ret, 1), "F1": tercile_fark(bm, ret, 1),
                    "F2": tercile_fark(r["olc"]["ag"], ret, -1), "F3": tercile_fark(r["olc"]["mx"], ret, -1)})
    return pd.DataFrame(out).set_index("ay") if out else pd.DataFrame()


def secim_ozel(navs, k, F):
    from h_testleri import newey_west
    fz = (aylik(navs[k]) - aylik(navs["Evren_esit"])).dropna()
    fz.index = fz.index.strftime("%Y-%m")
    X = F.reindex(fz.index)[["piyasa", "SMB", "HML"]].dropna()
    y = fz.reindex(X.index).values
    b, t = ols_nw(y, X.values) if len(X) > 12 else (None, None)
    o = {"ay": len(fz), "ort_fazla_aylik_pct": round(float(fz.mean()), 3), "regresyon": {"katsayi[alfa,piyasa,SMB,HML]": b, "t": t},
         "bootstrap_ort_2.5_50_97.5": blok_bootstrap(fz.values), "dsr": dsr(fz.values, DENEME_SAYISI)}
    if k in F.columns:
        o["ucte_bir_fark"] = newey_west([float(x) for x in F[k].dropna().values], 2)
    return o


def maliyetli(fn, maliyet):
    eski = pk.YON_MALIYET
    pk.YON_MALIYET = maliyet
    try:
        return fn()
    finally:
        pk.YON_MALIYET = eski


def duzeltme_kontrolu():
    """Git gecmisinde data/temel/ham_*.json ilk surumu ile su anki surum: ayni donemin 3Z/2O degeri degismis mi (TL ve USD)?
    Enflasyon muhasebesinde (TMS 29) gecmis donemler her ceyrek guncel alim gucune yeniden ifade edilir; bu kontrol bunun boyutunu olcer."""
    try:
        dosyalar = sorted(f for f in os.listdir("data/temel") if f.startswith("ham_"))
        top = {b: {"karsilastirilan_deger": 0, "degisen": 0, "sifira_donen": 0} for b in ("TRY", "USD")}
        dsay, ornek = 0, []
        for f in dosyalar:
            yol = f"data/temel/{f}"
            h = subprocess.run(["git", "log", "--format=%H", "--reverse", "--", yol], capture_output=True, text=True, timeout=60).stdout.split()
            if len(h) < 2:
                continue
            eski = json.loads(subprocess.run(["git", "show", f"{h[0]}:{yol}"], capture_output=True, text=True, timeout=60).stdout)
            yeni = json.load(open(yol, encoding="utf-8"))
            dsay += 1
            for b in top:
                a, d_, o, z = duzeltme_karsilastir(eski, yeni, borsa=b)
                top[b]["karsilastirilan_deger"] += a
                top[b]["degisen"] += d_
                top[b]["sifira_donen"] += z
                ornek += [{"sembol": f[4:-5], "borsa": b, **x} for x in o][:1]
        for b, v in top.items():
            v["degisen_pct"] = round(100 * v["degisen"] / v["karsilastirilan_deger"], 2) if v["karsilastirilan_deger"] else None
        return {"dosya": dsay, **top, "ornek": ornek[:12]}
    except Exception as e:
        return {"hata": f"{type(e).__name__}: {e}"}


# ------------------------------------------------------------------ asamalar
def ortak_navlar(cx, aylar, adlar, bas, son, sek):
    navs, devir = {}, {}
    for ad in adlar:
        for tur in ("sistem", "tam"):
            k = kayitlar(aylar, ad, tur)
            if k:
                navs[f"{ad}_{tur}"], devir[f"{ad}_{tur}"] = pk.p3(k, cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son)
    gecerli = [r for r in aylar if not r.get("atlandi")]
    ew = [{"fiyat_tarihi": r["ds"], "secilen": r["uygun"], "agirlik_hisse_basi": 1.0 / len(r["uygun"])} for r in gecerli]
    navs["Evren_esit"] = pk.p3(ew, cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son)[0]
    navs["Oran_kurali_XU030"], oranlar = oran_nav(cx, aylar, bas, son)
    navs["XU030"] = pk.p0(cx["xu"], bas, son)
    navs["Nakit"] = g.nakit_nav(cx["gf"], cx["takvim"], bas, son)
    return navs, devir, oranlar


def bas_son(cx, aylar):
    ilk = next(r["ds"] for r in aylar if not r.get("atlandi"))
    return int(cx["takvim"].searchsorted(pd.Timestamp(ilk))), len(cx["takvim"]) - 1


def asama1(cx, n_pl):
    hacim = hacim_paneli(cx["tum"], "2021-01-01").reindex(cx["takvim"])
    aylar, atl = aylik_tablo(cx, 0, hacim)
    bas, son = bas_son(cx, aylar)
    navs, devir, oranlar = ortak_navlar(cx, aylar, ("P3_E30", "P3_E100", "P6", "P5"), bas, son, cx["sek6"])
    navs["P6_lik25_tam"] = pk.p3(kayitlar(aylar, "P6_lik25", "tam"), cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son)[0]
    navs["Oran_sabit_XU030"] = oran_nav(cx, aylar, bas, son, sabit=float(np.mean(list(oranlar.values()))))[0]
    navs["Oran_yalniz_vol"] = oran_nav(cx, aylar, bas, son, alan="yalniz_vol")[0]
    navs["Oran_yalniz_prim"] = oran_nav(cx, aylar, bas, son, alan="yalniz_prim")[0]
    hedef_p1 = float(cx["sig"][(cx["sig"].index >= pk.HEDEF_PENCERE[0]) & (cx["sig"].index <= pk.HEDEF_PENCERE[1])].median())
    navs["P1"] = pk.p1(cx["xu"], bas, son, cx["gf"], hedef_p1)
    nak = navs["Nakit"]
    # 1D maliyet
    mal = {}
    for m in MALIYETLER[1:]:
        for ad, tur in (("P6", "sistem"), ("P6", "tam"), ("P3_E30", "sistem")):
            nv = maliyetli(lambda: pk.p3(kayitlar(aylar, ad, tur), cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son)[0], m)
            mal[f"{ad}_{tur}@{m}"] = g.ozet(nv, nak)
        mal[f"Oran_kurali_XU030@{m}"] = g.ozet(maliyetli(lambda: oran_nav(cx, aylar, bas, son)[0], m), nak)
    yil = (son - bas + 1) / 252
    # 1E gecikme
    aylar91, _ = aylik_tablo(cx, EK_GECIKME, None)
    for tur in ("sistem", "tam"):
        navs[f"P6_{tur}_gecikme91"] = pk.p3(kayitlar(aylar91, "P6", tur), cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son)[0]
    s = {"olcu": {k: g.ozet(v, nak) for k, v in navs.items()}, "maliyet": mal,
         "yillik_devir": {k: round(v / yil, 2) for k, v in devir.items()}, "alt_donem": {}, "plasebo": {}, "atlanan": atl,
         "duzeltme": duzeltme_kontrolu()}
    s["xu030_kiyas"] = {"P6_tam-XU030": nw(navs["P6_tam"], navs["XU030"]), "P6_lik25_tam-XU030": nw(navs["P6_lik25_tam"], navs["XU030"]),
                        "P3_E30_tam-XU030": nw(navs["P3_E30_tam"], navs["XU030"]),
                        "P6_sistem-Oran_kurali_XU030": nw(navs["P6_sistem"], navs["Oran_kurali_XU030"]),
                        "P3_E30_sistem-Oran_kurali_XU030": nw(navs["P3_E30_sistem"], navs["Oran_kurali_XU030"]),
                        "Oran_kurali_XU030-P1": nw(navs["Oran_kurali_XU030"], navs["P1"]),
                        "Oran_kurali_XU030-Oran_sabit_XU030": nw(navs["Oran_kurali_XU030"], navs["Oran_sabit_XU030"])}
    for a, b, ad in g.ALT_DONEMLER:
        s["alt_donem"][ad] = {k: g.ozet(v.loc[a:b] / v.loc[a:b].iat[0], nak.loc[a:b] / nak.loc[a:b].iat[0]) for k, v in navs.items() if len(v.loc[a:b]) > 20}
    if n_pl:
        um = {r["ds"]: r["uygun"] for r in aylar if not r.get("atlandi")}
        s["plasebo"]["P6_sistem_duz"] = duz_plasebo(kayitlar(aylar, "P6", "sistem"), um, cx["sek6"], cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son, navs["P6_sistem"], n_pl)
        s["plasebo"]["P6_tam_duz"] = duz_plasebo(kayitlar(aylar, "P6", "tam"), um, cx["sek6"], cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son, navs["P6_tam"], n_pl)
        u30 = {r["ds"]: r["e30_liste"] for r in aylar if not r.get("atlandi")}
        s["plasebo"]["P3_E30_tam_duz"] = duz_plasebo(kayitlar(aylar, "P3_E30", "tam"), u30, cx["sek3"], cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son, navs["P3_E30_tam"], n_pl)
        s["plasebo"]["oran_permutasyon"] = oran_plasebo(cx, oranlar, bas, son, navs["Oran_kurali_XU030"], n_pl)
    s["oranlar"] = {k: round(v, 3) for k, v in oranlar.items()}
    return s, navs, aylar


def asama2(cx, n_pl):
    aylar, atl = aylik_tablo(cx, 0, None)
    bas, son = bas_son(cx, aylar)
    navs, devir, _ = ortak_navlar(cx, aylar, ("F1", "F2", "F3"), bas, son, cx["sek6"])
    navs = {k: v for k, v in navs.items() if not k.endswith("_sistem")}
    navs["P6_tam"] = pk.p3(kayitlar(aylar, "P6", "tam"), cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son)[0]
    nak = navs["Nakit"]
    F = faktor_serisi(cx, aylar)
    s = {"olcu": {k: g.ozet(v, nak) for k, v in navs.items()}, "alt_donem": {}, "plasebo": {}, "atlanan": atl,
         "varlik_kapsama_medyan": float(np.median([r.get("varlik_kapsama", 0) for r in aylar if not r.get("atlandi")])),
         "ozel": {}, "xu030_kiyas": {}}
    for f in [x for x in ("F1", "F2", "F3") if x + "_tam" in navs]:
        navs[f] = navs.pop(f + "_tam")
        s["olcu"][f] = s["olcu"].pop(f + "_tam")
        s["ozel"][f] = secim_ozel(navs, f, F)
        s["xu030_kiyas"][f + "-XU030"] = nw(navs[f], navs["XU030"])
    for a, b, ad in g.ALT_DONEMLER:
        s["alt_donem"][ad] = {k: g.ozet(v.loc[a:b] / v.loc[a:b].iat[0], nak.loc[a:b] / nak.loc[a:b].iat[0]) for k, v in navs.items() if len(v.loc[a:b]) > 20}
    if n_pl:
        um = {r["ds"]: r["uygun"] for r in aylar if not r.get("atlandi")}
        mc = {r["ds"]: r["mc"] for r in aylar if not r.get("atlandi")}
        for f in [x for x in ("F1", "F2", "F3") if x in navs]:
            k = kayitlar(aylar, f, "tam")
            s["plasebo"][f + "_duz"] = duz_plasebo(k, um, cx["sek6"], cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son, navs[f], n_pl)
            s["plasebo"][f + "_eslesmeli"] = esles_plasebo(k, mc, um, cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son, navs[f], n_pl)
    s["faktorler"] = F.round(3).reset_index().to_dict("records") if len(F) else []
    return s, navs, aylar


def asama3(cx, n_pl):
    if cx["reel_kaynak"] == "YOK":
        return {"veri_yetersiz": "EVDS anahtari yok ya da seri cekilemedi (reel faiz/nakit)"}, {}, []
    aylar, atl = aylik_tablo(cx, 0, None)
    gec = [r for r in aylar if not r.get("atlandi")]
    s = {"atlanan": atl, "ay": len(aylar), "gecerli_ay": len(gec),
         "kapsama_medyan_pct": float(np.median([r["kapsama_pct"] for r in aylar])) if aylar else 0}
    if not gec or len(atl) > MAKS_ATLANAN * len(aylar) or s["kapsama_medyan_pct"] < MIN_KAPSAMA:
        s["veri_yetersiz"] = f"atlanan ay {len(atl)}/{len(aylar)}, medyan temel kapsama %{s['kapsama_medyan_pct']}"
        return s, {}, aylar
    bas, son = bas_son(cx, aylar)
    son = min(son, int(cx["takvim"].searchsorted(pd.Timestamp(DONEM[3][1]), side="right")) + 21)   # son secimden bir ay sonra
    son = min(son, len(cx["takvim"]) - 1)
    navs, devir, oranlar = ortak_navlar(cx, aylar, ("P3_E30", "P6", "P5", "F1", "F2", "F3"), bas, son, cx["sek6"])
    nak = navs["Nakit"]
    F = faktor_serisi(cx, aylar)
    s.update({"olcu": {k: g.ozet(v, nak) for k, v in navs.items()}, "alt_donem": {}, "plasebo": {}, "evren_fark": {}, "ozel": {}})
    for k in ("P6", "P3_E30", "F1", "F2", "F3"):
        s["evren_fark"][k] = nw_aylik(navs[k + "_tam"], navs["Evren_esit"]) if k + "_tam" in navs else {"durum": "secim yok"}
    for k in ("F1", "F2", "F3"):
        if k in F.columns:
            from h_testleri import newey_west
            s["ozel"][k + "_ucte_bir_fark"] = newey_west([float(x) for x in F[k].dropna().values], 2)
    for a, b, ad in ALT3:
        s["alt_donem"][ad] = {k: g.ozet(v.loc[a:b] / v.loc[a:b].iat[0], nak.loc[a:b] / nak.loc[a:b].iat[0]) for k, v in navs.items() if len(v.loc[a:b]) > 20}
    if n_pl:
        um = {r["ds"]: r["uygun"] for r in gec}
        for k in [x for x in ("P6", "F1", "F2", "F3") if x + "_tam" in navs]:
            s["plasebo"][k + "_tam_duz"] = duz_plasebo(kayitlar(aylar, k, "tam"), um, cx["sek6"], cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son, navs[k + "_tam"], n_pl)
        u30 = {r["ds"]: r["e30_liste"] for r in gec}
        s["plasebo"]["P3_E30_tam_duz"] = duz_plasebo(kayitlar(aylar, "P3_E30", "tam"), u30, cx["sek3"], cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son, navs["P3_E30_tam"], n_pl)
        s["plasebo"]["oran_permutasyon"] = oran_plasebo(cx, oranlar, bas, son, navs["Oran_kurali_XU030"], n_pl)
    return s, navs, aylar


# ------------------------------------------------------------------ cikti
def md(s):
    a = s["asama"]
    L = [f"# Asamali geriye test - Asama {a} ({s['uretim_utc'][:16]} UTC)", "",
         f"On kayit `{(s.get('on_kayit_sha256') or '')[:16]}`. Kesif, baglayici degil; portfoy kurallarini degistirmez. "
         f"{s.get('bas')} -> {s.get('son')}. Reel faiz: {s.get('reel_kaynak')}. Fiyat hatasi: {s.get('fiyat_hatasi')}. "
         f"Primi hesaplanamayan ay: {len(s.get('prim_eksik_ay') or [])} {(s.get('prim_eksik_ay') or [])[:3]}. "
         f"Veri sozlesmesi: {s.get('sozlesme')}. Meta: {json.dumps(s.get('meta') or {}, ensure_ascii=False)}", ""]
    y = s.get("yorum") or {}
    L += [f"## Yorum: {json.dumps(y, ensure_ascii=False, default=str)}", ""]
    if s.get("olcu"):
        L += ["| Portfoy | Toplam % | Yillik % | Fark nakit (puan) | Vol % | Maks dusus % | Negatif 12 ay % | Nakitten kotu 12 ay % |",
              "|---|---|---|---|---|---|---|---|"]
        for k, o in s["olcu"].items():
            L.append(f"| {k} | {o.get('toplam_pct')} | {o.get('yillik_pct')} | {o.get('fark_nakit_puan')} | {o.get('yillik_vol_pct')} | "
                     f"{o.get('maks_dusus_pct')} | {o.get('negatif_12ay_pay_pct')} | {o.get('nakitten_kotu_12ay_pay_pct')} |")
        L.append("")
    for baslik, alan in (("XU030 kiyasi (gunluk fark, NW)", "xu030_kiyas"), ("Evren ortalamasina gore (aylik, NW)", "evren_fark"),
                         ("Maliyet", "maliyet"), ("Yillik devir", "yillik_devir"), ("Ozel", "ozel"), ("Duzeltme kontrolu", "duzeltme")):
        if s.get(alan):
            L += [f"## {baslik}", ""]
            v = s[alan]
            if isinstance(v, dict):
                for k, x in v.items():
                    if isinstance(x, dict) and "yillik_pct" in x:
                        x = {kk: x.get(kk) for kk in ("yillik_pct", "fark_nakit_puan", "maks_dusus_pct")}
                    L.append(f"- {k}: {json.dumps(x, ensure_ascii=False, default=str)}")
            L.append("")
    if s.get("plasebo"):
        L += ["## Plasebolar", ""]
        for k, v in s["plasebo"].items():
            L.append(f"- {k}: gercek %{v['gercek_toplam_pct']} | medyan %{v['plasebo_medyan_pct']} (%5-%95 {v['plasebo_p5_pct']}/{v['plasebo_p95_pct']}) | p={v['p']}")
        L.append("")
    if s.get("alt_donem"):
        L += ["## Alt donemler (yillik % / fark nakit)", ""]
        for ad, d_ in s["alt_donem"].items():
            L.append(f"- {ad}: " + "; ".join(f"{k} {v.get('yillik_pct')} ({v.get('fark_nakit_puan')})" for k, v in d_.items()))
        L.append("")
    if s.get("atlanan"):
        L += [f"Atlanan ay: {len(s['atlanan'])} {s['atlanan'][:6]}", ""]
    L += ["Gozlem amaclidir, tavsiye degildir.", ""]
    return "\n".join(L)


def main():
    from h_testleri import sha256
    asama = int(os.environ.get("ASAMA", "1"))
    sha = sha256(ON_KAYIT)
    if not sha:
        raise SystemExit(f"{ON_KAYIT} yok")
    n_pl = int(os.environ.get("PLASEBO_N", pk.PLASEBO_SIM))
    cx = baglam(asama)
    s, navs, aylar = {1: asama1, 2: asama2, 3: asama3}[asama](cx, n_pl)
    s.update({"asama": asama, "uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "on_kayit_sha256": sha,
              "git_sha": os.environ.get("GITHUB_SHA"), "reel_kaynak": cx["reel_kaynak"], "fiyat_hatasi": cx["fiyat_hatasi"],
              "evren_tum": len(cx["tum"]), "deneme_sayisi": DENEME_SAYISI,
              "prim_eksik_ay": [r["ds"] for r in aylar if r.get("prim") is None]})
    if navs:
        n0 = next(iter(navs.values()))
        s["bas"], s["son"] = str(n0.index[0].date()), str(n0.index[-1].date())
    s["yorum"] = {1: yorum1, 2: yorum2, 3: yorum3}[asama](s) if (navs or asama == 3) else None
    # 04.12 (paket79): sonuc meta verisi ve veri sozlesmesi (sonuc_meta.py). Ihlal sonuc YAZILDIKTAN sonra firlatilir:
    # cikti commit edilir (if: always()) ama is akisi kirmizi olur.
    import sonuc_meta as sm
    bas_ = s.get("bas") or DONEM[asama][0]
    s["meta"] = sm.meta(fiyat_paneller=(cx["C"], cx["xu"][["Close"]]), eksik=sm.eksik_orani(cx["C"], bas_, s.get("son")),
                        ek={"deneme_defter": _defter_say()})
    try:
        sm.sozlesme([("primi_hesaplanamayan_ay", len(s["prim_eksik_ay"]), 0, "ust"),
                     ("fiyat_hatasi_payi", round(cx["fiyat_hatasi"] / max(1, len(cx["tum"])), 4), SOZLESME_FIYAT_HATASI, "ust")])
        s["sozlesme"], ihlal = "GECTI", None
    except sm.SozlesmeIhlali as e:
        s["sozlesme"], ihlal = str(e), e
    yol = f"{CIKTI}/asama{asama}"
    os.makedirs(yol, exist_ok=True)
    json.dump(s, open(f"{yol}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    if navs:
        pd.DataFrame(navs).to_csv(f"{yol}/nav.csv")
    sec_alan = ("ds", "oran", "taban", "vc", "prim", "kapsama_pct", "atlandi", "P3_E30", "P3_E100", "P6", "P5", "P6_lik25", "F1", "F2", "F3")
    json.dump([{k: r.get(k) for k in sec_alan if k in r} for r in aylar], open(f"{yol}/secimler.json", "w", encoding="utf-8"), ensure_ascii=False)
    open(f"{yol}/sonuc.md", "w", encoding="utf-8").write(md(s))
    print(md(s))
    if ihlal:
        raise ihlal


def _defter_say():
    try:
        import arastirma_defteri
        return arastirma_defteri.toplam_deneme()
    except Exception:
        return None


if __name__ == "__main__":
    main()
