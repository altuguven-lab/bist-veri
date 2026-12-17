import numpy as np
import pandas as pd

import sifir_etki as S
import sifir_etki_aday as SA


def _panel(T=700, n=40, seed=0):
    rng = np.random.default_rng(seed)
    idx = pd.bdate_range("2019-01-01", periods=T)
    cols = [f"S{i}" for i in range(n)]
    C = pd.DataFrame(100 * np.exp(np.cumsum(rng.standard_normal((T, n)) * 0.02, 0)), index=idx, columns=cols)
    O = C.shift(1).fillna(C) * (1 + rng.standard_normal((T, n)) * 0.002)
    V = pd.DataFrame(rng.uniform(1e5, 1e6, (T, n)), index=idx, columns=cols)
    uy = {"donemler": {f"{y}Q{q}": {"uyeler": cols} for y in (2019, 2020, 2021) for q in (1, 2, 3, 4)}}
    sek = {c: f"G{i % 5}" for i, c in enumerate(cols)}
    return O, C, V, uy, sek


def test_matrisler_ve_null_guc():
    O, C, V, uy, sek = _panel()
    M = SA.matrisler(O, C, V, uy, sek)
    assert M["F"].sum() > 0 and np.isfinite(M["Fk"][M["havuz"]]).all()
    rng = np.random.default_rng(1)
    gun = [d for d in range(SA.RS, len(C) - SA.H) if M["F"][d].sum() >= 3]
    PL = SA.plasebo_havuzu(M, gun, rng)
    muF = float(np.nanmean(np.where(M["F"], M["Fk"], np.nan)[gun]))
    muH = float(np.nanmean(np.where(M["havuz"], M["Fk"], np.nan)[gun]))
    s0 = SA.simule(M, gun, PL, muF, muH, 0.0, 120, rng, S.karar_dizisi)
    s3 = SA.simule(M, gun, PL, muF, muH, 4.0, 120, rng, S.karar_dizisi)
    g0 = sum(d in ("ERKEN_GECTI", "SON_GECTI") for d, _ in s0) / len(s0)
    g3 = sum(d in ("ERKEN_GECTI", "SON_GECTI") for d, _ in s3) / len(s3)
    assert g0 <= 0.08 and g3 > g0


def test_cikis_bilanco_isaret():
    import pandas as pd
    import cikis_bilanco as CB
    d = pd.DataFrame({"sinyal": ["ACIL_CIK"] * 6, "taban_gun": [f"2026-11-0{i}" for i in range(1, 7)],
                      **{f"rel_T{h}": [-2, -2, -2, 1, -2, -2] for h in CB.UFUK}, **{f"net_T{h}": [1.9] * 6 for h in CB.UFUK}})
    b = CB.bilanco(d.astype(str))
    x = b["ACIL_CIK"]["T5"]
    assert x["onlenen"] > x["kacirilan"] and x["net_brut"] == round((10 - 1) / 6, 3) and x["isabet"] == round(5 / 6, 3)


def test_2x2_maliyetsiz_alan():
    import p2_2x2 as T
    idx = pd.bdate_range("2026-07-01", periods=40)
    xu = pd.Series(np.linspace(100, 104, 40), index=idx)
    C = pd.DataFrame({"X": np.linspace(50, 55, 40)}, index=idx)
    gf = pd.Series(0.001, index=idx)
    c0, _, _ = T.sabit_secim(C, xu, gf, [["X"]] * 40, 0, 39, w=0.3, yon=0.0)
    c1, _, _ = T.sabit_secim(C, xu, gf, [["X"]] * 40, 0, 39, w=0.3, yon=0.01)
    assert c0[-1] >= c1[-1]


def test_takvim_zamanli_null_ve_guc(monkeypatch):
    monkeypatch.setattr(SA, "TK_N", [60])
    monkeypatch.setattr(SA, "DELTA", [0.0, 6.0])
    monkeypatch.setattr(SA, "PL_HAVUZ", 100)
    monkeypatch.setattr(SA, "PL_TEKRAR", 100)
    O, C, V, uy, sek = _panel(T=900, n=40, seed=3)
    M = SA.matrisler(O, C, V, uy, sek)
    gun = [d for d in range(SA.RS, len(C) - SA.H) if M["F"][d].sum() >= 3]
    muF = float(M["REL"][gun][M["F"][gun]].mean())
    muH = float(M["REL"][gun][M["havuz"][gun]].mean())
    r = SA.takvim_sim(M, gun, muF, muH, np.random.default_rng(2), n_yol=80)
    assert r["0.0"]["N60_beyhudesiz"] <= 0.1 and r["6.0"]["N60_beyhudesiz"] > r["0.0"]["N60_beyhudesiz"]


def test_aday_takvim_olcum_sentetik():
    import aday_tablosu as A
    gun = [f"2026-12-{d:02d}" for d in range(1, 29)]
    seri = {g: {"X": (100.0 + i, 101.0 + i, 1e6), "Y": (50.0, 50.0, 1e6)} for i, g in enumerate(gun)}
    kay = {gun[2]: {"gun": gun[2], "arastir": ["X"], "satirlar": [{"kod": "X", "neden": "", "C": 0}, {"kod": "Y", "neden": "", "C": 0}],
                    "uretim_utc": gun[2] + "T17:37"}}
    r = A.takvim_olcum(kay, seri, {"X": "s", "Y": "s"}, yz={gun[2]: gun[2] + "T17:37"})
    assert r["aktif_gun"] == A.H and r["ort_gunluk_pct"] > 0


def test_aday_takvim_plani_beyhudesiz():
    import ardisik_karar as ak
    p = ak.PLANLAR["ADAY_TAKVIM"]
    assert p["N"] == 250 and p["beyhude"] is False and p["bakislar"] == [83, 125, 167, 208, 250]
    r = ak.test_karari("ADAY_TAKVIM", -3.0, 83)
    assert r.get("durum") != "BEYHUDE"


def test_aday_takvim_plasebo_sentetik():
    import aday_tablosu as A
    gun = [f"2026-11-{d:02d}" for d in range(1, 29)] + [f"2026-12-{d:02d}" for d in range(1, 29)]
    seri = {g: {k: (100.0 + (i if k == "X" else 0), 100.5 + (i if k == "X" else 0), 1e6) for k in ("X", "Y", "Z", "W")} for i, g in enumerate(gun)}
    sek = {k: "s" for k in "XYZW"}
    satir = [{"kod": k, "neden": "", "C": 0} for k in "XYZW"]
    kay = {gun[i]: {"gun": gun[i], "arastir": ["X"], "satirlar": satir, "uretim_utc": gun[i] + "T17:37"} for i in range(2, 30, 3)}
    yz = {g: g + "T17:37" for g in kay}
    tk = A.takvim_olcum(kay, seri, sek, yz=yz)
    p = A.takvim_plasebo(tk["_girisler"], seri, sek, tk["ort_gunluk_pct"], n=200)
    assert tk["aktif_gun"] > 20 and p is not None and p < 0.5
