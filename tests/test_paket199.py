"""paket199 (23.12): WTREGEN birim duzeltmesi (EK1) ve likidite dort sutun. Ag yok. Tavsiye degildir."""
import datetime as dt
import gzip
import json

import numpy as np
import pandas as pd
import pytest

import likidite_pano as lp
import likidite_sutunlari as ls
import likidite_test as lt
import portfoy_kiyas as pk


def _s(v, ix="2026-12-16"):
    return pd.Series([v], index=pd.to_datetime([ix]))


def test_gercek_fred_degerleri_makul_net_likidite():
    n = lp.fed_net(_s(6_600_000.0), _s(849_676.0), _s(5.0)).iloc[0]
    assert 5700 < n < 5800
    assert lp.fed_net(_s(6_600_000.0), _s(849_676.0), _s(5.0), lp.FRED_HATALI).iloc[0] < -800_000


def test_birim_denetimi():
    ok = {"WALCL": _s(6_600_000.0), "WTREGEN": _s(849_676.0), "RRPONTSYD": _s(5.0)}
    lp.birim_denetle(ok)
    with pytest.raises(ValueError, match="BIRIM_SUPHELI WTREGEN"):
        lp.birim_denetle(dict(ok, WTREGEN=_s(849_676_000.0)))


def test_ek1_onayli_ve_kosu_ilk_sonucu_degistirmez(monkeypatch):
    assert lt.onayli(lt.EK1)
    rng = np.random.default_rng(5)
    cuma = pd.date_range("2012-01-06", "2026-12-18", freq="W-FRI")
    gun = pd.bdate_range("2012-01-02", "2026-12-22")
    rw = lambda ix, m=100: pd.Series(np.cumsum(rng.normal(0, 1, len(ix))) + m, index=ix)  # noqa: E731
    ham = {"TP.APIFON4": rw(gun), "TP.PPIGBTL": rw(gun), "TP.HPBITABLO1.18": rw(cuma, 2000), "TP.MKNETHAR.M7": rw(cuma), "TP.AB.TOPLAM": rw(cuma),
           "FED_NET": rw(cuma, 6000), "FED_NET_HATALI": rw(cuma, 9000), "DX-Y.NYB": rw(gun, 500), "^TNX": rw(gun)}
    monkeypatch.setattr(lp, "veri_topla", lambda a: (dict(ham), []))
    monkeypatch.setattr(lt, "PLASEBO_SIM", 5)
    monkeypatch.setattr(lt.plasebo, "__defaults__", (5,))
    tk = pd.bdate_range("2015-09-01", "2026-12-22")
    xu = pd.DataFrame({"Close": 100 * np.exp(np.cumsum(rng.normal(0.0005, 0.015, len(tk))))}, index=tk)
    gf = pd.Series(0.0005, index=tk)
    monkeypatch.setattr(pk, "faiz_kontrol", lambda *a: None)
    kayit = [{"hafta": "2026-12-18", "rejim": "SIKI"}]
    s = lt.ek1_kosusu(xu, tk, gf, 0.015, "x", ["2016-07-01", "2026-11-30"], kayit)
    assert s["hukum"] in ("KENAR_YOK", "TARIHSEL_TEYIT", "KONTROLU_GECEMEDI") and s["donem"][1] == "2026-11-30"
    assert s["ileri_kayit_kiyasi"][0]["kayitli"] == "SIKI" and kayit == [{"hafta": "2026-12-18", "rejim": "SIKI"}]
    assert 0 < s["rejimi_degisen_hafta"][0] < s["rejimi_degisen_hafta"][1]
    m = lt.md({"uretim_utc": "x", "on_kayit_sha": "a" * 64, "tarihsel": s, "tarihsel_ek1": s, "ileri": {"durum": "BEKLIYOR"}})
    assert "hatali birimle" in m and "Tarihsel_ek1" in m
    monkeypatch.setattr(lp, "veri_topla", lambda a: ({k: v for k, v in ham.items() if "FED" not in k}, ["FRED: URLError"]))
    assert lt.ek1_kosusu(xu, tk, gf, 0.015, "x", ["2016-07-01", "2026-11-30"], kayit)["durum"] == "VERI_YOK"


def test_sutun_yonu_ve_bayat():
    ix = pd.date_range("2024-01-05", "2026-12-18", freq="W-FRI")
    x = pd.Series(np.random.default_rng(1).normal(0, 0.1, len(ix)).cumsum() + 40, index=ix)
    x.iloc[-1] = x.iloc[-5] + 3
    b = dt.date(2026, 12, 23)
    o = ls.olc(x, -1, b)
    assert o["z"] == -3 and ls.yon(o["z"]) == "SIKISIYOR" and ls.yon(None) == "VERI_YOK"
    p = ls.uret("x", b, lambda g, a: x if g["seri"] != "TP.KTF17" else x[:-8])
    g = {k["seri"]: k for v in p["sutunlar"].values() for k in v["gostergeler"]}
    assert g["TP.KTF17"]["yon"] == "BAYAT" and p["sutunlar"]["FONLAMA"]["yon_TR"] == "SIKISIYOR"
    assert "getiri testi yapılmadı" in ls.md(p)

    def patla(g, a):
        raise OSError
    p = ls.uret("x", b, patla)
    assert len(p["hatalar"]) == len(ls.GOSTERGELER) and "veri yok" in ls.md(p)


def test_amihud_hacim_yariya_inince_iki_kat(tmp_path):
    for i in range(31):
        d = tmp_path / "2026" / "11"
        d.mkdir(parents=True, exist_ok=True)
        h = 1000 if i <= 20 else 500
        f = 10.0 if i % 2 else 10.1
        with gzip.open(d / f"{i:02d}.json.gz", "wt", encoding="utf-8") as y:
            json.dump({"tarih": f"g{i}", "veri": {"AAA": [f, f, f, f, h], "BBB": [f, f, f, f, h]}}, y)
    a = ls.bist_amihud(str(tmp_path))
    assert a["oran"] == 2.0 and ls.bist_yonu(a["oran"]) == "SIKISIYOR"
    assert ls.bist_amihud(str(tmp_path / "yok")) is None
