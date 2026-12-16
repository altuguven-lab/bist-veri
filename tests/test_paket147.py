import json
import fon_portfoy as fp

EKIM = """Ekim-2026 HISSE YABANCI MSFT US MICROSOFT USD US5949181045 10.000,00 400,0 01/10/26 410,000000 1.000.000,00 10,00 10,00 10,00
NVDA US NVIDIA USD US67066G1040 5.000,00 150,0 01/10/26 160,000000 800.000,00 8,00 8,00 8,00
FON PORTFÖY DEĞERİ 10.000.000,00 100,00"""
KASIM = """Kasım-2026 HISSE YABANCI MSFT US MICROSOFT USD US5949181045 10.000,00 400,0 01/10/26 410,000000 1.200.000,00 12,00 12,00 12,00
ANT US ANTHROPIC PBC CMN A USD 50.000,00 110,479311 20/11/26 97,670000 247.688.678,25 1,86 1,84 1,85
FON PORTFÖY DEĞERİ 10.000.000,00 100,00"""
IZIN = lambda u: ("User-agent: *\nAllow: /\n", 200)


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
