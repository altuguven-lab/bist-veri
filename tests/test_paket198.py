"""paket198 (23.12.2026): KAP ikincil takip - haber akisi kaynaklari, genis izleme listesi. Tavsiye degildir."""
import datetime as dt
import json

import yaml

import kap_ikincil as K

SIMDI = dt.datetime(2026, 12, 23, 6, 0, tzinfo=dt.timezone.utc)
BIL = {"ISCTR", "PGSUS", "FROTO", "EUPWR", "GESAN"}


def _url(adres, baslik, zaman):
    return (f"<url><loc>https://www.borsatek.com/{adres}/</loc><news:news><news:publication_date>{zaman}</news:publication_date>"
            f"<news:title><![CDATA[{baslik}]]></news:title></news:news></url>")


def test_haber_haritasi_isctr_yakalanir_ve_saat_tsi():
    m = "<urlset>" + _url("isatr-pay-geri-alim-programi", "Türkiye İş Bankası 1 milyar adet payı geri alacak", "2026-12-22T17:18:00+00:00") + \
        _url("bist-100-yon-arayisi", "BIST 100 yön arıyor", "2026-12-23T05:00:00+00:00") + \
        _url("pgsus-eski", "Pegasus eski haber", "2026-12-10T05:00:00+00:00") + "</urlset>"
    o, ham = K.haber_ayristir(m, "haberharitasi", BIL, simdi=SIMDI)
    assert ham == 3 and len(o) == 1
    assert o[0]["kodlar"] == ["ISCTR"] and o[0]["baslik_tarihi"] == "2026-12-22T20:18" and "CDATA" not in o[0]["baslik"]
    assert K.ONEMLI.search("Pay Geri Alım Programı")


def test_wpjson_parantez_kodu_haric_ve_bozuk_veri():
    v = [{"title": {"rendered": "Europower (EUPWR) ve Girişim (GESAN) ihalede"}, "link": "https://r.com/europower-x/", "date_gmt": "2026-12-23T04:00:00"},
         {"title": {"rendered": "Ford Otomotiv (FROTO) hisseleri 12 ay"}, "link": "https://r.com/ford-12-ay-icinde-x/", "date_gmt": "2026-12-23T04:00:00"},
         {"title": {"rendered": "Yarın 3 şirket (BIST)"}, "link": "https://r.com/yarin-3/", "date_gmt": "2026-12-23T04:00:00"}]
    o, _ = K.haber_ayristir(json.dumps(v), "wpjson", BIL, "12-ay-icinde", SIMDI)
    assert [x["kodlar"] for x in o] == [["EUPWR", "GESAN"]] and o[0]["baslik_tarihi"] == "2026-12-23T07:00"
    assert K.haber_ayristir("<html>", "wpjson", BIL, None, SIMDI) == ([], 0)


def test_genis_izlenen_takip_seti_ve_mp1():
    i = K.genis_izlenen({"BIMAS": "aday IZLE"})
    assert i["BIMAS"] == "aday IZLE" and i["ISCTR"] == "takip seti" and i["AYGAZ"] == "model portfoy MP1"


def test_blok_yarim_kalan_gorsel_baslik_olmaz():
    m = '<a href="/kap-haberi/x"></a><ul><li><image id="i" xlink:href="data:image/png;base64,' + "A" * 500
    assert K.blok_ayristir(m, "https://f.com", "^/kap-haberi/") == []


def test_config_kaynaklar():
    c = yaml.safe_load(open("config/kap_ikincil.yml", encoding="utf-8"))["kaynaklar"]
    aktif = {k["ad"] for k in c if k.get("aktif") is not False}
    assert aktif == {"CNN Türk Finans KAP haberleri", "Borsatek KAP haberleri", "Rota Borsa sirket haberleri"}
    assert not any("kap.org.tr" in k["url"] for k in c)


def test_main_uctan_uca(tmp_path, monkeypatch):
    simdi = dt.datetime.now(dt.timezone.utc)
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / "kap_ikincil.yml").write_text(open("config/kap_ikincil.yml", encoding="utf-8").read(), encoding="utf-8")
    izl = K.genis_izlenen({})
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(K, "genis_izlenen", lambda i: izl)
    monkeypatch.setattr(K.ga, "robots_izin", lambda u, okuyucu=None: ("IZINLI", "test"))
    harita = _url("isatr-pay-geri-alim-programi", "İş Bankası pay geri alım programı", simdi.isoformat())
    monkeypatch.setattr(K.ga, "getir", lambda u: harita if "borsatek" in u else ("[]" if "wp-json" in u else "<html></html>"))
    assert K.main() == 0
    d = json.load(open("data/kap_ikincil.json", encoding="utf-8"))
    x = [o for o in d["ogeler"] if o["kodlar"] == ["ISCTR"]][0]
    assert d["tazelik"] == "TAZE" and x["izlenen"] == {"ISCTR": "takip seti"} and x["onemli"] and "teyit" in x
    assert "ISCTR (takip seti)" in open("data/kap_ikincil.md", encoding="utf-8").read()
