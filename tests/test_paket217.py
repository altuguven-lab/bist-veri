"""paket217: golge arsivi birikir; 400 kayit siniri T1'i bozmaz."""
import json

import pytest

import golge_kiyas as gk
import kayit_butunluk as kb


def _k(i, gun, sv="v163.3-golge"):
    return {"eventId": f"E{i}", "zaman_utc": f"{gun}T10:00:00Z", "schemaVersion": sv, "skor": str(i)}


def test_arsiv_birikir_ve_degismez(tmp_path):
    son, desen = tmp_path / "son.json", str(tmp_path / "arsiv" / "tvgolge_*.json")

    def yaz(L):
        son.write_text(json.dumps({"sinyal_gecmisi": L}))
        return gk.arsivle(str(son), desen)
    assert yaz([_k(1, "2026-12-30"), _k(2, "2026-12-31"), _k(9, "2026-12-31", "v163.2")]) == 2      # canli kayit golgeye girmez
    assert yaz([{**_k(2, "2026-12-31"), "skor": "degisti"}, _k(3, "2027-01-04")]) == 1              # eski kayit ustune yazilmaz
    a = json.loads((tmp_path / "arsiv" / "tvgolge_2026_12.json").read_text())
    assert [k["eventId"] for k in a["sinyaller"]] == ["E2", "E1"] and a["sinyaller"][0]["skor"] == "2" and a["sinyal_sayisi"] == 2
    assert (tmp_path / "arsiv" / "tvgolge_2027_01.json").exists() and yaz([_k(3, "2027-01-04")]) == 0
    (tmp_path / "arsiv" / "tvgolge_2027_01.json").write_text("{bozuk")
    with pytest.raises(RuntimeError):
        yaz([_k(4, "2027-01-05")])


def test_kurtarilan_aralik_arsivi():
    L = gk.kayitlar([], "data/golge/arsiv/tvgolge_2026_12.json", True)
    assert len(L) >= 2647 and min(k["zaman_utc"] for k in L)[:10] == "2026-12-08"
    assert len({(k["eventId"], k["zaman_utc"]) for k in L}) == len(L)


def test_golge_arsivi_denetim_kapsaminda():
    assert ("data/golge/arsiv/tvgolge_*.json", "sinyaller") in kb.KAPSAM_KUME
