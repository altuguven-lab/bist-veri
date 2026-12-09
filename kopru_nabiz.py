#!/usr/bin/env python3
"""
KOPRU NABZI (09.12.2026, paket101; Asama 2 bulgu PN4/V4) - SALT IZLEME. Pine'a dokunmaz, emir uretmez.
Soru: Canli sinyal hatti (TradingView -> Cloudflare kopru -> GitHub) su an ayakta mi, KV'de takilan kayit var mi?
Neden: Hat tek; Cloudflare'e ulasilamazsa TradingView alarmi kaybolur, GitHub'a yazilamazsa kayitlar KV'de birikir.
  Mevcut denetimler (gunluk_ozet_kapsama, tazelik uyarisi, saglik_kontrol) sorunu ancak gun sonunda gorur.
Yontem: seans icinde saatte bir koprunun GET ?durum=1 ucunu cagirir (adres + anahtar YALNIZ GitHub Secret KOPRU_URL'de;
  bu betik adresi hicbir yere yazmaz). Kuyrukta 20 dakikadan eski kayit varsa ya da kopru 3 denemede yanit vermezse
  'saglik' etiketli GitHub Issue acar (ayni gun ayni baslik tekrar acilmaz). KOPRU_URL tanimli degilse sessizce atlar.
Cikti: yalniz Issue + konsol satiri (her saat commit gurultusu olmasin diye dosya yazmaz).
"""
import datetime as dt
import json
import os
import sys
import time
import urllib.parse
import urllib.request

ESIK_DK = 20
DENEME, BEKLE_SN = 3, 20
TR = dt.timezone(dt.timedelta(hours=3))
SEANS = (dt.time(10, 5), dt.time(18, 20))


def durum_adresi(url):
    p = urllib.parse.urlsplit(url)
    q = urllib.parse.parse_qsl(p.query, keep_blank_values=True) + [("durum", "1")]
    return urllib.parse.urlunsplit((p.scheme, p.netloc, p.path, urllib.parse.urlencode(q), ""))


def cek(url, deneme=DENEME, bekle=BEKLE_SN):
    son = None
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(durum_adresi(url), headers={"User-Agent": "bist-veri-nabiz"}), timeout=20) as r:
                return json.loads(r.read().decode("utf-8")), None
        except Exception as e:                                      # noqa: BLE001
            son = type(e).__name__ + (f" {e.code}" if hasattr(e, "code") else "")   # adres/anahtar YAZILMAZ
            if i < deneme - 1:
                time.sleep(bekle)
    return None, son


def degerlendir(d, hata, simdi_tr, tatiller=()):
    """(baslik, govde) listesi. Seans disinda, hafta sonu ve tatilde yalniz erisilemezlik raporlanir."""
    gun = simdi_tr.strftime("%Y-%m-%d")
    seans = simdi_tr.weekday() < 5 and gun not in tatiller and SEANS[0] <= simdi_tr.time() <= SEANS[1]
    out = []
    if d is None:
        out.append((f"SAGLIK: KOPRU erisilemiyor {gun}",
                     f"Cloudflare koprusu {DENEME} denemede yanit vermedi ({hata}). Bu surede gelen TradingView alarmlari "
                     "kaybolmus olabilir. Cloudflare panelinde Worker durumu ve son dagitim kontrol edilmeli."))
        return out
    if not seans:
        return out
    for onEk, ad in (("ev", "canli sinyal"), ("gv", "golge sinyal"), ("pg", "piyasa gunluk")):
        k = (d.get("kuyruk") or {}).get(onEk) or {}
        if k.get("en_eski_dk") is not None and k["en_eski_dk"] > ESIK_DK:
            out.append((f"SAGLIK: KOPRU aktarma takildi ({ad}) {gun}",
                         f"KV'de {k.get('bekleyen')} {ad} kaydi bekliyor; en eskisi {k['en_eski_dk']} dk once geldi (esik {ESIK_DK} dk). "
                         "Kayitlar kaybolmadi (KV'de 7 gun durur) ama depoya yazilamiyor: GitHub belirteci suresi, depo izni ya da "
                         "GitHub API kesintisi kontrol edilmeli."))
    return out


def main():
    url = os.environ.get("KOPRU_URL", "").strip()
    if not url:
        print("KOPRU_URL tanimli degil; nabiz atlandi.")
        return 0
    simdi_tr = dt.datetime.now(TR)
    try:
        from saglik_kontrol import TATIL_GUNLERI, issue_ac
    except Exception:                                               # noqa: BLE001
        TATIL_GUNLERI, issue_ac = set(), None
    d, hata = cek(url)
    sorunlar = degerlendir(d, hata, simdi_tr, TATIL_GUNLERI)
    if d is not None:
        print("Kopru ayakta | " + " | ".join(f"{k} bekleyen {v.get('bekleyen')} en eski {v.get('en_eski_dk')} dk"
                                             for k, v in (d.get("kuyruk") or {}).items()))
    for baslik, govde in sorunlar:
        print(baslik)
        if issue_ac and os.environ.get("GITHUB_TOKEN"):
            issue_ac(baslik, govde)
    return 0


if __name__ == "__main__":
    sys.exit(main())
