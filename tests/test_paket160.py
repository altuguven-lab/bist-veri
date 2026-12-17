import numpy as np
import pandas as pd

import p2_2x2 as T


def _veri(n=60):
    idx = pd.bdate_range("2026-07-01", periods=n)
    xu = pd.Series(np.linspace(100, 110, n), index=idx)
    C = pd.DataFrame({"X": np.linspace(50, 60, n), "Y": np.full(n, 20.0)}, index=idx)
    gf = pd.Series(0.001, index=idx)
    return idx, xu, C, gf


def test_sabit_pasif_maliyetsiz_formul():
    idx, xu, C, gf = _veri()
    a = T.sabit_pasif(xu, gf, 0, len(idx) - 1, w=0.0)
    assert abs(a[-1] - (1.001) ** (len(idx) - 1)) < 1e-9
    a1 = T.sabit_pasif(xu, gf, 0, len(idx) - 1, w=1.0)
    assert abs(a1[-1] - 1.1) < 1e-9


def test_sabit_secim_bos_sepette_xu_dolgu_ve_pasifle_ayni():
    idx, xu, C, gf = _veri()
    n = len(idx) - 1
    c, dolgu, _ = T.sabit_secim(C, xu, gf, [[]] * (n + 1), 0, n, w=0.3)
    a = T.sabit_pasif(xu, gf, 0, n, w=0.3)
    assert dolgu == n and np.allclose(c, a)                     # sepet hep bossa C = A


def test_sabit_secim_sepet_ve_maliyet():
    idx, xu, C, gf = _veri()
    n = len(idx) - 1
    tut = [["X"]] * 10 + [["Y"]] * (n + 1 - 10)
    c0, _, d0 = T.sabit_secim(C, xu, gf, tut, 0, n, w=0.5, yon=0.0)
    c1, _, d1 = T.sabit_secim(C, xu, gf, tut, 0, n, w=0.5, yon=0.01)
    assert d0 == d1 >= 1 and c1[-1] < c0[-1]
