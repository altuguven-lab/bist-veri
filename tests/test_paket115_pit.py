import pit_envanter as P


def test_evren_sinifi():
    assert P.evren_sinifi('json.load(open("data/arsiv/endeks_uyelik_geri/bist100.json"))') == "PIT"
    assert P.evren_sinifi('open("config/bist100_uyeler.txt")') == "BUGUNKU_LISTE"
    assert P.evren_sinifi("semboller, fb = evren_oku()") == "SABIT_EVREN"
    assert P.evren_sinifi('_cek("XU030", False)') == "ENDEKS"


def test_calisir(tmp_path, monkeypatch):
    monkeypatch.setattr(P, "CIKTI", str(tmp_path))
    assert P.main() == 0
    assert (tmp_path / "pit_envanter.md").exists()


def test_kural13_yururluk(tmp_path):
    f = tmp_path / "c.md"
    f.write_text("13. **Nokta-zaman evren varsayılandır.** **(TASLAK 11.12.2026 — ...)**\n")
    assert P.kural13_yururluk(str(f)) is None
    f.write_text("13. **Nokta-zaman evren varsayılandır.** **(ONAYLANDI 12.12.2026 — ...)**\n")
    assert P.kural13_yururluk(str(f)) == "2026-12-12"


def test_kural13_mevcut_listesi_muaf():
    import json
    m = json.load(open("config/kural13_mevcut.json", encoding="utf-8"))
    assert m["tarih"] == "2026-12-11" and "h_testleri" in m["klasorler"]
