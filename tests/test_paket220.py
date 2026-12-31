"""paket220: 2027 takvimi, yarim gun, stopaj uzatmasi, vadeli yedek kodlari, bayat gosterge uyarisi, SPK Ocak gecisi."""
import datetime as dt
import sys
import types

import pytest
import yaml

import kurum_taramasi as kt
import piyasa_takvimi as pt
import sabit_getiri as sg
import saglik_kontrol as sk
import senaryo_esik_kontrol as se

D = dt.date


@pytest.fixture
def fe(monkeypatch):
    if "yfinance" not in sys.modules:
        monkeypatch.setitem(sys.modules, "yfinance", types.ModuleType("yfinance"))
    import fetch_endeks
    return fetch_endeks


def test_2027_takvimi_resmi_tabloyla_ayni():
    t = {x for x in pt.tatil_gunleri_yukle() if x.year == 2027}
    assert t == {D(2027, *g) for g in ((1, 1), (3, 9), (3, 10), (3, 11), (4, 23), (5, 1), (5, 16), (5, 17), (5, 18), (5, 19),
                                       (7, 15), (8, 30), (10, 29))}
    assert pt.yarim_gunler() == {D(2027, 3, 8), D(2027, 10, 28)} and not pt.yarim_gunler() & t


def test_takvim_eksik_uyarisi():
    t = pt.tatil_gunleri_yukle()
    assert pt.takvim_eksik_mi(D(2027, 1, 4), t) == [] and pt.takvim_eksik_mi(D(2027, 12, 14), t) == []
    assert pt.takvim_eksik_mi(D(2027, 12, 15), t) == [2028]


def test_yarim_gunde_ogleden_sonra_seans_acik_sayilmaz(monkeypatch):
    def acik(g, s):
        monkeypatch.setattr(sk, "simdi_utc", lambda: dt.datetime(2027, 3, g, s, 0))
        return sk.seans_acik_mi()
    assert sk.seans_son("2027-03-08") == 9 and sk.seans_son("2027-03-05") == sk.SEANS_SON
    assert acik(8, 8) and not acik(8, 11) and acik(5, 11)


def test_bayat_gosterge_uyarisi():
    d = {"gostergeler": {a: {"gun_sonlari": {"2026-12-30": 1}} for a in sk.GEREKLI_GOSTERGE if a != "BRENT"},
         "gun_sonlari_yedek": {"BRENT": {"2026-12-28": 85.0}}}
    assert sk.gosterge_arizasi(d, D(2026, 12, 30)) is None
    k, m = sk.gosterge_arizasi(d, D(2026, 12, 31))
    assert "BRENT (son 2026-12-28)" in m and "ONS_ALTIN" not in m
    d["gun_sonlari_yedek"] = {}
    assert "son yok" in sk.gosterge_arizasi(d, D(2026, 12, 30))[1]


def test_esik_son_bilinen_degeri_tarihiyle_kullanir(monkeypatch):
    esik = next(x for x in yaml.safe_load(open(se.CONFIG, encoding="utf-8"))["esikler"] if x["id"] == "brent_kirmizi")
    e = {"gostergeler": {}, "gun_sonlari_yedek": {"BRENT": {"2026-12-29": 80.0, "2026-12-30": 84.98}}}
    monkeypatch.setattr(se, "_bugun", lambda: D(2027, 1, 4))
    v, t, b = se.deger_bul(esik, e, {})
    assert (v, t) == (84.98, "2026-12-30") and "son bilinen" in b
    monkeypatch.setattr(se, "_bugun", lambda: D(2027, 1, 5))
    assert se.deger_bul(esik, e, {})[0] is None


def test_vadeli_yedek_kodlari(fe):
    f = fe.vadeli_yedekler
    assert f("BRENT", D(2026, 12, 31)) == ["BZG27.NYM", "BZH27.NYM"] and f("BRENT", D(2027, 11, 30))[0] == "BZF28.NYM"
    assert f("SP500_VADELI", D(2026, 12, 31))[0] == "ESH27.CME" and f("NASDAQ_VADELI", D(2027, 3, 20))[0] == "NQM27.CME"
    assert f("ONS_ALTIN", D(2026, 12, 31))[0] == "GCG27.CMX" and f("XU100", D(2026, 12, 31)) == []


def test_stopaj_ve_duzenleme_takvimi():
    K = yaml.safe_load(open("config/stopaj_kurallari.yml", encoding="utf-8"))["kurallar"]
    assert K["dibs_tl"]["bitis"] == "2027-12-31" and K["mevduat_tl_6ay"]["bitis"] is None and K["mevduat_tl_6ay"]["oran"] == 17.5
    C = {a["seri"]: a for a in yaml.safe_load(open("config/sabit_getiri.yml", encoding="utf-8"))["araclar"]}
    assert sg.arac_hesapla(C["TR02Y"], 38.0, "2027-01-04", K, D(2027, 1, 4))["stopaj_pct"] == 0


def _sayfa(*nolar):
    return "".join(f'<li><a href="/data/x{n.replace("/", "-")}.pdf">{n}</a> {t}</li>' for n, t in nolar).encode()


def test_spk_ocakta_eski_yil_sayfasi_da_okunur(monkeypatch):
    istenen = []

    def getir(url, *a, **k):
        istenen.append(url)
        if "2027-yili" in url:
            raise OSError("404")
        return _sayfa(("2026/93", "29.12.2026"), ("2026/94", "31.12.2026"))
    monkeypatch.setattr(kt, "getir", getir)
    monkeypatch.setattr(kt, "kaydet_ham", lambda *a, **k: None)
    r = kt.spk_bulten(D(2027, 1, 4))
    assert any("2026-yili" in u for u in istenen) and "ERISILEMEDI" not in str(r.get("durum", "")) and "2026/94" in str(r)
    istenen.clear()
    kt.spk_bulten(D(2027, 2, 4))
    assert all("2026-yili" not in u for u in istenen)
