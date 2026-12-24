"""paket205 (24.12): HV1 kaydi ve yalniz_arsiv serileri. Ag yok, sentetik veri. Tavsiye degildir."""
import json
import shutil

import yaml

import makro_aktivite as m

ARSIV = {"TP.MKNETHAR.M7", "TP.MKNETHAR.M8", "TP.HPBITABLO5.1", "TP.HPBITABLO5.7", "TP.AB.C1", "TP.AB.C2"}


def test_liste_ayrik():
    c = yaml.safe_load(open("config/makro_aktivite.yml", encoding="utf-8"))
    assert {x["kod"] for x in c["yalniz_arsiv"]} == ARSIV
    assert not ARSIV & {x["kod"] for x in c["seriler"]}


def _kos(tmp_path, monkeypatch, bozuk=None):
    (tmp_path / "config").mkdir()
    (tmp_path / "data").mkdir()
    shutil.copy("config/makro_aktivite.yml", tmp_path / "config")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("TCMB_EVDS_API_KEY", "sahte")
    import makro_akim_reel

    def cek(kod, *a):
        if kod == bozuk:
            raise RuntimeError("yok")
        return [{"tarih": "18-12-2026", "deger": 5.0}]
    monkeypatch.setattr(makro_akim_reel, "cek", cek)
    assert m.main() == 0
    out = json.load(open("data/makro_aktivite.json", encoding="utf-8"))
    ars = {json.loads(x)["seri"] for f in (tmp_path / m.VINTAGE).glob("*.jsonl") for x in open(f, encoding="utf-8")}
    return out, ars, open("data/makro_aktivite.md", encoding="utf-8").read()


def test_arsive_yazilir_tabloya_girmez(tmp_path, monkeypatch):
    out, ars, md = _kos(tmp_path, monkeypatch)
    assert ARSIV <= ars and not out["hatalar"]
    assert not ARSIV & {x["kod"] for x in out["seriler"]} and "DIBS" not in md


def test_bir_seri_gelmezse_digerleri_yazilir(tmp_path, monkeypatch):
    out, ars, _ = _kos(tmp_path, monkeypatch, bozuk="TP.AB.C2")
    assert ars >= ARSIV - {"TP.AB.C2"} and any("TP.AB.C2" in h for h in out["hatalar"])


def test_hv1_deftere_islendi():
    a = {x["id"]: x for x in yaml.safe_load(open("config/arastirma_aileleri.yaml", encoding="utf-8"))["aileler"]}
    assert a["HV1"]["deneme"] == 14 and a["HV1"]["bekleyen"] == 0
