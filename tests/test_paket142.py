import json
import makro_akim_reel as m


def test_ppk_politika(tmp_path):
    y = tmp_path / "ppk.json"
    y.write_text(json.dumps({"kararlar": {"2026-09-10": {"politika_faizi": 37.0}, "2026-10-22": {"politika_faizi": 36.0}}}))
    assert m._ppk_politika(str(y)) == {"tarih": "2026-10-22", "deger": 36.0}
    assert m._ppk_politika(str(tmp_path / "yok.json")) is None


def test_etiket_duzeltmesi_kaynakta():
    s = open("makro_akim_reel.py", encoding="utf-8").read()
    assert '"fonlama_maliyeti": pf[-1]' in s and '"politika_faizi": pf[-1]' not in s


def test_makro_akim_reel_sirali_calisir():
    import yaml
    w = yaml.safe_load(open(".github/workflows/makro_akim_reel.yml", encoding="utf-8"))
    assert w["concurrency"]["group"] == "makro-akim-reel" and w["concurrency"]["cancel-in-progress"] is False
