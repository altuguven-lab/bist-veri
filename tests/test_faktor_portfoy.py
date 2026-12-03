"""faktor_portfoy.py kural testleri (sentetik, ag yok)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import faktor_portfoy as fp  # noqa: E402


def _veri():
    ev = ["B1", "B2", "B3", "H1", "H2", "H3", "S1", "S2", "S3", "S4", "S5", "S6", "S7"]
    sek = {"B1": "Banka", "B2": "Banka", "B3": "Banka", "H1": "Holding", "H2": "Holding", "H3": "Holding"}
    sek.update({f"S{i}": f"Sek{i}" for i in range(1, 8)})
    T = {s: {"ek_olculer": {"roe_usd": 30 - i, "norm_fk_usd": 3 + i, "pddd_roe": 3 + i, "kazanc_getirisi": 12.0},
             "kalite_kar_usd": True, "kalite_ozkaynak_usd": True} for i, s in enumerate(ev)}
    idx = pd.bdate_range("2025-01-01", periods=300)
    P = pd.DataFrame({s: np.linspace(100, 100 + 50 - 3 * i, 300) for i, s in enumerate(ev)}, index=idx)
    return ev, sek, T, P


def test_sektor_ve_banka_holding_siniri():
    ev, sek, T, P = _veri()
    df, sec, _ = fp.secim(T, ev, P, sek)
    assert len(sec) == fp.N_HISSE
    s = [sek[x] for x in sec]
    assert s.count("Banka") <= 2 and s.count("Holding") <= 2 and sum(x in ("Banka", "Holding") for x in s) <= 4


def test_eksik_faktor_secilmez_ve_haric():
    ev, sek, T, P = _veri()
    T["B1"]["ek_olculer"]["roe_usd"] = None
    _, sec, _ = fp.secim(T, ev, P, sek, haric={"S1"})
    assert "B1" not in sec and "S1" not in sec


def test_hisse_orani_formulu(monkeypatch):
    ev, sek, T, P = _veri()
    monkeypatch.setattr(fp, "oku", lambda yol: {"ozet": {"reel_faiz": {"ex_ante_reel_faiz_pct": 14.5}}})
    xu = pd.Series(np.exp(np.cumsum(np.r_[np.zeros(1), np.full(899, 0.0)])), index=pd.bdate_range("2023-12-04", periods=900))
    o = fp.hisse_orani(T, ev, xu * 100)
    assert abs(o["prim"] - (12.0 - 14.5)) < 1e-9
    assert abs(o["taban"] - (0.60 + 0.08 * -2.5)) < 1e-9
    assert 0.2 <= o["hisse_orani"] <= 1.0


def test_momentum_skora_girmez():
    # 02.12 (paket68): fiyat serisi degisse de (momentum degisir) secim ve skor ayni kalmali
    ev, sek, T, P = _veri()
    df1, sec1, _ = fp.secim(T, ev, P, sek)
    P2 = P.copy()
    P2[ev[0]] = np.linspace(200, 50, len(P2))      # ilk hissenin 12-1 ay getirisi cok negatif
    df2, sec2, _ = fp.secim(T, ev, P2, sek)
    assert sec1 == sec2 and np.allclose(df1["skor"].sort_index(), df2["skor"].sort_index())
    assert "M" not in df1.columns


def test_evren100_listesi():
    # 03.12 (paket71): BIST 100 uyeleri config/bist100_uyeler.txt'den (yorum satirlari haric)
    kok = os.path.join(os.path.dirname(__file__), "..")
    eski = os.getcwd()
    os.chdir(kok)
    try:
        ev = fp.evren100()
    finally:
        os.chdir(eski)
    assert len(ev) == 100 and all(not x.startswith("#") for x in ev)
