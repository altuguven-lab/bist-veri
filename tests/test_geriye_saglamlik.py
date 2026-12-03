"""geriye_saglamlik.py yardimci fonksiyon testleri (sentetik, ag yok)."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import geriye_saglamlik as gs  # noqa: E402


def test_uyeler_tarihte_nokta_zaman():
    u = {"2021-01-04": {"XU100": ["A", "B"]}, "2021-04-01": {"XU100": ["A", "C"]}, "ONCESI_2016-07-01": {"XU100": ["Z"]}}
    import datetime as dt
    assert gs.uyeler_tarihte(u, dt.date(2021, 3, 31)) == ["A", "B"]
    assert gs.uyeler_tarihte(u, dt.date(2021, 4, 1)) == ["A", "C"]
    assert gs.uyeler_tarihte(u, dt.date(2020, 1, 1)) == []


def test_ols_nw_bilinen_katsayi():
    rng = np.random.default_rng(1)
    X = rng.normal(size=(200, 2))
    y = 0.5 + 1.0 * X[:, 0] - 2.0 * X[:, 1] + rng.normal(scale=0.01, size=200)
    b, t = gs.ols_nw(y, X)
    assert abs(b[0] - 0.5) < 0.01 and abs(b[1] - 1.0) < 0.01 and abs(b[2] + 2.0) < 0.01 and t[0] > 50


def test_dsr_deneme_sayisi_artinca_duser():
    rng = np.random.default_rng(2)
    r = rng.normal(0.8, 3.0, 66)
    d1, d40 = gs.dsr(r, 2), gs.dsr(r, 40)
    assert d1["dsr"] >= d40["dsr"] and d40["sr0_esik"] > d1["sr0_esik"]


def test_bootstrap_sirali():
    lo, med, hi = gs.blok_bootstrap(np.r_[np.ones(30), np.zeros(30)], n=300)
    assert lo <= med <= hi and 0.3 < med < 0.7
