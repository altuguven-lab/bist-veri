import numpy as np
import ardisik_karar as ak


def test_harcama_ve_sinirlar():
    assert abs(ak.harcama(1.0, 0.025) - 0.025) < 1e-9 and ak.harcama(0.25, 0.025) < 0.001
    s = ak.sinirlar([0.25, 0.5, 0.75, 1.0], 0.025, n_sim=100000)
    assert all(a > b for a, b in zip(s, s[1:])) and 1.95 < s[-1] < 2.1      # sona dogru iner; son esik sabit testin biraz ustu


def test_toplam_yanlis_pozitif_alfa_civarinda():
    plan = list(range(15, 61, 5))
    r = ak.beklenen_sure(plan, 0.025, drift_list=(0.0,), n_sim=20000)
    assert r["senaryo"]["etki_yok"]["gecti_orani"] < 0.035
    assert r["senaryo"]["etki_yok"]["ort_durma_n"] < 45                  # beyhudelik etki yokken erken durdurur


def test_karar_durumlari():
    plan = [20, 40, 60]
    s = ak.sinirlar([1 / 3, 2 / 3, 1.0], 0.025, n_sim=100000)
    assert ak.karar(5.0, 20, 60, plan, 0.025, sinir=s)["durum"] == "ERKEN_GECTI"
    assert ak.karar(-2.0, 20, 60, plan, 0.025, sinir=s)["durum"] == "BEYHUDE"
    assert ak.karar(1.0, 40, 60, plan, 0.025, sinir=s)["durum"] in ("DEVAM", "BEYHUDE")
    assert ak.karar(2.5, 60, 60, plan, 0.025, sinir=s)["durum"] == "SON_GECTI"
    assert ak.karar(1.0, 30, 60, plan, 0.025, sinir=s)["durum"] == "RESMI_BAKIS_DEGIL"


def test_ek_kosul_ve_onay(tmp_path, monkeypatch):
    r = ak.test_karari("H2_ILERI", 5.0, 32, ek_kosul=False)
    assert r["durum"] == "DEVAM" and "ek kosul" in r["not"]
    p = tmp_path / "o.md"
    p.write_text("**Durum: TASLAK 15.12.2026** — ONAYLANDI 15.12.2026 yazmak icin...\n", encoding="utf-8")
    assert not ak.onayli(str(p))
    p.write_text("**Durum: ONAYLANDI 15.12.2026** — ...\n", encoding="utf-8")
    assert ak.onayli(str(p))


def test_uyelik_eski_ceyrekler_korunur(tmp_path):
    # 15.12 (paket135): yalniz son ceyregi goren kosu gecmisi silmez
    import json
    import bist100_uyelik_geri as bu
    y = tmp_path / "b.json"
    y.write_text(json.dumps({"donemler": {"2015Q3": {"uyeler": ["A"]}, "2026Q4": {"uyeler": ["ESKI"]}}}))
    s = {"ilk": "2026Q4", "donemler": {"2026Q4": {"uyeler": ["YENI"]}}}
    assert bu.eski_donemleri_koru(s, str(y)) == ["2015Q3"]
    assert s["ilk"] == "2015Q3" and s["donemler"]["2026Q4"]["uyeler"] == ["YENI"] and list(s["donemler"]) == ["2015Q3", "2026Q4"]
