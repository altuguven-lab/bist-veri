#!/usr/bin/env python3
"""
KAP EK METIN TOPLAMA - BIST 100 donem ici olaylari ve kod degisiklikleri (09.12.2026, paket105; Asama 2 V1). SALT VERI.
Neden: data/endeks_kap/liste.json yalniz konu/ozetinde "endeks" gecen Borsa Istanbul bildirimlerinin METNINI indirmisti.
  BIST 100 uyeligini dogru geriye kurmak icin iki olay turunun metni daha gerekiyor:
    (1) "Kod Degisikligi" bildirimleri (or. YAZIC->AGHOL, IPEKE, EFORC, GUSGR, AVISA): eski kod -> yeni kod ve tarih.
    (2) Halka arz hizli girisleri ve yakin izleme / pazar degisikligi / birlesme nedeniyle donem ici BIST 100 degisiklikleri.
Yontem: endeks_kap_topla.py'nin listesini (byCriteria, robots'a uyar) gunceller; secilen bildirimlerin YALNIZ metnini indirir
  (ek dosya indirmez). Kaldigi yerden devam eder; istekler arasi 2 sn. Lisansli veri degildir (kamuya acik KAP bildirimi).
Cikti: data/endeks_kap/liste.json (metinler + indirilen alanlarina ekler; "ek_secim" alaninda neden secildigi)
"""
import datetime
import json
import os
import re
import sys
import time

import endeks_kap_topla as ekt

YOL = f"{ekt.CIKTI}/liste.json"
MAX_METIN = int(os.environ.get("MAX_METIN", "600"))


KONU = {"Kod Değişikliği", "Pazar Değişikliği", "Borsa İstanbul A.Ş. Duyurusu", "Borsa Genel Müdürlüğü Duyurusu",
        "BISTECH Pay Piyasası Alım Satım Sistemi Duyurusu"}
HARIC = re.compile(r"Fon|Borçlanma|Kira Sertifika|Varant|Sertifika|VİOP|Vadeli|Gayrimenkul Yatırım Fonu|Yukarı Adım|Açığa Satış", re.I)
OZET = re.compile(r"Kod|Dahil|Endeks|Yakın İzleme|Pazar|Birleşme|devral|İşlem Sırası|Kottan|Kotundan", re.I)


def sec(tum, metinler):
    """Pay ile ilgili kod degisikligi, pazar degisikligi ve endekse dahil etme / cikarma bildirimleri (fon, borclanma araci haric)."""
    out = {}
    for idx, b in tum.items():
        if idx in metinler:
            continue
        konu, ozet = str(b.get("subject") or ""), str(b.get("summary") or "")
        if konu.strip() not in KONU or HARIC.search(konu + " " + ozet):
            continue
        if konu.strip() in ("Kod Değişikliği", "Pazar Değişikliği") or OZET.search(ozet):
            out[idx] = f"{konu} | {ozet}"[:120]
    return out


def main():
    d = json.load(open(YOL, encoding="utf-8"))
    d.setdefault("metinler", {})
    d.setdefault("ek_secim", {})
    d["hatalar"] = []
    ekt.robots()
    if d.get("oid"):
        ekt.listele(d["oid"], d)
    secili = sec(d["tum"], d["metinler"])
    say = 0
    for idx in sorted(secili, key=int, reverse=True):                  # once yeniler
        if say >= MAX_METIN:
            break
        try:
            s = ekt.getir(f"{ekt.KOK}/tr/Bildirim/{idx}")[0].decode("utf-8", errors="replace")
            d["metinler"][idx] = ekt.metin_cikar(s)
            d["indirilen"].setdefault(idx, [])
            d["ek_secim"][idx] = secili[idx]
        except Exception as e:                                         # noqa: BLE001
            d["hatalar"].append(f"metin {idx}: {str(e)[:80]}")
            if "robots" in str(e):
                break
        say += 1
        if say % 50 == 0:
            json.dump(d, open(YOL, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        time.sleep(ekt.BEKLE)
    d["guncelleme_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    json.dump(d, open(YOL, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    kalan = len(sec(d["tum"], d["metinler"]))
    print(f"KAP ek metin: secilen {len(secili)}, indirilen {say}, kalan {kalan}, hata {len(d['hatalar'])} {d['hatalar'][:3]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
