"""paket212: dip_swing.py - kural, dolum, portfoy muhasebesi ve hukum kapilari (sentetik veri)."""
import json

import numpy as np
import pandas as pd

import dip_swing as d


def _panel(getiri, bas="2015-10-01"):
    """getiri: (T, K) gunluk kapanis getirisi. Acilis = onceki kapanis."""
    T, K = getiri.shape
    idx, kol = pd.bdate_range(bas, periods=T), [f"H{i}" for i in range(K)]
    C = pd.DataFrame(100 * np.cumprod(1 + getiri, axis=0), index=idx, columns=kol)
    O = C.shift(1).fillna(100.0)
    return O, np.maximum(O, C), C, pd.DataFrame(True, index=idx, columns=kol)


def _rastgele(T, K, tohum, donus=0.0):
    g = np.random.default_rng(tohum).normal(0.0005, 0.02, (T, K))
    if donus:                                             # son 14 gunu cok dusen hisseye sonraki gunlerde prim
        for t in range(15, T):
            g[t] += donus * (g[t - 14:t].sum(axis=0) < -0.10)
    return g


def test_kural_ve_ertesi_acilis():
    g = np.r_[np.tile([0.002, -0.002], 40), np.full(20, -0.02), np.full(60, 0.02)][:, None]
    O, H, C, u = _panel(g, "2016-01-04")
    L = d.islemler(O, H, C, u, "2016-01-04", "2021-07-30")
    r = d.rsi(C["H0"]).values
    k, s, e, x, neden, bitti = L[0]
    assert r[s - 1] < 30 <= r[s] and e == s + 1 and neden == "ASIRI_ALIM" and not bitti
    assert r[x - 1] >= 70 and (r[e:x - 1] < 70).all()     # esik gorulen kapanistan SONRAKI acilis
    u.iloc[s] = False                                     # sinyal gunu uye degilse alim yok
    assert not [i for i in d.islemler(O, H, C, u, "2016-01-04", "2021-07-30") if i[1] == s]


def test_taban_kilidinde_satilamaz_tavanda_alinamaz():
    g = np.r_[np.tile([0.002, -0.002], 40), np.full(20, -0.02), np.full(9, 0.015), np.full(12, -0.02), np.full(30, 0.0)][:, None]
    O, H, C, u = _panel(g, "2016-01-04")
    k, s, e, x, neden, _ = d.islemler(O, H, C, u, "2016-01-04", "2021-07-30")[0]
    assert neden == "BASARISIZ"
    O2, H2 = O.copy(), H.copy()
    O2.iloc[x], H2.iloc[x] = C.iloc[x - 1] * 0.90, C.iloc[x - 1] * 0.90
    assert d.islemler(O2, H2, C, u, "2016-01-04", "2021-07-30")[0][3] == x + 1
    O3 = O.copy()
    O3.iloc[e] = C.iloc[s] * 1.10
    assert not [i for i in d.islemler(O3, H, C, u, "2016-01-04", "2021-07-30") if i[1] == s]


def test_portfoy_muhasebesi():
    T = 40
    O, H, C, _ = _panel(np.zeros((T, 2)))
    R, _ = d.getiri_matrisi(O, C)
    R["H0"] = 0.01
    nakit, evren = np.full(T, 0.001), np.full(T, 0.002)
    a, secim, nk, oran = d.portfoy([("H0", 4, 5, 15, "SURE", False)], R, C, O, evren, nakit)
    assert list(a) == list(range(5, 16)) and np.allclose(oran[:10], 1 / 20)
    assert np.isclose(secim[1], (0.01 - 0.002) / 20) and np.isclose(nk[1], (0.01 - 0.001) / 20)
    assert np.isclose(secim[0], (0.01 - 0.002) / 20 - 0.00125 / 20) and np.isclose(secim[-1], -0.00125 / 20)


def test_veri_hatasi_sifirlanir():
    g = np.zeros((40, 1))
    g[20] = 1.0
    O, H, C, _ = _panel(g)
    R, n = d.getiri_matrisi(O, C)
    assert n == 1 and np.allclose(R.fillna(0), 0)


def test_etki_yokken_yok_varken_var(monkeypatch):
    monkeypatch.setattr(d, "PLASEBO", 60)
    monkeypatch.setattr(d.plasebo_p, "__defaults__", (60, 212))
    T, sonuc = 2900, {}
    for ad, prim in (("yok", 0.0), ("var", 0.012)):
        O, H, C, u = _panel(_rastgele(T, 40, 5, prim))
        sonuc[ad] = d.hesapla(O, H, C, u, np.full(T, 0.0003))[0]
    assert sonuc["yok"]["hukum"] in ("KENAR_YOK", "TERS") and sonuc["yok"]["A"]["islem"] >= 100
    assert sonuc["var"]["hukum"] == "TARIHSEL_TEYIT" and sonuc["var"]["plasebo_p"] < 0.05
    s = {**sonuc["yok"], "uretim_utc": "x", "on_kayit_sha256": "0" * 64, "fiyat_kapsama_pct": 99, "fiyatsiz_kod": []}
    assert "KENAR_YOK" in d.md(s) or "TERS" in d.md(s)
    json.dumps(sonuc)


def test_hukum_kapilari():
    A = {"islem": 300, "secim_t": 2.5, "nakit_farki_yillik_pct": 2.0, "nakit_t": 1.8, "secim_yillik_pct": 2.0}
    B = {"secim_t": 0.5, "secim_yillik_pct": 0.5, "nakit_farki_yillik_pct": 0.5}
    assert d.hukum(A, B, 0.01) == "TARIHSEL_TEYIT"
    assert d.hukum(A, B, 0.20) == d.hukum({**A, "nakit_t": 1.0}, B, 0.01) == d.hukum(A, {**B, "nakit_farki_yillik_pct": -1}, 0.01) == "ZAYIF"
    assert d.hukum({**A, "nakit_farki_yillik_pct": -1}, B, 0.01) == "KENAR_YOK"
    assert d.hukum({**A, "secim_t": -2.1}, B, 0.9) == "TERS" and d.hukum({**A, "islem": 99}, B, 0.01) == "VERI_YETERSIZ"


def test_nakit_onceki_ayin_degeri():
    idx = pd.DatetimeIndex(["2016-01-29", "2016-02-01"])
    assert np.allclose(d.nakit_serisi(idx, {(2015, 12): 36.5, (2016, 1): 73.0}), [0.003, 0.002])


def test_onaysiz_ve_faizsiz_sonuc_yazmaz(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / d.ON_KAYIT).write_text("**Durum: TASLAK 30.12.2026**\n", encoding="utf-8")
    assert d.main() == 0
    (tmp_path / d.ON_KAYIT).write_text("**Durum: ONAYLANDI 30.12.2026**\n", encoding="utf-8")
    monkeypatch.delenv("TCMB_EVDS_API_KEY", raising=False)
    assert d.main() == 1 and not (tmp_path / "data/dip_swing").exists()


def test_bastan_sona_ve_bir_kez(tmp_path, monkeypatch):
    """Is akisinin yapacagi calistirma, sahte fiyat ve faizle: dort dosya yazilir, ikinci calisma olcmez."""
    import csv
    import os
    import geriye_p3
    kok = os.getcwd()
    uy = json.load(open(d.UYELIK, encoding="utf-8"))
    kodlar = sorted(set().union(*(set(x["uyeler"]) for x in uy["donemler"].values())))
    T = 2870
    O, H, C, _ = _panel(_rastgele(T, len(kodlar), 9), "2015-06-01")
    for X in (O, H, C):
        X.columns = kodlar
    O["AKBNK"] = O["AKBNK"].where(O.index < "2020-01-01")                       # listeden cikan hisse
    H["AKBNK"], C["AKBNK"] = H["AKBNK"].where(H.index < "2020-01-01"), C["AKBNK"].where(C.index < "2020-01-01")
    monkeypatch.setattr(d, "ohlc", lambda *a, **k: (O, H, C))
    monkeypatch.setattr(geriye_p3, "fonlama_aylik", lambda bas: {(y, m): 15.0 for y in range(2015, 2027) for m in range(1, 13) if (y, m) >= (bas.year, bas.month)})
    monkeypatch.setattr(d.plasebo_p, "__defaults__", (10, 212))
    monkeypatch.chdir(tmp_path)
    for y in (d.ON_KAYIT, d.UYELIK):
        os.makedirs(os.path.dirname(y) or ".", exist_ok=True)
        os.symlink(os.path.join(kok, y), y)
    assert d.main() == 0
    s = json.load(open("data/dip_swing/sonuc.json", encoding="utf-8"))
    assert s["hukum"] in ("KENAR_YOK", "TERS", "ZAYIF") and s["A"]["islem"] > 100 and s["fiyat_kapsama_pct"] > 95
    n = sum(1 for _ in csv.DictReader(open("data/dip_swing/islemler.csv", encoding="utf-8")))
    assert n == s["A"]["islem"] + s["B"]["islem"]
    k = json.load(open("data/dip_swing/deneme_kaydi.json", encoding="utf-8"))["denemeler"]
    assert k[0]["evren_turu"] == "PIT" and set(k[0]["hukum"]) == {"DIP_SWING", "DIP_SWING_SABIT27"}
    once = open("data/dip_swing/sonuc.json", encoding="utf-8").read()
    assert d.main() == 0 and open("data/dip_swing/sonuc.json", encoding="utf-8").read() == once
