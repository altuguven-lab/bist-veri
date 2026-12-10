"""paket107 (10.12): nokta-zaman hayatta kalma duyarliligi - sentetik."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sagkalim_pit_duyarlilik as sp  # noqa: E402


def test_kod_haritasi_zincir():
    h = sp.yeni_kod_haritasi([("2020-01-01", "A", "B", "x"), ("2021-01-01", "B", "C", "y")])
    assert h["A"] == "C" and h["B"] == "C"


def test_uyelik_maskesi_ve_ew():
    g = pd.bdate_range("2026-03-25", "2026-04-10")
    m = sp.uyelik_maskesi(g, {"2026Q1": {"uyeler": ["X"]}, "2026Q2": {"uyeler": ["Y"]}}, ["X", "Y"])
    assert m.loc["2026-03-31", "X"] and not m.loc["2026-04-01", "X"] and m.loc["2026-04-01", "Y"]
    R = pd.DataFrame({"X": 0.01, "Y": 0.02}, index=g)
    e = sp.ew_getiri(R, m)
    assert abs(e.loc["2026-03-31"] - 0.01) < 1e-12 and abs(e.loc["2026-04-02"] - 0.02) < 1e-12


def test_secim_testi_yon():
    g = pd.bdate_range("2025-01-01", periods=400)
    rng = np.random.default_rng(0)
    P = pd.DataFrame({f"S{i}": 100 * np.exp(np.cumsum(rng.normal(0, 0.01, 400))) for i in range(30)}, index=g)
    m = pd.DataFrame(True, index=g, columns=P.columns)
    x, boy = sp.secim_testi(P, m, 20, 0, 10, 0.2, -1)
    assert len(x) > 10 and boy == 30
    assert abs(x.mean() + 0.25) < 1.0          # rastgele yuruyuste fazla getiri ~ -maliyet
