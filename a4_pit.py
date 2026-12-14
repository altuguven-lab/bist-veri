#!/usr/bin/env python3
"""
A4 NOKTA-ZAMAN YENIDEN OLCUMU (11.12.2026, paket121; kurul 11.12 P1, kural 13). ON KAYIT: ON_KAYIT_A4_PIT.md (ONAYLANDI degilse calismaz).
Soru: A4'te (A1 kaybeden %20 pozisyonlarina 2 x ATR14 stop) sabit 32 hissede gorulen kuyruk kaybi iyilesmesi, (1) o tarihteki
gercek BIST 100 uyeleri ve (2) islem yapilabilir stop cikisi kullanildiginda da kaliyor mu? YENI deneme (1). Tarihsel, BIR KEZ.
Tanim (ON_KAYIT_ADAY_SINYALLER.md A4 ile ayni; yalniz evren ve cikis uygulanabilirligi degisir):
  Donem: 2019-01-01 .. 2026-11-30, her 10 seansta; siralama son 20 seans getirisi; en kotu %20; t+1 acilis giris, t+11 acilis cikis.
  Evren: sinyal gununun ceyregindeki gercek BIST 100 uyeleri (data/arsiv/endeks_uyelik_geri/bist100.json), fiyati olanlar.
  Stop: kapanis < giris - 2 x ATR14 (kapanistan kapanisa). Cikis ertesi acilis; ANCAK o gun taban kilidi varsa
        (acilis ve gun ici en yuksek, onceki kapanisa gore <= -%9,5) satis yapilamaz sayilir ve ilk kilitsiz gunun acilisina kayar.
        Kalan sure nakit (faiz 0; A4 ile ayni).
  Maliyet: donem basina gidis-donus %0,25 (stoplu ve stopsuz ayni).
  Hukum (A4 ile ayni): TARIHSEL_TEYIT = CVaR%5 farkinin (stoplu - stopsuz) haftalik blok bootstrap %95 alt siniri > 0 ve ortalama
        fark t > -2,24; TERS = ortalama fark t <= -2,24; ZAYIF = CVaR iyilesiyor ama aralik 0'i iceriyor; aksi KENAR_YOK.
  Bilgi: ayni evrende eski cikis (kilit yok) varyanti; fiyati bulunamayan uye orani ve varsayim (disarida birakildi).
Cikti: data/a4_pit/sonuc.json, sonuc.md, deneme_kaydi.json (evren_turu PIT). Gozlem amaclidir, tavsiye degildir.
"""
import datetime as dt
import json
import os
import re
import sys

import numpy as np
import pandas as pd

from aday_sinyaller import ATR_KAT, GERI, K, KANTIL, MALIYET, Z_AILE, atr_kk, blok_bootstrap_fark, cvar, t_basit
from sagkalim_pit_duyarlilik import ceyrek, yeni_kod_haritasi

ON_KAYIT = "ON_KAYIT_A4_PIT.md"
UYELIK = "data/arsiv/endeks_uyelik_geri/bist100.json"
CIKTI = "data/a4_pit"
BAS, SON = "2019-01-01", "2026-11-30"
KILIT = -0.095


def onayli(yol=None):
    yol = yol or ON_KAYIT
    from arastirma_defteri import durum_onay_tarihi          # 14.12 (paket132): yalniz Durum satiri
    return durum_onay_tarihi(yol) is not None


def ohlc(kodlar, harita, bas="2018-06-01"):
    import yfinance as yf
    O, H, C = {}, {}, {}
    for k in sorted(kodlar):
        try:
            df = yf.Ticker(harita.get(k, k) + ".IS").history(start=bas, interval="1d", auto_adjust=True)
        except Exception:                                              # noqa: BLE001
            continue
        if df is None or df.empty:
            continue
        df.index = pd.to_datetime(df.index).tz_localize(None).normalize()
        df = df[~df.index.duplicated()]
        df = df[(df["Close"] > 0) & (df["Open"] > 0)]
        if len(df):
            O[k], H[k], C[k] = df["Open"], df["High"], df["Close"]
    return pd.DataFrame(O).sort_index(), pd.DataFrame(H).sort_index(), pd.DataFrame(C).sort_index()


def kilitli(o, h, c_once):
    """Taban kilidi: acilis ve gun ici en yuksek, onceki kapanisa gore <= KILIT."""
    return (np.isfinite(o) and np.isfinite(h) and np.isfinite(c_once) and c_once > 0
            and o / c_once - 1 <= KILIT and h / c_once - 1 <= KILIT)


def stoplu(c, o, hi, t, giris, islem=True):
    seviye = giris - ATR_KAT * atr_kk(c, t)
    for j in range(t + 1, t + 1 + K):
        if j + 1 >= len(o):
            break
        if c.iloc[j] < seviye:
            x = j + 1
            while islem and x < t + 1 + K and kilitli(o.iloc[x], hi.iloc[x], c.iloc[x - 1]):
                x += 1                                               # kilitli gun satilamaz, ilk kilitsiz acilis
            return o.iloc[min(x, t + 1 + K)] / giris - 1
    return o.iloc[t + 1 + K] / giris - 1


def donemler(O, H, C, uyeler_gun):
    idx = C.index
    i0 = max(GERI, int(idx.searchsorted(pd.Timestamp(BAS))))
    i1 = int(idx.searchsorted(pd.Timestamp(SON), side="right")) - 1
    out = []
    for t in range(i0, i1 - K, K):
        uy = [k for k in uyeler_gun(idx[t]) if k in C.columns]
        if not uy:
            continue
        gecmis = (C.iloc[t][uy] / C.iloc[t - GERI][uy] - 1).dropna()
        giris, cikis = O.iloc[t + 1], O.iloc[t + 1 + K]
        gecerli = [k for k in gecmis.index if np.isfinite(giris.get(k, np.nan)) and np.isfinite(cikis.get(k, np.nan))]
        if len(gecerli) < 10:
            continue
        g = gecmis[gecerli].sort_values()
        sec = list(g.index[:max(1, int(round(len(g) * KANTIL)))])
        sz = [cikis[s] / giris[s] - 1 for s in sec]
        si = [stoplu(C[s], O[s], H[s], t, giris[s], islem=True) for s in sec]
        se = [stoplu(C[s], O[s], H[s], t, giris[s], islem=False) for s in sec]
        out.append({"tarih": str(idx[t].date()), "uye": len(uy), "fiyatli": len(gecerli),
                    "stopsuz": float(np.mean(sz)) - MALIYET, "stoplu_islem": float(np.mean(si)) - MALIYET,
                    "stoplu_eski": float(np.mean(se)) - MALIYET})
    return out


def degerlendir(a, b):
    a, b = np.asarray(a), np.asarray(b)
    if len(a) < 8:
        return {"hukum": "VERI_YETERSIZ", "n": int(len(a))}
    ort = t_basit(a - b)
    cv_a, cv_b = cvar(a), cvar(b)
    ara = blok_bootstrap_fark(a, b, cvar)
    if ara is None:
        h = "VERI_YETERSIZ"
    elif ort["t"] is not None and ort["t"] <= -Z_AILE:
        h = "TERS"
    elif ara[0] > 0:
        h = "TARIHSEL_TEYIT"
    elif cv_a > cv_b:
        h = "ZAYIF"
    else:
        h = "KENAR_YOK"
    return {"ortalama_fark": ort, "cvar5_stoplu": round(cv_a, 5), "cvar5_stopsuz": round(cv_b, 5),
            "cvar5_fark_bootstrap_95": ara, "hukum": h, "n": int(len(a))}


def main():
    if not onayli():
        print("A4_PIT: ON_KAYIT_A4_PIT.md ONAYLANDI degil; calismadi.")
        return 0
    os.makedirs(CIKTI, exist_ok=True)
    if os.path.exists(f"{CIKTI}/sonuc.json"):
        print("A4_PIT: tarihsel olcum zaten yapildi (bir kez).")
        return 0
    u = json.load(open(UYELIK, encoding="utf-8"))
    donem = {q: d for q, d in u["donemler"].items() if d["bas"] >= "2018-07-01"}
    kmap = yeni_kod_haritasi(u.get("kod_degisiklikleri") or [])
    kodlar = {k for d in donem.values() for k in d["uyeler"]}
    O, H, C = ohlc(kodlar, kmap)
    C, O, H = C.reindex(columns=sorted(C.columns)), O.reindex(C.index), H.reindex(C.index)

    def uyeler_gun(g):
        return donem.get(ceyrek(g), {}).get("uyeler", [])
    D = donemler(O, H, C, uyeler_gun)
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "donem": [BAS, SON], "n_donem": len(D),
         "fiyat_kapsama_pct": round(100 * float(np.mean([x["fiyatli"] / x["uye"] for x in D])), 1) if D else None,
         "fiyatsiz_kod": sorted(kodlar - set(C.columns)),
         "varsayim": "fiyati olmayan uyeler ilgili donemde disarida; endeksten cikis getirisi varsayilmadi",
         "A4_PIT": degerlendir([x["stoplu_islem"] for x in D], [x["stopsuz"] for x in D]),
         "bilgi_eski_cikis": degerlendir([x["stoplu_eski"] for x in D], [x["stopsuz"] for x in D]),
         "ortalama": {k: round(float(np.mean([x[k] for x in D])) * 100, 3) for k in ("stopsuz", "stoplu_islem", "stoplu_eski")} if D else None}
    json.dump(s, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    a = s["A4_PIT"]
    L = ["# A4 nokta-zaman yeniden olcumu (tarihsel, bir kez)", "", f"Uretim {s['uretim_utc']} UTC | {BAS}..{SON} | {s['n_donem']} donem | "
         f"fiyat kapsamasi %{s['fiyat_kapsama_pct']} | fiyatsiz eski uyeler: {', '.join(s['fiyatsiz_kod']) or '-'} ({s['varsayim']}).", "",
         f"**Hukum A4_PIT (islem yapilabilir stop): {a.get('hukum')}** | CVaR5 stoplu {a.get('cvar5_stoplu')} vs stopsuz {a.get('cvar5_stopsuz')} | "
         f"bootstrap %95 {a.get('cvar5_fark_bootstrap_95')} | ortalama fark {a.get('ortalama_fark')}", "",
         f"Bilgi (kilit kurali olmadan, A4 ile ayni cikis): {s['bilgi_eski_cikis'].get('hukum')} | CVaR5 {s['bilgi_eski_cikis'].get('cvar5_stoplu')} vs "
         f"{s['bilgi_eski_cikis'].get('cvar5_stopsuz')}", f"Donem ortalamalari % (net): {s['ortalama']}", "",
         "Gozlem amaclidir, tavsiye degildir."]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    from arastirma_defteri import deneme_ekle, evren_bilgisi
    deneme_ekle(f"{CIKTI}/deneme_kaydi.json", ON_KAYIT, {"A4_PIT": "BEKLIYOR" if a.get("hukum") == "VERI_YETERSIZ" else a.get("hukum")},
                guncelleme_utc=s["uretim_utc"], **evren_bilgisi("PIT", veri_kesim_tarihi=SON))
    print(f"A4_PIT: {a.get('hukum')} | {s['n_donem']} donem")
    return 0


if __name__ == "__main__":
    sys.exit(main())
