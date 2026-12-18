#!/usr/bin/env python3
"""
KURUM NOTU OZETI (18.12.2026, paket179) - SALT VERI, TAVSIYE DEGILDIR.

Neden: Brifing ortami kurumlarin kendi not sayfalarini (ING THINK vb.) acamiyor: 18.12 ogle brifinginde ECB ve BoJ notlari
"PROVENANCE_REQUIRED" ile acilamadi, ECB karari 2 gun "teyitsiz" kaldi. Arastirma akisi bu notlarin yalniz BASLIGINI tutuyor.
Bu betik GitHub Actions'ta, data/arastirma_akisi.json'daki BIRINCIL kurum notlarindan makro ile ilgili olanlarin sayfasini
robots.txt'e uyarak acar ve yalniz kisa yapilandirilmis alanlari saklar:
  - sayfanin kendi yayim tarihi (meta article:published_time / <time>)
  - kurumun kendi kisa ozeti (meta description / og:description; en fazla 300 karakter)
  - rakam iceren en fazla 4 kisa cumle (karar/beklenti: bp, %, hike/cut/hold ...; her biri en fazla 220 karakter)
Notun metni kopyalanmaz. Okunan baglanti data/arastirma/not_ozet/YYYY-MM.jsonl'e yazilir ve bir daha istenmez.
Cikti: data/kurum_notlari.json / .md (son 7 gun).

18.12 (paket180): ilk calismada 12 notun hicbirinde sayfa tarihi bulunamadi (ING tarihi meta article:published_time'da vermiyor)
ve bazi cumlelere paylasim dugmesi yazisi ("Share X LinkedIn E-mail Copy link ... Download") karisti. Duzeltmeler:
  - tarih sirasiyla: meta etiketleri, JSON-LD (datePublished/dateCreated), itemprop="datePublished", <time datetime>,
    son care sayfa basligi bolgesindeki yazili tarih ("16 December 2026"); hangisinden alindigi sayfa_tarihi_kaynagi'na yazilir
  - tarih yine bulunamazsa yalniz meta/JSON-LD/<time> etiketleri ve tarihe benzeyen ifadelerin kisa baglami
    data/arastirma/not_ozet/teshis/ altina yazilir (makale metni degil); ayristirici buna gore duzeltilir
  - paylasim/indir yazilari ve gomulu ara basliklar cumlelerden ayiklanir; uzun cumle kelime sinirinda "…" ile kesilir
  - AYRISTIRICI_SURUM: arsivdeki eski surumle okunmus ve tarihi olmayan notlar bir kez yeniden okunur
Erisim korumasi asilmaz: robots.txt yasak/okunamadi ise istek atilmaz (robots_onbellek.RobotsOnbellek).
"""
import datetime as dt
import glob
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

from robots_onbellek import RobotsOnbellek

UA = "Mozilla/5.0 (compatible; bist-veri-arastirma/1.0; +https://github.com/altuguven-lab/bist-veri)"
GIRDI = "data/arastirma_akisi.json"
ARSIV = "data/arastirma/not_ozet"
CIKTI = "data/kurum_notlari"
AZAMI = 12                                   # bir calismada en fazla yeni sayfa
AYRISTIRICI_SURUM = 2                        # paket180: tarih ve cumle ayiklama duzeltmesi
TESHIS = "data/arastirma/not_ozet/teshis"
AYLAR_EN = {a: i + 1 for i, a in enumerate(["january", "february", "march", "april", "may", "june", "july", "august",
                                             "september", "october", "november", "december"])}
YAZILI_TARIH = re.compile(r"\b(\d{1,2}) (January|February|March|April|May|June|July|August|September|October|November|December) "
                          r"(\d{4})\b", re.I)
PAYLASIM = re.compile(r"(?:\b(?:Share|X|LinkedIn|E-mail|Email|Facebook|Copy link|Download|Print)\b[\s|·]*){3,}", re.I)
GUN = 7
# Makro ile ilgili notlar: Turkiye, merkez bankalari, faiz/kur gunlukleri
ILGILI = re.compile(r"Turk|CBRT|TCMB|\bECB\b|\bFed\b|FOMC|\bBoJ\b|\bBoE\b|central bank|Monitoring|FX Daily|Rates Spark|"
                    r"rate (?:hike|cut|decision)|inflation|emerging", re.I)
RAKAM_CUMLE = re.compile(r"\d+(?:[.,]\d+)?\s*(?:bp|basis points?|%|per ?cent)|\b(?:hike|hiked|cut|cuts|hold|held|raise|raised|"
                         r"lower|lowered)\b", re.I)


def _meta(ham, *adlar):
    for ad in adlar:
        m = re.search(r'<meta[^>]+(?:property|name)=["\']' + re.escape(ad) + r'["\'][^>]+content=["\']([^"\']+)', ham, re.I) or \
            re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\']' + re.escape(ad) + r'["\']', ham, re.I)
        if m:
            return html.unescape(m.group(1)).strip()
    return None


def _iso(t):
    """'2026-12-16T09:00:00+00:00' / '2026-12-16' -> '2026-12-16'; yazili tarih -> ISO; olmazsa None."""
    if not t:
        return None
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", t)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    m = YAZILI_TARIH.search(t)
    if m:
        return f"{int(m.group(3)):04d}-{AYLAR_EN[m.group(2).lower()]:02d}-{int(m.group(1)):02d}"
    return None


def sayfa_tarihi(ham):
    """(tarih ISO, kaynak) - paket180: birden cok yerde aranir."""
    t = _meta(ham, "article:published_time", "og:article:published_time", "date", "dcterms.date", "publish-date",
              "pubdate", "DC.date.issued", "sailthru.date", "parsely-pub-date")
    if _iso(t):
        return _iso(t), "meta"
    for blok in re.findall(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>', ham):
        m = re.search(r'"(?:datePublished|dateCreated)"\s*:\s*"([^"]+)"', blok)
        if m and _iso(m.group(1)):
            return _iso(m.group(1)), "json-ld"
    m = re.search(r'itemprop=["\']datePublished["\'][^>]*(?:content|datetime)=["\']([^"\']+)', ham, re.I) or \
        re.search(r'(?:content|datetime)=["\']([^"\']+)["\'][^>]*itemprop=["\']datePublished', ham, re.I)
    if m and _iso(m.group(1)):
        return _iso(m.group(1)), "itemprop"
    m = re.search(r'<time[^>]+datetime=["\']([^"\']+)', ham, re.I)
    if m and _iso(m.group(1)):
        return _iso(m.group(1)), "time"
    # son care: govdenin basindaki yazili tarih (baslik bolgesi; gezinme/menu atlanir)
    govde = re.sub(r"(?is)<(script|style|noscript|nav|header|footer)[^>]*>.*?</\1>", " ", ham)
    duz = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", govde)))
    m = YAZILI_TARIH.search(duz[:4000])
    if m:
        return _iso(m.group(0)), "sayfa_metni"
    return None, None


def tarih_teshisi(ham):
    """Tarih bulunamadiginda: yalniz meta/JSON-LD/<time> etiketleri ve tarihe benzeyen ifadelerin kisa baglami (metin degil)."""
    etiket = re.findall(r"(?i)<meta[^>]+>", ham)[:60]
    ld = [b[:1500] for b in re.findall(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>', ham)][:3]
    zaman = re.findall(r"(?i)<time[^>]*>", ham)[:10]
    adaylar = []
    for m in re.finditer(r"\d{4}-\d{2}-\d{2}|" + YAZILI_TARIH.pattern, ham, re.I):
        adaylar.append(ham[max(0, m.start() - 80):m.end() + 20].replace("\n", " "))
        if len(adaylar) >= 10:
            break
    return {"meta": etiket, "json_ld": ld, "time": zaman, "tarih_benzeri": adaylar}


def _temiz_cumle(c):
    c = PAYLASIM.sub(" ", c)
    c = re.sub(r"\s+", " ", c).strip(" -–|·")
    c = re.sub(r" ([,.;:!?)])", r"\1", c)                              # etiket kaldirmadan kalan bosluk
    if len(c) > 220:
        c = c[:219].rsplit(" ", 1)[0] + "…"
    return c


def sayfa_alanlari(ham):
    """Not sayfasindan kisa alanlar. Govde metni saklanmaz."""
    tarih, kaynak = sayfa_tarihi(ham)
    ozet = _meta(ham, "description", "og:description", "twitter:description")
    govde = re.sub(r"(?is)<(script|style|noscript|nav|header|footer)[^>]*>.*?</\1>", " ", ham)
    paragraflar = []
    for p in re.findall(r"(?is)<p[^>]*>(.*?)</p>", govde):
        # paket180: paragraf icindeki blok/ara baslik etiketleri ayri satir sayilir (cumleye yapismasin)
        p = re.sub(r"\s+", " ", p)                                     # HTML kaynagindaki satir sonlari bolme sayilmaz
        p = re.sub(r"(?i)<br\s*/?>|</?(?:h\d|div|li|ul|ol|figcaption|blockquote)\b[^>]*>", "\x00", p)
        for satir in html.unescape(re.sub(r"<[^>]+>", " ", p)).split("\x00"):
            satir = re.sub(r"\s+", " ", satir).strip()
            if satir:
                paragraflar.append(satir)
    cumleler = []
    for p in paragraflar:
        for c in re.split(r"(?<=[.!?])\s+", p):
            c = _temiz_cumle(c)
            if 25 <= len(c) and RAKAM_CUMLE.search(c) and not PAYLASIM.search(c) and c not in cumleler:
                cumleler.append(c)
            if len(cumleler) >= 4:
                break
        if len(cumleler) >= 4:
            break
    return {"sayfa_tarihi": tarih, "sayfa_tarihi_kaynagi": kaynak, "kurum_ozeti": (ozet or "")[:300] or None,
            "rakamli_cumleler": cumleler, "paragraf_sayisi": len(paragraflar), "ayristirici_surum": AYRISTIRICI_SURUM}


def arsiv_oku():
    out = {}
    for y in sorted(glob.glob(f"{ARSIV}/*.jsonl")):
        for l in open(y, encoding="utf-8"):
            if l.strip():
                r = json.loads(l)
                out[r["link"]] = r
    return out


def getir(url):
    r = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html", "Accept-Language": "en,tr;q=0.8"})
    with urllib.request.urlopen(r, timeout=40) as f:
        return f.status, f.read().decode("utf-8", "replace")


def adaylar(kayitlar, simdi):
    sinir = (simdi - dt.timedelta(days=GUN)).date().isoformat()
    out, gor = [], set()
    for k in kayitlar:
        if k.get("teyit") != "birincil" or not k.get("link") or k["link"] in gor:
            continue
        if k.get("tip") not in ("turkiye_notu", "kurum_yayini"):
            continue
        if (k.get("tarih") or (k.get("ilk_gorulme") or "")[:10]) < sinir:
            continue
        if k.get("tip") != "turkiye_notu" and not ILGILI.search(k.get("baslik") or ""):
            continue
        gor.add(k["link"])
        out.append(k)
    out.sort(key=lambda k: k.get("tarih") or "", reverse=True)          # en yeni once
    out.sort(key=lambda k: k.get("tip") != "turkiye_notu")              # Turkiye notlari en basta (kararli siralama)
    return out


def main(robots=None, getirici=None):
    simdi = dt.datetime.now(dt.timezone.utc)
    robots = robots or RobotsOnbellek(UA)
    getirici = getirici or getir
    try:
        kayitlar = (json.load(open(GIRDI, encoding="utf-8")) or {}).get("kayitlar_7gun") or []
    except Exception as e:                                             # noqa: BLE001
        print(f"HATA: {GIRDI} okunamadi: {e}", file=sys.stderr)
        return 1
    os.makedirs(ARSIV, exist_ok=True)
    bilinen = arsiv_oku()
    yeni = []
    secilen = adaylar(kayitlar, simdi)
    for k in secilen:
        onceki = bilinen.get(k["link"]) or {}
        if onceki.get("durum") == "ROBOTS_YASAK":
            continue
        if onceki.get("durum") == "OK" and (onceki.get("sayfa_tarihi")
                                            or (onceki.get("ayristirici_surum") or 1) >= AYRISTIRICI_SURUM):
            continue                                                   # paket180: tarihsiz eski surum kayitlari bir kez yeniden okunur
        if len(yeni) >= AZAMI:
            break
        r = {"link": k["link"], "kurum": k.get("kurum"), "baslik": (k.get("baslik") or "")[:200], "tip": k.get("tip"),
             "akis_tarihi": k.get("tarih"), "okuma_utc": simdi.strftime("%Y-%m-%dT%H:%M")}
        durum, aciklama = robots.izin(k["link"])
        if durum != "IZINLI":
            r.update({"durum": "ROBOTS_YASAK" if durum == "YASAK" else "ROBOTS_OKUNAMADI", "hata": aciklama})
        else:
            try:
                kod, ham = getirici(k["link"])
                r.update({"durum": "OK", "http": kod, **sayfa_alanlari(ham)})
                if not r.get("sayfa_tarihi"):                          # paket180: ayristiriciyi duzeltmek icin etiket teshisi
                    os.makedirs(TESHIS, exist_ok=True)
                    ad = re.sub(r"[^a-z0-9]+", "-", k["link"].lower()).strip("-")[-80:]
                    json.dump(tarih_teshisi(ham), open(f"{TESHIS}/{ad}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            except urllib.error.HTTPError as e:
                r.update({"durum": f"HTTP {e.code}"})
            except Exception as e:                                     # noqa: BLE001
                r.update({"durum": "HATA", "hata": f"{type(e).__name__}: {str(e)[:120]}"})
            time.sleep(1)
        yeni.append(r)
        bilinen[k["link"]] = r
    if yeni:
        with open(f"{ARSIV}/{simdi:%Y-%m}.jsonl", "a", encoding="utf-8") as f:
            for r in yeni:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    liste = [bilinen[k["link"]] for k in secilen if k["link"] in bilinen]
    liste.sort(key=lambda r: (r.get("tip") != "turkiye_notu",
                              -int((r.get("akis_tarihi") or r.get("sayfa_tarihi") or "0").replace("-", "") or 0)))
    out = {"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "yeni_okuma": len(yeni), "notlar": liste,
           "kaynak": "kurumlarin kendi not sayfalari (birincil, GitHub Actions okumasi; robots.txt'e uyulur)",
           "not": "Yalniz sayfa tarihi, kurumun kendi kisa ozeti ve rakamli kisa cumleler; not metni kopyalanmaz. Salt veri, tavsiye degildir."}
    json.dump(out, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Kurum notları (birincil sayfa özeti; salt veri, tavsiye değildir)", "",
         f"Üretim {out['uretim_utc']} UTC. Kaynak: kurumların kendi sayfaları, GitHub Actions okuması (robots.txt'e uyulur). "
         "Yalnız sayfanın tarihi, kurumun kendi kısa özeti ve rakamlı kısa cümleler; not metni kopyalanmaz.", ""]
    for r in liste:
        L.append(f"## {r.get('akis_tarihi') or r.get('sayfa_tarihi') or '?'} · {r.get('kurum')} · [{r['baslik'][:150]}]({r['link']})")
        if r.get("durum") != "OK":
            L.append(f"- okunamadı: {r.get('durum')} {r.get('hata', '')}".rstrip())
        else:
            L.append(f"- sayfa tarihi: {r.get('sayfa_tarihi') or 'sayfada bulunamadı'}"
                     + (f" ({r['sayfa_tarihi_kaynagi']})" if r.get("sayfa_tarihi_kaynagi") else "")
                     + f" · okuma {r['okuma_utc']} UTC")
            if r.get("kurum_ozeti"):
                L.append(f"- kurumun özeti: {r['kurum_ozeti']}")
            L += [f"- rakam: {c}" for c in r.get("rakamli_cumleler") or []]
        L.append("")
    if not liste:
        L += ["(son 7 günde makro ile ilgili birincil kurum notu yok)", ""]
    L.append("Gözlem amaçlıdır, tavsiye değildir.")
    open(f"{CIKTI}.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"Kurum notlari: {len(liste)} not, {len(yeni)} yeni okuma; " +
          ", ".join(f"{r.get('durum')}" for r in yeni[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
