import gorus_akisi as g

KONU = {"faiz": "faiz|PPK", "enflasyon": "enflasyon"}


def test_robots_durumlari():
    izin = lambda u: ("User-agent: *\nDisallow: /search\n", 200)
    assert g.robots_izin("https://x.org/yayin", izin)[0] == "IZINLI"
    assert g.robots_izin("https://x.org/search?q=a", izin)[0] == "YASAK"
    assert g.robots_izin("https://x.org/a", lambda u: ("", 404))[0] == "IZINLI"
    assert g.robots_izin("https://x.org/a", lambda u: ("", 403))[0] == "IZINLI"     # paket185: RFC 9309 2.3.1.3
    assert g.robots_izin("https://x.org/a", lambda u: ("", 503))[0] == "OKUNAMADI"

    def hata(u):
        raise TimeoutError("zaman asimi")
    assert g.robots_izin("https://x.org/a", hata)[0] == "OKUNAMADI"


def test_yasakli_kaynak_istenmez():
    cagri = []
    k = {"ad": "A", "katman": "dusunce", "tur": "sayfa", "url": "https://x.org/p", "desen": "/n/"}
    kayit, o = g.kaynak_topla(k, KONU, okuyucu=lambda u: ("User-agent: *\nDisallow: /\n", 200),
                              getirici=lambda u: cagri.append(u) or "")
    assert kayit["robots"] == "YASAK" and kayit["sayfa"] == "ISTENMEDI" and not o and not cagri


def test_rss_ve_sayfa_ayristir():
    rss = ("<rss><channel><item><title><![CDATA[Faiz ve enflasyon üzerine]]></title><link>https://b.com/1</link>"
           "<pubDate>Tue, 15 Dec 2026 08:00:00 +0000</pubDate></item></channel></rss>")
    r = g.rss_ayristir(rss)
    assert r == [("Faiz ve enflasyon üzerine", "https://b.com/1", "2026-12-15")]
    atom = '<feed><entry><title>Başlık uzun bir yazı</title><link rel="alternate" href="https://b.com/2"/><published>2026-12-14T10:00:00Z</published></entry></feed>'
    assert g.rss_ayristir(atom)[0][1] == "https://b.com/2"
    h = '<a href="/n/1">PPK kararı sonrası değerlendirme</a><a href="/x">Başka bir uzun bağlantı metni</a><a href="/n/1">tekrar tekrar tekrar</a>'
    s = g.sayfa_ayristir(h, "https://x.org/p", "/n/")
    assert s == [("PPK kararı sonrası değerlendirme", "https://x.org/n/1", None)]
    assert g.konu_bul("PPK faiz ve enflasyon", KONU) == ["faiz", "enflasyon"]


def test_arsiv_bir_kez(tmp_path):
    o = [{"baslik": "a", "link": "https://b.com/1"}]
    assert len(g.arsive_ekle(o, "2026-12-16T06:00", kok=str(tmp_path))) == 1
    assert g.arsive_ekle(o, "2026-12-16T09:00", kok=str(tmp_path)) == []


def test_config_gecerli():
    import yaml, re
    c = yaml.safe_load(open("config/gorus_kaynaklari.yml", encoding="utf-8"))
    for k in c["kaynaklar"]:
        assert k["tur"] in ("rss", "sayfa", "sitemap", "wpjson") and k["url"].startswith("https://") and k["katman"] in ("ekonomist", "dusunce", "uluslararasi", "mikro")
        re.compile(k.get("desen", "."))
    for d in c["konular"].values():
        re.compile(d)
