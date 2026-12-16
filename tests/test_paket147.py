import json
import fon_portfoy as fp
import kap_fon_portfoy as kfp

EKIM = """Ekim-2026 HISSE YABANCI MSFT US MICROSOFT USD US5949181045 10.000,00 400,0 01/10/26 410,000000 1.000.000,00 10,00 10,00 10,00
NVDA US NVIDIA USD US67066G1040 5.000,00 150,0 01/10/26 160,000000 800.000,00 8,00 8,00 8,00
FON PORTFÖY DEĞERİ 10.000.000,00 100,00"""
KASIM = """Kasım-2026 HISSE YABANCI MSFT US MICROSOFT USD US5949181045 10.000,00 400,0 01/10/26 410,000000 1.200.000,00 12,00 12,00 12,00
ANT US ANTHROPIC PBC CMN A USD 50.000,00 110,479311 20/11/26 97,670000 247.688.678,25 1,86 1,84 1,85
FON PORTFÖY DEĞERİ 10.000.000,00 100,00"""
IZIN = lambda u: ("User-agent: *\nAllow: /\n", 200)


import pytest


@pytest.fixture(autouse=True)
def _bos_girdi(tmp_path, monkeypatch):
    """16.12 (paket154): depoda gercek yuklenmis raporlar (data/fon_portfoy/girdi) testleri etkilemesin."""
    monkeypatch.setattr(fp, "GIRDI", str(tmp_path / "bos_girdi"))


def test_iki_ay_degisim(tmp_path, monkeypatch):
    monkeypatch.setattr(fp, "KOK", str(tmp_path))
    f = {"kod": "AFT", "ad": "a", "rapor_url": "https://www.akportfoy.com.tr/doc/6085"}
    k1 = fp.fon_isle(f, IZIN, lambda u: (EKIM.encode(), "text/html"))
    assert k1["durum"] == "OK" and k1["donem"] == "2026-10" and k1["yeni_donem"] and "degisim" not in k1
    k2 = fp.fon_isle(f, IZIN, lambda u: (KASIM.encode(), "text/html"))
    d = k2["degisim"]
    assert k2["onceki_donem"] == "2026-10" and [x["kod"] for x in d["giren"]] == ["ANT US"] and [x["kod"] for x in d["cikan"]] == ["NVDA US"]
    assert d["en_cok_artan"][0]["kod"] == "MSFT US" and d["en_cok_artan"][0]["fark_puan"] == 2.0
    k3 = fp.fon_isle(f, IZIN, lambda u: (KASIM.encode(), "text/html"))      # ayni donem tekrar: dosya degismez
    assert k3["yeni_donem"] is False
    assert json.load(open(tmp_path / "AFT" / "2026-11.json"))["satir_sayisi"] == 2


def test_robots_yasaksa_istenmez(tmp_path, monkeypatch):
    monkeypatch.setattr(fp, "KOK", str(tmp_path))
    cagri = []
    k = fp.fon_isle({"kod": "X", "ad": "x", "rapor_url": "https://x.org/doc/1"}, lambda u: ("User-agent: *\nDisallow: /\n", 200),
                    lambda u: cagri.append(u))
    assert k["durum"] == "ISTENMEDI" and not cagri


def test_config_kap_kullanmaz():
    import yaml
    c = yaml.safe_load(open("config/fon_izleme.yml", encoding="utf-8"))
    assert all("kap.org.tr" not in (f.get("rapor_url") or "") for f in c["fonlar"])


def test_yerel_yukleme_ag_istegi_atmaz(tmp_path, monkeypatch):
    monkeypatch.setattr(fp, "KOK", str(tmp_path / "k"))
    monkeypatch.setattr(fp, "GIRDI", str(tmp_path / "g"))
    (tmp_path / "g").mkdir()
    (tmp_path / "g" / "AFT_2026-11.pdf").write_bytes(b"x")
    monkeypatch.setattr(fp, "metne_cevir", lambda ham, tip: KASIM)
    cagri = []
    k = fp.fon_isle({"kod": "AFT", "ad": "a", "rapor_url": "https://x"}, lambda u: cagri.append(u), lambda u: cagri.append(u), otomatik=False)
    assert k["durum"] == "OK" and k["donem"] == "2026-11" and not cagri and "yerel" in k["kaynak"]
    k2 = fp.fon_isle({"kod": "ICZ", "ad": "i", "rapor_url": "https://x"}, otomatik=False)
    assert k2["durum"].startswith("BEKLIYOR")


# 16.12 (paket154): Ak Portfoy site bicimi (pypdf metni; gercek AFT/ICZ Kasim-2026 dosyalarindan kesit)
AKP_ICZ = """Kasım-2026
ICZ-AK PY TEKNOLOJİ ŞİRKET.HİSSE SENEDİ(TL)FON
ISIN KODU
HİSSE SENETLERİ
Hisse Türk
ALCTL ALCTL 50.000,00 119,333036 02/11/26 64,450000 3.222.500,00 0,64 0,56TL 80100511 0,56TRAALCTL91H9
ASELS ASELS 360.000,00 265,783633 13/11/26 330,500000 118.980.000,00 23,68 20,79TL 80100511 20,62TRAASELS91H2
ASELS ASELS -20.000,00 265,783633 27/11/26 330,500000 -6.610.000,00 -1,32 -1,16TL 80100511 -1,15TRAASELS91H2
FORTE Forte Bilgi
Iletisim
579.400,00 108,262339 20/10/26 82,400000 47.742.560,00 9,50 8,34TL 80100517 8,28
TREFRTE00012
Y.Fonu Türk
BHE Ak
Portföy Birinci Hisse
2.643.010,00 1,891782 27/08/26 1,497360 3.957.537,45 100,00 0,69TL 0,69TRYAKPO01656
572.270.049,21FON PORTFÖY DEĞERİ 100,00
"""
AKP_AFT = """Kasım-2026
TOPLAM
(FTD
GÖRE)
ISIN KODU
CORP
META US FACEBOOK
INC
20.864,00 665,949020 15/10/26 634,720000 671.668.097,22 5,03 5,00USD 5,02US30303M1027
SMSN LI SAMSUNG
ELECTRON
4.385,00 3.030,613932 27/07/26 3.568,300000 793.607.788,26 5,95 5,90USD 5,93
US7960508882
13.441.452.731,21FON PORTFÖY DEĞERİ 100,00
"""


def test_akp_bicimi_icz():
    r = kfp.ayristir(AKP_ICZ)
    assert r["durum"] == "OK" and r["donem"] == "2026-11" and r["toplam_deger"] == 572270049.21
    k = {x["kod"]: x for x in r["satirlar"]}
    assert set(k) == {"ALCTL", "ASELS", "FORTE", "BHE"}
    assert k["ASELS"]["birlesen_satir"] == 2 and abs(k["ASELS"]["fpd_pct"] - 19.63) < 1e-9 and k["ASELS"]["nominal"] == 340000
    assert k["FORTE"]["isin"] == "TREFRTE00012" and k["BHE"]["tur"] == "fon" and k["ALCTL"]["tur"] == "hisse"
    assert abs(r["hisse_fpd_pct"] - 28.53) < 1e-9


def test_akp_bicimi_aft_sayfa_basi_artik():
    r = kfp.ayristir(AKP_AFT)
    assert [x["kod"] for x in r["satirlar"]] == ["META US", "SMSN LI"]
    assert r["satirlar"][1]["isin"] == "US7960508882" and r["toplam_deger"] == 13441452731.21
