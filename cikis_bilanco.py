"""
CIKIS ALARMLARI BILANCOSU (17.12.2026, paket161; dis kurul 16.12 Pine maddesi). BILGI; hukum yok, deneme sayisina eklenmez.
Gozlem amaclidir, tavsiye degildir.

Soru: Risk/cikis alarmlari (IC_STOP, ACIL_CIK, POZ_AZALT, STOP_KIRILDI) cikistan sonra hissenin XU100'e gore dusmesiyle onlenen kaybi,
  yanlis cikistan sonra kacirilan toparlanmadan fazla mi?
Veri: data/alarm_karne_olaylar.csv (alarm karnesinin olcumu; rel_Th = hissenin XU100'e gore h gunluk getirisi, kapanis bazli).
Her ASAGI olay ve ufuk h (1, 3, 5, 10 gun):
  onlenen kayip    = max(-rel_Th, 0)    kacirilan toparlanma = max(rel_Th, 0)
  net (brut)       = -rel_Th = onlenen - kacirilan;  net (maliyetli) = net_Th (satis tek yon maliyeti dusulmus; alarm karnesi)
  isabet           = rel_Th < 0 oran;  gun kumelenmis t (net brut).
Not: Olaylar pozisyondan bagimsizdir (alarm her durumda uretilir); gercek pozisyonda cikis etkisi ayrica gercek kayitla olculmelidir.
"""
import datetime as dt
import json
import math
import os
import sys

import numpy as np
import pandas as pd

KAYNAK = "data/alarm_karne_olaylar.csv"
KOK = "data/cikis_bilanco"
UFUK = (1, 3, 5, 10)


def kume_t(v, g):
    v = np.asarray(v, float)
    n = len(v)
    if n < 5:
        return None
    m = v.mean()
    top = {}
    for x, k in zip(v, g):
        top[k] = top.get(k, 0.0) + x - m
    G = len(top)
    if G < 3:
        return None
    se = math.sqrt(sum(s * s for s in top.values()) * G / (G - 1)) / n
    return round(m / se, 2) if se else None


def bilanco(d):
    out = {}
    for sinyal, grp in [("TUMU", d)] + sorted(d.groupby("sinyal")):
        r = {"olay": int(len(grp)), "gun": int(grp["taban_gun"].nunique())}
        for h in UFUK:
            rel = pd.to_numeric(grp[f"rel_T{h}"], errors="coerce")
            net = pd.to_numeric(grp[f"net_T{h}"], errors="coerce")
            m = rel.notna()
            if m.sum() == 0:
                r[f"T{h}"] = None
                continue
            x = -rel[m]
            r[f"T{h}"] = {"n": int(m.sum()), "onlenen": round(float(np.maximum(x, 0).mean()), 3), "kacirilan": round(float(np.maximum(-x, 0).mean()), 3),
                          "net_brut": round(float(x.mean()), 3), "net_maliyetli": round(float(net[m].mean()), 3) if net[m].notna().any() else None,
                          "isabet": round(float((x > 0).mean()), 3), "gun_t": kume_t(x.values, grp.loc[m, "taban_gun"].values)}
        out[sinyal] = r
    return out


def md(b, uretim, donem):
    L = ["# Cikis alarmlari bilancosu (bilgi; hukum yok; tavsiye degildir)", "",
         f"Uretim {uretim} UTC. Olaylar {donem[0]} - {donem[1]} (alarm karnesi). Birim: XU100'e gore puan, olay basina ortalama.",
         "Onlenen = cikistan sonra hissenin endeksten geride kalmasi; kacirilan = endeksten one gecmesi. Net = onlenen - kacirilan.", "",
         "| Sinyal | Olay (gun) | Ufuk | Onlenen | Kacirilan | Net brut | Net maliyetli | Isabet | Gun-t |", "|---|---|---|---|---|---|---|---|---|"]
    for s, r in b.items():
        for h in UFUK:
            x = r.get(f"T{h}")
            if not x:
                continue
            L.append(f"| {s} | {r['olay']} ({r['gun']}) | T{h} | {x['onlenen']} | {x['kacirilan']} | {x['net_brut']} | {x['net_maliyetli']} | "
                     f"{x['isabet']} | {x['gun_t']} |")
    L += ["", "Olaylar pozisyondan bagimsizdir; alarm karnesi bu donemi gordu (kesif). Gercek pozisyonlu cikis etkisi ayrica olculmelidir.",
          "", "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


def main():
    d = pd.read_csv(KAYNAK, dtype=str)
    d = d[d["yon"] == "ASAGI"]
    b = bilanco(d)
    uretim = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    donem = [str(d["taban_gun"].min()), str(d["taban_gun"].max())]
    os.makedirs(KOK, exist_ok=True)
    json.dump({"uretim_utc": uretim, "donem": donem, "bilanco": b}, open(f"{KOK}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{KOK}/sonuc.md", "w", encoding="utf-8").write(md(b, uretim, donem))
    t = b["TUMU"].get("T5") or {}
    print(f"Cikis bilancosu: {b['TUMU']['olay']} olay; T5 net brut {t.get('net_brut')}, isabet {t.get('isabet')}, gun-t {t.get('gun_t')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
