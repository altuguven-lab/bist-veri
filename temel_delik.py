#!/usr/bin/env python3
"""TEMEL VERI DELIK CEYREK ONARIMI (07.12.2026, paket83). SALT VERI TEMIZLIGI; olcum kurali degistirmez.

Sorun: Is Yatirim MaliTablo servisi bazi sembol/ceyreklerde butun kalemleri "0" donduruyor (orn. AKBNK ve GARAN 2025/09:
ozkaynak, net kar, aktif = 0; komsu ceyrekler dolu). Okuyucular bu 0'i gercek deger sayiyordu (TTM kar, ozkaynak, B/M).
Kural (veri gorulmeden once yazildi; esikler sabit):
  Bir ceyrek, iki komsusu da DOLU olan kalemlerin en az %ORAN_ESIK'inde degeri tam 0 ise ve bu kalem sayisi >= MIN_KALEM ise
  "delik" sayilir. Son ceyrek icin yalniz onceki komsu aranir ve esik %SON_ESIK'tir.
  Delik ceyregin BUTUN kalemleri null yapilir (eksik). Okuyucular (h4_bilanco_surprizi.kalem, temel_carpan_gozlem.seri)
  null'u zaten atliyor: o ceyrek bilinmiyor sayilir, bir onceki ceyrek kullanilir.
Toplayici (temel_veri_topla.py) delik ceyregi once tek paketle YENIDEN ister; hala delikse null yazar ve ozetine isler.

Kullanim: python temel_delik.py            -> data/temel/ham_*.json dosyalarini yerinde onarir, rapor yazar
          python temel_delik.py --kontrol  -> yalniz rapor (dosya degismez); delik varsa cikis kodu 1
Cikti: data/temel/delik_raporu.json
"""
import glob
import json
import os
import sys
import datetime as dt

ORAN_ESIK = 0.30
SON_ESIK = 0.50
MIN_KALEM = 5


def _f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def delikler(kalemler):
    """{donem: (sifir, dolu_komsulu)} delik ceyrekler."""
    donemler = sorted({p for v in kalemler.values() for p in (v.get("v") or {})})
    out = {}
    for i, p in enumerate(donemler):
        if i == 0:
            continue
        onceki = donemler[i - 1]
        sonraki = donemler[i + 1] if i + 1 < len(donemler) else None
        sifir = n = 0
        for v in kalemler.values():
            d = v.get("v") or {}
            a, b = _f(d.get(onceki)), _f(d.get(p))
            c = _f(d.get(sonraki)) if sonraki else None
            if b is None or not a:
                continue
            if sonraki and not c:
                continue
            n += 1
            sifir += b == 0
        esik = ORAN_ESIK if sonraki else SON_ESIK
        if n >= MIN_KALEM and sifir / n >= esik:
            out[p] = (sifir, n)
    return out


def onar(ham):
    """ham (temel_veri_topla bicimi) yerinde onarilir. Donus: {borsa: {donem: [sifir, n]}}."""
    rapor = {}
    for borsa, blok in (ham or {}).items():
        K = (blok or {}).get("kalemler") or {}
        dl = delikler(K)
        for p in dl:
            for v in K.values():
                if p in (v.get("v") or {}):
                    v["v"][p] = None
        if dl:
            rapor[borsa] = {p: list(x) for p, x in dl.items()}
            blok["delik_ceyrek"] = sorted(set(blok.get("delik_ceyrek") or []) | set(dl))
    return rapor


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    kontrol = "--kontrol" in argv
    dizin = os.environ.get("TEMEL_DIZIN", "data/temel")
    rapor = {}
    for yol in sorted(glob.glob(f"{dizin}/ham_*.json")):
        ham = json.load(open(yol, encoding="utf-8"))
        r = onar(ham)
        if r:
            rapor[os.path.basename(yol)[4:-5]] = r
            if not kontrol:
                json.dump(ham, open(yol, "w", encoding="utf-8"), ensure_ascii=False)
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "kural": {"oran_esik": ORAN_ESIK, "son_esik": SON_ESIK,
           "min_kalem": MIN_KALEM}, "mod": "kontrol" if kontrol else "onarim", "delikli_sembol": len(rapor), "delikler": rapor,
           "not": "Delik ceyregin butun kalemleri null yapildi (eksik veri). Kaynak servis 0 dondurmustu."}
    if not kontrol:
        json.dump(out, open(f"{dizin}/delik_raporu.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for s, r in rapor.items():
        print(s, {b: sorted(x) for b, x in r.items()})
    print(f"delikli sembol: {len(rapor)} ({'kontrol' if kontrol else 'onarildi'})")
    return 1 if (kontrol and rapor) else 0


if __name__ == "__main__":
    sys.exit(main())
