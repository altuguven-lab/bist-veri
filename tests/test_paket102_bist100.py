"""paket102 (09.12): BIST 100 gecmis uyelik - ag yok."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bist100_uyelik_geri as b  # noqa: E402

HTML = """<p><strong>BIST 30 ENDEKSİ</strong></p><table><tr><td colspan=3>ALINACAK PAYLAR</td></tr>
<tr><td>1</td><td>XXXX</td><td>X</td><td>1</td><td>YYYY</td><td>Y</td><td>1</td><td>ZZZZ</td><td>Z</td></tr></table>
<p><strong>BIST 100 ENDEKSİ</strong></p><table><tr><td colspan=3>ALINACAK PAYLAR</td><td colspan=3>ÇIKARILACAK PAYLAR</td><td colspan=3>YEDEK</td></tr>
<tr><td>1</td><td><span>AGHOL</span></td><td>ANADOLU</td><td>1</td><td>BALSU</td><td>BALSU GIDA</td><td>1</td><td>KLGYO</td><td>KILER</td></tr>
<tr><td>2</td><td>AHGAZ</td><td>AHLATCI</td><td>2</td><td>BSOKE</td><td>B</td><td></td><td>&nbsp;</td><td></td></tr></table>
<p><strong>BIST KATILIM 100 ENDEKSİ</strong></p><table><tr><td>1</td><td>QQQQ</td><td>Q</td></tr></table>"""


def test_bist100_tablosu():
    al, cik, yed = b.bist100_degisiklik(HTML)
    assert al == {"AGHOL", "AHGAZ"} and cik == {"BALSU", "BSOKE"} and yed == {"KLGYO"}
    assert b.bist100_degisiklik("<p>BIST 30 ENDEKSİ</p><table><tr><td>1</td></tr></table>") is None


def test_ceyrek_bul():
    d = {"tur": "Endeks İçeriklerinde Yapılan Dönemsel Değişiklikler", "tarih": "2016-06-17",
         "baslik": "2016 yılı üçüncü üç aylık dönemi için BIST Pay Endeksleri kapsamında yer alacak paylarda değişiklik yapılmıştır"}
    assert b.ceyrek_bul(d) == "2016Q3"
    assert b.ceyrek_bul(dict(d, baslik="BIST Pay Endeksleri Dönemsel Değişiklikleri", tarih="2026-09-21")) == "2026Q4"
    assert b.ceyrek_bul(dict(d, baslik="BIST Pay Endeksleri Dönemsel Değişiklikleri", tarih="2026-12-19")) == "2027Q1"
    assert b.ceyrek_bul(dict(d, baslik="2017 yılı birinci üç aylık dönemi için BIST-KYD Fon Endeksleri dönemsel")) is None
    assert b.ceyrek_bul(dict(d, tur="Endeks İçeriklerinde Yapılan Dönem İçi Değişiklikler")) is None


def test_capa_ceyregi():
    assert b.capa_ceyregi("30/09/2026", True) == "2026Q4"
    assert b.capa_ceyregi("30/09/2026", False) == "2026Q3"
    assert b.capa_ceyregi("15/08/2026", True) == "2026Q3"
    assert b.capa_ceyregi("31/12/2026", True) == "2027Q1"


def test_kur_geri_ve_ileri():
    capa = {f"S{i:03d}" for i in range(100)}
    deg = {"2026Q4": ({"S000", "S001"}, {"OLD1", "OLD2"}), "2026Q3": ({"S002"}, {"OLD3"}), "2027Q1": ({"NEW1"}, {"S050"})}
    M, u = b.kur(deg, "2026Q4", capa)
    assert M["2026Q3"] == (capa - {"S000", "S001"}) | {"OLD1", "OLD2"}
    assert "S002" not in M["2026Q2"] and "OLD3" in M["2026Q2"]
    assert "NEW1" in M["2027Q1"] and "S050" not in M["2027Q1"]
    assert not u
    M2, u2 = b.kur({"2026Q4": ({"YOK"}, set())}, "2026Q4", capa)
    assert any("alinan YOK" in x for x in u2["2026Q4"])
