"""paket99 (09.12): likidite panosu ve L1 olcumu - sentetik veriyle, ag yok."""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import likidite_pano as lp  # noqa: E402
import likidite_test as lt  # noqa: E402


def test_bilinen_gelecek_bilgisi_yok():
    s = pd.Series([1.0, 2.0, 3.0], index=pd.to_datetime(["2026-01-02", "2026-01-09", "2026-01-16"]))
    g = pd.DatetimeIndex(pd.to_datetime(["2026-01-09", "2026-01-16", "2026-01-23"]))
    h = lp.bilinen(s, 8, g)
    # 09.01 Cuma: 02.01 gozlemi 10.01'de yayimlanir -> henuz bilinmez
    assert np.isnan(h.iloc[0])
    assert h.iloc[1] == 1.0 and h.iloc[2] == 2.0


def test_toplam_bilinen_son_n_gozlem():
    idx = pd.date_range("2026-01-02", periods=6, freq="W-FRI")
    s = pd.Series([1, 2, 3, 4, 5, 6], index=idx, dtype=float)
    out = lp.toplam_bilinen(s, 0, idx, 4)
    assert np.isnan(out.iloc[2]) and out.iloc[3] == 10 and out.iloc[5] == 18


def test_zskor_kendi_haftasini_icermez():
    x = pd.Series(np.r_[np.zeros(150) + np.random.default_rng(1).normal(0, 1, 150), 10.0])
    z = lp.zskor(x)
    assert z.iloc[-1] == lp.Z_KIRP                 # asiri deger kirpilir; pencere kendi degerini icerseydi z daha kucuk olurdu
    assert z.iloc[:lp.Z_MIN].isna().all()


def test_rejim_esikleri():
    assert lp.rejim(0.5) == "GEVSEK" and lp.rejim(-0.5) == "SIKI" and lp.rejim(0.1) == "NOTR" and lp.rejim(np.nan) == "VERI_YOK"


def test_fred_csv():
    ham = "observation_date,WALCL\n2026-11-25,6500000\n2026-12-02,.\n"
    s = lp.fred_csv_coz(ham)
    assert len(s) == 1 and s.iloc[0] == 6500000


def test_fed_net_birimler():
    i = pd.to_datetime(["2026-11-25"])
    w = pd.Series([6_500_000.0], index=i)        # milyon -> 6500 milyar
    t = pd.Series([800_000.0], index=i)          # paket199: WTREGEN de milyon -> 800 milyar
    r = pd.Series([100.0], index=i)
    assert lp.fed_net(w, t, r).iloc[0] == 5600.0


def _sentetik_ham(n=400, tohum=3):
    rng = np.random.default_rng(tohum)
    cuma = pd.date_range("2018-01-05", periods=n, freq="W-FRI")
    gun = pd.bdate_range("2018-01-01", cuma[-1])
    rw = lambda k, ix: pd.Series(np.cumsum(rng.normal(0, 1, len(ix))) + 100, index=ix)  # noqa: E731
    return {"TP.APIFON4": rw(0, gun), "TP.PPIGBTL": rw(0, gun), "TP.HPBITABLO1.18": rw(0, cuma) + 1000,
            "TP.MKNETHAR.M7": pd.Series(rng.normal(0, 100, n), index=cuma), "TP.AB.TOPLAM": rw(0, cuma),
            "FED_NET": rw(0, cuma), "DX-Y.NYB": rw(0, gun), "^TNX": rw(0, gun) / 20}, cuma


def test_haftalik_tablo_bilesik_ve_rejim():
    ham, cuma = _sentetik_ham()
    df = lp.haftalik_tablo(ham, cuma)
    son = df.dropna(subset=["z_bilesik"]).iloc[-1]
    assert son["bilesen_sayisi"] == len(lp.BILESENLER)
    assert son["rejim"] in ("GEVSEK", "NOTR", "SIKI")
    # eksik kaynak: bilesik yine hesaplanir (>= 5 bilesen)
    ham2 = dict(ham)
    ham2.pop("FED_NET")
    df2 = lp.haftalik_tablo(ham2, cuma)
    assert df2["bilesen_sayisi"].max() == len(lp.BILESENLER) - 1 and df2["z_bilesik"].notna().any()


def test_yaz_ve_kayit_ekleme_degistirmez(tmp_path, monkeypatch):
    monkeypatch.setattr(lp, "CIKTI", str(tmp_path))
    ham, cuma = _sentetik_ham()
    df = lp.haftalik_tablo(ham, cuma)
    p = lp.yaz(df, ham, [], pd.Timestamp("2026-12-09 10:00"))
    k1 = json.load(open(tmp_path / "rejim_kayit.json"))
    p2 = dict(p, rejim="DEGISTI")
    k2 = lp.kayit_ekle(p2, str(tmp_path / "rejim_kayit.json"))
    assert len(k1) == 1 and len(k2) == 1 and k2[0]["rejim"] == p["rejim"]
    assert (tmp_path / "pano.md").read_text().startswith("# Likidite panosu")


def test_gunluk_carpan_cuma_kapanisinda():
    takvim = pd.bdate_range("2026-01-05", "2026-01-16")
    h = pd.Series({pd.Timestamp("2026-01-09"): "SIKI"})
    c = lt.gunluk_carpan(takvim, h)
    assert c[pd.Timestamp("2026-01-08")] == 1.0 and c[pd.Timestamp("2026-01-09")] == 0.5 and c[pd.Timestamp("2026-01-12")] == 0.5


def _xu(n=600, tohum=5):
    rng = np.random.default_rng(tohum)
    t = pd.bdate_range("2021-01-04", periods=n)
    c = pd.Series(100 * np.exp(np.cumsum(rng.normal(0.0003, 0.015, n))), index=t)
    return pd.DataFrame({"Open": c, "Close": c}), t


def test_overlay_carpansiz_p1_ile_ayni():
    import portfoy_kiyas as pk
    xu, t = _xu()
    gf = pd.Series(0.0004, index=t)
    a, _ = lt.overlay_nav(xu, 0, len(t) - 1, gf, 0.2, None)
    b = pk.p1(xu, 0, len(t) - 1, gf, 0.2)
    assert np.allclose(a.values, b.values)
    c1, _ = lt.overlay_nav(xu, 0, len(t) - 1, gf, 0.2, pd.Series(1.0, index=t))
    assert np.allclose(a.values, c1.values)


def test_degerlendir_ve_hukum_tipleri():
    xu, t = _xu(700)
    gf = pd.Series(0.0004, index=t)
    cuma = pd.date_range(t[0], t[-1], freq="W-FRI")
    h = pd.Series(np.where(np.arange(len(cuma)) % 7 == 0, "SIKI", "NOTR"), index=cuma)
    r = lt.degerlendir(xu, t, gf, 0.2, h, str(t[50].date()), str(t[-1].date()), np.random.default_rng(1))
    assert r["hukum"] in ("TARIHSEL_TEYIT", "KENAR_YOK", "KONTROLU_GECEMEDI", "VERI_YETERSIZ")
    assert r["siki_gun"] > 0 and r["P1"]["gun"] == r["L1"]["gun"]


def test_hukum_kurali():
    d = {"d_sharpe": 0.2, "d_azami_dusus_puan": 1.0}
    assert lt.hukum(d, 0.01, {"d_sharpe": 0.1}) == "TARIHSEL_TEYIT"
    assert lt.hukum(d, 0.01, {"d_sharpe": 0.3}) == "KONTROLU_GECEMEDI"
    assert lt.hukum(d, 0.2, {"d_sharpe": 0.1}) == "KENAR_YOK"
    assert lt.hukum(d, 0.08, {"d_sharpe": 0.1}, ileri=True) == "GECTI"
    assert lt.hukum(d, None, {"d_sharpe": 0.1}) == "VERI_YETERSIZ"


def test_onaysiz_calismaz(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "ON_KAYIT_LIKIDITE.md").write_text("**Durum:** TASLAK\n")
    assert lt.main() == 0
    assert "ONAYLANDI degil" in capsys.readouterr().out
