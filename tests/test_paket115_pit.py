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
