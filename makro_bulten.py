"""
MAKRO BULTEN OKUMASI: TUIK haber bultenleri + ISO Turkiye Imalat PMI (01.12.2026, teyitsiz azaltma).
SALT VERI, TAVSIYE DEGILDIR.

Neden: 01.12 oglen brifinginde 3. ceyrek GSYH (%3,0) ve ISO PMI (46,8) yalniz haber sitelerinden (◐) verilebildi;
brifing ortami TUIK bultenini aramada bulamadi, iso.org.tr sayfasi "client_error" dondu. GitHub Actions bu sitelere
ulasabiliyor (tuik_takvim.py yoklamasi: veriportali.tuik.gov.tr 200). Bu betik aciklanan bultenin basligini,
tarihini ve "%" iceren ilk cumlelerini depoya yazar; brifing rakami ✅ depodan verir.

Calisma bicimi (tuik_takvim.py gibi iki asamali; sayfa yapisi ilk calismada kesfedilir):
  1) Aday sayfalar acilir; ONEMLI konulu bulten / PMI haberi baglantilari toplanir (en fazla AZAMI_BULTEN).
  2) Her bulten sayfasi (ya da PMI PDF'i) acilir: baslik, sayfadaki tarih, "%"/"yuzde" iceren ilk cumleler ve
     PMI icin manset deger (ör. "46,8") cikarilir.
  Hic bulten bulunamazsa durum "KESIF" kalir; bulunan baglantilar data/makro_bulten_ham/kesif.json'a yazilir.
robots.txt her alan adi icin okunur ve uyulur. Istekler arasinda 1 sn beklenir. Erisim korumasi asilmaz.
Metnin tamami saklanmaz: bulten basina en fazla AZAMI_CUMLE cumle (resmi istatistik bultenleri, kisi verisi yok).
"""
import datetime as dt
import html
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse

import tuik_takvim as tt   # izinli(), getir(), duz_metin(), tarih_coz(), UA: ayni robots ve istek kurallari

TR = dt.timezone(dt.timedelta(hours=3))
CIKTI = "data/makro_bulten.json"
CIKTI_MD = "data/makro_bulten.md"
HAM = "data/makro_bulten_ham"
AZAMI_BULTEN = 8
AZAMI_CUMLE = 4
SAKLA_GUN = 14

TUIK_ADAY = ["https://veriportali.tuik.gov.tr/", "https://data.tuik.gov.tr/", "https://www.tuik.gov.tr/"]
ISO_ADAY = ["https://www.iso.org.tr/haberler", "https://www.iso.org.tr/haberler/diger-haberler", "https://www.iso.org.tr/"]
TUIK_KONU = re.compile(r"Gayrisafi|GSYH|Tüketici Fiyat|Üretici Fiyat|Dış Ticaret|İşgücü|Sanayi Üretim|Perakende|"
                       r"Tüketici Güven|Ekonomik Güven|Konut Satış|Hizmet Üretici|Ödemeler", re.I)
ISO_KONU = re.compile(r"PMI|Satın Alma Yöneticileri", re.I)
BULTEN_YOL = re.compile(r"bulten|bülten|Bulten|haber", re.I)
PMI_DEGER = re.compile(r"PMI[^0-9]{0,120}?(\d{2}[.,]\d)\b", re.I | re.S)


def sayfa_al(url):
    """(durum, son_url, tur, metin_ya_da_bayt) ya da hata sozlugu."""
    if not tt.izinli(url):
        return {"url": url, "durum": "ROBOTS_YASAK_YA_DA_OKUNAMADI"}
    try:
        durum, son_url, tur, govde = tt.getir(url)
        time.sleep(1)
        return {"url": url, "durum": durum, "son_url": son_url, "tur": (tur or "").split(";")[0], "govde": govde}
    except urllib.error.HTTPError as e:
        return {"url": url, "durum": e.code, "hata": str(e)[:120]}
    except Exception as e:
        return {"url": url, "durum": "HATA", "hata": str(e)[:160]}


def baglantilar(ham_html, taban, konu, alan):
    out = []
    for m in re.finditer(r'href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', ham_html, re.I | re.S):
        hedef = urllib.parse.urljoin(taban, html.unescape(m.group(1)))
        yazi = re.sub(r"<[^>]+>|\s+", " ", m.group(2)).strip()
        if alan in urllib.parse.urlparse(hedef).netloc and konu.search(yazi + " " + hedef):
            out.append({"url": hedef, "yazi": yazi[:160]})
    tekil = {}
    for b in out:
        tekil.setdefault(b["url"], b)
    return list(tekil.values())


def pdf_metin(ham):
    try:
        from pypdf import PdfReader
        return " ".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(ham)).pages[:3])
    except Exception as e:
        print(f"pypdf: {e}", file=sys.stderr)
        return ""


def cumleler(metin):
    parca, out = re.split(r"(?<=[.!?])\s+(?=[A-ZÇĞİÖŞÜ0-9])", " ".join(metin.split())), []
    for c in parca:   # "III. çeyrek", "No. 5" gibi kisaltmalardan sonra bolunmus parcalar birlestirilir
        if out and re.search(r"\b(?:[IVX]{1,4}|No|vb|Tel|Md)\.$", out[-1]):
            out[-1] += " " + c
        else:
            out.append(c)
    return [c[:300] for c in out if re.search(r"%|yüzde|puan|PMI", c, re.I) and 25 <= len(c) <= 600][:AZAMI_CUMLE]


def bulten_oku(baglanti, kurum, bugun):
    s = sayfa_al(baglanti["url"])
    k = {"kurum": kurum, "baslik": baglanti["yazi"], "url": baglanti["url"], "durum": s.get("durum")}
    if s.get("durum") != 200:
        k["hata"] = s.get("hata") or str(s.get("durum"))
        return k
    govde = s["govde"]
    if "pdf" in s["tur"] or govde[:5] == b"%PDF-":
        metin = pdf_metin(govde)
    else:
        ham = govde.decode("utf-8", "replace")
        metin = tt.duz_metin(ham)
        # PMI haberinde asil rapor PDF'te olabilir: sayfadaki PMI PDF baglantisi da okunur
        if kurum == "ISO" and not PMI_DEGER.search(metin):
            for p in baglantilar(ham, s["son_url"], re.compile(r"PMI.*\.pdf|\.pdf", re.I), "iso.org.tr")[:2]:
                if re.search(r"PMI", p["url"] + p["yazi"], re.I):
                    ps = sayfa_al(p["url"])
                    if ps.get("durum") == 200:
                        metin += " " + pdf_metin(ps["govde"])
                        k["pdf"] = p["url"]
                        break
    t = tt.tarih_coz(metin[:3000], bugun) or tt.tarih_coz(baglanti["yazi"], bugun)
    k.update({"durum": "OK" if metin.strip() else "METIN_YOK", "sayfa_tarihi": t.isoformat() if t else None,
              "cumleler": cumleler(metin)})
    if kurum == "ISO":
        m = PMI_DEGER.search(metin)
        if m:
            k["pmi"] = float(m.group(1).replace(",", "."))
    return k


def main():
    simdi = dt.datetime.now(dt.timezone.utc)
    bugun = simdi.astimezone(TR).date()
    os.makedirs(HAM, exist_ok=True)
    kesif, adaylar = [], []
    for kurum, liste, konu, alan in (("TUIK", TUIK_ADAY, TUIK_KONU, "tuik.gov.tr"), ("ISO", ISO_ADAY, ISO_KONU, "iso.org.tr")):
        for url in liste:
            s = sayfa_al(url)
            k = {k2: v for k2, v in s.items() if k2 != "govde"}
            if s.get("durum") == 200 and "html" in s.get("tur", "html"):
                ham = s["govde"].decode("utf-8", "replace")
                bl = [b for b in baglantilar(ham, s["son_url"], konu, alan)
                      if kurum == "ISO" or BULTEN_YOL.search(b["url"])]
                k["baglantilar"] = bl[:30]
                adaylar += [(kurum, b) for b in bl]
            kesif.append(k)
    gorulen, bultenler = set(), []
    for kurum, b in adaylar:
        if b["url"] in gorulen or len(bultenler) >= AZAMI_BULTEN:
            continue
        gorulen.add(b["url"])
        bultenler.append(bulten_oku(b, kurum, bugun))

    try:
        eski = json.load(open(CIKTI, encoding="utf-8")).get("bultenler") or []
    except Exception:
        eski = []
    sinir = (bugun - dt.timedelta(days=SAKLA_GUN)).isoformat()
    birlesik = {b["url"]: b for b in eski if (b.get("sayfa_tarihi") or b.get("ilk_gorulme") or "9") >= sinir}
    for b in bultenler:
        if b.get("durum") == "OK" or b["url"] not in birlesik:
            b.setdefault("ilk_gorulme", (birlesik.get(b["url"]) or {}).get("ilk_gorulme") or bugun.isoformat())
            birlesik[b["url"]] = b
    son = sorted(birlesik.values(), key=lambda b: (b.get("sayfa_tarihi") or "", b.get("kurum")), reverse=True)
    bugunku = [b for b in son if b.get("sayfa_tarihi") == bugun.isoformat() and b.get("durum") == "OK"]
    json.dump({"tarih": simdi.isoformat(), "kesif": kesif}, open(os.path.join(HAM, "kesif.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    out = {"uretim_utc": simdi.isoformat(), "uretim_tr": simdi.astimezone(TR).strftime("%Y-%m-%d %H:%M"),
           "durum": "OK" if any(b.get("durum") == "OK" for b in son) else "KESIF",
           "bugun_yayimlanan": len(bugunku), "bultenler": son,
           "not": ("TUIK haber bultenleri ve ISO PMI sayfalarindan baslik, tarih ve '%' iceren ilk cumleler (birincil). "
                   "durum KESIF ise bulten bulunamadi; data/makro_bulten_ham/kesif.json'a bakilir. Salt veri, tavsiye degildir.")}
    json.dump(out, open(CIKTI + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(CIKTI + ".tmp", CIKTI)
    L = ["# Makro bültenler (TÜİK, İSO PMI)", "", f"Üretim: {out['uretim_tr']} TR · durum {out['durum']} · bugün {len(bugunku)} bülten",
         "", "Salt veri, tavsiye değildir.", ""]
    for b in son[:20]:
        ek = f" · PMI {b['pmi']:.1f}".replace(".", ",") if b.get("pmi") else ""
        L.append(f"- {b.get('sayfa_tarihi') or '?'} {b['kurum']} [{b['baslik'][:90]}]({b['url']}) · {b.get('durum')}{ek}")
        L += [f"  - {c}" for c in b.get("cumleler") or []]
    open(CIKTI_MD, "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"Makro bulten: {out['durum']} · {len(son)} bulten · bugun {len(bugunku)}")
    for k in kesif:
        print(" ", k.get("durum"), k["url"], "->", k.get("son_url", ""), len(k.get("baglantilar") or []), "baglanti")
    return 0


if __name__ == "__main__":
    sys.exit(main())
