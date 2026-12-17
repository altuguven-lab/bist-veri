"""paket165 (17.12.2026): KAP ikincil kod/tarih ayiklama, robots onbellegi (haber + ekonomist sorgulari), cikis bilancosu saati."""
import datetime as dt

import kap_ikincil as KI
from robots_onbellek import RobotsOnbellek

HT = ("BIENY/BIEN YAPI URUNLERI SAN. TUR. VE TIC. A.S. BİEN YAPI ÜRÜNLERİ SANAYİ TURİZM VE TİCARET A.Ş. - "
      "Özel Durum Açıklaması (Genel) Güncelleme 15.10.2026 23:51")


def test_kod_slash_oncesi():
    assert KI.kodlar(HT, "", {}) == ["BIENY"]
    assert KI.kodlar("PETUN/PINAR ENTEGRE ET VE UN SANAYII A.S. - Özel Durum Açıklaması (Genel)", "", {}) == ["PETUN"]
    assert KI.kodlar("GARAN, TGB/ORTAK BILDIRIM - Genel", "", {}) == ["GARAN", "TGB"]


def test_kod_slashsiz_yalniz_bilinen():
    assert KI.kodlar("ASELS'ten yeni sözleşme: KAP açıklaması", "https://x/kaphaber/1-aselsan", {"ASELS": "aday"}) == ["ASELS"]
    k = KI.kodlar("Pay Bazında Devre Kesici Bildirimi AKSEN.E işlem sırasında devreye girmiştir", "", {}, set())
    assert k == ["AKSEN"]
    assert "SANAYI" not in KI.kodlar("ORNEK SANAYI DURUM GENEL bildirim", "", {}, set())
    assert KI.kodlar("Çorum GES Projesinin Devreye Alınması 17 Aralık 2026 14:57 OFSYM", "", {}, set()) == ["OFSYM"]


def test_baslik_tarihi_ve_tazelik():
    assert KI.baslik_tarihi(HT) == "2026-10-15T23:51"
    assert KI.baslik_tarihi("Çorum GES 17 Aralık 2026 14:57 OFSYM") == "2026-12-17T14:57"
    assert KI.baslik_tarihi("tarihsiz") is None
    simdi = dt.datetime(2026, 12, 17, 12, 0, tzinfo=dt.timezone.utc)
    en, d = KI.tazelik([{"baslik_tarihi": "2026-10-15T23:51"}, {"baslik_tarihi": "2026-10-16T22:44"}], simdi)
    assert en == "2026-10-16T22:44" and d.startswith("BAYAT")
    assert KI.tazelik([{"tarih": "2026-12-16"}], simdi)[1] == "TAZE"
    assert KI.tazelik([], simdi) == (None, "TARIH_YOK")


def test_robots_onbellek():
    cagri = []

    def okuyucu(rurl):
        cagri.append(rurl)
        if "news.google.com" in rurl:
            return "User-agent: *\nDisallow: /rss/search\nAllow: /rss/\n", 200
        if "kapali.example" in rurl:
            return "", 503
        return "", 404

    r = RobotsOnbellek("Mozilla/5.0 (bist-veri haber botu)", okuyucu=okuyucu)
    assert r.izin("https://news.google.com/rss/search?q=x")[0] == "YASAK"
    assert r.izin("https://news.google.com/rss/search?q=y")[0] == "YASAK"
    assert r.izin("https://www.aa.com.tr/tr/rss/default?cat=ekonomi")[0] == "IZINLI"
    assert r.izin("https://kapali.example/rss")[0] == "OKUNAMADI"
    assert sum("news.google.com" in c for c in cagri) == 1          # ana makine basina tek robots istegi


def test_fetch_news_robots_yasak_istek_atmaz(monkeypatch):
    import types
    import fetch_news as FN
    monkeypatch.setattr(FN, "ROBOTS", RobotsOnbellek(FN.HABER_UA, okuyucu=lambda u: ("User-agent: *\nDisallow: /\n", 200)))
    sahte = types.SimpleNamespace(parse=lambda *a, **k: (_ for _ in ()).throw(AssertionError("istek atildi")))
    monkeypatch.setattr(FN, "feedparser", sahte)
    monkeypatch.setattr(FN.time, "sleep", lambda s: None)
    kayit, ham, hata = FN.kaynak_cek("X", ["https://news.google.com/rss/search?q=a", "https://news.google.com/rss/search?q=b"], 1)
    assert kayit == [] and ham == 0 and hata.startswith("ROBOTS_YASAK")


def test_ekonomist_haber_robots(monkeypatch):
    import sys
    import types
    import gorus_akisi as GA
    sahte = types.ModuleType("feedparser")
    sahte.parse = lambda *a, **k: (_ for _ in ()).throw(AssertionError("istek atildi"))
    monkeypatch.setitem(sys.modules, "feedparser", sahte)
    r = RobotsOnbellek(GA.UA, okuyucu=lambda u: ("User-agent: *\nDisallow: /rss/search\n", 200))
    assert GA.ekonomist_haber([{"ad": "E1", "sorgu": "x"}], {}, robots=r) == []
    assert GA.EKONOMIST_ROBOTS["E1"] == "YASAK"


def test_cikis_bilanco_kuruldan_once():
    s = open(".github/workflows/cikis_bilanco.yml", encoding="utf-8").read()
    assert '"57 7 * * 6"' in s and '"47 8 * * 6"' not in s


def test_kesif_ornegi_govde():
    html = "<head>" + "x" * 9000 + "</head><body>" + "y" * 3000 + '<a href="/kap-haberi/1">Özel Durum Açıklaması (Genel)</a>' + "z" * 500
    o = KI.kesif_ornegi(html)
    assert "kap-haberi/1" in o and o.startswith("# kesif ornegi") and "'kap-haberi' 1" in o
