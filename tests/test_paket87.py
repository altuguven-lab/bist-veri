"""paket87 (08.12.2026): H10d uc olay fiyat dogrulamasi."""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import uc_olay_dogrulama as uo  # noqa: E402


def test_bolumler_cakisan_olaylari_birlestirir():
    U = [{"kod": "R", "tarih": "2026-10-09", "getiri": -56}, {"kod": "R", "tarih": "2026-10-22", "getiri": -61},
         {"kod": "R", "tarih": "2026-12-20", "getiri": -55}, {"kod": "S", "tarih": "2026-10-10", "getiri": 60}]
    B = uo.bolumler(U)
    assert [(b["kod"], len(b["olaylar"])) for b in B] == [("R", 2), ("R", 1), ("S", 1)]


def _yol(degisim, bas="2026-09-01"):
    idx = pd.bdate_range(bas, periods=len(degisim) + 1)
    c = [100.0]
    for d in degisim:
        c.append(c[-1] * (1 + d / 100))
    P = pd.DataFrame({"Open": [100.0] + c[:-1], "Close": c, "High": c, "Low": c, "Volume": 1000}, index=idx)
    return P


def test_taban_serisi_ve_marj_disi():
    P = _yol([-10] * 12)
    x = {"kod": "R", "tarih": str(P.index[1].date()), "getiri": round((P["Close"].iat[10] / P["Open"].iat[1] - 1) * 100, 3)}
    f = uo.olay_fiyat(x, P, {}, {})
    assert f["taban_gun"] >= 9 and not f["marj_disi"] and abs(f["fark_puan"]) < 0.01
    assert uo.siniflandir(x, f, False, []) == "TABAN_SERISI"
    assert uo.siniflandir(x, f, True, []) == "FON_KRIZI_COKUSU"
    P2 = _yol([10] * 5 + [40] + [10] * 6)
    x2 = {"kod": "S", "tarih": str(P2.index[1].date()), "getiri": round((P2["Close"].iat[10] / P2["Open"].iat[1] - 1) * 100, 3)}
    f2 = uo.olay_fiyat(x2, P2, {}, {})
    assert f2["marj_disi"] and uo.siniflandir(x2, f2, False, []) == "VERI_SUPHELI"
    f3 = uo.olay_fiyat(x2, P2, {str(P2.index[6].date()): 0.5}, {})
    assert uo.siniflandir(x2, f3, False, []) == "YAPAY_BOLUNME"
