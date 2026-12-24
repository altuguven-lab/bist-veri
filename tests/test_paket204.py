"""paket204 (24.12): FED_DOLAR on kaydi. Ag yok, sentetik veri. Tavsiye degildir."""
import json

import numpy as np
import pandas as pd
import pytest

import fed_dolar_oncu as fd


def _veri(etki, bas="2002-10-01", bit="2015-06-30", tohum=1):
    """Aylik soklardan gunluk seri: fed ve kur soklari, NDX'in izleyen 3 ayina 'etki' ile gecer."""
    rng = np.random.default_rng(tohum)
    g = pd.date_range(bas, bit, freq="D")
    ay = pd.date_range(bas, bit, freq="MS")
    a, b, c = (rng.normal(size=len(ay)) for _ in range(3))
    itki = pd.Series(a + b)
    ret = etki * itki.shift(1).rolling(3, min_periods=1).mean().fillna(0).to_numpy() * 0.03 + c * 0.03
    yay = lambda x: pd.Series(np.cumsum(x), index=ay + pd.offsets.MonthEnd(0)).reindex(g).interpolate().bfill()
    return {"fed": np.exp(yay(a * 0.04)) * 800, "eur": np.exp(yay(b * 0.02)), "jpy": np.exp(-yay(b * 0.02)) * 100, "ndx": np.exp(yay(ret)) * 1000}


def _dizin(tmp_path, monkeypatch, durum="ONAYLANDI 24.12.2026"):
    monkeypatch.chdir(tmp_path)
    (tmp_path / fd.KAYIT).write_text(f"# x\n\n**Durum: {durum}** — not\n", encoding="utf-8")


def test_sabitler_on_kayitla_ayni():
    m = open(fd.KAYIT, encoding="utf-8").read()
    for s in ("0,605", "7,07", "0,415", "3,826", "2,03", "2,47", "2003-06", "2014-09", "±3"):
        assert s in m
    assert fd.SABIT == {"x1": (0.605, 7.07), "x2": (-0.415, 3.826)} and (fd.T_A, fd.T_B, fd.N_B) == (2.03, 2.47, 36)
    assert fd.durum_onay_tarihi(fd.KAYIT) == "2026-12-24"


def test_gelecek_bilgisi_kullanilmaz():
    v = _veri(1.0)
    ay = fd.ay_sonlari("2005-01-31", "2006-12-31")
    t1 = fd.skor_tablosu(v["fed"], v["eur"], v["jpy"], ay)
    kes = pd.Timestamp("2006-06-30")
    bozuk = {k: v[k].where(v[k].index <= kes, v[k] * 5) for k in ("fed", "eur", "jpy")}
    t2 = fd.skor_tablosu(bozuk["fed"], bozuk["eur"], bozuk["jpy"], ay)
    pd.testing.assert_frame_equal(t1.loc[:kes], t2.loc[:kes])
    # yayim gecikmesi: ay sonundan 1 gun onceki Fed gozlemi o ay bilinmez
    tek = v["fed"].copy()
    tek.loc["2006-06-29":"2006-06-30"] *= 3
    assert fd.skor_tablosu(tek, v["eur"], v["jpy"], ay).loc[kes, "x1"] == pytest.approx(t1.loc[kes, "x1"])


def test_isaret_dolar_zayiflayinca_ve_likidite_artinca_skor_artar():
    g = pd.date_range("2010-01-01", "2010-12-31")
    sabit = pd.Series(1.0, index=g)
    artan = pd.Series(np.exp(np.linspace(0, 0.3, len(g))), index=g)
    ay = fd.ay_sonlari("2010-01-31", "2010-12-31")
    s = lambda f, e, j: fd.skor_tablosu(f, e, j, ay)["skor"].iloc[-1]
    taban = s(sabit, sabit, sabit)
    assert s(artan, sabit, sabit) > taban and s(sabit, artan, sabit) > taban and s(sabit, sabit, artan) < taban


def test_yarim_ay_hedef_sayilmaz():
    g = pd.date_range("2010-01-01", "2010-09-10")
    t = fd.getiri_tablosu(pd.Series(np.linspace(100, 200, len(g)), index=g), fd.ay_sonlari("2010-01-31", "2010-12-31"))
    assert np.isfinite(t.loc["2010-05-31", "hedef"]) and np.isnan(t.loc["2010-06-30", "hedef"])


def test_asama_a_etki_varsa_teyit_yoksa_kapanir(tmp_path, monkeypatch):
    _dizin(tmp_path, monkeypatch)
    monkeypatch.setattr(fd, "veri_topla", lambda: _veri(3.0))
    fd.main()
    a = json.load(open(f"{fd.CIKTI}/asama_a.json"))
    assert a["hukum"] == "TARIHSEL_TEYIT" and a["ay"] == 136 and a["ilk_ay"] == "2003-06-30" and a["son_ay"] == "2014-09-30"
    ilk = open(f"{fd.CIKTI}/asama_a.json").read()
    monkeypatch.setattr(fd, "veri_topla", lambda: _veri(-3.0))
    fd.main()
    assert open(f"{fd.CIKTI}/asama_a.json").read() == ilk                       # bir kez
    n = json.load(open(f"{fd.CIKTI}/deneme_kaydi.json"))["denemeler"]
    assert len(n) == 1


def test_ters_etki_kapanir_ve_b_baslamaz(tmp_path, monkeypatch):
    _dizin(tmp_path, monkeypatch)
    monkeypatch.setattr(fd, "veri_topla", lambda: _veri(-3.0))
    fd.main()
    assert json.load(open(f"{fd.CIKTI}/asama_a.json"))["hukum"] == "KENAR_YOK"
    assert not (tmp_path / fd.CIKTI / "ileri_kayit.json").exists()
    monkeypatch.setattr(fd, "veri_topla", lambda: pytest.fail("kapali aile veri cekmemeli"))
    assert fd.main() == 0


def test_onaysizken_hicbir_sey_yapmaz(tmp_path, monkeypatch):
    _dizin(tmp_path, monkeypatch, "TASLAK")
    monkeypatch.setattr(fd, "veri_topla", lambda: pytest.fail("veri cekilmemeli"))
    assert fd.main() == 0 and not (tmp_path / "data").exists()


def test_ileri_kayit_yalniz_ekleme_ve_onaydan_sonra(tmp_path, monkeypatch):
    _dizin(tmp_path, monkeypatch)
    v = _veri(3.0, bit="2027-03-15")
    b = fd.asama_b(v, "x", "t", "2026-12-24")
    k = json.load(open(f"{fd.CIKTI}/ileri_kayit.json"))
    assert [x["ay"] for x in k] == ["2026-12-31", "2027-01-31", "2027-02-28"] and b["hukum"] == "ARA_RAPOR"
    v2 = _veri(3.0, bit="2027-05-15", tohum=9)
    fd.asama_b(v2, "x", "t", "2026-12-24")
    k2 = json.load(open(f"{fd.CIKTI}/ileri_kayit.json"))
    assert k2[:3] == k and len(k2) == 5


def test_hukum_esikleri():
    s = {"ay": 136, "egim": 1, "t_nw": 2.03, "plasebo_p": 0.04, "t_kontrollu": 1.7}
    assert fd.hukum_a(s) == "TARIHSEL_TEYIT"
    assert fd.hukum_a(dict(s, t_nw=2.02)) == "KENAR_YOK" and fd.hukum_a(dict(s, plasebo_p=0.05)) == "KENAR_YOK"
    assert fd.hukum_a(dict(s, t_kontrollu=1.6)) == "KONTROLU_GECEMEDI" and fd.hukum_a(dict(s, ay=119)) == "VERI_YETERSIZ"
    assert fd.hukum_b(dict(s, ay=36, t_nw=2.46)) == "KENAR_YOK" and fd.hukum_b(dict(s, ay=36, t_nw=2.5)) == "GECTI" and fd.hukum_b(dict(s, ay=35)) == "ARA_RAPOR"
