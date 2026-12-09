"""paket97 (09.12.2026): aday sinyal ailesi (A1-A4) ve defter esik bilgisi."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import aday_sinyaller as a  # noqa: E402
import arastirma_defteri as ad  # noqa: E402


def _panel(n_gun=900, n_s=20, ters=0.0, tohum=1):
    r = np.random.default_rng(tohum)
    idx = pd.bdate_range("2018-01-01", periods=n_gun)
    ret = r.normal(0, 0.02, (n_gun, n_s))
    if ters:                                    # 20 gunluk kumulatif getiriye karsi ortalama donus
        for t in range(21, n_gun):
            ret[t] -= ters * ret[t - 20:t].sum(axis=0) / 20
    C = pd.DataFrame(100 * np.exp(np.cumsum(ret, axis=0)), index=idx, columns=[f"S{i}" for i in range(n_s)])
    O = C.shift(1).fillna(C.iloc[0]) * (1 + r.normal(0, 0.002, C.shape))
    V = pd.DataFrame(r.lognormal(10, 0.3, C.shape), index=idx, columns=C.columns)
    return C, O, V


def test_donem_baslari_kesismez():
    C, O, _ = _panel()
    d = a.donem_baslari(C.index, "2018-03-01", "2021-06-30")
    assert all(b - a_ == a.K for a_, b in zip(d, d[1:])) and d[0] >= a.GERI


def test_a1_ters_donusu_yakalar_ve_rastgele_yakalamaz(monkeypatch):
    monkeypatch.setattr(a, "PLASEBO_N", 40)
    C, O, _ = _panel(ters=0.6)
    s, d = a.a1_degerlendir(C, O, "2018-03-01", "2021-06-30")
    assert s["birincil"]["ort"] > 0 and s["birincil"]["t"] > 2
    C2, O2, _ = _panel(ters=0.0, tohum=5)
    s2, _ = a.a1_degerlendir(C2, O2, "2018-03-01", "2021-06-30")
    assert s2["hukum"] in ("KENAR_YOK", "ZAYIF", "TERS")


def test_a1_maliyet_dusulur():
    C, O, _ = _panel()
    d = a.a1_donemleri(C, O, "2018-03-01", "2019-06-30")
    x = d[0]
    ham = np.mean([O[s].iloc[O.index.get_loc(pd.Timestamp(x["tarih"])) + 1 + a.K] / O[s].iloc[O.index.get_loc(pd.Timestamp(x["tarih"])) + 1] - 1 for s in x["secilen"]])
    assert abs(x["strateji"] - (ham - a.MALIYET)) < 1e-12


def test_stop_tetiklenince_erken_cikar():
    idx = pd.bdate_range("2020-01-01", periods=60)
    c = pd.Series(100.0, index=idx)
    c.iloc[30:] = 80.0                           # sert dusus
    o = c.copy()
    t = 25
    x = a.stoplu_getiri(c, o, t, o.iloc[t + 1])
    assert abs(x - (80 / 100 - 1)) < 1e-9        # 31. gun acilisinda cikis
    c2 = pd.Series(100.0, index=idx)
    assert a.stoplu_getiri(c2, c2, t, 100.0) == 0.0


def test_a3_olay_kosulu_ve_tekillik():
    C, O, V = _panel(n_gun=300, n_s=3)
    V.iloc[120, 0] = V.iloc[60:120, 0].mean() * 5           # hacim soku, fiyat sakin
    V.iloc[123, 0] = V.iloc[60:120, 0].mean() * 5           # 10 seans icinde ikinci -> sayilmaz
    C.iloc[120, 0] = C.iloc[119, 0]
    olay = a.a3_olaylari(C, O, V, "2018-03-01", "2018-12-31")
    s0 = [o for o in olay if o["sembol"] == "S0" and o["tarih"] in (C.index[120].strftime("%Y-%m-%d"), C.index[123].strftime("%Y-%m-%d"))]
    assert len(s0) == 1


def test_gun_kumeli_ayni_gunu_tek_sayar():
    o = [{"tarih": "2020-01-02", "fark": 0.01}, {"tarih": "2020-01-02", "fark": 0.03}] + \
        [{"tarih": f"2020-02-{i:02d}", "fark": 0.0} for i in range(1, 10)]
    g = a.gun_kumeli(o)
    assert g["gun"] == 10 and g["olay"] == 11


def test_hukum_esikleri():
    assert a.hukum(2.5, 0.01) == "TARIHSEL_TEYIT"
    assert a.hukum(2.5, 0.01, plasebo_gecti=False) == "ZAYIF"
    assert a.hukum(-2.3, -0.01) == "TERS"
    assert a.hukum(None, None) == "VERI_YETERSIZ"


def test_cvar_ve_bootstrap():
    x = np.arange(100) / 100 - 0.5
    assert abs(a.cvar(x) - np.mean(np.sort(x)[:5])) < 1e-12
    assert a.blok_bootstrap_fark(x + 0.1, x, a.cvar)[0] > 0


def test_defter_esik():
    assert ad.duzeltilmis_esik(130) == 3.36 and ad.duzeltilmis_esik(4) == 2.24


def test_a3_hacmi_eksik_sembol_hata_vermez():
    C, O, V = _panel(n_gun=300, n_s=3)
    V = V.drop(columns=["S1"])
    a.a3_olaylari(C, O, V, "2018-03-01", "2018-12-31")
