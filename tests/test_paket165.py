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


CNN = """<ul>
<li><a class="position-absolute w-100 h-100 href" href="/kap-haberi/ozel-durum-aciklamasi-genel-6b23"></a>
<div class="col-2"><svg><image xlink:href="data:image/png;base64,AAAA"/></svg></div>
<div><h6>Özel Durum Açıklaması (Genel)</h6><p>Çorum GES Projesinin Devreye Alınması</p></div>
<div><span>17 Aralık 2026 14:57</span><b>OFSYM</b></div></li>
<li><a class="position-absolute" href="/kap-haberi/pay-bazinda-devre-kesici-1"></a>
<div><svg>x</svg></div><div><h6>Pay Bazında Devre Kesici Bildirimi</h6><p>AKSEN.E işlem sırasında devreye girmiştir</p>
<span>17 Aralık 2026 14:57</span><b>AKSEN</b></div></li>
</ul><div>footer <a href="/kap-haberi/baska">reklam metni uzun bir alt bilgi</a></div>"""


def test_blok_ayristir_cnn():
    o = KI.blok_ayristir(CNN, "https://finans.cnnturk.com/kap-haberleri", "^/kap-haberi/")
    assert len(o) >= 2
    a, b = o[0], o[1]
    assert a["link"] == "https://finans.cnnturk.com/kap-haberi/ozel-durum-aciklamasi-genel-6b23"
    assert "Çorum GES" in a["baslik"] and "base64" not in a["baslik"]
    assert KI.baslik_tarihi(a["baslik"]) == "2026-12-17T14:57"
    assert KI.kodlar(a["baslik"], "", {}, set()) == ["OFSYM"]
    assert KI.kodlar(b["baslik"], "", {}, set()) == ["AKSEN"]
    assert "footer" not in b["baslik"]


def test_blok_topla_robots_yasak(monkeypatch):
    import gorus_akisi as GA
    monkeypatch.setattr(GA, "robots_izin", lambda url, okuyucu=None: ("YASAK", "test"))
    monkeypatch.setattr(GA, "getir", lambda url: (_ for _ in ()).throw(AssertionError("istek atildi")))
    kayit, o, m = KI.blok_topla({"ad": "x", "katman": "ikincil", "url": "https://finans.cnnturk.com/kap-haberleri"})
    assert kayit["sayfa"] == "ISTENMEDI" and o == [] and m is None


def test_bayat_basliklar_tabloya_girmez(monkeypatch, tmp_path):
    import gorus_akisi as GA
    HTB = '<a href="/ekonomi/borsa/hisse/kaphaber/1-x">' + HT + "</a>"

    def getir(url):
        return CNN if "cnnturk" in url else HTB
    monkeypatch.chdir(tmp_path)
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / "kap_ikincil.yml").write_text(
        'kaynaklar:\n  - {ad: "HT", katman: ikincil, tur: sayfa, url: "https://www.haberturk.com/k", desen: "/kaphaber/[0-9]+-"}\n'
        '  - {ad: "CNN", katman: ikincil, tur: sayfa, url: "https://finans.cnnturk.com/kap-haberleri", desen: "^/kap-haberi/", ayristirici: blok}\n',
        encoding="utf-8")
    monkeypatch.setattr(GA, "robots_izin", lambda url, okuyucu=None: ("IZINLI", "t"))
    monkeypatch.setattr(GA, "getir", getir)
    monkeypatch.setattr(KI, "izlenenler", lambda: {})

    class Sabit(dt.datetime):
        @classmethod
        def now(cls, tz=None):
            return dt.datetime(2026, 12, 17, 13, 0, tzinfo=dt.timezone.utc)
    monkeypatch.setattr(KI.dt, "datetime", Sabit)
    assert KI.main() == 0
    md = (tmp_path / "data" / "kap_ikincil.md").read_text(encoding="utf-8")
    assert "OFSYM" in md and "BIENY" not in md and "Listelenmeyen: 2" in md   # HT eski + CNN tarihsiz alt bilgi
