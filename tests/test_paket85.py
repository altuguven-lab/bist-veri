"""paket85 (07.12.2026): kesif raporlari - P2 ayristirma, H10d duyarlilik, eventId izleme."""
import datetime as dt
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import h10d_duyarlilik as hd  # noqa: E402
import p2_ayristirma as pa  # noqa: E402
import portfoy_kiyas as pk  # noqa: E402
import sinyal_izleme as si  # noqa: E402


def _piyasa():
    idx = pd.bdate_range("2026-07-01", periods=60)
    r = np.random.default_rng(3)
    C = pd.DataFrame({s: 10 * np.cumprod(1 + r.normal(0, 0.02, 60)) for s in ("AAAA", "BBBB", "CCCC")}, index=idx)
    O = C.shift(1).bfill()
    gf = pd.Series(0.001, index=idx)
    alarm = pd.DataFrame({"sembol": ["AAAA", "BBBB", "AAAA"], "sinyal": ["P3_SKOR_AL", "P2_ADAY", "ACIL_CIK"],
                          "taban_gun": [str(idx[5].date()), str(idx[8].date()), str(idx[12].date())],
                          "zaman_utc": ["1", "2", "3"], "karar": ["AL", "?", "?"]})
    return C, O, gf, alarm, idx


def test_maruziyet_kaydi_nav_degistirmez():
    C, O, gf, alarm, idx = _piyasa()
    n1, _ = pk.p2(alarm, C, O, idx, gf, 1, 59, {})
    m = []
    n2, _ = pk.p2(alarm, C, O, idx, gf, 1, 59, {}, maruz=m)
    assert np.allclose(n1.values, n2.values) and len(m) == 59 and max(m) > 0 and min(m) >= 0


def test_esit_maruziyet_sifir_ise_nakit():
    idx = pd.bdate_range("2026-01-01", periods=5)
    xu = pd.Series([100, 110, 90, 95, 99.0], index=idx)
    gf = pd.Series(0.01, index=idx)
    eq = pa.esit_maruziyet(xu, gf, [0, 0, 0, 0, 0], 0, 4)
    assert np.isclose(eq[-1], 1.01 ** 4)


def test_h10d_ayni_kod_tekil_ve_kirp():
    gun = [str(d.date()) for d in pd.bdate_range("2023-11-01", periods=30)]
    D = pd.DataFrame({"tarih": [gun[0], gun[2], gun[20], gun[0]], "kod": ["SAMAT", "SAMAT", "SAMAT", "XXXX"],
                      "h10d": [1.0, 2.0, 3.0, 4.0], "h10e": [100.0, 120.0, 1.0, 0.0]})
    T = hd.ayni_kod_tekil(D)
    assert sorted(T["h10d"]) == [1.0, 3.0, 4.0]          # 2 gun sonraki tekrar atildi, 20 gun sonraki kaldi
    K = hd.kirp(pd.DataFrame({"h10d": list(range(100)) + [10000.0], "h10e": [0.0] * 101}))
    assert K["h10d"].max() < 10000


def test_izleme_bar_bitis_ve_ozet():
    r = {"eventId": "THYAO|15|P3_SKOR_AL|2026-12-07T11:00:00Z", "interval": "15"}
    assert si.bar_bitis(r) == dt.datetime(2026, 12, 7, 11, 15, tzinfo=dt.timezone.utc)
    o = si.ozet([10, 20, 30, None])
    assert o["n"] == 3 and o["medyan"] == 20
