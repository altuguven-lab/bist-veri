"""paket78 (04.12.2026): dis denetim bulgularina karsi regresyon testleri (sentetik, ag yok)."""
import os
import sys

import numpy as np
import pandas as pd
import pytest

KOK = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, KOK)
import faktor_portfoy as fp  # noqa: E402
import geriye_p3 as g  # noqa: E402
import portfoy_kiyas as pk  # noqa: E402
import wf_denetim as wd  # noqa: E402


def test_faiz_serisi_ilk_karardan_once_doldurmaz():
    takvim = pd.bdate_range("2024-01-01", periods=30)
    s = pk.faiz_serisi(takvim, {"2024-01-10": {"politika_faizi": 45.0}})
    assert s.loc[:"2024-01-10"].isna().all()                  # karar ertesi gun yururlukte; oncesi bilinmiyor
    assert s.loc["2024-01-11":].eq(45.0).all()


def test_faiz_kontrol_bilinmeyen_gunde_durdurur():
    takvim = pd.bdate_range("2024-01-01", periods=30)
    gf = pk.gun_faiz(takvim, pk.faiz_serisi(takvim, {"2024-01-10": {"politika_faizi": 45.0}}))
    with pytest.raises(ValueError):
        g.nakit_nav(gf, takvim, 0, 29)
    bas = int(takvim.searchsorted(pd.Timestamp("2024-01-11")))
    nav = g.nakit_nav(gf, takvim, bas, 29)
    assert nav.notna().all() and nav.iat[-1] > 1.0


def test_p3_bilinmeyen_faizle_calismaz():
    takvim = pd.bdate_range("2024-01-01", periods=10)
    C = pd.DataFrame({"A": np.linspace(10, 11, 10)}, index=takvim)
    gf = pd.Series(np.nan, index=takvim)
    with pytest.raises(ValueError):
        pk.p3([{"fiyat_tarihi": "2024-01-02", "secilen": ["A"], "agirlik_hisse_basi": 1.0}], C, C, takvim, gf, 0, 9)


@pytest.mark.parametrize("fn", [pk.ewma_vol, fp.ewma_vol])
def test_ewma_nokta_zaman(fn):
    """t gunundeki oynaklik t'den sonraki fiyatlardan etkilenmemeli (baslangic dahil)."""
    gun = pd.bdate_range("2024-01-01", periods=60)
    rng = np.random.default_rng(5)
    c = pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.02, 60))), index=gun)
    c2 = c.copy()
    c2.iloc[15:] *= np.exp(np.cumsum(rng.normal(0, 0.08, 45)))   # 15. gunden sonrasini degistir
    a, b = fn(c), fn(c2)
    assert np.allclose(a.iloc[:15].values, b.iloc[:15].values)


def test_donem_ay_ve_bilanco_haric():
    assert fp.donem_ay("2026Q3") == "2026/09" and fp.donem_ay("2027Q1") == "2027/03"
    assert fp.donem_ay("2026/09") == "2026/09" and fp.donem_ay("2026-9") == "2026/09" and fp.donem_ay("x") is None
    T = {"AAA": {"son_bilanco": "2027/03"}, "BBB": {"son_bilanco": "2026/12"}, "CCC": {}}
    eks = [{"sembol": "AAA", "donem": "2027Q1"}, {"sembol": "BBB", "donem": "2027Q1"}, {"sembol": "CCC", "donem": "2027Q1"},
           {"sembol": "DDD", "donem": "bilinmeyen"}]
    assert fp.bilanco_haric(eks, T) == {"BBB", "CCC", "DDD"}     # 2027'de de calisir; AAA aciklamis


def test_pytest_ini_toplama_alani():
    metin = open(os.path.join(KOK, "pytest.ini"), encoding="utf-8").read()
    assert "testpaths = tests" in metin and "python_files = test_*.py" in metin


def test_wf_denetim_kesin_ve_olasi(tmp_path):
    a = tmp_path / "a.yml"
    b = tmp_path / "b.yml"
    c = tmp_path / "c.yml"
    d = tmp_path / "d.yml"
    a.write_text("name: a\npermissions:\n  contents: write\njobs:\n  j:\n    steps:\n      - run: |\n          git add data/x.json data/y  # yorum data/z\n          git pull --rebase origin main\n")
    b.write_text("name: b\npermissions:\n  contents: write\njobs:\n  j:\n    steps:\n      - run: git add data/x.json 2>/dev/null || true\n")
    c.write_text("name: c\nconcurrency:\n  group: g1\njobs:\n  j:\n    steps:\n      - run: git add data/y/q.json\n")
    d.write_text("name: d\njobs:\n  j:\n    steps:\n      - run: |\n          # git pull --rebase -X theirs (eski)\n          git pull --rebase -X theirs origin main\n")
    ozet, riskli, W = wd.denetle([str(a), str(b), str(c), str(d)])
    turler = {(r["a"], r["b"]): r["tur"] for r in riskli}
    assert turler[("a.yml", "b.yml")] == "kesin" and turler[("a.yml", "c.yml")] == "olasi"
    assert ozet["kesin_cakisma"] == 1 and ozet["x_theirs"] == 1
    yol_a = next(w for w in W if w["ad"] == "a.yml")["yollar"]
    assert yol_a == ["data/x.json", "data/y"]                    # yorum ve yonlendirme ayiklandi


def test_ayni_grup_cakisma_sayilmaz(tmp_path):
    for ad in ("a", "b"):
        (tmp_path / f"{ad}.yml").write_text(f"name: {ad}\nconcurrency:\n  group: ortak\njobs:\n  j:\n    steps:\n      - run: git add data/x.json\n")
    ozet, riskli, _ = wd.denetle([str(tmp_path / "a.yml"), str(tmp_path / "b.yml")])
    assert ozet["kesin_cakisma"] == 0 and not riskli
