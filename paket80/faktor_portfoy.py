#!/usr/bin/env python3
"""FAKTOR PORTFOYU (P3) - 02.12.2026, paket66. SALT OLCUM / MODEL PORTFOY. Emir uretmez, tavsiye degildir.

Kurallar ON_KAYIT_PORTFOY_KIYAS.md "P3" bolumundedir; bu dosyadaki sabitler oradaki tabloyla aynidir.
Ayda bir (ayin ilk is gunu) calisir: o gunun depo verisiyle (temel_carpan, makro_akim_reel, fiyat) secim yapar ve
data/faktor_portfoy/secim_gecmisi.json'a EKLER (sonradan degistirilmez). portfoy_kiyas.py P3'u bu kayittan simule eder;
boylece P3 her ay yalniz o gun bilinen veriyle kurulmus olur (ileriye bakis yok).

1) Hisse orani (makro kural):
   prim = evren medyan kazanc getirisi (1/F/K, TL, son 12 ay) - ex-ante reel faiz (makro_akim_reel.json)
   taban = sinirla(0,60 + 0,08 x prim; 0,20; 1,00)
   oynaklik carpani = min(1; hedef / sigma)   sigma: XU030 EWMA (lambda 0,94) yillik; hedef: 2023-12-04..2026-07-07 medyani
   hisse orani = taban x oynaklik carpani. Kalan nakit (politika faizi).
2) Hisse secimi (evren config/universe.yml):
   Kalite  K = ort( yuzdelik(ROE USD), (kalite_kar_usd + kalite_ozkaynak_usd)/2 )
   Deger   D = ort( yuzdelik(1 / normalize F/K USD), yuzdelik(1 / (PD/DD / ROE)) )   (biri yoksa digeri)
   Skor = ort(K, D). Iki grup da tanimli olmali.
   02.12 (paket68): momentum CIKARILDI. H8 (30.10) 6-1 ay momentumu kendi verimizde KENAR_YOK buldu; 12-1 ay ayni fikrin
   parametre degisikligidir (ARASTIRMA_CERCEVESI kural 6 ruhu). 12-1 ay getirisi tabloda yalniz BILGI olarak raporlanir.
   En yuksek skordan baslayarak 10 hisse; ayni sektorde en fazla 2; Banka + Holding en fazla 4 hisse (%40).
   Hisse kismi esit agirlik. Son bilancosu yasal son tarihi gecmis ve aciklanmamis hisse secilmez.
"""
import datetime as dt
import json
import os
import re
import sys

import numpy as np
import pandas as pd

CIKTI = "data/faktor_portfoy"
N_HISSE = 10
MAKS_SEKTOR = 2
MAKS_BANKA_HOLDING = 4
PRIM_TABAN, PRIM_EGIM, ORAN_MIN, ORAN_MAKS = 0.60, 0.08, 0.20, 1.00
LAMBDA = 0.94
HEDEF_PENCERE = ("2023-12-04", "2026-07-07")
MOM_UZUN, MOM_KISA = 252, 21


def oku(yol):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except Exception:
        return None


def evren():
    return [l.strip()[2:].split("#")[0].strip() for l in open("config/universe.yml", encoding="utf-8")
            if l.strip().startswith("- ")]


def temel():
    """temel_carpan.json (30) + temel_carpan_bist100.json'dan eksikler (TCELL, TRALT)."""
    a = (oku("data/temel_carpan.json") or {}).get("semboller") or {}
    b = (oku("data/temel_carpan_bist100.json") or {}).get("semboller") or {}
    out = dict(b)
    out.update(a)
    return out, (oku("data/temel_carpan.json") or {}).get("olusturma_utc")


def yuzdelik(s, yuksek_iyi=True):
    s = pd.Series(s, dtype=float)
    r = s.rank(pct=True, ascending=yuksek_iyi)
    return r.where(s.notna())


def ewma_vol(c):
    r = c.pct_change().fillna(0.0).values
    var = 1e-4   # 04.12 (paket78): sabit ex-ante baslangic (onceden ilk 20 gunun varyansi = gelecek bilgisi); kullanilan donemde etkisiz
    out = np.empty(len(r))
    for i, x in enumerate(r):
        var = LAMBDA * var + (1 - LAMBDA) * x * x
        out[i] = np.sqrt(var * 252)
    return pd.Series(out, index=c.index)


def hisse_orani(T, ev, xu):
    mk = oku("data/makro_akim_reel.json") or {}
    rf = (mk.get("ozet") or {}).get("reel_faiz") or {}
    reel = rf.get("ex_ante_reel_faiz_pct")      # TCMB ort. fonlama maliyeti ve 12 ay TUFE beklentisinden (EVDS)
    kg = [((T.get(s) or {}).get("ek_olculer") or {}).get("kazanc_getirisi") for s in ev]
    kg = [x for x in kg if x is not None]
    med = float(np.median(kg)) if kg else None
    prim = (med - reel) if (med is not None and reel is not None) else None
    taban = min(ORAN_MAKS, max(ORAN_MIN, PRIM_TABAN + PRIM_EGIM * prim)) if prim is not None else 0.5
    sig = ewma_vol(xu.dropna())
    pen = sig[(sig.index >= HEDEF_PENCERE[0]) & (sig.index <= HEDEF_PENCERE[1])]
    hedef, son = float(pen.median()), float(sig.iat[-1])
    vc = min(1.0, hedef / son) if son > 0 else 1.0
    return {"medyan_kazanc_getirisi": med, "kazanc_getirisi_n": len(kg), "ex_ante_reel_faiz": reel,
            "prim": None if prim is None else round(prim, 2), "taban": round(taban, 3),
            "xu030_sigma": round(son, 4), "hedef_sigma": round(hedef, 4), "oynaklik_carpani": round(vc, 3),
            "hisse_orani": round(taban * vc, 3), "sigma_tarihi": str(sig.index[-1].date())}


def secim(T, ev, P, sektor, haric=()):
    son = P.index[-1]
    rows = {}
    for s in ev:
        t = T.get(s) or {}
        e = t.get("ek_olculer") or {}
        c = P[s].dropna() if s in P else pd.Series(dtype=float)
        mom = None
        if len(c) > MOM_UZUN:
            mom = (c.iat[-1 - MOM_KISA] / c.iat[-1 - MOM_UZUN] - 1) * 100
        rows[s] = {"roe_usd": e.get("roe_usd"),
                   "kalite_bayrak": (int(bool(t.get("kalite_kar_usd"))) + int(bool(t.get("kalite_ozkaynak_usd")))) / 2 if t else None,
                   "norm_fk_usd": e.get("norm_fk_usd"), "pddd_roe": e.get("pddd_roe"),
                   "kazanc_getirisi": e.get("kazanc_getirisi"), "temettu_verimi": e.get("temettu_verimi"),
                   "mom_12_1_pct": None if mom is None else round(mom, 2), "son_bilanco": t.get("son_bilanco"),
                   "fiyat": None if not len(c) else float(c.iat[-1]), "sektor": sektor.get(s, "_" + s)}
    df = pd.DataFrame(rows).T
    for k in ("roe_usd", "norm_fk_usd", "pddd_roe", "mom_12_1_pct", "kalite_bayrak"):
        df[k] = pd.to_numeric(df[k], errors="coerce")
    df["K"] = pd.concat([yuzdelik(df["roe_usd"]), df["kalite_bayrak"]], axis=1).mean(axis=1, skipna=False)
    df.loc[df["roe_usd"].isna(), "K"] = np.nan
    inv_fk = 1 / df["norm_fk_usd"].where(df["norm_fk_usd"] > 0)
    inv_pr = 1 / df["pddd_roe"].where(df["pddd_roe"] > 0)
    df["D"] = pd.concat([yuzdelik(inv_fk), yuzdelik(inv_pr)], axis=1).mean(axis=1)   # biri yoksa digeri
    df["skor"] = df[["K", "D"]].mean(axis=1, skipna=False)   # 02.12 (paket68): momentum skora girmez
    df = df.sort_values("skor", ascending=False)
    secilen, sek_say, bh = [], {}, 0
    for s, r in df.iterrows():
        if len(secilen) >= N_HISSE:
            break
        if not np.isfinite(r["skor"]) or s in haric:
            continue
        if sek_say.get(r["sektor"], 0) >= MAKS_SEKTOR:
            continue
        if r["sektor"] in ("Banka", "Holding") and bh >= MAKS_BANKA_HOLDING:
            continue
        secilen.append(s)
        sek_say[r["sektor"]] = sek_say.get(r["sektor"], 0) + 1
        bh += r["sektor"] in ("Banka", "Holding")
    return df, secilen, str(son.date())


def evren100():
    """config/bist100_uyeler.txt (donemlik BIST 100 uyeleri)."""
    try:
        return [l.strip().split()[0] for l in open("config/bist100_uyeler.txt", encoding="utf-8")
                if l.strip() and not l.lstrip().startswith("#")]
    except Exception:
        return []


def usdtry_son():
    try:
        import yfinance as yf
        u = yf.download("USDTRY=X", period="10d", progress=False, auto_adjust=False)["Close"]
        u = u.iloc[:, 0] if hasattr(u, "columns") else u
        if len(u.dropna()):
            return float(u.dropna().iat[-1]), "yfinance"
    except Exception:
        pass
    g = ((oku("data/endeks_intraday.json") or {}).get("gostergeler") or {}).get("USDTRY") or {}
    return (float(g["son"]), "endeks_intraday.json") if g.get("son") else (None, None)


def e100_calistir(P, haric=()):
    """03.12 (paket71): IKINCIL olcum P3-E100. Evren: BIST 100 uyeleri. Temel olculer 100 hisse icin AYNI yontemle,
    geriye_p3.olcu_pit ile mali tablolardan o gun hesaplanir (temel_carpan_bist100.json'da normalize F/K yok; karisik
    kaynak kullanilmaz). Hisse orani formulu ve secim kurallari P3 ile ayni; sektor eslemesi olmayan hisselerde yalniz
    banka siniri uygulanir."""
    from alarm_karne import SEKTOR
    from geriye_p3 import BANKALAR, kap_tarihleri, olcu_pit, temel_listeler
    ev = evren100()
    son = P.index[-1]
    kur, kur_kaynak = usdtry_son()
    kapt = kap_tarihleri()
    T = {}
    for s_ in ev:
        b = temel_listeler(s_, kapt)
        c = P[s_].dropna() if s_ in P else pd.Series(dtype=float)
        if b and len(c) and kur:
            m = olcu_pit(b, son.date(), float(c.iat[-1]), kur)
            if m:
                T[s_] = m
    sektor = {s_: SEKTOR.get(s_, "Banka" if s_ in BANKALAR else "_" + s_) for s_ in ev}
    oran = hisse_orani(T, list(T), P["XU030"])
    df, sec, ft = secim(T, list(T), P, sektor, haric)
    return {"evren": "BIST100", "uye": len(ev), "temel_kapsama": len(T), "usdtry": kur, "usdtry_kaynak": kur_kaynak,
            "hisse_orani": oran, "secilen": sec, "fiyat_tarihi": ft,
            "agirlik_hisse_basi": round(oran["hisse_orani"] / max(1, len(sec)), 4),
            "tablo": json.loads(df.round(4).replace({np.nan: None}).to_json(orient="index", force_ascii=False))}


def fiyat_paneli(semboller):
    try:
        from h_testleri import evren_oku, panel_kur, _cek
        sem, fb = evren_oku()
        ek = [x for x in semboller if x not in sem]          # 03.12 (paket71): BIST 100 ikincil olcum icin
        sem = sem + ek
        C, _, _, _ = panel_kur(sem, fb, adj=False)
        xu = _cek("XU030", False)["Close"]
        C = C.copy(); C["XU030"] = xu
        if len(C.dropna(how="all")) > MOM_UZUN:
            return C, "yfinance"
    except Exception:
        pass
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fiyat_yerel
    return fiyat_yerel.panel(semboller + ["XU030"]), "depo arsivi (60 dk + gunluk)"


def donem_ay(donem):
    """'2026Q3' / '2026/09' / '2026-09' -> '2026/09' (karsilastirma icin). Taninmazsa None."""
    d = str(donem or "").strip().upper()
    m = re.match(r"^(\d{4})\s*Q([1-4])$", d)
    if m:
        return f"{m.group(1)}/{int(m.group(2)) * 3:02d}"
    m = re.match(r"^(\d{4})[/-](\d{1,2})$", d)
    return f"{m.group(1)}/{int(m.group(2)):02d}" if m else None


def bilanco_haric(eksikler, T):
    """Son tarihi gecmis bilancosu KAP arsivinde gorunmeyen semboller; temel verideki son bilanco o donemi (ya da sonrasini)
    iceriyorsa bilanco aciklanmistir, haric tutulmaz. Donem okunamazsa ihtiyaten haric tutulur."""
    out = set()
    for x in eksikler:
        s = x.get("sembol")
        if not s:
            continue
        hedef, son = donem_ay(x.get("donem")), donem_ay((T.get(s) or {}).get("son_bilanco"))
        if hedef and son and son >= hedef:
            continue
        out.add(s)
    return out


def main():
    from alarm_karne import SEKTOR
    ev = evren()
    T, t_uretim = temel()
    P, kaynak = fiyat_paneli(ev + [x for x in evren100() if x not in ev])
    bu = oku("data/denetim/bilanco_uyari.json") or {}
    # bilanco_uyari yanlis alarm olabilir: temel veride son bilanco donemi o ceyregi iceriyorsa haric tutulmaz
    # 04.12 (paket78): sabit "2026/09" yerine uyaridaki donemle karsilastirilir (2027'de de calisir)
    haric = bilanco_haric(bu.get("son_tarihi_gecmis_eksik") or [], T)
    oran = hisse_orani(T, ev, P["XU030"])
    df, sec, fiyat_tarihi = secim(T, ev, P, dict(SEKTOR), haric)
    simdi = dt.datetime.now(dt.timezone.utc)
    kayit = {"uretim_utc": simdi.isoformat(), "fiyat_tarihi": fiyat_tarihi, "fiyat_kaynagi": kaynak,
             "temel_uretim_utc": t_uretim, "hisse_orani": oran, "secilen": sec, "haric": sorted(haric),
             "agirlik_hisse_basi": round(oran["hisse_orani"] / max(1, len(sec)), 4),
             "tablo": json.loads(df.round(4).replace({np.nan: None}).to_json(orient="index", force_ascii=False))}
    import sonuc_meta as sm      # 04.12 (paket80): sonuc meta verisi (veri/kod izi); hesaplanamazsa kayit bozulmaz
    kayit["meta"] = sm.meta_guvenli(fiyat_paneller=(P,), aile="PORTFOY", evren="sabit 32 hisse (canli kural)",
                                    duzeltme=f"fiyat kaynagi: {kaynak}")
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(kayit, open(f"{CIKTI}/secim.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    gyol = f"{CIKTI}/secim_gecmisi.json"
    g = oku(gyol) or {"not": "Her kayit o gun bilinen veriyle yapilan P3 secimidir; sonradan degistirilmez.", "kayitlar": []}
    ay = fiyat_tarihi[:7]
    if not any(k["fiyat_tarihi"][:7] == ay for k in g["kayitlar"]):   # ayda bir kayit
        g["kayitlar"].append({k: kayit[k] for k in ("uretim_utc", "fiyat_tarihi", "secilen", "agirlik_hisse_basi")}
                             | {"hisse_orani": oran["hisse_orani"], "prim": oran["prim"], "iz": sm.kisa(kayit["meta"])})
        json.dump(g, open(gyol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = [f"# Faktor portfoyu (P3) - {fiyat_tarihi}", "", "Model portfoy, salt olcum. Tavsiye degildir; emir uretmez.", "",
         f"- Hisse orani: **%{oran['hisse_orani'] * 100:.1f}** (taban %{oran['taban'] * 100:.0f} x oynaklik carpani {oran['oynaklik_carpani']})",
         f"- Prim: medyan kazanc getirisi %{oran['medyan_kazanc_getirisi']} - ex-ante reel faiz {oran['ex_ante_reel_faiz']} = {oran['prim']} puan",
         f"- XU030 oynakligi %{oran['xu030_sigma'] * 100:.1f} (hedef %{oran['hedef_sigma'] * 100:.1f})",
         f"- Fiyat kaynagi: {kaynak}; temel veri {t_uretim}", "",
         "| # | Hisse | Sektor | Skor | Kalite | Deger | ROE USD | Norm F/K USD | PD/DD/ROE | 12-1 ay % (bilgi) | Secildi |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, (s, r) in enumerate(df.iterrows(), 1):
        f = lambda x, n=2: "-" if x is None or (isinstance(x, float) and not np.isfinite(x)) else round(float(x), n)
        L.append(f"| {i} | {s} | {r['sektor']} | {f(r['skor'])} | {f(r['K'])} | {f(r['D'])} | {f(r['roe_usd'], 1)} | "
                 f"{f(r['norm_fk_usd'], 1)} | {f(r['pddd_roe'], 1)} | {f(r['mom_12_1_pct'], 1)} | {'✓' if s in sec else ''} |")
    # 03.12 (paket71): IKINCIL olcum - BIST 100 evreni (ayri kayit; P3 ana olcumunu etkilemez)
    try:
        e = e100_calistir(P, haric)
        e["uretim_utc"] = simdi.isoformat()
        json.dump(e, open(f"{CIKTI}/secim_e100.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        g2yol = f"{CIKTI}/secim_gecmisi_e100.json"
        g2 = oku(g2yol) or {"not": "IKINCIL olcum (BIST 100). Her kayit o gun bilinen veriyle; sonradan degistirilmez.", "kayitlar": []}
        if not any(k["fiyat_tarihi"][:7] == e["fiyat_tarihi"][:7] for k in g2["kayitlar"]):
            g2["kayitlar"].append({k: e[k] for k in ("uretim_utc", "fiyat_tarihi", "secilen", "agirlik_hisse_basi")}
                                  | {"hisse_orani": e["hisse_orani"]["hisse_orani"], "prim": e["hisse_orani"]["prim"]})
            json.dump(g2, open(g2yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        o2 = e["hisse_orani"]
        L += ["", f"## Ikincil olcum: BIST 100 ({e['temel_kapsama']}/{e['uye']} hisse temel verili)", "",
              f"- Hisse orani: **%{o2['hisse_orani'] * 100:.1f}** (prim {o2['prim']} puan; medyan kazanc getirisi %{o2['medyan_kazanc_getirisi']})",
              f"- Secilen: {', '.join(e['secilen'])}", f"- USDTRY {e['usdtry']} ({e['usdtry_kaynak']})"]
    except Exception as ex:
        L += ["", f"## Ikincil olcum: BIST 100 - HATA: {type(ex).__name__}: {ex}"]
    # 03.12 (paket74): test portfoyleri P5-P8 (ayni hisse orani; yalniz ON_KAYIT_TEST_PORTFOYLERI.md onayliysa kayit yazar)
    try:
        import test_portfoyleri
        kur, _ = usdtry_son()
        tp = test_portfoyleri.calistir(P, oran["hisse_orani"], fiyat_tarihi, kur, simdi)
        L += ["", "## Test portfoyleri (ayrinti data/test_portfoyleri/secim.md)", ""] + \
             [f"- {k}: {', '.join(v or []) or '(secim yok)'}" for k, v in tp["secimler"].items()] + \
             [f"- Yazilan kayit: {tp.get('kayit_yazilan')}"]
    except Exception as ex:
        L += ["", f"## Test portfoyleri - HATA: {type(ex).__name__}: {ex}"]
    open(f"{CIKTI}/secim.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
