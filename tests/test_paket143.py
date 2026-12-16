import kap_fon_portfoy as k

ORNEK = """Temmuz-2025
AFT-AK PORTFÖY YENI TEKNOLOJILER Y.HISSE FONU
Hisse Yabancı
AAPL US USD APPLE INC US0378331005 74.369,00 189,514214 31/07/25 208,840000 629.213.289,02 4,86 4,82 4,84
ADBE US ADOBE
SYSTEMS
INC
USD US00724F1012 42.436,00 404,132303 31/07/25 358,940000 617.090.071,84 4,77 4,73 4,74
GRUP TOPLAMI 1.246.303.360,86 9,63 9,55 9,58
FON PORTFÖY DEĞERİ 13.058.137.984,12 100,00
FON TOPLAM DEĞERİ 13.012.625.366,06 100,00 %
"""


def test_ayristir_ornek_bicim():
    r = k.ayristir(ORNEK)
    assert r["durum"] == "OK" and r["donem"] == "2025-07" and r["satir_sayisi"] == 2
    a, b = r["satirlar"]
    assert a["kod"] == "AAPL US" and a["isin"] == "US0378331005" and a["nominal"] == 74369.0 and a["deger"] == 629213289.02 and a["fpd_pct"] == 4.82
    assert b["kod"] == "ADBE US" and "ADOBE SYSTEMS INC" in b["unvan"] and b["fpd_pct"] == 4.73
    assert r["toplam_deger"] == 13058137984.12 and 9.0 < r["kapsama_pct"] < 10.0


def test_donem_aylik_bildirim_ve_bos():
    assert k.ayristir("Portföy Dağılım Raporu 2026 - 4. Aylık Bildirim")["donem"] == "2026-04"
    assert k.ayristir("")["durum"] == "SATIR_YOK"


def test_degisim():
    o = {"satirlar": [{"isin": "A", "kod": "X", "fpd_pct": 5.0}, {"isin": "B", "kod": "Y", "fpd_pct": 3.0}]}
    s = {"satirlar": [{"isin": "A", "kod": "X", "fpd_pct": 7.5}, {"isin": "C", "kod": "Z", "fpd_pct": 2.0}]}
    d = k.degisim(o, s)
    assert [x["kod"] for x in d["giren"]] == ["Z"] and [x["kod"] for x in d["cikan"]] == ["Y"]
    assert d["en_cok_artan"][0]["fark_puan"] == 2.5


def test_kesif_tahmin_adres_kullanmaz():
    s = open("kesif_kap_fon.py", encoding="utf-8").read()
    assert "robots_izin" in s and "byCriteria" not in s
