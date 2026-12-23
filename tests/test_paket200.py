"""paket200 (23.12): hak kullanimi gunleri Yahoo'dan, KAP listesi istege bagli. Ag yok. Tavsiye degildir."""
import datetime as dt
import json

import hak_kullanimi as H
import hak_yahoo as Y
import kap_ikincil as K
import kap_liste as KL

SAAT = dt.datetime(2026, 12, 23, 15, 45, tzinfo=dt.timezone.utc)      # 18:45 TSI


def _olay(k):
    if k == "HATA":
        raise ValueError("bos")
    return {"BIMAS": [{"gun": "2026-06-17", "tur": "temettu", "deger": 5.0}, {"gun": "2026-12-21", "tur": "temettu", "deger": 4.0}],
            "TCELL": []}.get(k, [])


def test_uret_dogrulama_kapsam_ve_yaklasan():
    kodlar = ["BIMAS", "TCELL"] + [f"X{i:03d}" for i in range(20)]
    d = Y.uret(kodlar, {"TCELL": "takip seti"}, {"BIMAS": ["2026-06-16"], "TCELL": ["2026-12-09"]}, SAAT, _olay, lambda k: "2026-12-29")
    assert d["durum"] == "OK" and d["kapsam_son"] == "2026-12-23"
    v = d["dogrulama"]
    assert (v["kap_gun"], v["kap_yakalanan"], v["yakalama_pct"], v["yahoo_kapta_pct"]) == (2, 1, 50.0, 100.0)
    assert v["kacan_son_15"] == ["TCELL 2026-12-09"] and d["yaklasan"] == [{"gun": "2026-12-29", "kod": "TCELL", "neden": "takip seti"}]
    sabah = Y.uret(kodlar, {}, {}, SAAT.replace(hour=5), _olay, lambda k: None)
    assert sabah["kapsam_son"] == "2026-12-22"
    eksik = Y.uret(["BIMAS", "HATA"], {}, {}, SAAT, _olay, lambda k: None)
    assert eksik["durum"] == "EKSIK" and eksik["kapsam_son"] is None and eksik["hatali"] == ["HATA"]


def test_hak_kullanimi_yahoo_yalniz_1712_sonrasi(tmp_path):
    y = tmp_path / "h.json"
    y.write_text(json.dumps({"kapsam_son": "2026-12-23", "olaylar": {"BIMAS": [{"gun": "2026-06-17"}, {"gun": "2026-12-21"}], "A": [{"gun": "2025-01-01"}]}}))
    assert H.yahoo_gunleri(str(y)) == {"BIMAS": {"2026-12-21"}}
    g, son = H.kapsam(str(tmp_path / "x"), str(tmp_path / "z"), str(y))
    assert len(g) == 7 and son == "2026-12-23"
    assert H.kapsam(str(tmp_path / "x"), str(tmp_path / "z"), str(tmp_path / "yok")) == (set(), None)


def test_md_bolumu(tmp_path):
    y = tmp_path / "h.json"
    y.write_text(json.dumps(Y.uret(["BIMAS"], {"BIMAS": "model portfoy MP1"}, {}, SAAT, _olay, lambda k: None)))
    m = "\n".join(Y.md_bolum(str(y), dt.date(2026, 12, 23)))
    assert "2026-12-21 BIMAS temettu 4.0 TL/pay" in m and "2026-06-17" not in m and "Yaklasan (21 gun" in m
    assert Y.md_bolum(str(tmp_path / "yok")) == []


def test_kap_listesi_istege_bagli():
    m = KL.md([], {}, ["Son yuklenen bildirim: 2026-12-18"], [])
    assert "ISTEGE BAGLI" in m and "⚠" not in m
    s = open("BRIFING_SABLONU.md", encoding="utf-8").read()
    assert "isteğe bağlıdır" in s and "hak_yahoo.json" in open(".github/workflows/kap_ikincil.yml", encoding="utf-8").read()


def test_onemli_haber_dili():
    for b in ("Türkiye İş Bankası 1 milyar adet payı geri alacak", "Ford Otomotiv’e Rekabet Kurulu soruşturması açıldı", "Borsa İstanbul’un endeks başvurusunu reddettiğini duyurdu"):
        assert K.ONEMLI_HABER.search(b)
    assert not K.ONEMLI_HABER.search("Aselsan hisselerinde BofA üzerinden yüklü alım")
