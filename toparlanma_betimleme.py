#!/usr/bin/env python3
"""
DUSUS SONRASI TOPARLANMA BETIMLEMESI (09.12.2026, paket101; Asama 1 son madde) - SALT BETIMLEME, hukum/deneme DEGIL.
Soru: Risk azaltan filtreler (P1 oynaklik hedefi, L1 likidite rejimi) buyuk dususlerin ardindan gelen toparlanmayi ne kadar kaciriyor?
  Literatur: oynaklik hedefi ve rejim filtreleri dususu keserken toparlanmanin ilk haftalarinda dusuk agirlikta kalir (whipsaw).
Tanim (veriden once sabit): XU030'da zirveden >= %15 dusus olan donemler; dip = o donemin en dusuk kapanisi.
  Toparlanma penceresi: dipten sonraki ilk 20 ve 60 islem gunu. Her pencere icin: XU030 getirisi, P0 (tam hisse), P1 ve L1'in
  ortalama hisse agirligi ve nakit dahil getirisi. Yeni kural onerilmez; ON_KAYIT_LIKIDITE ve PORTFOY_KIYAS hukumlerine girmez.
Donem: 2016-07-01 .. son tamamlanmis ay. Bir kez calisir (cikti varsa atlar).
Cikti: data/likidite/toparlanma.json, toparlanma.md
"""
import datetime as dt
import json
import os
import sys

import numpy as np
import pandas as pd

CIKTI = "data/likidite"
ESIK = 0.15
PENCERELER = (20, 60)
BAS = "2016-07-01"


def dusus_donemleri(c, esik=ESIK):
    """(zirve, dip) tarih ciftleri: zirveden >= esik dusus; dip, yeni zirveye kadar olan en dusuk kapanis."""
    out, zirve_t, zirve, dip_t, dip, icinde = [], c.index[0], c.iat[0], None, None, False
    for t, v in c.items():
        if v >= zirve:
            if icinde:
                out.append((zirve_t, dip_t))
            zirve_t, zirve, icinde, dip_t, dip = t, v, False, None, None
            continue
        if dip is None or v < dip:
            dip_t, dip = t, v
        if v / zirve - 1 <= -esik:
            icinde = True
    if icinde:
        out.append((zirve_t, dip_t))
    return out


def pencere_ozeti(c, navs, agir, dip_t, n):
    i = int(c.index.get_loc(dip_t))
    j = min(i + n, len(c) - 1)
    if j <= i:
        return None
    # 10.12 (paket110): pencere son bara kirpilmissa tamamlanmamis olarak isaretlenir (tam +20/+60 ile karistirilmasin)
    sat = {"gun": j - i, "hedef": n, "tamamlandi": (j - i) >= n, "XU030_pct": round((c.iat[j] / c.iat[i] - 1) * 100, 2)}
    for ad, nav in navs.items():
        if dip_t in nav.index and c.index[j] in nav.index:
            sat[f"{ad}_pct"] = round((nav[c.index[j]] / nav[dip_t] - 1) * 100, 2)
            if ad in agir:
                sat[f"{ad}_ort_hisse"] = round(float(agir[ad].loc[dip_t:c.index[j]].mean()), 3)
    return sat


def md(s):
    L = ["# Dusus sonrasi toparlanma (betimleme)", "", f"Uretim {s['uretim_utc']} UTC. Hukum ya da deneme degildir; tavsiye degildir.",
         f"XU030 zirveden >= %{int(ESIK * 100)} dusus donemleri; pencere dipten sonraki {PENCERELER} islem gunu.", ""]
    for d in s["donemler"]:
        L.append(f"## Zirve {d['zirve']} → dip {d['dip']} (dusus %{d['dusus_pct']})")
        for n, p in d["pencereler"].items():
            if p:
                L.append(f"- +{n} g ({p['gun']}/{p.get('hedef', n)} seans{'' if p.get('tamamlandi', True) else ', TAMAMLANMADI'}): XU030 %{p['XU030_pct']} | P0 %{p.get('P0_pct')} | P1 %{p.get('P1_pct')} (ort. hisse {p.get('P1_ort_hisse')}) "
                         f"| L1 %{p.get('L1_pct')} (ort. hisse {p.get('L1_ort_hisse')})")
        L.append("")
    return "\n".join(L + ["Gozlem amaclidir, tavsiye degildir."]) + "\n"


def main():
    yol = f"{CIKTI}/toparlanma.json"
    # 11.12 (paket120; kurul): izlenebilir yeniden uretim. Betimleme (hukum yok); TOPARLANMA_YENIDEN=1 ile yeniden uretilir,
    # onceki surum toparlanma_onceki_<zaman>.json olarak saklanir (uzerine yazilmaz).
    if os.path.exists(yol) and os.environ.get("TOPARLANMA_YENIDEN") != "1":
        print("toparlanma.json var; yeniden calismaz (TOPARLANMA_YENIDEN=1 ile yeniden uretilir).")
        return 0
    if os.path.exists(yol):
        import shutil
        shutil.copy(yol, f"{CIKTI}/toparlanma_onceki_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M}.json")
    anahtar = os.environ.get("TCMB_EVDS_API_KEY")
    if not anahtar:
        print("HATA: TCMB_EVDS_API_KEY yok", file=sys.stderr)
        return 1
    import likidite_pano as lp
    import likidite_test as lt
    import portfoy_kiyas as pk
    xu, takvim, gf, hedef = lt.baglam()
    ham, _ = lp.veri_topla(anahtar)
    df = lp.haftalik_tablo(ham, lp.cumalar(lp.VERI_BAS, lp.son_cuma(dt.date.today())))
    h = df["rejim"][df["z_bilesik"].notna()]
    ay_sonu = (pd.Timestamp(dt.date.today()).to_period("M") - 1).to_timestamp(how="end").normalize()
    i, j = lt.aralik(takvim, BAS, ay_sonu)
    p1, w1 = lt.overlay_nav(xu, i, j, gf, hedef, None)
    l1, wl = lt.overlay_nav(xu, i, j, gf, hedef, lt.gunluk_carpan(takvim, h))
    navs = {"P0": pk.p0(xu, i, j), "P1": p1, "L1": l1}
    c = xu["Close"].iloc[i:j + 1]
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "donemler": []}
    for z, d in dusus_donemleri(c):
        s["donemler"].append({"zirve": str(z.date()), "dip": str(d.date()), "dusus_pct": round((c[d] / c[z] - 1) * 100, 1),
                              "pencereler": {str(n): pencere_ozeti(c, navs, {"P1": w1, "L1": wl}, d, n) for n in PENCERELER}})
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(s, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}/toparlanma.md", "w", encoding="utf-8").write(md(s))
    print(f"Toparlanma: {len(s['donemler'])} dusus donemi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
