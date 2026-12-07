#!/usr/bin/env python3
"""H10D/H10E DUYARLILIK (07.12.2026, paket85). KESIF / BETIMLEYICI; H10D hukmunu degistirmez, yeni deneme sayilmaz
(ayni veri, ayni olcu; yalniz uc gozlem ve cakisan olay etkisi).

Dis inceleme (07.12): en buyuk 5 katkinin 3'u arka arkaya SAMAT olaylari (2023-11-16/17/20). Soru: Asama 1 sonucu (KENAR_YOK)
bu uc ve cakisan gozlemlere ne kadar bagli?
Varyantlar (data/h10d/olaylar.csv; gun ortalamasi -> Newey-West t, h10d_eslestirilmis.ozet ile ayni):
  TEMEL            : butun olaylar
  KIRPILMIS_1_99   : olay degerleri %1-%99 araligina kirpilir (winsorize)
  AYNI_KOD_TEKIL   : ayni kodda 10 islem gunu icindeki tekrar olaylar atilir (ilk olay kalir; cakisan pencereler)
  TAVAN_HARIC      : tavan_suphe = True olaylar atilir
  HEPSI            : uc kural birlikte
Ayrica |getiri| > %50 olan olaylar fiyat dogrulamasi icin listelenir (bedelsiz/veri hatasi adayi).
Cikti: data/h10d/duyarlilik.json, duyarlilik.md
"""
import json
import os

import numpy as np
import pandas as pd

CIKTI = "data/h10d"
TEKRAR_GUN = 10
UC_GETIRI = 50.0


def ayni_kod_tekil(D):
    D = D.sort_values(["kod", "tarih"]).copy()
    tut, son = [], {}
    # is gunu sirasi (hafta sonu atlanir); yalniz olay tarihlerinin sirasi DEGIL (seyrek olaylar yakin sanilmasin)
    gunler = {g: int(np.busday_count("2000-01-03", g)) for g in D["tarih"].unique()}
    for i, r in D.iterrows():
        g = gunler[r["tarih"]]
        if r["kod"] in son and g - son[r["kod"]] <= TEKRAR_GUN:
            continue
        son[r["kod"]] = g
        tut.append(i)
    return D.loc[tut]


def kirp(D, alanlar=("h10d", "h10e")):
    D = D.copy()
    for a in alanlar:
        lo, hi = D[a].quantile(0.01), D[a].quantile(0.99)
        D[a] = D[a].clip(lo, hi)
    return D


def gunluk(D):
    return D.groupby("tarih").agg(h10d=("h10d", "mean"), h10e=("h10e", "mean")).reset_index()


def main():
    import h10d_eslestirilmis as h
    D = pd.read_csv(f"{CIKTI}/olaylar.csv")
    D["tavan_suphe"] = D["tavan_suphe"].astype(str).str.lower() == "true"
    V = {"TEMEL": D, "KIRPILMIS_1_99": kirp(D), "AYNI_KOD_TEKIL": ayni_kod_tekil(D), "TAVAN_HARIC": D[~D["tavan_suphe"]]}
    V["HEPSI"] = kirp(ayni_kod_tekil(D[~D["tavan_suphe"]]))
    out = {"not": "Kesif; H10D Asama 1 hukmu (KENAR_YOK) degismez. Yeni deneme sayilmaz.", "varyant": {}}
    for ad, X in V.items():
        G = gunluk(X)
        r = {}
        for a in ("h10d", "h10e"):
            o = h.ozet(G[a], G["tarih"])
            r[a.upper()] = {"olay": int(X[a].notna().sum()), "gun": o["n"], "ort": o["ort"], "t": o["t"], "oos_ort": o["oos_ort"],
                            "hukum_kurali_ile": h.hukum1(o)}
        out["varyant"][ad] = r
    uc = D[D["getiri"].abs() > UC_GETIRI][["tarih", "kod", "getiri", "h10e"]].sort_values("getiri")
    out["uc_getiri"] = uc.to_dict("records")
    top = D.reindex(D["h10e"].abs().sort_values(ascending=False).index).head(10)[["tarih", "kod", "getiri", "h10e"]]
    out["en_buyuk_10"] = top.to_dict("records")
    json.dump(out, open(f"{CIKTI}/duyarlilik.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=float)
    L = ["# H10d/H10e duyarlilik (kesif)", "", out["not"], "",
         "| Varyant | H10D olay | H10D ort % | H10D t | H10E olay | H10E ort % | H10E t | H10E kuralla |", "|---|---|---|---|---|---|---|---|"]
    for ad, r in out["varyant"].items():
        d, e = r["H10D"], r["H10E"]
        L.append(f"| {ad} | {d['olay']} | {d['ort']} | {d['t']} | {e['olay']} | {e['ort']} | {e['t']} | {e['hukum_kurali_ile']} |")
    L += ["", f"## |getiri| > %{UC_GETIRI:.0f} olaylar (fiyat dogrulamasi adayi): {len(uc)}", ""] + \
         [f"- {x['tarih']} {x['kod']}: getiri {round(x['getiri'], 1)} · h10e {round(x['h10e'], 1)}" for x in out["uc_getiri"][:20]] + \
         ["", "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/duyarlilik.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
