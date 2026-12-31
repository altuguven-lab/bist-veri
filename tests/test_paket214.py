"""paket214: trend_bilanco.py - kural, plasebo, hukum kapilari ve gercek motorla uctan uca (sentetik veri, ag yok)."""
import json
import os

import numpy as np
import pandas as pd
import pytest

import geriye_asamali as ga
import geriye_p3 as g
import test_portfoyleri as tp
import trend_bilanco as t


def _ay(ds, S, up=None):
    return {"ds": ds, "S": S, "up": set(S) if up is None else set(up)}


def test_trend_yukari():
    c = pd.Series(np.r_[np.full(199, 100.0), 101.0], index=pd.bdate_range("2020-01-01", periods=200))
    assert t.trend_yukari(c, c.index[-1]) and not t.trend_yukari(c, c.index[-2])       # 199 gozlem yetmez
    assert not t.trend_yukari(-c + 300, c.index[-1])


def test_al_tut_sat():
    H = [f"H{i:02d}" for i in range(40)]
    S0 = {h: float(i + 1) for i, h in enumerate(H)}                                    # H39 en yuksek
    L = t.yuru([_ay("1", S0)], {})
    assert L[0]["secilen"] == H[:-11:-1]
    S1 = {**S0, "H39": 21.5, "H38": 0.5}                                               # H39 ust yarida kalir, H38 alt yariya iner
    L = t.yuru([_ay("1", S0), _ay("2", S1), _ay("3", S1, set(H) - {"H39"})], {})
    assert "H39" in L[1]["secilen"] and "H38" not in L[1]["secilen"] and len(L[1]["secilen"]) == 10
    assert "H39" not in L[2]["secilen"]                                                # trend bozuldu
    assert "H39" not in t.yuru([_ay("1", S0), _ay("2", S1)], {}, tut=False)[1]["secilen"]
    eksi = t.yuru([_ay("1", {h: v - 38 for h, v in S0.items()})], {})[0]["secilen"]
    assert eksi == ["H39", "H38"]                                                      # S <= 0 alinmaz; kalan yer nakit
    assert t.yuru([_ay("1", S0, [])], {})[0]["secilen"] == []
    sek = {h: "Banka" for h in H[-6:]}
    assert sum(sek.get(h) == "Banka" for h in t.yuru([_ay("1", S0)], sek)[0]["secilen"]) == 2


def test_tek_hisse_nan_ve_kapsam():
    S = {"A": np.nan, "B": 3.0, "C": 1.0}
    y = t.yuru([_ay("1", S), _ay("2", {"C": 1.0})], {})
    assert y[0]["secilen"] == ["B"] and "B" not in y[1]["secilen"]


def test_karistir_ayni_hisse_kumesi():
    rng = np.random.default_rng(1)
    a = [_ay("1", {"A": 1.0, "B": 2.0, "C": 3.0}), _ay("2", {"A": 1.0, "B": 2.0, "D": 4.0}, ["A"])]
    k = t.karistir(a, rng)
    assert [set(x["S"]) for x in k] == [set(x["S"]) for x in a] and k[1]["up"] == {"A"}
    assert all(set(x["S"].values()) <= set(y["S"].values()) | {1.0, 2.0, 3.0, 4.0} for x, y in zip(k, a))


def test_ayni_oran_ve_sure():
    a = [_ay("1", {"A": 1.0, "B": 2.0}), _ay("2", {"A": 1.0, "B": 2.0})]
    y = [{"ds": "1", "secilen": ["A"]}, {"ds": "2", "secilen": ["A", "B"]}]
    r = t.ayni_oran(y, a)
    assert np.isclose(r[0]["agirlik_hisse_basi"] * 2, 0.1) and np.isclose(r[1]["agirlik_hisse_basi"] * 2, 0.2)
    assert sorted(t.tutma_suresi(y)) == [1, 2]


def test_hukum_kapilari():
    b = {"secim_t": 2.1, "nakit_t": 1.7, "secim_donem_ort": [0.5, 0.4], "nakit_donem_ort": [0.5, 0.1], "plasebo_p": 0.01, "sharpe": 0.8, "sharpe_xu030": 0.5}
    assert t.hukum(b) == "TARIHSEL_TEYIT"
    for d in ({"plasebo_p": 0.2}, {"nakit_t": 1.0}, {"sharpe": 0.4}, {"secim_t": 1.7}):
        assert t.hukum({**b, **d}) == "ZAYIF"
    assert t.hukum({**b, "nakit_donem_ort": [0.5, -0.1]}) == "KENAR_YOK"
    assert t.hukum({**b, "secim_t": -2.0}) == "TERS" and t.hukum({**b, "secim_t": None}) == "VERI_YETERSIZ"


# ---------------------------------------------------------------- gercek aylik_tablo / p3 ile uctan uca
def _sahte(monkeypatch, tmp_path, etki, tohum=3, K=36):
    """Her hissenin 2012-2026 ceyreklik mali tablosu + fiyati. etki: S'nin gelecek gunluk getiriye katkisi."""
    rng = np.random.default_rng(tohum)
    tk = pd.bdate_range("2015-09-01", "2027-01-15")
    H = [f"Q{i:02d}" for i in range(K)]
    donemler = [(y, p) for y in range(2012, 2027) for p in (3, 6, 9, 12) if (y, p) <= (2026, 9)]
    os.makedirs(tmp_path / "temel")
    getiri = rng.normal(0.0006, 0.015, (len(tk), K)) + rng.normal(0, 0.012, (len(tk), 1))
    for i, h in enumerate(H):
        kar, oz, seviye = {}, {}, {y: 100 + 60 * rng.normal() for y in range(2011, 2028)}
        for y, p in donemler:
            kar[f"{y}/{p:02d}"], oz[f"{y}/{p:02d}"] = seviye[y] * p / 12, 1000.0
        ham = {b: {"kalemler": {"3Z": {"ad": "NET KAR", "v": kar}, "2O": {"ad": "OZKAYNAK", "v": oz}, "1BL": {"ad": "TOPLAM VARLIKLAR", "v": oz}}}
               for b in ("TRY", "USD")}
        json.dump(ham, open(tmp_path / "temel" / f"ham_{h}.json", "w"))
        for y in range(2016, 2027):                                                    # o yilin kar artisi yil icinde fiyata yansir
            m = tk.year == y
            getiri[m, i] += etki * (seviye[y] - seviye[y - 1]) / 1000
    C = pd.DataFrame(100 * np.cumprod(1 + getiri, axis=0), index=tk, columns=H)
    C.iloc[:400, 3] = np.nan                                                           # sonradan halka acilan hisse
    O = C.shift(1)
    xu = pd.DataFrame({"Close": C.mean(axis=1), "Open": C.mean(axis=1).shift(1).bfill()})
    monkeypatch.setenv("TEMEL_DIZIN", str(tmp_path / "temel"))
    monkeypatch.setenv("TCMB_EVDS_API_KEY", "x")

    def olcu(b, d, f, kur):
        return {"ek_olculer": {"kazanc_getirisi": 10.0, "roe_usd": 0.1, "norm_fk_usd": 8.0, "pddd_roe": 1.0}, "kalite_kar_usd": True, "kalite_ozkaynak_usd": True}
    monkeypatch.setattr(g, "olcu_pit", olcu)
    monkeypatch.setattr(g, "temel_listeler", lambda s, k: {"adet": 1.0})
    monkeypatch.setattr(ga.fp, "secim", lambda T, ev, P, sek: ([], list(ev)[:10]))
    monkeypatch.setattr(tp, "liste", lambda yol: [])
    son = {1: tk[-1], 3: pd.Timestamp("2021-05-31")}

    def baglam(a):
        bas = pd.Timestamp(ga.DONEM[a][0])
        ay = [x for x in pd.Series(tk, index=tk).groupby(tk.to_period("M")).max() if bas <= x <= son[a]]
        ay = ay[:-1] if a == 1 else ay
        fz = pd.Series(np.where(tk < pd.Timestamp("2015-12-01"), np.nan, 0.0004), index=tk)   # gercekteki gibi faiz seridi daha gec baslar
        return {"asama": a, "kapt": {}, "uyelik": {"ONCESI_2016-07-01": {"XU030": H[:20], "XU100": H}, "2016-07-01": {"XU030": H[:20], "XU100": H}},
                "xu": xu, "takvim": tk, "usd": pd.Series(30.0, index=tk), "gf": fz, "ay_sonlari": ay, "tum": H, "C": C, "O": O, "fiyat_hatasi": 2,
                "tufe": {(y, m): 20.0 for y in range(2015, 2028) for m in range(1, 13)}, "pf": {(y, m): 25.0 for y in range(2015, 2028) for m in range(1, 13)},
                "reel_kaynak": "test", "sig": pd.Series(0.2, index=tk), "hedef_sig": 0.2, "sek3": {}, "sek6": {}}
    monkeypatch.setattr(ga, "baglam", baglam)
    monkeypatch.setattr(t, "CIKTI", str(tmp_path / "cikti"))
    monkeypatch.setenv("PLASEBO_N", "20")
    return baglam


@pytest.mark.parametrize("etki,beklenen", [(0.0, {"KENAR_YOK", "TERS", "ZAYIF"}), (0.02, {"TARIHSEL_TEYIT"})])
def test_uctan_uca(monkeypatch, tmp_path, etki, beklenen):
    _sahte(monkeypatch, tmp_path, etki)
    assert t.main() == 0
    s = json.load(open(tmp_path / "cikti" / "sonuc.json"))
    assert s["hukum"] in beklenen, s["birlesik"]
    assert 100 <= s["birlesik"]["ay"] <= 130 and set(s["donemler"]) == {"2016", "2021"}
    assert s["veri_son"] == "2026-12-31"                                               # ocakta calissa da donem ayni
    y = json.load(open(tmp_path / "cikti" / "secimler.json"))
    assert y["2016"][0]["ds"] == "2016-06-30" and y["2016"][0]["secilen"] and y["2021"][-1]["ds"] == "2026-11-30"
    d = json.load(open(tmp_path / "cikti" / "deneme_kaydi.json"))
    assert set(d["denemeler"][-1]["hukum"]) == {"TREND_BILANCO", "TB_TUTMADAN", "TREND_EVREN"}
    once = os.path.getmtime(tmp_path / "cikti" / "sonuc.json")
    assert t.main() == 0 and os.path.getmtime(tmp_path / "cikti" / "sonuc.json") == once          # bir kez


def test_veri_eksikse_yazmaz(monkeypatch, tmp_path):
    b = _sahte(monkeypatch, tmp_path, 0.0)
    monkeypatch.setattr(ga, "baglam", lambda a: {**b(a), "fiyat_hatasi": 30})
    assert t.main() == 1 and not (tmp_path / "cikti").exists()
    monkeypatch.setattr(ga, "baglam", lambda a: {**b(a), "reel_kaynak": "YOK"})
    assert t.main() == 1
    monkeypatch.delenv("TCMB_EVDS_API_KEY")
    assert t.main() == 1 and not (tmp_path / "cikti").exists()


def test_onaysiz_calismaz(monkeypatch, tmp_path):
    p = tmp_path / "x.md"
    p.write_text("**Durum: TASLAK**\n", encoding="utf-8")
    monkeypatch.setattr(t, "ON_KAYIT", str(p))
    monkeypatch.setattr(t, "CIKTI", str(tmp_path / "c"))
    assert t.main() == 0 and not (tmp_path / "c").exists()


def test_is_akisi():
    import yaml
    w = open(".github/workflows/trend_bilanco.yml", encoding="utf-8").read() if os.path.exists(".github/workflows/trend_bilanco.yml") else None
    if w is None:
        pytest.skip("is akisi ayri yuklenir")
    yaml.safe_load(w)
    assert "ref: main" in w and "TEMEL_DIZIN" in w and "BASLANGIC_YIL=2012" in w
