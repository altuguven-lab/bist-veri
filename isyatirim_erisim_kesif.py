#!/usr/bin/env python3
"""
IS YATIRIM "GUNLUK YABANCI ORANLARI" TAM TABLO ERISIM KESFI (10.12.2026, paket108). SALT KESIF; veri arsivlemez.

Amac: S1 (yabanci payi ivmesi) adayi icin gereken ~300 paylik tam tablonun (rapor PDF'i) GitHub Actions'tan
  robots.txt'ye uygun ve uye girisi gerekmeden alinip alinamayacagini, ayristirilip ayristirilamayacagini olcmek.
Kurallar: robots.txt hem rapor hem PDF alan adi icin kontrol edilir; yasaksa istek atilmaz. Giris/WAF/403 asilmaz.
  Yalniz SON rapor ve onun tek PDF'i indirilir. Ham tablo DEPOYA YAZILMAZ: yalniz sayilar (satir sayisi, ornek baslik
  kelimeleri, sayfa sayisi) ve kullanim sartlari sayfasinin adresi + ilgili cumlelerden kisa alintilar yazilir.
Kullanim sartlari makine tarafindan KARARA baglanmaz: "SARTLAR: INSAN_OKUMALI" her zaman yazilir; Altug okuyup onaylar.
Cikti: data/rotasyon/isyatirim_kesif.json, isyatirim_kesif.md
Durum: ERISIM_VAR | ROBOTS_YASAK | PDF_YOK | INDIRILEMEDI | AYRISMADI | RAPOR_YOK
"""
import datetime as dt
import html
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.robotparser

ARSIV = "data/yabanci_oran_arsiv.json"
CIKTI = "data/rotasyon"
UA_AD = "bist-veri-arastirma"
UA = {"User-Agent": f"Mozilla/5.0 (compatible; {UA_AD}/1.0; kisisel arastirma)", "Accept-Language": "tr-TR,tr;q=0.9"}
BEKLE = 2.0
SART_KELIME = ("yasal uyar", "kullanım koşul", "kullanim kosul", "sorumluluk red", "disclaimer", "telif", "gizlilik")
SART_CUMLE = re.compile(r"[^.]{0,160}(izin\w*\s+(?:alınmaksızın|olmaksızın|alinmaksizin)|çoğaltıl\w*|cogaltil\w*|yayınlan\w*mez|"
                        r"ticari amaç|ticari amac|kopyala\w*|dağıtıl\w*|dagitil\w*)[^.]{0,160}\.", re.I)
_rp = {}


def robots(url):
    p = urllib.parse.urlparse(url)
    kok = f"{p.scheme}://{p.netloc}"
    if kok not in _rp:
        rp = urllib.robotparser.RobotFileParser()
        try:
            with urllib.request.urlopen(urllib.request.Request(kok + "/robots.txt", headers=UA), timeout=20) as r:
                rp.parse(r.read().decode("utf-8", errors="replace").splitlines())
        except Exception:                                              # noqa: BLE001
            rp.parse([])
        _rp[kok] = rp
    return _rp[kok].can_fetch(UA_AD, url) and _rp[kok].can_fetch("*", url)


def getir(url, ikili=False):
    if not robots(url):
        raise PermissionError("robots_yasak")
    time.sleep(BEKLE)
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        veri = r.read()
        return (veri, r.headers.get("Content-Type", "")) if ikili else veri.decode("utf-8", errors="replace")


def duz_metin(sayfa):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", sayfa, flags=re.S)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", t)).split())


def baglantilar(sayfa, taban):
    out = []
    for href, metin in re.findall(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', sayfa, flags=re.S | re.I):
        out.append((urllib.parse.urljoin(taban, html.unescape(href)), duz_metin(metin)))
    return out


def pdf_ozet(veri):
    """Ham tabloyu dondurmez: satir sayisi ve basliklardaki kelimeler."""
    metin, sayfa = "", 0
    try:
        import pdfplumber
        with pdfplumber.open(io.BytesIO(veri)) as pdf:
            sayfa = len(pdf.pages)
            metin = "\n".join((p.extract_text() or "") for p in pdf.pages)
    except Exception:                                                  # noqa: BLE001
        try:
            from pypdf import PdfReader
            rd = PdfReader(io.BytesIO(veri))
            sayfa = len(rd.pages)
            metin = "\n".join((p.extract_text() or "") for p in rd.pages)
        except Exception:                                              # noqa: BLE001
            return {"sayfa": sayfa, "satir_kod_sayi": 0, "hata": "metin_cikmadi"}
    satir = [l for l in metin.splitlines() if re.match(r"^\s*[A-ZÇĞİÖŞÜ]{3,6}\b.*-?\d+[,.]\d+", l)]
    kodlar = {re.match(r"^\s*([A-ZÇĞİÖŞÜ]{3,6})", l).group(1) for l in satir}
    baslik = [l.strip()[:80] for l in metin.splitlines() if re.search(r"(?i)yabanc|oran|değişim|degisim|hisse", l)][:5]
    return {"sayfa": sayfa, "satir_kod_sayi": len(satir), "farkli_kod": len(kodlar), "ornek_baslik": baslik,
            "sayi_sutun_ort": round(sum(len(re.findall(r"-?\d+[,.]\d+", l)) for l in satir) / len(satir), 1) if satir else 0}


def main():
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "durum": None, "sartlar": "INSAN_OKUMALI"}
    try:
        k = [r for r in json.load(open(ARSIV, encoding="utf-8")).get("kayitlar", []) if r.get("url")]
        rapor = sorted(k, key=lambda r: r["tarih"])[-1]["url"]
    except Exception:                                                  # noqa: BLE001
        rapor = None
    s["rapor"] = rapor
    if not rapor:
        s["durum"] = "RAPOR_YOK"
        return yaz(s)
    try:
        sayfa = getir(rapor)
    except PermissionError:
        s["durum"] = "ROBOTS_YASAK"
        return yaz(s)
    except Exception as e:                                             # noqa: BLE001
        s["durum"], s["hata"] = "INDIRILEMEDI", f"rapor: {type(e).__name__} {str(e)[:120]}"
        return yaz(s)
    bag = baglantilar(sayfa, rapor)
    pdfler = [u for u, _ in bag if re.search(r"\.pdf(\?|$)", u, re.I)]
    pdfler = [u for u in pdfler if not any(w in urllib.parse.unquote(u).lower() for w in ("kullanım", "kullanim", "gizlilik", "kişisel", "kvkk"))]
    pdfler += [u for u in re.findall(r'["\'](https?://[^"\']+\.pdf)["\']', sayfa, re.I) if u not in pdfler
               and not any(w in urllib.parse.unquote(u).lower() for w in ("kullanım", "kullanim", "gizlilik", "kişisel", "kvkk"))]
    s["pdf_adaylari"] = pdfler[:5]
    sart = [(u, m) for u, m in bag if any(w in (m + " " + u).lower() for w in SART_KELIME)]
    s["sart_sayfalari"] = [u for u, _ in sart][:5]
    alinti = []
    for u in s["sart_sayfalari"][:2]:
        try:
            for m in SART_CUMLE.finditer(duz_metin(getir(u))):
                alinti.append({"url": u, "cumle": m.group(0).strip()[:300]})
                if len(alinti) >= 6:
                    break
        except PermissionError:
            alinti.append({"url": u, "cumle": "robots_yasak"})
        except Exception as e:                                         # noqa: BLE001
            alinti.append({"url": u, "cumle": f"okunamadi {type(e).__name__}"})
    for m in SART_CUMLE.finditer(duz_metin(sayfa)):                    # rapor sayfasinin kendi uyarisi
        alinti.append({"url": rapor, "cumle": m.group(0).strip()[:300]})
        if len(alinti) >= 8:
            break
    s["sart_alintilari"] = alinti
    if not pdfler:
        s["durum"] = "PDF_YOK"
        return yaz(s)
    pdf = pdfler[0]
    s["pdf_robots_izin"] = robots(pdf)
    if not s["pdf_robots_izin"]:
        s["durum"] = "ROBOTS_YASAK"
        return yaz(s)
    try:
        veri, tip = getir(pdf, ikili=True)
    except Exception as e:                                             # noqa: BLE001
        s["durum"], s["hata"] = "INDIRILEMEDI", f"pdf: {type(e).__name__} {str(e)[:120]}"
        return yaz(s)
    s["pdf"] = {"url": pdf, "bayt": len(veri), "tip": tip, "pdf_imza": veri[:4] == b"%PDF"}
    if not s["pdf"]["pdf_imza"]:
        s["durum"] = "INDIRILEMEDI"
        s["hata"] = "PDF degil (giris/koruma sayfasi olabilir; asilmaz)"
        return yaz(s)
    s["pdf_ozet"] = pdf_ozet(veri)
    s["durum"] = "ERISIM_VAR" if s["pdf_ozet"].get("farkli_kod", 0) >= 150 else "AYRISMADI"
    return yaz(s)


def yaz(s):
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(s, open(f"{CIKTI}/isyatirim_kesif.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Is Yatirim tam tablo erisim kesfi", "", f"Uretim {s['uretim_utc']} UTC | DURUM: **{s['durum']}** | SARTLAR: **{s['sartlar']}**", "",
         f"Rapor: {s.get('rapor')}", f"PDF adaylari: {s.get('pdf_adaylari')}", f"PDF robots izni: {s.get('pdf_robots_izin')}",
         f"PDF: {s.get('pdf')}", f"PDF ozeti (ham tablo yazilmaz): {s.get('pdf_ozet')}", f"Hata: {s.get('hata')}", "",
         "## Kullanim sartlari (insan okumali)", f"Sayfalar: {s.get('sart_sayfalari')}", ""]
    L += [f"- {a['url']}: \"{a['cumle']}\"" for a in s.get("sart_alintilari", [])] or ["- alinti bulunamadi"]
    L += ["", "Bu dosya S1 icin veri toplama izni DEGILDIR; Altug sartlari okuyup onaylarsa ayri paketle arsiv kurulur."]
    open(f"{CIKTI}/isyatirim_kesif.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"Is Yatirim kesif: {s['durum']} | {s.get('pdf_ozet')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
