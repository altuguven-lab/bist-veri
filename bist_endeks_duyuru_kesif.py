#!/usr/bin/env python3
"""
BIST ENDEKS DUYURULARI KESIF (09.12.2026, paket101; Asama 2 V1 hazirligi) - SALT VERI TOPLAMA, tek seferlik, elle tetiklenir.
Amac: Gecmis BIST 100 / BIST 30 uyeligini Borsa Istanbul'un KAMUYA ACIK donemsel degisiklik duyurularindan geriye kurmak
  (hayatta kalma yanliligi, bulgu V1). Ayristirici yazmadan once sayfalarin HAM yapisini gormek icin birkac sayfa indirilir.
Kurallar: robots.txt izin vermiyorsa indirmez; istekler arasi 3 sn; giris/WAF/403 asilmaz (hata kaydedilir, tekrar denenmez).
Cikti: data/arsiv/bist_duyuru/kesif/*.html.gz + ozet.json (URL, HTTP durumu, boyut). Lisansli veri degildir (kamuya acik duyuru).
"""
import datetime as dt
import gzip
import json
import os
import re
import sys
import time
import urllib.request

from veri_arsivi import TARAYICI, izinli

CIKTI = "data/arsiv/bist_duyuru/kesif"
SAYFALAR = [
    "https://www.borsaistanbul.com/endeksler/endeks-duyurulari",
    "https://www.borsaistanbul.com/duyuru/15598/bist-pay-endeksleri-donemsel-degisiklikleri",
    "https://www.borsaistanbul.com/duyuru/15483/bist-pay-endeksleri-donemsel-degisiklikleri",
    "https://www.borsaistanbul.com/duyuru/15391/2026-yili-ikinci-uc-aylik-donemi-icin-bist-pay-endeksleri-kapsaminda-yer-alacak-paylar-belirlenmistir",
    "https://www.borsaistanbul.com/duyuru/15218/2025-yili-dorduncu-uc-aylik-donemi-icin-bist-pay-endeksleri-kapsaminda-yer-alacak-paylar-belirlenmistir",
]


def ad(url):
    return re.sub(r"[^a-z0-9]+", "_", url.split("borsaistanbul.com/")[-1].lower())[:90]


def main():
    os.makedirs(CIKTI, exist_ok=True)
    ozet = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "sayfalar": []}
    for u in SAYFALAR:
        k = {"url": u}
        if not izinli(u):
            k["durum"] = "ROBOTS_YASAK"
        else:
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers=TARAYICI), timeout=40) as r:
                    ham = r.read()
                    k.update(durum=r.status, bayt=len(ham), dosya=f"{ad(u)}.html.gz")
                with gzip.open(os.path.join(CIKTI, k["dosya"]), "wb") as f:
                    f.write(ham)
            except Exception as e:                                   # noqa: BLE001
                k["durum"] = f"{type(e).__name__} {getattr(e, 'code', '')}".strip()
        ozet["sayfalar"].append(k)
        print(k)
        time.sleep(3)
    json.dump(ozet, open(os.path.join(CIKTI, "ozet.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
