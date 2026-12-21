"""paket188 (21.12.2026): site haritasinda tarihsiz oge alinmaz; ODMD yalniz haber (type=25), ISO yalniz Turkce. Gozlem amaclidir."""
import datetime as dt
import re

import yaml

import gorus_akisi as G


def test_tarihsiz_sitemap_ogesi_alinmaz():
    h = ("<urlset><url><loc>https://e.com/news/2009/ebrd-turkey.html</loc></url>"
         "<url><loc>https://e.com/news/2026/ebrd-turkiye.html</loc><lastmod>2026-12-18</lastmod></url></urlset>")
    o = G.sitemap_ayristir(h, "turk", bugun=dt.date(2026, 12, 21))
    assert [x[1] for x in o] == ["https://e.com/news/2026/ebrd-turkiye.html"]


def test_sitemap_tarih_notu(monkeypatch):
    monkeypatch.setattr(G, "robots_izin", lambda url, okuyucu=None: ("IZINLI", "t"))
    h = f"<urlset><url><loc>https://e.com/n/turkiye</loc><lastmod>{dt.date.today().isoformat()}</lastmod></url></urlset>"
    _, o = G.kaynak_topla({"ad": "E", "katman": "uluslararasi", "tur": "sitemap", "url": "https://e.com/s.xml", "desen": "turkiye"},
                          {}, getirici=lambda u: h)
    assert o and "guncelleme" in o[0]["tarih_notu"]


def test_odmd_iso_desen():
    c = {k["ad"]: k for k in yaml.safe_load(open("config/gorus_kaynaklari.yml", encoding="utf-8"))["kaynaklar"]}
    d = c["ODMD otomotiv pazarı"]["desen"]
    assert re.search(d, "entitialfocus.aspx?primary_id=6167&target=categorial1&type=25&detail=single")
    assert not re.search(d, "entitialfocus.aspx?primary_id=6215&target=categorial1&type=32&detail=single")
    assert not re.search(c["İSO Türkiye İmalat PMI"]["desen"], "https://www.iso.org.tr/news/ici-released-pmi/")
