import numpy as np
import pandas as pd

import ardisik_karar as ak
import sifir_etki as S


def test_karar_dizisi_ve_carpan():
    p = ak.PLANLAR["H2_ILERI"]
    yuksek = [(10.0, True)] * len(p["bakislar"])
    assert S.karar_dizisi("H2_ILERI", yuksek)[0] == "ERKEN_GECTI"
    assert S.karar_dizisi("H2_ILERI", [(10.0, False)] * len(p["bakislar"]))[0] != "ERKEN_GECTI"   # ek kosul yoksa gecis yok
    sinir_ilk = ak.plan_sinirlari("H2_ILERI")[0]
    y = [(sinir_ilk + 0.1, True)] + [(0.0, True)] * (len(p["bakislar"]) - 1)
    assert S.karar_dizisi("H2_ILERI", y)[0] == "ERKEN_GECTI" and S.karar_dizisi("H2_ILERI", y, 1.2)[0] != "ERKEN_GECTI"


def test_kalibre_hedefe_iner():
    rng = np.random.default_rng(0)
    n = len(ak.PLANLAR["H2_ILERI"]["bakislar"])
    yollar = [[(float(z), True) for z in np.cumsum(rng.standard_normal(n) * 1.4) / np.sqrt(np.arange(1, n + 1))] for _ in range(3000)]
    k = S.kalibre("H2_ILERI", yollar)
    assert k["carpan"] > 1.0 and k["oran"] <= ak.PLANLAR["H2_ILERI"]["alfa"] + 1e-9


def test_aday_matrisleri_sentetik():
    idx = pd.bdate_range("2025-01-01", periods=80)
    rng = np.random.default_rng(1)
    C = pd.DataFrame(100 * np.exp(np.cumsum(rng.standard_normal((80, 30)) * 0.02, axis=0)), index=idx)
    O = C.shift(1).fillna(C)
    R, F = S.aday_matrisleri(C, O)
    assert F[S.RS:].sum(axis=1).min() >= 5 and np.isnan(R[-S.H:]).all()
    v = S.aday_gun_farki(R, F, 30, 3, rng)
    assert v is not None


def test_h2_z_secenekleri():
    vals, kume = [1.0, 2.0, -1.0, 0.5, 0.2, 0.1], [0, 0, 1, 2, 5, 6]
    assert S.h2_z(vals, kume, "gun_kume")[1] is not None
    assert S.h2_z(vals, kume, "hafta_kume")[0] == np.mean(vals)


def test_ek1_taslakken_plan_degismez():
    assert ak.ek1_onayli() is False or ak.PLANLAR["P2"]["alfa"] == 0.0125
    if not ak.ek1_onayli():
        assert ak.PLANLAR["P2"]["alfa"] == 0.05 and "carpan" not in ak.PLANLAR["H2_ILERI"]


def test_ek1_esikleri(monkeypatch):
    monkeypatch.setitem(ak.PLANLAR, "H2_ILERI", {**ak.PLANLAR["H2_ILERI"], "carpan": 1.138})
    monkeypatch.setattr(ak, "_SINIR", {})
    s = ak.plan_sinirlari("H2_ILERI")
    assert abs(s[-1] - 2.834) < 0.02
    monkeypatch.setattr(ak, "_SINIR", {})


def test_p5_p8_ardisik_disi():
    import portfoy_kiyas as pk
    idx = pd.bdate_range("2026-12-01", periods=45)
    nav = pd.Series(np.linspace(1, 1.1, 45), index=idx)
    r = pk.ardisik_durum(nav, nav * 0.99, None, kol="P5")
    assert r["onayli"] is False and "kapsami disi" in r["not"]
