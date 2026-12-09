"""paket99 (09.12): Asama 2 bulgulari K1, K2, H1, P1/P2 bilgi satirlari, P5 kapasite."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import alarm_karne as ak  # noqa: E402
import portfoy_kiyas as pk  # noqa: E402


def _r(o3, o5, o10, t=3.0):
    oz = lambda o: {"n": 100, "ort": o, "t_kume": t, "p": 0.001}  # noqa: E731
    return {"yon": "YUKARI", "net_T3": oz(o3), "net_T5": oz(o5), "net_T10": oz(o10), "yon_T3": oz(o3), "yon_T5": oz(o5),
            "rejim_donem": {}}


def test_k2_kaliteli_icin_t10_pozitif_olmali():
    anl = {("X", 3): True, ("X", 5): True}
    assert ak.hukum(_r(0.5, 0.6, 0.4), anl, anl, "X")[0] == "KALITELI"
    h, g = ak.hukum(_r(0.5, 0.6, -0.1), anl, anl, "X")
    assert h == "ADAY" and "T+10" in g
    assert ak.hukum(_r(0.5, 0.6, None), anl, anl, "X")[0] == "ADAY"


def test_k1_cikis_maliyeti_kaynakta():
    src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "alarm_karne.py"), encoding="utf-8").read()
    assert 'r[f"net_T{h}"] = round(-rel - MALIYET_PCT / 2, 3)' in src


def test_h1_t_dagilimi():
    assert abs(ak.t_dagilim_p(2.228, 10) - 0.025) < 0.001
    assert abs(ak.t_dagilim_p(1.96, 10000) - 0.025) < 0.001
    assert ak.t_dagilim_p(None, 10) is None and ak.t_dagilim_p(2.0, 0) is None


def test_guc_bilgisi_durumlari():
    rng = np.random.default_rng(0)
    kisa = rng.normal(0, 1.0, 60)                       # gunluk % fark, 60 gun: guc yok
    b = pk.guc_bilgisi(kisa, {"t": 0.3})
    assert b["olcum_durumu"] == "OLCULEMEDI" and b["mde_yillik_puan"] > 5 and not b["aile_esigini_gecer"]
    uzun = rng.normal(0, 0.01, 3000)                    # cok dusuk oynaklik: GA dar -> FARK_YOK
    assert pk.guc_bilgisi(uzun)["olcum_durumu"] == "FARK_YOK"
    pozitif = rng.normal(0.2, 0.1, 500)
    assert pk.guc_bilgisi(pozitif)["olcum_durumu"] == "FARK_VAR"


def test_hukum_bekliyor_bilgi_tasir():
    t = pd.bdate_range("2026-01-01", periods=30)
    a = pd.Series(np.linspace(1, 1.1, 30), index=t)
    b = pd.Series(np.linspace(1, 1.05, 30), index=t)
    h = pk.hukum(a, b)
    assert h["hukum"] == "BEKLIYOR" and "bilgi" in h


def test_p2_kapasite_reddi_sayilir():
    t = pd.bdate_range("2026-01-05", periods=20)
    semb = [f"S{i}" for i in range(7)]
    C = pd.DataFrame(100.0, index=t, columns=semb)
    O = C.copy()
    gf = pd.Series(0.0, index=t)
    alarm = pd.DataFrame({"sembol": semb, "sinyal": ["P1_AL"] * 7, "taban_gun": [str(t[1].date())] * 7,
                          "zaman_utc": [f"2026-01-06T0{i}:00" for i in range(7)], "karar": ["AL"] * 7})
    red = []
    pk.p2(alarm, C, O, t, gf, 0, len(t) - 1, {s: s for s in semb}, red=red)
    assert red.count("maks_pozisyon") == 2
