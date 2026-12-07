#!/usr/bin/env python3
"""SPK BULTEN ARSIVI: yaptirim kararlari (04.12.2026, paket81). SALT VERI.

Kaynak: spk.gov.tr bulten sayfalari (robots.txt'ye uyulur; kurum_taramasi.getir). Yil sayfalari:
  2016-2024: /spk-bultenleri/gecmis-yillara-ait-bultenler/{yil}-yili-spk-bultenleri  (+ ?s=2.. sayfalama)
  2025-    : /spk-bultenleri/{yil}-yili-spk-bultenleri
Her bultenin PDF'i kurum_taramasi.spk_pdf_ozet ile okunur. Bolum basligina gore kod atanir (islem yasagi, tedbir, suc duyurusu,
idari para cezasi...). Metin ya da kisi adi SAKLANMAZ; yalniz bulten no, tarih, karar turu -> borsa kodlari.
Bilinen kodlar: endeks uyelik gecmisi (2016+) + guncel BIST 100 + KAP arsivi (son 90 gun).
Artimli: daha once basariyla okunan bulten yeniden indirilmez.
Cikti: data/spk_tedbir/arsiv.json (bulten bazli), data/spk_tedbir/yaptirim.json (kod -> karar tarihleri).
"""
import datetime as dt
import json
import os
import re
import sys
import time

CIKTI = "data/spk_tedbir"
YAPTIRIM_TURLERI = ("islem_yasagi", "tedbir", "suc_duyurusu")   # manipulasyon/piyasa bozucu eylem kararlari
BEKLEME = float(os.environ.get("SPK_BEKLEME", "1.0"))
YENIDEN = os.environ.get("SPK_YENIDEN", "0") == "1"   # 07.12 (paket82): gerekce alani olmayan bultenleri yeniden oku
# 07.12 (paket83c): okuma surumu. paket82 kosulu ("kod_gerekce" yoksa yeniden oku) paket83'un yeni okuyucusunu (yaziyla sure,
# madde numaralari) tetiklemiyordu: butun bultenlerde alan zaten vardi. YENIDEN=1 artik okuma_surumu eski olan her bulteni okur.
OKUMA_SURUMU = 2


def yil_url(yil, bugun=None):
    bugun = bugun or dt.date.today()
    if yil >= 2025:
        return f"https://spk.gov.tr/spk-bultenleri/{yil}-yili-spk-bultenleri"
    return f"https://spk.gov.tr/spk-bultenleri/gecmis-yillara-ait-bultenler/{yil}-yili-spk-bultenleri"


def bulten_no(k):
    m = re.search(r"(\d{4})\s*/\s*(\d+)", k.get("baslik", "")) or re.search(r"(\d{4})-(\d+)-?\.pdf", k.get("url", ""))
    return f"{m.group(1)}/{int(m.group(2))}" if m else None


def bilinen_kodlar_genis():
    import kurum_taramasi as kt
    kod = set(kt.bilinen_kodlar())
    try:
        u = json.load(open("data/endeks_uyelik/donemsel.json", encoding="utf-8"))["uyelik"]
        for v in u.values():
            for e in v.values():
                kod |= set(e)
    except Exception:
        pass
    try:
        kod |= {l.split("#")[0].strip() for l in open("config/bist100_uyeler.txt", encoding="utf-8") if l.split("#")[0].strip()}
    except OSError:
        pass
    return {k for k in kod if re.fullmatch(r"[A-Z0-9]{4,6}", k)}


def yil_bultenleri(yil, sayfa_azami=6):
    import kurum_taramasi as kt
    taban, tek = yil_url(yil), {}
    for s in range(1, sayfa_azami + 1):
        url = taban if s == 1 else f"{taban}?s={s}"
        try:
            html = kt.getir(url).decode("utf-8", errors="replace")
        except Exception as e:
            print(f"UYARI {url}: {e}", file=sys.stderr)
            break
        kay = kt.baglanti_kayitlari(html, url, lambda u, t: re.search(r"\d{4}\s*/\s*\d+", t) or u.lower().endswith(".pdf"),
                                    bugun=dt.date.today(), baslik_tarihi_once=True)
        if not any(k["url"].lower().endswith(".pdf") for k in kay):
            kay = eski_tablo_kayitlari(html, url)     # 2016-2021 sayfalari: bos metinli PDF simgesi + tablo hucreleri
        yeni = 0
        for k in kay:
            no = bulten_no(k)
            if no and no.startswith(str(yil)) and no not in tek and k["url"].lower().endswith(".pdf"):
                tek[no] = {"bulten_no": no, "tarih": k.get("tarih"), "url": k["url"]}
                yeni += 1
        time.sleep(BEKLEME)
        if not yeni:
            break
    return sorted(tek.values(), key=lambda x: int(x["bulten_no"].split("/")[1]))


PDF_RE = re.compile(r'href="([^"]*?(\d{4})-(\d+)-?\.pdf)"', re.I)
TARIH_RE = re.compile(r"(\d{2})\.(\d{2})\.(\d{4})")


def eski_tablo_kayitlari(html, taban_url):
    """04.12 (paket81b): 2016-2021 yil sayfalarinda baglanti metni bos (yalniz PDF simgesi); bulten no 'Sayi' hucresinde,
    tarih 'Tarih' hucresinde. Her PDF baglantisi icin no URL'den (YYYY-N.pdf), tarih baglantidan ONCEKI son gg.aa.yyyy'den."""
    from urllib.parse import urljoin
    out, onceki = [], 0
    for m in PDF_RE.finditer(html):
        parca = html[onceki:m.start()]
        tarihler = TARIH_RE.findall(parca[-1500:])
        tarih = None
        if tarihler:
            g_, a_, y_ = tarihler[-1]
            tarih = f"{y_}-{a_}-{g_}"
        out.append({"baslik": f"{m.group(2)}/{int(m.group(3))}", "url": urljoin(taban_url, m.group(1)), "tarih": tarih})
        onceki = m.end()
    return out


def yaptirim_tablosu(arsiv):
    """kod -> [{tarih, bulten_no, tur}] (yalniz YAPTIRIM_TURLERI iceren bolumler; birlesik etiketler dahil)."""
    out = {}
    for b in arsiv.values():
        if b.get("durum") != "OK" or not b.get("tarih"):
            continue
        for tur, kodlar in (b.get("karar_kodlari") or {}).items():
            if not any(t in tur for t in YAPTIRIM_TURLERI):
                continue
            for k in kodlar:
                g_ = (b.get("kod_gerekce") or {}).get(k) or {}
                out.setdefault(k, []).append({"tarih": b["tarih"], "bulten_no": b["bulten_no"], "tur": tur,
                                              "gerekce": g_.get("gerekce"), "sure_ay": g_.get("sure_ay")})
    for k in out:
        out[k].sort(key=lambda x: x["tarih"])
    return out


def ilk_yaptirim(tablo, kod):
    x = tablo.get(kod)
    return x[0]["tarih"] if x else None


def main():
    import kurum_taramasi as kt
    bas = int(os.environ.get("SPK_BAS_YIL", "2016"))
    os.makedirs(CIKTI, exist_ok=True)
    yol = f"{CIKTI}/arsiv.json"
    arsiv = json.load(open(yol, encoding="utf-8")) if os.path.exists(yol) else {}
    bilinen = bilinen_kodlar_genis()
    ozet = {"yil": {}, "bilinen_kod": len(bilinen)}
    for yil in range(bas, dt.date.today().year + 1):
        L = yil_bultenleri(yil)
        ok = 0
        for k in L:
            eski = arsiv.get(k["bulten_no"])
            if eski and eski.get("durum") == "OK" and (not YENIDEN or eski.get("okuma_surumu", 1) >= OKUMA_SURUMU):
                ok += 1
                continue
            ozet["yeniden_okunan"] = ozet.get("yeniden_okunan", 0) + bool(eski)
            oz = kt.spk_pdf_ozet(k, bilinen=bilinen)
            arsiv[k["bulten_no"]] = {"bulten_no": k["bulten_no"], "tarih": k.get("tarih"), "url": k["url"], "durum": oz.get("durum"),
                                     "karar_kodlari": oz.get("karar_kodlari"), "gecen_kodlar": oz.get("gecen_kodlar"),
                                     "pay_satis_kodlari": oz.get("pay_satis_kodlari"), "metin_yetersiz": oz.get("metin_yetersiz"),
                                     "kod_gerekce": oz.get("kod_gerekce"), "okuma_surumu": OKUMA_SURUMU}
            ok += oz.get("durum") == "OK"
            time.sleep(BEKLEME)
        ozet["yil"][yil] = {"bulten": len(L), "okunan": ok}
        json.dump(arsiv, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=0)     # yil sonunda ara kayit
    tablo = yaptirim_tablosu(arsiv)
    json.dump({"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "turler": YAPTIRIM_TURLERI, "ozet": ozet,
               "kod_sayisi": len(tablo), "yaptirim": tablo,
               "not": "Bultende ilgili bolumde kodun gecmesi; karar sirketin kendisi hakkinda olmayabilir (cogu islem yasagi kisiler "
                      "hakkindadir, kod islemin yapildigi paydir). Hukum degildir."},
              open(f"{CIKTI}/yaptirim.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(ozet, ensure_ascii=False))
    print("Yaptirim bolumlerinde gecen kod:", len(tablo))


if __name__ == "__main__":
    main()
