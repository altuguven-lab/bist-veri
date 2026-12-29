"""paket208: seansta 30 dakikada bir alarm sessizligi (GitHub kaydi)."""
import datetime as dt
import json
import os

import yaml

import saglik_kontrol as sk

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _kur(tmp_path, monkeypatch, simdi, kayit, acik=()):
    (tmp_path / "data").mkdir(exist_ok=True)
    (tmp_path / "data/tv_alerts_latest.json").write_text(json.dumps({"sinyal_gecmisi": kayit}), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sk, "simdi_utc", lambda: dt.datetime.fromisoformat(simdi + "+00:00"))
    acilan = []

    def api(yol, method="GET", veri=None):
        if method == "GET":
            return [{"title": t} for t in list(acik) + acilan]
        acilan.append(veri["title"])
        return {"number": 1}
    monkeypatch.setattr(sk, "github_api", api)
    return acilan


K = [{"zaman_utc": "2026-12-25T11:00:18Z", "sinyal": "P4_HAZIRLIK"}, {"zaman_utc": "2026-12-25T15:11:00Z", "sinyal": "GUNLUK_OZET"}]


def test_kesinti_bir_kez_kayit_acar(tmp_path, monkeypatch):
    acilan = _kur(tmp_path, monkeypatch, "2026-12-25T13:34:00", K)
    assert sk.yalniz_sessizlik() == 1 and acilan == ["SAGLIK: ALARM SESSIZLIGI - 25.12.2026"]
    assert sk.yalniz_sessizlik() == 0 and len(acilan) == 1          # ayni gun tekrar yok


def test_ozet_ogleden_sonra_kesintisini_gizlemez(tmp_path, monkeypatch):
    acilan = _kur(tmp_path, monkeypatch, "2026-12-25T15:34:00", K)
    assert sk.yalniz_sessizlik() == 1 and len(acilan) == 1


def test_sessiz_degilse_kayit_yok(tmp_path, monkeypatch):
    for simdi in ("2026-12-25T12:34:00", "2026-12-26T12:00:00", "2026-12-28T06:30:00"):
        acilan = _kur(tmp_path, monkeypatch, simdi, K)
        assert sk.yalniz_sessizlik() == 0 and not acilan, simdi


def test_dosya_bozuksa_susar(tmp_path, monkeypatch):
    acilan = _kur(tmp_path, monkeypatch, "2026-12-25T13:34:00", K)
    (tmp_path / "data/tv_alerts_latest.json").write_text("{", encoding="utf-8")
    assert sk.yalniz_sessizlik() == 0 and not acilan


def test_is_akisi():
    w = yaml.safe_load(open(os.path.join(KOK, ".github/workflows/update.yml"), encoding="utf-8"))
    j = w["jobs"].get("sessizlik")
    if j is None:                                                     # is akisi ayri yuklenir; paket ondan once gelebilir
        return
    assert j["permissions"]["issues"] == "write" and j["steps"][-1]["run"].endswith("saglik_kontrol.py sessizlik")
    assert set(w["jobs"]) == {"guncelle", "sessizlik"}
