import numpy as np
import pandas as pd

import p2_karar_tablosu as T
import portfoy_kiyas as pk


def _veri():
    g = pd.bdate_range("2026-01-01", periods=80)
    rng = np.random.default_rng(4)
    kod = ["AAA", "BBB", "CCC"]
    C = pd.DataFrame({k: 100 * np.exp(np.cumsum(rng.normal(0.001, 0.02, len(g)))) for k in kod}, index=g)
    O = C.shift(1).fillna(C)
    xu = pd.DataFrame({"Close": 100 * np.exp(np.cumsum(rng.normal(0, 0.01, len(g))))}, index=g)
    gf = pd.Series(0.0015, index=g)
    rows = []
    for j in range(5, 70, 7):
        rows.append({"sembol": kod[j % 3], "sinyal": "P1_AL", "taban_gun": str(g[j].date()), "zaman_utc": f"{g[j].date()}T10:00",
                     "karar": "AL"})
    return pd.DataFrame(rows), C, O, xu, g, gf, {k: k for k in kod}


def test_tablo_alanlari_ve_maliyet_sirasi():
    a, C, O, xu, g, gf, sek = _veri()
    t = T.tablo(pk, a, C, O, xu, g, gf, 1, len(g) - 1, sek)
    for k in ("P2a", "P2b"):
        v = t[k]
        assert v["olgun_seans"] == len(g) - 2 and v["gereken_seans"] == pk.MIN_GUN_HUKUM
        assert 0 <= v["ort_hisse_maruziyeti_pct"] <= 100
        m = v["maliyet_duyarliligi_toplam_pct"]
        assert m["sifir"] >= m["baz"] >= m["iki_kat"]
        assert v["nakit_katkisi_puan"] > 0
    assert pk.YON_MALIYET == 0.00125                                # global geri yuklendi


def test_p1e_tam_nakit_faiz_kadar():
    g = pd.bdate_range("2026-01-01", periods=11)
    xu = pd.Series(np.linspace(100, 120, 11), index=g)
    gf = pd.Series(0.001, index=g)
    n = T._p1e(xu, [0.0] * 11, gf, 0, 10, 0.00125)
    assert abs(n.iat[-1] - 1.001 ** 10) < 1e-12


def test_p1e_maliyet_gerceklesen_agirliktan():
    import p2_ayristirma as A
    g = pd.bdate_range("2026-01-01", periods=4)
    xu = pd.Series([100.0, 150.0, 150.0, 150.0], index=g)          # ilk gun +%50: hedef sabitken agirlik kayar
    gf = pd.Series(0.0, index=g)
    m = [0.5, 0.5, 0.5, 0.5]
    n0 = A.esit_maruziyet(xu, gf, m, 0, 3, 0.0)
    n1 = A.esit_maruziyet(xu, gf, m, 0, 3, 0.01)
    # ilk gun: h=0 (baslangic nakit) -> hedef 0.5'e gecis maliyeti; ikinci gun kayma (0.6 -> 0.5) maliyeti
    assert n1[-1] < n0[-1]
    eski = [1.0]
    r = xu.pct_change().values
    for i in range(1, 4):
        eski.append(eski[-1] * (1 + m[i - 1] * r[i] + (1 - m[i - 1]) * gf.iat[i - 1]))
    assert abs(n0[-1] - eski[-1]) < 1e-12                            # maliyetsiz = eski gunluk dengeli formul
