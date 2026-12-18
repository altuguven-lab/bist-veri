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


def sayfa_alanlari(ham):
    """Not sayfasindan kisa alanlar. Govde metni saklanmaz."""
    tarih = _meta(ham, "article:published_time", "og:article:published_time", "date", "dcterms.date")
    if not tarih:
        m = re.search(r'<time[^>]+datetime=["\']([^"\']+)', ham, re.I)
        tarih = m.group(1) if m else None
    ozet = _meta(ham, "description", "og:description", "twitter:description")
    govde = re.sub(r"(?is)<(script|style|noscript|nav|header|footer)[^>]*>.*?</\1>", " ", ham)
    paragraflar = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", p))).strip()
                   for p in re.findall(r"(?is)<p[^>]*>(.*?)</p>", govde)]
    cumleler = []
    for p in paragraflar:
        for c in re.split(r"(?<=[.!?])\s+", p):
            if 25 <= len(c) and RAKAM_CUMLE.search(c) and c not in cumleler:
                cumleler.append(c[:220])
            if len(cumleler) >= 4:
                break
        if len(cumleler) >= 4:
            break
    return {"sayfa_tarihi": tarih, "kurum_ozeti": (ozet or "")[:300] or None, "rakamli_cumleler": cumleler,
            "paragraf_sayisi": len(paragraflar)}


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
        if k["link"] in bilinen and bilinen[k["link"]].get("durum") in ("OK", "ROBOTS_YASAK"):
            continue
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
    liste.sort(key=lambda r: (r.get("tip") != "turkiye_notu", -(int((r.get("akis_tarihi") or "0").replace("-", "") or 0))))
    out = {"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "yeni_okuma": len(yeni), "notlar": liste,
           "kaynak": "kurumlarin kendi not sayfalari (birincil, GitHub Actions okumasi; robots.txt'e uyulur)",
           "not": "Yalniz sayfa tarihi, kurumun kendi kisa ozeti ve rakamli kisa cumleler; not metni kopyalanmaz. Salt veri, tavsiye degildir."}
    json.dump(out, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Kurum notları (birincil sayfa özeti; salt veri, tavsiye değildir)", "",
         f"Üretim {out['uretim_utc']} UTC. Kaynak: kurumların kendi sayfaları, GitHub Actions okuması (robots.txt'e uyulur). "
         "Yalnız sayfanın tarihi, kurumun kendi kısa özeti ve rakamlı kısa cümleler; not metni kopyalanmaz.", ""]
    for r in liste:
        L.append(f"## {r.get('akis_tarihi') or '?'} · {r.get('kurum')} · [{r['baslik'][:150]}]({r['link']})")
        if r.get("durum") != "OK":
            L.append(f"- okunamadı: {r.get('durum')} {r.get('hata', '')}".rstrip())
        else:
            L.append(f"- sayfa tarihi: {r.get('sayfa_tarihi') or 'sayfada yok'} · okuma {r['okuma_utc']} UTC")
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
