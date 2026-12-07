#!/usr/bin/env python3
"""SEKTOR ESLESME DOGRULAMASI (04.12.2026, paket80). SALT OLCUM; sektor haritasini DEGISTIRMEZ.

07.12 (paket83) DUZELTME: resmi BIST sektor endeksi uyeligi depoda VAR (Borsa Istanbul endeks agirlik dosyasi,
data/arsiv/endeks_agirlik; sektor_resmi.py). Artik her bayrakli satirda resmi sektor de yazilir; "resmi_teyit" = bayrak ile
resmi siniflama ayni yonu gosteriyor (atanan sektor resmi siniflamadan farkli). Korelasyon bayragi tek basina harita hatasi degildir
(holding ve grup sirketleri ortak hareket eder).
Istatistiksel dogrulama: her hissenin piyasadan arindirilmis gunluk getirisinin (XU030 betasi cikarilmis kalinti)
atandigi sektordeki diger hisselerle ortalama korelasyonu, en yakin baska sektorle karsilastirilir.
Bayrak: en yakin sektor farkli VE fark >= ESIK; ya da sektorunde tek hisse (sektor siniri fiilen islemiyor).
Veri: depo arsivi (fiyat_yerel.panel, ~3 yil). Harita: h4_bilanco_surprizi.SEKTOR100 (P5-P8 sinirlari).
Cikti: data/sektor_dogrulama/sonuc.json, sonuc.md
"""
import json
import os

import numpy as np
import pandas as pd

CIKTI = "data/sektor_dogrulama"
ESIK = 0.05
MIN_GUN = 250


def kalinti(R, piyasa):
    """Her sutun icin piyasa betasini cikar (OLS, sabitli)."""
    out = {}
    for c in R.columns:
        x = pd.concat([R[c], piyasa], axis=1).dropna()
        if len(x) < MIN_GUN:
            continue
        b = np.polyfit(x.iloc[:, 1], x.iloc[:, 0], 1)
        out[c] = x.iloc[:, 0] - (b[0] * x.iloc[:, 1] + b[1])
    return pd.DataFrame(out)


def dogrula(E, harita, esik=ESIK):
    """E: kalinti getiri DataFrame. Donus: hisse bazli tablo ve bayraklar."""
    K = E.corr(min_periods=MIN_GUN)
    sek = {s: harita.get(s) for s in E.columns if harita.get(s)}
    gruplar = {}
    for s, g in sek.items():
        gruplar.setdefault(g, []).append(s)
    satir = []
    for s, g in sek.items():
        ort = {}
        for g2, uyeler in gruplar.items():
            digerleri = [x for x in uyeler if x != s]
            if digerleri:
                ort[g2] = float(K.loc[s, digerleri].mean())
        kendi = ort.get(g)
        en_iyi = max(ort, key=ort.get) if ort else None
        bayrak = None
        if kendi is None:
            bayrak = "sektorunde_tek"
        elif en_iyi != g and ort[en_iyi] - kendi >= esik:
            bayrak = "baska_sektore_yakin"
        satir.append({"sembol": s, "sektor": g, "kendi_ort_korelasyon": None if kendi is None else round(kendi, 3),
                      "en_yakin_sektor": en_iyi, "en_yakin_korelasyon": round(ort[en_iyi], 3) if en_iyi else None, "bayrak": bayrak})
    return sorted(satir, key=lambda r: (r["bayrak"] is None, r["sektor"], r["sembol"]))


def main():
    import fiyat_yerel
    from h4_bilanco_surprizi import SEKTOR100
    harita = dict(SEKTOR100)
    P = fiyat_yerel.panel(sorted(harita) + ["XU030"])
    R = P.pct_change()
    E = kalinti(R.drop(columns=["XU030"], errors="ignore"), R["XU030"])
    T = dogrula(E, harita)
    try:
        import sektor_resmi
        uy, _ = sektor_resmi.uyelikler(sektor_resmi.son_dosya())
        RH = sektor_resmi.harita_kur(uy)
        kars = {r["pay"]: r["sinif"] for r in sektor_resmi.karsilastir(RH, harita)}
    except Exception:
        RH, kars = {}, {}
    for r in T:
        r["resmi_sektor"] = (RH.get(r["sembol"]) or {}).get("sektor")
        r["resmi_teyit"] = bool(r["bayrak"]) and kars.get(r["sembol"]) == "resmi_farkli"
    bay = [r for r in T if r["bayrak"]]
    out = {"donem": [str(P.index[0].date()), str(P.index[-1].date())], "hisse": len(T), "haritada": len(harita),
           "veri_yok": sorted(set(harita) - set(E.columns)), "bayrakli": len(bay),
           "bayrakli_resmi_teyitli": sorted(r["sembol"] for r in bay if r["resmi_teyit"]),
           "resmi_farkli_tum": sorted(p for p, c in kars.items() if c == "resmi_farkli"), "tablo": T}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(out, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Sektor eslesme dogrulamasi (istatistiksel)", "",
         f"{out['donem'][0]} -> {out['donem'][1]}; {out['hisse']} hisse (haritada {out['haritada']}; verisi olmayan {len(out['veri_yok'])}). "
         f"Piyasadan arindirilmis getiri korelasyonu. Bayrakli: {out['bayrakli']}; resmi siniflamayla da teyitli: "
         f"{', '.join(out['bayrakli_resmi_teyitli']) or '-'}. Resmi siniflamada farkli olanlarin tumu: {', '.join(out['resmi_farkli_tum']) or '-'}.", "",
         "| Hisse | Atanan sektor | Kendi sektoruyle ort. korelasyon | En yakin sektor | Korelasyon | Bayrak | Resmi sektor (BIST) | Resmi teyit |",
         "|---|---|---|---|---|---|---|---|"]
    for r in T:
        if r["bayrak"]:
            L.append(f"| {r['sembol']} | {r['sektor']} | {r['kendi_ort_korelasyon']} | {r['en_yakin_sektor']} | {r['en_yakin_korelasyon']} | {r['bayrak']} | {r['resmi_sektor']} | {'evet' if r['resmi_teyit'] else '-'} |")
    L += ["", "Bayrak tek basina harita hatasi demek degildir; resmi teyit sutunu BIST siniflamasiyla karsilastirmadir. Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
