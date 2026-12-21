"""paket186 (21.12.2026): gorus akisi yeni yontemler (site haritasi, WordPress REST) ve kaynak kesfi. Gozlem amaclidir."""
import datetime as dt

import gorus_akisi as G
import gorus_kesif as K
import robots_onbellek as R

HARITA = """<?xml version="1.0"?><urlset>
<url><loc>https://x.org/en/news/2026/12/18/turkiye-staff-concluding-statement</loc><lastmod>2026-12-18</lastmod></url>
<url><loc>https://x.org/en/news/2026/06/01/eski-haber</loc><lastmod>2026-06-01</lastmod></url>
<url><loc>https://x.org/en/about</loc><lastmod>2026-12-19</lastmod></url></urlset>"""


def test_sitemap_desen_ve_tarih():
    o = G.sitemap_ayristir(HARITA, "/news/", bugun=dt.date(2026, 12, 21))
    assert len(o) == 1 and o[0][2] == "2026-12-18" and "turkiye staff" in o[0][0]


def test_sitemap_dizini():
    d = ("<sitemapindex><sitemap><loc>https://x.org/s-news.xml</loc><lastmod>2026-12-20</lastmod></sitemap>"
         "<sitemap><loc>https://x.org/s-pages.xml</loc></sitemap></sitemapindex>")
    assert G.sitemap_alt(d, "news") == ["https://x.org/s-news.xml"]


def test_wpjson():
    m = '[{"title":{"rendered":"Enflasyon g&#246;r&#252;n&#252;m&#252; Aral&#305;k"},"link":"https://b.org/a","date":"2026-12-19T10:00:00"}]'
    o = G.wpjson_ayristir(m)
    assert o == [("Enflasyon görünümü Aralık", "https://b.org/a", "2026-12-19")]
    assert G.wpjson_ayristir("<html>") == []


def test_kaynak_topla_sitemap(monkeypatch):
    monkeypatch.setattr(G, "robots_izin", lambda url, okuyucu=None: ("IZINLI", "t"))
    k = {"ad": "X", "katman": "uluslararasi", "tur": "sitemap", "url": "https://x.org/sitemap.xml", "desen": "/news/"}
    monkeypatch.setattr(G.dt, "date", type("D", (dt.date,), {"today": classmethod(lambda c: dt.date(2026, 12, 21))}))
    kayit, o = G.kaynak_topla(k, {"x": "staff"}, getirici=lambda u: HARITA)
    assert kayit["sayfa"] == "OK" and len(o) == 1 and o[0]["teyit"] == "birincil"


def test_bildirilen_yollar():
    h = ('<head><link rel="alternate" type="application/rss+xml" href="/feed/">'
         '<link rel="https://api.w.org/" href="https://b.org/wp-json/"></head>')
    assert K.bildirilen_yollar(h, "https://b.org/x") == [("rss", "https://b.org/feed/"),
                                                         ("wpjson", "https://b.org/wp-json/wp/v2/posts?per_page=10")]


def test_kesif_robots_yoksa_istek_yok(monkeypatch):
    monkeypatch.setattr(K, "_ROB", R.RobotsOnbellek(K.UA, okuyucu=lambda u: ("", 503)))
    istek = []
    monkeypatch.setattr(K.urllib.request, "urlopen", lambda *a, **k: istek.append(a))
    out = K.kaynak_kesfet({"ad": "T", "baslangic": ["https://t.org/a"], "anahtar": "."})
    assert istek == [] and out["yollar"][0]["sonuc"] == "ISTENMEDI" and out["oneri"] is None


def test_kesif_403_engel_tekrar_yok(monkeypatch):
    import urllib.error
    monkeypatch.setattr(K, "_ROB", R.RobotsOnbellek(K.UA, okuyucu=lambda u: ("", 403)))   # RFC 9309: robots 403 -> izinli
    monkeypatch.setattr(K, "BEKLE", 0)
    say = []

    def red(*a, **k):
        say.append(1)
        raise urllib.error.HTTPError("u", 403, "F", {}, None)
    monkeypatch.setattr(K.urllib.request, "urlopen", red)
    out = K.kaynak_kesfet({"ad": "T", "baslangic": ["https://t.org/a"], "anahtar": "."})
    assert out["yollar"][0]["sonuc"] == "ERISIM_ENGELI" and len(say) == 1


def test_oneri_onceligi():
    y = [{"tur": "sitemap", "url": "s", "sonuc": "OK", "ilgili": 9}, {"tur": "rss", "url": "r", "sonuc": "OK", "ilgili": 2},
         {"tur": "wpjson", "url": "w", "sonuc": "OK", "ilgili": 0}]
    assert K.oneri(y)["tur"] == "rss"
