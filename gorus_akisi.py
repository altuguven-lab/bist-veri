"""
GORUS AKISI - KATMAN B (16.12.2026, paket138). SALT VERI; sinyal/hukum/tavsiye uretmez.
Altug 15.12: "farkli gorus ve bilgi yelpazesini genisletelim; teyit edilemeyenleri cozerek." Bu betik:
  1) her kaynak icin CALISMA ANINDA robots.txt okur (urllib.robotparser). YASAK ya da OKUNAMADI -> sayfa istenmez (⛔).
     Sonuc data/kaynak_robots.json'a yazilir: "teyit edilemeyen" robots durumlari boylece her calismada birincil olarak cozulur.
  2) izinli kaynaklarda yalniz BASLIK + BAGLANTI + ilk gorulme zamani toplar (metin kopyalanmaz).
  3) bagimsiz ekonomist yorumlarini Google News RSS ile (◐ ikincil) toplar; X/Twitter okunmaz.
  21.12 (paket186): tur = rss | sayfa | sitemap (site haritasi, lastmod) | wpjson (WordPress REST). robots kurali RFC 9309.
  4) basliklara konu etiketi koyar (faiz, enflasyon...). Yon siniflamasi YAPILMAZ.
Arsiv: data/arsiv/gorus/YYYY.jsonl (yalniz ekleme; ayni baglanti bir kez). Cikti: data/gorus_akisi.json / .md
"""
import datetime as dt
import glob
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser

UA = "Mozilla/5.0 (bist-veri arastirma botu; gunde birkac kez)"
UA_KISA = "bist-veri"
CIKTI = "data/gorus_akisi"
ROBOTS = "data/kaynak_robots.json"
ARSIV = "data/arsiv/gorus"


def temiz(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def robots_izin(url, okuyucu=None):
    """(durum, aciklama). durum: IZINLI | YASAK | OKUNAMADI. robots.txt 4xx ise (401/403 dahil) RFC 9309 geregi izinli
    (paket185); ag hatasi/zaman asimi -> OKUNAMADI (temkinli: sayfa istenmez)."""
    p = urllib.parse.urlparse(url)
    rurl = f"{p.scheme}://{p.netloc}/robots.txt"
    rp = urllib.robotparser.RobotFileParser()
    try:
        if okuyucu:
            metin, kod = okuyucu(rurl)
        else:
            try:
                with urllib.request.urlopen(urllib.request.Request(rurl, headers={"User-Agent": UA}), timeout=20) as f:
                    metin, kod = f.read().decode("utf-8", errors="replace"), f.status
            except urllib.error.HTTPError as e:
                metin, kod = "", e.code
        if 400 <= kod < 500:                    # 21.12 (paket185): RFC 9309 2.3.1.3 - 401/403 dahil kural yok
            return "IZINLI", f"robots.txt erisilemez HTTP {kod} (RFC 9309 2.3.1.3: kural yok)"
        if kod >= 500:
            return "OKUNAMADI", f"robots.txt HTTP {kod}"
        rp.parse(metin.splitlines())
    except Exception as e:                                             # noqa: BLE001
        return "OKUNAMADI", f"{type(e).__name__}: {str(e)[:80]}"
    izin = rp.can_fetch(UA_KISA, url) and rp.can_fetch(UA, url)
    return ("IZINLI", "robots.txt izin veriyor") if izin else ("YASAK", "robots.txt bu yolu yasakliyor")


def getir(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as f:
        ham = f.read(8 * 1024 * 1024)
    if ham[:2] == b"\x1f\x8b":                        # 21.12 (paket186): .xml.gz site haritalari
        import gzip
        ham = gzip.decompress(ham)
    return ham.decode("utf-8", errors="replace")


# ---- 21.12 (paket186): yeni okuma yontemleri ----
def sitemap_ayristir(metin, desen=".", en_fazla=25, gun=60, bugun=None):
    """Site haritasi (<urlset>): desene uyan adresler, lastmod'a gore yeniden eskiye; baslik = adresin son parcasi.
    Betikle yuklenen sayfalarin (IMF, ISO gibi) yayin listesi boylece sayfa calistirilmadan gorulur."""
    bugun = bugun or dt.date.today()
    out = []
    for blok in re.findall(r"<url>(.*?)</url>", metin, re.S):
        loc = re.search(r"<loc>\s*(.*?)\s*</loc>", blok, re.S)
        lm = re.search(r"<lastmod>\s*(.*?)\s*</lastmod>", blok, re.S)
        if not loc or not re.search(desen, loc.group(1)):
            continue
        t = tarih_coz(lm.group(1)) if lm else None
        if not t or (bugun - dt.date.fromisoformat(t)).days > gun:   # 21.12 (paket188): tarihsiz oge alinmaz (EBRD 2009-2012 arsivi)
            continue
        adres = html.unescape(loc.group(1))
        out.append((href_baslik(adres).replace("-", " "), adres, t))
    out.sort(key=lambda x: x[2] or "", reverse=True)
    return out[:en_fazla]


def sitemap_alt(metin, desen=".", en_fazla=3):
    """Site haritasi dizini (<sitemapindex>): desene uyan alt haritalar (en yeni lastmod once)."""
    alt = []
    for blok in re.findall(r"<sitemap>(.*?)</sitemap>", metin, re.S):
        loc = re.search(r"<loc>\s*(.*?)\s*</loc>", blok, re.S)
        lm = re.search(r"<lastmod>\s*(.*?)\s*</lastmod>", blok, re.S)
        if loc and re.search(desen, loc.group(1)):
            alt.append((tarih_coz(lm.group(1)) if lm else "", html.unescape(loc.group(1))))
    return [u for _, u in sorted(alt, reverse=True)[:en_fazla]]


def wpjson_ayristir(metin):
    """WordPress REST (/wp-json/wp/v2/posts): yayinlanmis yazilarin baslik/baglanti/tarihi (herkese acik uc)."""
    try:
        veri = json.loads(metin)
    except ValueError:
        return []
    return [(temiz((p.get("title") or {}).get("rendered", "")), p.get("link", ""), (p.get("date") or "")[:10] or None)
            for p in veri if isinstance(p, dict) and p.get("link")]


def ogeleri_oku(k, metin, getirici):
    tur = k["tur"]
    if tur == "rss":
        return rss_ayristir(metin)
    if tur == "wpjson":
        return wpjson_ayristir(metin)
    if tur == "sitemap":
        if "<sitemapindex" in metin:
            ogeler = []
            for u in sitemap_alt(metin, k.get("alt_desen", ".")):
                if robots_izin(u)[0] != "IZINLI":
                    continue
                time.sleep(1.0)
                ogeler += sitemap_ayristir(getirici(u), k.get("desen", "."))
            return sorted(ogeler, key=lambda x: x[2] or "", reverse=True)[:25]
        return sitemap_ayristir(metin, k.get("desen", "."))
    return sayfa_ayristir(metin, k["url"], k.get("desen", "."), baslik_kaynagi=k.get("baslik", "metin"))


def rss_ayristir(metin):
    """RSS <item> ya da Atom <entry>: (baslik, baglanti, tarih)."""
    out = []
    for blok in re.findall(r"<(?:item|entry)\b.*?</(?:item|entry)>", metin, re.S):
        b = re.search(r"<title[^>]*>(.*?)</title>", blok, re.S)
        l = re.search(r"<link[^>]*?href=\"([^\"]+)\"[^>]*rel=\"alternate\"|<link[^>]*rel=\"alternate\"[^>]*href=\"([^\"]+)\"|<link>(.*?)</link>", blok, re.S)
        t = re.search(r"<(?:pubDate|published|updated)>(.*?)</", blok, re.S)
        baslik = temiz(re.sub(r"<!\[CDATA\[(.*?)\]\]>", r"\1", b.group(1), flags=re.S)) if b else ""
        link = next((g for g in (l.groups() if l else ()) if g), "").strip()
        if baslik and link:
            out.append((baslik, temiz(link), tarih_coz(t.group(1)) if t else None))
    return out


def tarih_coz(s):
    s = temiz(s)
    for f in ("%a, %d %b %Y %H:%M:%S %z", "%a, %d %b %Y %H:%M:%S %Z", "%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%S.%f%z"):
        try:
            return dt.datetime.strptime(s, f).date().isoformat()
        except ValueError:
            continue
    m = re.match(r"(\d{4}-\d{2}-\d{2})", s)
    return m.group(1) if m else None


def href_baslik(href):
    """16.12 (paket139): baglanti metni bos/kisa olan dosya listeleri (OSD, TIM, DHMI) icin baslik = dosya yolunun son iki parcasi."""
    yol = urllib.parse.unquote(href.split("?")[0])
    parca = [p for p in re.split(r"[/\\]", yol) if p]
    return " / ".join(parca[-2:])


def sayfa_ayristir(metin, taban, desen, en_fazla=25, baslik_kaynagi="metin"):
    out, gor = [], set()
    for m in re.finditer(r'<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', metin, re.S):
        href = html.unescape(m.group(1))
        baslik = href_baslik(href) if baslik_kaynagi == "href" else temiz(m.group(2))
        if not re.search(desen, href) or (baslik_kaynagi != "href" and len(baslik) < 15) or href in gor:
            continue
        gor.add(href)
        out.append((baslik, urllib.parse.urljoin(taban, href), None))
        if len(out) >= en_fazla:
            break
    return out


def konu_bul(baslik, konular):
    return [k for k, d in konular.items() if re.search(d, baslik, re.I)]


def kaynak_topla(k, konular, okuyucu=None, getirici=getir):
    if k.get("aktif") is False:                                        # 16.12 (paket139): okunamayan/yasak kaynak, haber sorgusuna tasindi
        return {"ad": k["ad"], "katman": k["katman"], "url": k["url"], "robots": "DEVRE_DISI", "robots_aciklama": k.get("not", "-"),
                "robots_16_12": k.get("robots_16_12"), "sayfa": "ISTENMEDI", "baslik_sayisi": 0}, []
    durum, aciklama = robots_izin(k["url"], okuyucu)
    kayit = {"ad": k["ad"], "katman": k["katman"], "url": k["url"], "robots": durum, "robots_aciklama": aciklama,
             "robots_16_12": k.get("robots_16_12"), "sayfa": None, "baslik_sayisi": 0}
    if durum != "IZINLI":
        kayit["sayfa"] = "ISTENMEDI"
        return kayit, []
    try:
        metin = getirici(k["url"])
    except Exception as e:                                             # noqa: BLE001
        kayit["sayfa"] = f"SAYFA_OKUNAMADI: {type(e).__name__}"
        return kayit, []
    ogeler = ogeleri_oku(k, metin, getirici)
    kayit["sayfa"] = "OK" if ogeler else "BASLIK_YOK"
    kayit["baslik_sayisi"] = len(ogeler)
    teyit = "birincil"                                                 # kaynagin kendi yayini
    ek = {"tarih_notu": "site haritasi guncelleme tarihi (yayin tarihi olmayabilir)"} if k["tur"] == "sitemap" else {}
    return kayit, [{**ek, "kaynak": k["ad"], "katman": k["katman"], "teyit": teyit, "baslik": b[:200], "link": l, "tarih": t,
                    "konular": konu_bul(b, konular), "hisseler": k.get("hisseler", [])} for b, l, t in ogeler[:25]]


EKONOMIST_ROBOTS = {}                                                  # 17.12 (paket165): son calismanin robots sonucu (rapor icin)


def ekonomist_haber(ekonomistler, konular, robots=None):
    import feedparser
    from robots_onbellek import RobotsOnbellek
    robots = robots or RobotsOnbellek(UA)
    out, gor = [], set()
    simdi = dt.datetime.now(dt.timezone.utc)
    for e_ in ekonomistler:
        url = ("https://news.google.com/rss/search?q=" + urllib.parse.quote(e_["sorgu"] + " when:7d") +
               "&hl=tr&gl=TR&ceid=TR:tr")
        durum, aciklama = robots.izin(url)                             # robots.txt'e uy: YASAK/OKUNAMADI -> istek yok
        EKONOMIST_ROBOTS[e_["ad"]] = durum
        if durum != "IZINLI":
            continue
        time.sleep(0.8)
        f = feedparser.parse(url, agent=UA)
        for e in f.entries[:12]:
            baslik = temiz(getattr(e, "title", ""))
            n = re.sub(r"\W+", "", baslik.lower())[:70]
            pp = getattr(e, "published_parsed", None)
            if not baslik or n in gor or (pp and (simdi - dt.datetime(*pp[:6], tzinfo=dt.timezone.utc)).days > 7):
                continue
            gor.add(n)
            out.append({"kaynak": "Google News", "katman": e_.get("katman", "ekonomist_haber"), "teyit": "ikincil", "ekonomist": e_["ad"],
                        "baslik": baslik[:200], "link": getattr(e, "link", ""), "tarih": dt.date(*pp[:3]).isoformat() if pp else None,
                        "konular": konu_bul(baslik, konular), "hisseler": []})
    return out


def arsive_ekle(ogeler, simdi, kok=ARSIV):
    """Ayni baglanti (ya da baglantisiz ayni baslik) bir kez yazilir; yeni olanlari dondurur."""
    os.makedirs(kok, exist_ok=True)
    bilinen = set()
    for y in glob.glob(f"{kok}/*.jsonl"):
        for s in open(y, encoding="utf-8"):
            try:
                bilinen.add(json.loads(s)["anahtar"])
            except (ValueError, KeyError):
                continue
    yeni = []
    for o in ogeler:
        a = hashlib.sha1((o.get("link") or o["baslik"]).encode()).hexdigest()[:16]
        if a in bilinen:
            continue
        bilinen.add(a)
        r = dict(o, anahtar=a, ilk_gorulme_utc=simdi)
        with open(f"{kok}/{simdi[:4]}.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
        yeni.append(r)
    return yeni


def md(out):
    L = ["# Görüş akışı (Katman B: ekonomist, düşünce kuruluşu, uluslararası kurum, sektör bültenleri)", "",
         f"Üretim {out['uretim_utc'][:16]} UTC. Yalnız başlık ve bağlantı; metin kopyalanmaz. Konu etiketi başlıktan; "
         "görüşün yönü otomatik sınıflanmaz. Gözlem amaçlıdır, tavsiye değildir.", "",
         "## Kaynak durumu (robots.txt bu çalışmada okundu)", "", "| Kaynak | Katman | robots | Sayfa | Başlık | 16.12 elle bakış |", "|---|---|---|---|---|---|"]
    isaret = {"IZINLI": "✅", "YASAK": "⛔", "OKUNAMADI": "⛔", "DEVRE_DISI": "◐ haber sorgusu"}
    for k in out["kaynaklar"]:
        L.append(f"| {k['ad']} | {k['katman']} | {isaret.get(k['robots'], '?')} {k['robots']} ({k['robots_aciklama']}) | {k['sayfa']} | "
                 f"{k['baslik_sayisi']} | {k.get('robots_16_12') or '-'} |")
    L += ["", f"## Bu çalışmada yeni görülen ({len(out['yeni'])})", ""]
    for o in out["yeni"][:60]:
        kim = o.get("ekonomist") or o["kaynak"]
        L.append(f"- [{kim}] {o.get('tarih') or '-'} [{o['baslik']}]({o['link']}) · {o['teyit']}"
                 + (f" · konu: {', '.join(o['konular'])}" if o.get("konular") else "")
                 + (f" · ilgili: {', '.join(o['hisseler'])}" if o.get("hisseler") else ""))
    if not out["yeni"]:
        L.append("- (yeni başlık yok)")
    er = out.get("ekonomist_robots") or {}
    if er:
        engel = sorted(a for a, d in er.items() if d != "IZINLI")
        L += ["", f"Ekonomist haber sorguları (Google Haberler RSS): {len(er) - len(engel)}/{len(er)} izinli"
              + (f"; robots.txt gereği istek atılmayan: {', '.join(engel)}" if engel else "") + "."]
    L += ["", "X/Twitter doğrudan okunmaz; ekonomistlerin paylaşımları yalnız basına yansıdığı kadarıyla (◐)."]
    if out.get("hatalar"):
        L += ["", "Hatalar: " + "; ".join(out["hatalar"])]
    return "\n".join(L) + "\n"


def main():
    import yaml
    cfg = yaml.safe_load(open("config/gorus_kaynaklari.yml", encoding="utf-8"))
    simdi = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    kaynaklar, ogeler, hatalar = [], [], []
    for k in cfg["kaynaklar"]:
        try:
            kayit, o = kaynak_topla(k, cfg["konular"])
        except Exception as e:                                         # noqa: BLE001
            kayit, o = {"ad": k["ad"], "katman": k["katman"], "url": k["url"], "robots": "OKUNAMADI",
                        "robots_aciklama": str(e)[:80], "sayfa": "HATA", "baslik_sayisi": 0}, []
        kaynaklar.append(kayit)
        ogeler += o
        time.sleep(1.0)
    try:
        ogeler += ekonomist_haber(cfg.get("ekonomistler") or [], cfg["konular"])
    except Exception as e:                                             # noqa: BLE001
        hatalar.append(f"ekonomist haberleri: {str(e)[:80]}")
    yeni = arsive_ekle(ogeler, simdi)
    out = {"uretim_utc": simdi, "kaynaklar": kaynaklar, "toplam_baslik": len(ogeler), "yeni": yeni, "hatalar": hatalar,
           "ekonomist_robots": dict(EKONOMIST_ROBOTS)}
    os.makedirs("data", exist_ok=True)
    json.dump({"uretim_utc": simdi, "kaynaklar": kaynaklar}, open(ROBOTS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(out, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}.md", "w", encoding="utf-8").write(md(out))
    izinli = sum(1 for k in kaynaklar if k["robots"] == "IZINLI")
    print(f"Gorus akisi: {izinli}/{len(kaynaklar)} kaynak izinli; {len(ogeler)} baslik, {len(yeni)} yeni")
    return 0


if __name__ == "__main__":
    sys.exit(main())
