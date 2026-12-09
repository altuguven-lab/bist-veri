"""paket101 (09.12): toparlanma betimlemesi - dusus donemi tespiti."""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import toparlanma_betimleme as tb  # noqa: E402


def test_dusus_donemleri():
    t = pd.bdate_range("2026-01-01", periods=12)
    c = pd.Series([100, 105, 95, 88, 90, 110, 108, 100, 92, 93, 94, 95], index=t, dtype=float)
    d = tb.dusus_donemleri(c)
    assert d == [(t[1], t[3]), (t[5], t[8])]          # ikinci donem acik kaldi ama esigi gecti (%-16,4)
    assert tb.dusus_donemleri(pd.Series([100, 95, 99, 101], index=t[:4], dtype=float)) == []


def test_pencere_ozeti():
    t = pd.bdate_range("2026-01-01", periods=30)
    c = pd.Series(range(100, 130), index=t, dtype=float)
    nav = pd.Series(1.0, index=t)
    w = pd.Series(0.5, index=t)
    p = tb.pencere_ozeti(c, {"P1": nav}, {"P1": w}, t[0], 20)
    assert p["gun"] == 20 and p["XU030_pct"] == 20.0 and p["P1_pct"] == 0.0 and p["P1_ort_hisse"] == 0.5
