#!/usr/bin/env python3
"""GERIYE DONUK TEST: P5 (bilanco ivmesi) ve P6 (kalite + deger + ivme) - 03.12.2026, paket74.
SALT OLCUM, KESIF NITELIGINDE, TAVSIYE DEGILDIR. Kurallar ON_KAYIT_TEST_PORTFOYLERI.md "Geriye donuk test" bolumunde.

Her ay sonu yalniz o gun bilinen veriyle (KAP aciklama tarihi; yoksa donem sonu + gecikme):
- hisse orani: P3 kurali, 32 hisselik evrenin medyan kazanc getirisiyle (geriye_p3 ile ayni) -> butun portfoylerde ayni
- secim: BIST 100 evreninde test_portfoyleri.py kurallari (hacim sarti gecmiste uygulanmaz; yalniz liste disi/ozkaynak)
P7 (kurum gorusu) ve P8 (kurul) icin gecmis veri yoktur; yalniz ileri donem.
Cikti: data/geriye_test/sonuc.json, sonuc.md, secimler.json, nav.csv
"""
import datetime as dt
import json
import os

import numpy as np
import pandas as pd

import faktor_portfoy as fp
import geriye_p3 as g
import portfoy_kiyas as pk
import test_portfoyleri as tp

ON_KAYIT = "ON_KAYIT_TEST_PORTFOYLERI.md"
CIKTI = "data/geriye_test"


def main():
    from alarm_karne import SEKTOR
    from h_testleri import _cek, evren_oku, newey_west, panel_kur, sha256
    sha = sha256(ON_KAYIT)
    plasebo_n = int(os.environ.get("PLASEBO_N", pk.PLASEBO_SIM))
    kapt = g.kap_tarihleri()
    xu = _cek("XU030", False)
    import yfinance as yf
    u = yf.download("USDTRY=X", start="2020-06-01", progress=False, auto_adjust=False)["Close"]
    usd = u.iloc[:, 0] if hasattr(u, "columns") else u
    usd.index = pd.to_datetime(usd.index).tz_localize(None).normalize()
    takvim = xu.index
    gf = pk.gun_faiz(takvim, pk.faiz_serisi(takvim, g.faiz_kararlari()))
    sem32, fb = evren_oku()
    sem100 = tp.liste("config/bist100_uyeler.txt")
    C32, O32, _, h32 = panel_kur(sem32, fb, adj=False)
    C1, O1, _, h1 = panel_kur(sem100, {}, adj=False)
    C32, O32, C1, O1 = (x.reindex(takvim) for x in (C32, O32, C1, O1))
    sek100 = tp.sektor100()
    tufe = g.aylik_seri("tufe_beklenti_12ay_pct")
    fon = g.fonlama_aylik()
    pf = fon or g.aylik_seri("politika_faizi_bis_pct")
    sig = fp.ewma_vol(xu["Close"].dropna())
    pen = sig[(sig.index >= fp.HEDEF_PENCERE[0]) & (sig.index <= fp.HEDEF_PENCERE[1])]
    hedef_sig = float(pen.median())
    t32 = {s: g.temel_listeler(s, kapt) for s in sem32}
    ay_sonlari = [x for x in pd.Series(takvim, index=takvim).groupby(takvim.to_period("M")).max() if x >= pd.Timestamp(g.BAS)]
    ay_sonlari = ay_sonlari[:-1] if ay_sonlari and ay_sonlari[-1] == takvim[-1] else ay_sonlari
    sec = {k: [] for k in ("P5", "P6", "P3_E32")}
    kayit = []
    for gun in ay_sonlari:
        d = gun.date()
        uu = usd.loc[:gun].dropna()
        kur = float(uu.iat[-1]) if len(uu) else None
        # hisse orani (P3 kurali, 32 hisse)
        T32 = {}
        for s in sem32:
            c = C32[s].loc[:gun].dropna() if s in C32 else pd.Series(dtype=float)
            if t32.get(s) and len(c):
                m = g.olcu_pit(t32[s], d, float(c.iat[-1]), kur)
                if m:
                    T32[s] = m
        kg = [v["ek_olculer"]["kazanc_getirisi"] for v in T32.values() if v["ek_olculer"]["kazanc_getirisi"] is not None]
        p_, t_ = g.ay_degeri(pf, d), g.ay_degeri(tufe, d)
        reel = (p_ - t_) if (p_ is not None and t_ is not None) else None
        prim = (float(np.median(kg)) - reel) if (kg and reel is not None) else None
        taban = min(fp.ORAN_MAKS, max(fp.ORAN_MIN, fp.PRIM_TABAN + fp.PRIM_EGIM * prim)) if prim is not None else 0.5
        oran = taban * min(1.0, hedef_sig / float(sig.loc[:gun].iat[-1]))
        # P3 (32 hisse) referans
        if len(T32) >= fp.N_HISSE:
            _, s3, _ = fp.secim(T32, list(T32), C32[list(T32)].loc[:gun], dict(SEKTOR))
            sec["P3_E32"].append({"fiyat_tarihi": str(d), "secilen": s3, "agirlik_hisse_basi": oran / 10})
        # P5, P6 (BIST 100)
        fiyat = {s: float(C1[s].loc[:gun].dropna().iat[-1]) for s in sem100 if s in C1 and len(C1[s].loc[:gun].dropna())}
        T = tp.temel_tablo(sem100, d, fiyat, kur, kapt)
        uygun, _ = tp.uygun_evren(sem100, T, hacim=None, d=d)
        if len(uygun) < 20:
            kayit.append({"tarih": str(d), "atlandi": f"uygun {len(uygun)} < 20"})
            continue
        df, K, D = tp.kalite_deger(T, uygun)
        skor = {"P5": df["S"], "P6": pd.concat([K, D, tp.yuzdelik(df["S"])], axis=1).mean(axis=1, skipna=False)}
        rec = {"tarih": str(d), "hisse_orani": round(oran, 3), "prim": None if prim is None else round(prim, 2), "uygun": len(uygun)}
        for k, v in skor.items():
            s_ = tp.sec(v, sek100)
            sec[k].append({"fiyat_tarihi": str(d), "secilen": s_, "agirlik_hisse_basi": oran / 10})
            rec[k] = s_
        kayit.append(rec)
    bas = int(takvim.searchsorted(pd.Timestamp(sec["P5"][0]["fiyat_tarihi"])))
    son = len(takvim) - 1
    navs, pl = {}, {}
    for k, C_, O_, sk in (("P5", C1, O1, sek100), ("P6", C1, O1, sek100), ("P3_E32", C32, O32, dict(SEKTOR))):
        navs[k], _ = pk.p3(sec[k], C_, O_, takvim, gf, bas, son)
        tam = [{**x, "agirlik_hisse_basi": 1.0 / max(1, len(x["secilen"]))} for x in sec[k]]
        navs[k + "_tam"], _ = pk.p3(tam, C_, O_, takvim, gf, bas, son)
        if plasebo_n and k != "P3_E32":
            pl[k + "_tam"] = pk.p3_plasebo(tam, C_, O_, takvim, gf, bas, son, sk, navs[k + "_tam"], n=plasebo_n)
    navs["XU030"] = pk.p0(xu, bas, son)
    navs["Nakit"] = g.nakit_nav(gf, takvim, bas, son)
    nak = navs["Nakit"]
    sonuc = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "on_kayit_sha256": sha, "git_sha": os.environ.get("GITHUB_SHA"),
             "bas": sec["P5"][0]["fiyat_tarihi"], "son": str(takvim[son].date()), "ay": len(sec["P5"]),
             "reel_faiz_kaynagi": "fonlama (TP.APIFON4)" if fon else "YEDEK: politika faizi (BIS)",
             "olcu": {k: g.ozet(v, nak) for k, v in navs.items()}, "plasebo": pl, "alt_donem": {},
             "fiyat_hatasi": {"E32": len(h32), "E100": len(h1)}}
    for a, b, ad in g.ALT_DONEMLER:
        sonuc["alt_donem"][ad] = {k: g.ozet(v.loc[a:b] / v.loc[a:b].iat[0], nak.loc[a:b] / nak.loc[a:b].iat[0])
                                  for k, v in navs.items() if len(v.loc[a:b]) > 20}
    for k in ("P5", "P6"):
        f = (navs[k + "_tam"].pct_change() - navs["P3_E32_tam"].pct_change()).dropna() * 100
        sonuc[f"{k}_tam_eksi_P3_tam_gunluk"] = newey_west(list(f.values), 10)
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(sonuc, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    json.dump(kayit, open(f"{CIKTI}/secimler.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    pd.DataFrame(navs).to_csv(f"{CIKTI}/nav.csv")
    L = [f"# Geriye donuk test: P5 / P6 ({sonuc['uretim_utc'][:16]} UTC)", "",
         f"On kayit `{(sha or '')[:16]}`. Kesif, baglayici degil. {sonuc['bas']} -> {sonuc['son']}, {sonuc['ay']} ay. Reel faiz: {sonuc['reel_faiz_kaynagi']}.", "",
         "| Portfoy | Toplam % | Yillik % | Fark nakit (puan) | Vol % | Maks dusus % | Negatif 12 ay % | Nakitten kotu 12 ay % |", "|---|---|---|---|---|---|---|---|"]
    for k, o in sonuc["olcu"].items():
        L.append(f"| {k} | {o.get('toplam_pct')} | {o.get('yillik_pct')} | {o.get('fark_nakit_puan')} | {o.get('yillik_vol_pct')} | "
                 f"{o.get('maks_dusus_pct')} | {o.get('negatif_12ay_pay_pct')} | {o.get('nakitten_kotu_12ay_pay_pct')} |")
    L.append("")
    for ad, d_ in sonuc["alt_donem"].items():
        L.append(f"- {ad}: " + "; ".join(f"{k} %{v.get('yillik_pct')}" for k, v in d_.items()))
    for k, v in pl.items():
        L.append(f"- Plasebo {k}: gercek %{v['gercek_toplam_pct']} | medyan %{v['plasebo_medyan_pct']} (%5-%95 {v['plasebo_p5_pct']}/{v['plasebo_p95_pct']}) | p={v['p']}")
    for k in ("P5", "P6"):
        L.append(f"- {k}_tam - P3_tam gunluk fark: {sonuc[f'{k}_tam_eksi_P3_tam_gunluk']}")
    # 09.12 (paket99, Asama 2 V1): evren bugunun listesi ise hayatta kalma yanliligi notu
    L += ["", "Hayatta kalma notu: bu testte evren, donem basindaki uyelikten degil bugunku listeden (config/universe.yml) "
          "gelir; endeksten cikan ya da batan hisseler yoktur. Sonuc yukari yanli olabilir (Asama 2 bulgu V1).",
          "", "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
