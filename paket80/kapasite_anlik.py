#!/usr/bin/env python3
"""ANLIK KAPASITE (04.12.2026, paket80). SALT OLCUM. Son kayitli secimlerin (P3, P5, P6, P7) 0,1-50 mn TL portfoyde
gunluk hacme oranini ve tahmini tek yon islem maliyetini hesaplar (uygulanabilirlik.islem_maliyeti ile ayni model).
Veri: depo arsivi (20 gunluk hacim: test_portfoyleri.hacim_ortalama; 60 gunluk oynaklik: fiyat_yerel.panel).
Kapasite = tum pozisyonlar gunluk hacmin %10'unun altinda VE ortalama tek yon maliyet %0,25'in altinda kalan en buyuk portfoy.
Cikti: data/kapasite/anlik.json, anlik.md
"""
import json
import os

import numpy as np

import uygulanabilirlik as u

CIKTI = "data/kapasite"
BUYUKLUK_MN = (0.1, 1.0, 5.0, 10.0, 25.0, 50.0, 100.0)
KAYIT = {"P3": "data/faktor_portfoy/secim.json", "P5": "data/test_portfoyleri/secim_gecmisi_P5.json",
         "P6": "data/test_portfoyleri/secim_gecmisi_P6.json", "P7": "data/test_portfoyleri/secim_gecmisi_P7.json"}


def son_kayit(yol):
    d = json.load(open(yol, encoding="utf-8"))
    if "kayitlar" in d:
        d = d["kayitlar"][-1]
    oran = d.get("hisse_orani")
    oran = oran.get("hisse_orani") if isinstance(oran, dict) else oran
    if oran is None and d.get("agirlik_hisse_basi") and d.get("secilen"):
        oran = d["agirlik_hisse_basi"] * len(d["secilen"])
    return d["secilen"], float(oran or 1.0), d.get("fiyat_tarihi")


def portfoy_kapasite(secilen, oran, adv_mn, fiyat, sigma, buyuklukler=BUYUKLUK_MN, katilim=u.KATILIM, maks_maliyet=0.0025):
    satir, kapasite = [], 0.0
    for b in buyuklukler:
        poz = b * 1e6 * oran / len(secilen)
        kat = {s: poz / (adv_mn[s] * 1e6) for s in secilen if adv_mn.get(s)}
        mal = [u.islem_maliyeti(poz, fiyat[s], adv_mn[s] * 1e6, sigma.get(s, np.nan)) for s in secilen if adv_mn.get(s) and fiyat.get(s)]
        mk, ort = max(kat.values()) if kat else None, float(np.mean(mal)) if mal else None
        ok = mk is not None and mk <= katilim and ort is not None and ort <= maks_maliyet
        if ok:
            kapasite = b
        satir.append({"buyukluk_mn": b, "pozisyon_tl": round(poz), "maks_katilim_pct": round(100 * mk, 2) if mk is not None else None,
                      "en_sig_hisse": max(kat, key=kat.get) if kat else None, "ort_tek_yon_maliyet_pct": round(100 * ort, 3) if ort else None,
                      "uygun": ok})
    return kapasite, satir


def main():
    import fiyat_yerel
    import test_portfoyleri as tp
    out = {}
    for m, yol in KAYIT.items():
        if not os.path.exists(yol):
            continue
        secilen, oran, tarih = son_kayit(yol)
        adv = tp.hacim_ortalama(secilen)
        P = fiyat_yerel.panel(secilen)
        fiyat = {s: float(P[s].dropna().iat[-1]) for s in secilen if s in P and len(P[s].dropna())}
        sigma = {s: float(P[s].pct_change().tail(60).std()) for s in fiyat}
        kap, satir = portfoy_kapasite(secilen, oran, adv, fiyat, sigma)
        out[m] = {"fiyat_tarihi": tarih, "hisse_orani": oran, "kapasite_mn_tl": kap, "tablo": satir,
                  "adv20_mn_tl": {s: round(v, 1) for s, v in adv.items() if v}}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(out, open(f"{CIKTI}/anlik.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Anlik kapasite (son kayitli secimler)", "", "Kapasite: butun pozisyonlar gunluk hacmin %10'u altinda ve ortalama tek yon maliyet <= %0,25.", ""]
    for m, v in out.items():
        L += [f"## {m} ({v['fiyat_tarihi']}, hisse orani {v['hisse_orani']:.2f}) -> kapasite {v['kapasite_mn_tl']} mn TL", "",
              "| Portfoy (mn TL) | Hisse basi pozisyon (TL) | En yuksek hacim payi % | En sig hisse | Ort. tek yon maliyet % | Uygun |", "|---|---|---|---|---|---|"]
        for r in v["tablo"]:
            L.append(f"| {r['buyukluk_mn']} | {r['pozisyon_tl']:,} | {r['maks_katilim_pct']} | {r['en_sig_hisse']} | {r['ort_tek_yon_maliyet_pct']} | {'✅' if r['uygun'] else '✖'} |")
        L.append("")
    L += ["Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/anlik.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
