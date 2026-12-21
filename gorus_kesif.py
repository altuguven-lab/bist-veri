"""
GORUS KAYNAK KESFI (21.12.2026, paket186). SALT VERI; sinyal/tavsiye uretmez. Altug 21.12: "yeni kurala gore tekrar dene,
yeni yontemler kesfet". Kapali kaynaklar icin her baslangic sayfasinda:
  1) robots.txt (RFC 9309, robots_onbellek) - izin yoksa o ana makineye HIC istek atilmaz; Sitemap satirlari okunur.
  2) sayfa (durust kimlik); 401/403 -> ERISIM_ENGELI (tekrar denenmez). Yonlendirme varsa son adres kaydedilir.
  3) sayfanin KENDI bildirdigi yollar: <link rel=alternate type=rss/atom>, WordPress api.w.org; robots.txt Sitemap satirlari;
     bunlar yoksa yalniz standart /sitemap.xml (tahmini icerik adresi denenmez).
  4) statik sayfada icerik baglantisi azsa (betikle yukleniyorsa) ve RENDER=1 ise sayfa Playwright ile bir kez calistirilir.
Her aday yol icin oge sayisi, en yeni tarih, 3 ornek baslik ve onerilen yontem (rss > wpjson > sitemap > render > sayfa).
Cikti: data/kesif/gorus_kesif.json / .md. config/gorus_kaynaklari.yml'ye yazmaz. Gozlem amaclidir, tavsiye degildir.
"""
import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

import gorus_akisi as G
import robots_onbellek as R

UA = G.UA
CIKTI = "data/kesif/gorus_kesif"
BEKLE = float(os.environ.get("BEKLE_SN", "1.5"))
AZAMI_ISTEK = 12                                  # kaynak basina
_ROB = R.RobotsOnbellek(UA)


def robots(url):
    durum, aciklama = _ROB.izin(url)
    rp = _ROB._host.get(urllib.parse.urlparse(url).netloc, (None, None, None))[2]
    return durum, aciklama, list((rp.site_maps() if rp else None) or [])


def getir(url, sayac):
    """(kod, son_adres, metin) - 401/403/404 tekrar denenmez; tek deneme."""
    if sayac[0] >= AZAMI_ISTEK:
        return "LIMIT", url, ""
    sayac[0] += 1
    time.sleep(BEKLE)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as f:
            ham, son = f.read(8 * 1024 * 1024), f.geturl()
        if ham[:2] == b"\x1f\x8b":
            import gzip
            ham = gzip.decompress(ham)
        return 200, son, ham.decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, url, ""
    except Exception as e:                                             # noqa: BLE001
        return type(e).__name__, url, ""


def bildirilen_yollar(metin, taban):
    """Sayfanin kendi <head> bildirimleri: RSS/Atom ve WordPress REST kokleri."""
    yol = []
    for m in re.finditer(r"<link\b[^>]*>", metin, re.I):
        t = m.group(0)
        href = re.search(r'href=["\']([^"\']+)', t)
        if not href:
            continue
        u = urllib.parse.urljoin(taban, html.unescape(href.group(1)))
        if re.search(r'type=["\']application/(rss|atom)\+xml', t, re.I):
            yol.append(("rss", u))
        elif re.search(r'rel=["\']https://api\.w\.org/', t, re.I):
            yol.append(("wpjson", u.rstrip("/") + "/wp/v2/posts?per_page=10"))
    return yol


def icerik_baglantisi(metin, anahtar):
    say = 0
    for m in re.finditer(r'<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', metin, re.S):
        if len(G.temiz(m.group(2))) >= 15 and re.search(anahtar, m.group(1) + " " + G.temiz(m.group(2)), re.I):
            say += 1
    return say


def tur_bul(metin):
    m = metin.lstrip()[:600]
    if "<sitemapindex" in m:
        return "sitemapindex"
    if "<urlset" in m:
        return "sitemap"
    if "<rss" in m or "<feed" in m:
        return "rss"
    if m.startswith("["):
        return "wpjson"
    return "html"


def yol_dene(tur, url, anahtar, sayac):
    kayit = {"tur": tur, "url": url}
    d, a, _ = robots(url)
    kayit["robots"] = f"{d} ({a})"
    if d != "IZINLI":
        kayit["sonuc"] = "ISTENMEDI"
        return kayit
    kod, son, metin = getir(url, sayac)
    kayit.update(http=kod, son_adres=son if son != url else None)
    if kod != 200:
        kayit["sonuc"] = "ERISIM_ENGELI" if kod in (401, 403) else f"OKUNAMADI ({kod})"
        return kayit
    gercek = tur_bul(metin)
    if gercek == "sitemapindex":
        alt = G.sitemap_alt(metin, ".", en_fazla=40)
        secilen = [u for u in alt if re.search(r"news|haber|yayin|publication|press|basin|post", u, re.I)][:2] or alt[:1]
        ogeler = []
        for u in secilen:
            if robots(u)[0] == "IZINLI":
                k2, _, m2 = getir(u, sayac)
                if k2 == 200:
                    ogeler += G.sitemap_ayristir(m2, ".", en_fazla=500, gun=120)
        kayit["alt_haritalar"] = alt[:15]
    elif gercek == "sitemap":
        ogeler = G.sitemap_ayristir(metin, ".", en_fazla=500, gun=120)
    elif gercek == "rss":
        ogeler = G.rss_ayristir(metin)
    elif gercek == "wpjson":
        ogeler = G.wpjson_ayristir(metin)
    else:
        ogeler = []
    ilgili = [o for o in ogeler if re.search(anahtar, o[0] + " " + o[1], re.I)]
    kayit.update(bicim=gercek, oge=len(ogeler), ilgili=len(ilgili),
                 en_yeni=max((o[2] for o in ogeler if o[2]), default=None),
                 ornek=[{"baslik": o[0][:120], "link": o[1], "tarih": o[2]} for o in (ilgili or ogeler)[:3]])
    kayit["sonuc"] = "OK" if ogeler else "OGE_YOK"
    return kayit


def render(url, anahtar):
    """Betikle yuklenen sayfa: Playwright ile bir kez, durust kimlikle. Yalniz baglanti sayisi ve ornek basliklar."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return {"tur": "render", "url": url, "sonuc": "PLAYWRIGHT_YOK"}
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            s = b.new_page(user_agent=UA)
            yanit = s.goto(url, wait_until="networkidle", timeout=60000)
            kod = yanit.status if yanit else None
            metin = s.content()
            b.close()
    except Exception as e:                                             # noqa: BLE001
        return {"tur": "render", "url": url, "sonuc": f"HATA {type(e).__name__}"}
    if kod in (401, 403):
        return {"tur": "render", "url": url, "http": kod, "sonuc": "ERISIM_ENGELI"}
    bag = [(G.temiz(m.group(2)), urllib.parse.urljoin(url, m.group(1)))
           for m in re.finditer(r'<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', metin, re.S)]
    ilgili = [b_ for b_ in bag if len(b_[0]) >= 15 and re.search(anahtar, b_[0] + " " + b_[1], re.I)]
    return {"tur": "render", "url": url, "http": kod, "oge": len(bag), "ilgili": len(ilgili),
            "ornek": [{"baslik": t[:120], "link": u} for t, u in ilgili[:3]], "sonuc": "OK" if ilgili else "OGE_YOK"}


ONCELIK = {"rss": 0, "wpjson": 1, "sitemap": 2, "render": 3, "sayfa": 4}


def oneri(yollar):
    iyi = [y for y in yollar if y.get("sonuc") == "OK" and y.get("ilgili", 0) > 0]
    if not iyi:
        return None
    iyi.sort(key=lambda y: (ONCELIK.get(y["tur"], 9), -(y.get("ilgili") or 0)))
    return {"tur": iyi[0]["tur"], "url": iyi[0]["url"], "ilgili": iyi[0]["ilgili"], "en_yeni": iyi[0].get("en_yeni")}


def kaynak_kesfet(k, render_ac=False):
    sayac, yollar, gorulen = [0], [], set()
    anahtar = k.get("anahtar", ".")
    for bas in k["baslangic"]:
        d, a, haritalar = robots(bas)
        y = {"tur": "sayfa", "url": bas, "robots": f"{d} ({a})"}
        if d != "IZINLI":
            y["sonuc"] = "ISTENMEDI"
            yollar.append(y)
            continue
        kod, son, metin = getir(bas, sayac)
        y.update(http=kod, son_adres=son if son != bas else None)
        if kod != 200:
            y["sonuc"] = "ERISIM_ENGELI" if kod in (401, 403) else f"OKUNAMADI ({kod})"
            yollar.append(y)
            continue
        n = icerik_baglantisi(metin, anahtar)
        y.update(ilgili=n, sonuc="OK" if n else "OGE_YOK")
        yollar.append(y)
        adaylar = bildirilen_yollar(metin, son) + [("sitemap", h) for h in haritalar]
        if not any(t == "sitemap" for t, _ in adaylar):
            p = urllib.parse.urlparse(son)
            adaylar.append(("sitemap", f"{p.scheme}://{p.netloc}/sitemap.xml"))
        for tur, u in adaylar:
            if u in gorulen:
                continue
            gorulen.add(u)
            yollar.append(yol_dene(tur, u, anahtar, sayac))
        if n < 3 and render_ac:
            yollar.append(render(son, anahtar))
    return {"ad": k["ad"], "istek": sayac[0], "yollar": yollar, "oneri": oneri(yollar)}


def md(out):
    L = ["# Görüş kaynak keşfi (RFC 9309 robots kuralıyla yeniden deneme + yeni okuma yolları)", "",
         f"Üretim {out['uretim_utc']} UTC. Kimlik dürüst; robots izin vermeyen ya da 401/403 dönen yol bırakıldı. "
         "Yalnız başlık/bağlantı sayıldı, metin kopyalanmadı. Gözlem amaçlıdır, tavsiye değildir.", ""]
    for k in out["kaynaklar"]:
        o = k["oneri"]
        L += [f"## {k['ad']} — " + (f"✅ önerilen yol: **{o['tur']}** {o['url']} (ilgili {o['ilgili']}, en yeni {o.get('en_yeni') or '-'})"
                                     if o else "⛔ çalışan yol bulunamadı"), "",
              "| Yol | Adres | robots | HTTP | Biçim | Öğe | İlgili | En yeni | Sonuç |", "|---|---|---|---|---|---|---|---|---|"]
        for y in k["yollar"]:
            L.append(f"| {y['tur']} | {y['url']}{' → ' + y['son_adres'] if y.get('son_adres') else ''} | {y.get('robots', '-')} | "
                     f"{y.get('http', '-')} | {y.get('bicim', '-')} | {y.get('oge', '-')} | {y.get('ilgili', '-')} | {y.get('en_yeni') or '-'} | {y['sonuc']} |")
        for y in k["yollar"]:
            for e in y.get("ornek") or []:
                L.append(f"- örnek ({y['tur']}): {e.get('tarih') or '-'} {e['baslik']} — {e['link']}")
        L.append("")
    return "\n".join(L) + "\n"


def main():
    import yaml
    cfg = yaml.safe_load(open("config/gorus_kesif.yml", encoding="utf-8"))
    render_ac = os.environ.get("RENDER") == "1"
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "render": render_ac, "kaynaklar": []}
    for k in cfg["kaynaklar"]:
        try:
            out["kaynaklar"].append(kaynak_kesfet(k, render_ac))
        except Exception as e:                                         # noqa: BLE001
            out["kaynaklar"].append({"ad": k["ad"], "istek": None, "yollar": [], "oneri": None, "hata": str(e)[:120]})
        print(f"{k['ad']}: {out['kaynaklar'][-1]['oneri']}")
    os.makedirs("data/kesif", exist_ok=True)
    json.dump(out, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}.md", "w", encoding="utf-8").write(md(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
