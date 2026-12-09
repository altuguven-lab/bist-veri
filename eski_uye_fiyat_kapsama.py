#!/usr/bin/env python3
"""
ESKI BIST 100 UYELERININ FIYAT KAPSAMI (09.12.2026, paket104; Asama 2 V1, ikinci engel) - SALT VERI OLCUMU, hukum degil.
Soru: Gecmis uyelik (data/arsiv/endeks_uyelik_geri/bist100.json) elde; geriye donuk testlerde hayatta kalma yanliligini
  gercekten gidermek icin bugun endekste OLMAYAN eski uyelerin gecmis fiyatlari var mi?
Kaynak: Yahoo (yfinance, KOD.IS; config/universe.yml'deki fallback eski kodlar da denenir). Baska fiyat kaynagi yok
  (lisansli veri depoya konmaz).
Olcu: her ceyrek icin "uyelerin kacinin o ceyregin islem gunlerinin en az %80'inde fiyati var" ve fiyatsiz kalan uyeler.
  Ayrica eski uyeler icin ilk/son fiyat tarihi (son tarih uyelikten cikis donemiyle karsilastirilir).
Cikti: data/arsiv/endeks_uyelik_geri/fiyat_kapsama.json, fiyat_kapsama.md
"""
import datetime as dt
import json
import os
import sys

import pandas as pd

UYELIK = "data/arsiv/endeks_uyelik_geri/bist100.json"
CIKTI = "data/arsiv/endeks_uyelik_geri"
BAS = "2016-07-01"
ESIK = 0.80


def fallback():
    try:
        from universe import yukle_evren
        return yukle_evren()[1] or {}
    except Exception:                                                  # noqa: BLE001
        return {}


def cek(kod, yedek=None):
    import yfinance as yf
    for k in [kod] + ([yedek] if yedek else []):
        try:
            df = yf.Ticker(k + ".IS").history(start="2015-06-01", interval="1d", auto_adjust=False)
            s = df["Close"].dropna()
            s = s[s > 0]
            if len(s):
                s.index = pd.to_datetime(s.index).tz_localize(None).normalize()
                return s, k
        except Exception:                                              # noqa: BLE001
            continue
    return pd.Series(dtype=float), None


def kapsama(uyelik, seriler, takvim):
    out = {}
    for q, d in sorted(uyelik.items()):
        b = pd.Timestamp(d["bas"])
        e = b + pd.offsets.QuarterEnd(0)
        gun = takvim[(takvim >= b) & (takvim <= e)]
        if not len(gun):
            continue
        fiyatsiz = []
        for k in d["uyeler"]:
            s = seriler.get(k)
            oran = 0.0 if s is None or not len(s) else float(s.reindex(gun).notna().mean())
            if oran < ESIK:
                fiyatsiz.append(k)
        out[q] = {"uye": len(d["uyeler"]), "fiyatli": len(d["uyeler"]) - len(fiyatsiz), "fiyatsiz": sorted(fiyatsiz),
                  "oran": round(1 - len(fiyatsiz) / len(d["uyeler"]), 3)}
    return out


def md(s):
    L = ["# Eski BIST 100 uyelerinin fiyat kapsami (Yahoo)", "", f"Uretim {s['uretim_utc']} UTC. Salt veri olcumu.",
         f"Bugun endekste olmayan eski uye: {s['eski_uye_sayisi']}; Yahoo'da hic fiyati olmayan: {len(s['hic_fiyat_yok'])} "
         f"({', '.join(s['hic_fiyat_yok'][:40])}).", "",
         f"Ceyrek basina kapsama (uyelerin, ceyregin islem gunlerinin >= %{int(ESIK * 100)}'inde fiyati olanlar):", "",
         "| Ceyrek | Uye | Fiyatli | Oran | Fiyatsiz |", "|---|---|---|---|---|"]
    for q, v in sorted(s["ceyrek"].items(), reverse=True):
        L.append(f"| {q} | {v['uye']} | {v['fiyatli']} | {v['oran']} | {', '.join(v['fiyatsiz'][:12])} |")
    L += ["", f"Ozet: ortalama kapsama {s['ortalama_oran']}; en dusuk {s['en_dusuk']}.", "",
          f"T5 teyit - ilk islem gununden once uye gorunen (kurulum hatasi adayi): {len(s['T5_ilk_fiyattan_once_uyelik'])} "
          f"{s['T5_ilk_fiyattan_once_uyelik'][:30]}", "",
          "Yorum kurali: kapsama %95'in altindaki ceyreklerde geriye donuk sonuc 'hayatta kalma yanliligi azaltildi ama giderilmedi' diye yazilir."]
    return "\n".join(L) + "\n"


def main():
    if not os.path.exists(UYELIK):
        print("bist100.json yok; once BIST100 Uyelik Geri calismali")
        return 1
    u = json.load(open(UYELIK, encoding="utf-8"))["donemler"]
    u = {q: d for q, d in u.items() if d["bas"] >= BAS}
    son = max(u)
    tum = sorted({k for d in u.values() for k in d["uyeler"]})
    eski = sorted(set(tum) - set(u[son]["uyeler"]))
    fb = fallback()
    # 09.12 (paket105): KAP kod degisiklikleri (eski -> yeni); Yahoo cogu zaman tum gecmisi YENI kodla verir
    yeni_kod = {e: y for _, e, y, _ in json.load(open(UYELIK, encoding="utf-8")).get("kod_degisiklikleri") or []}
    seriler, kullanilan = {}, {}
    for k in tum:
        hedef = k
        while hedef in yeni_kod and yeni_kod[hedef] != hedef:          # zincirleme degisiklik (A->B->C)
            hedef = yeni_kod[hedef]
        s, kk = cek(hedef, fb.get(k) or (k if hedef != k else None))
        seriler[k] = s
        if kk and kk != k:
            kullanilan[k] = kk
    takvim, _ = cek("XU100")
    takvim = takvim.index
    c = kapsama(u, seriler, takvim)
    hic = sorted(k for k in tum if not len(seriler[k]))
    sk = {k: {"ilk": str(seriler[k].index[0].date()) if len(seriler[k]) else None,
              "son": str(seriler[k].index[-1].date()) if len(seriler[k]) else None,
              "son_uye_ceyrek": max(q for q, d in u.items() if k in d["uyeler"])} for k in eski}
    # T5 (teyit): bir pay ilk islem gununden (ilk fiyat) once uye olamaz -> ihlal = uyelik kurulumunda hata adayi
    ihlal = []
    for q, d in sorted(u.items()):
        son_gun = (pd.Timestamp(d["bas"]) + pd.offsets.QuarterEnd(0))
        for k in d["uyeler"]:
            sr = seriler.get(k)
            if sr is not None and len(sr) and sr.index[0] > son_gun + pd.Timedelta(days=5):
                ihlal.append(f"{q} {k} (ilk fiyat {sr.index[0].date()})")
    oranlar = [v["oran"] for v in c.values()]
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "eski_uye_sayisi": len(eski),
         "hic_fiyat_yok": hic, "eski_kod_kullanilan": kullanilan, "eski_uyeler": sk, "ceyrek": c,
         "T5_ilk_fiyattan_once_uyelik": ihlal,
         "ortalama_oran": round(sum(oranlar) / len(oranlar), 3) if oranlar else None, "en_dusuk": min(oranlar) if oranlar else None}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(s, open(f"{CIKTI}/fiyat_kapsama.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}/fiyat_kapsama.md", "w", encoding="utf-8").write(md(s))
    print(f"Fiyat kapsami: eski uye {len(eski)}, hic fiyat yok {len(hic)}, ortalama ceyrek kapsami {s['ortalama_oran']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
