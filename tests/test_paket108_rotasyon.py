import json

import numpy as np
import pandas as pd

import isyatirim_erisim_kesif as K
import rotasyon_pano as R


def _veri():
    gun = pd.bdate_range("2026-01-01", periods=120)
    kod = ["AAA", "BBB", "CCC", "DDD"]
    P = pd.DataFrame({k: 100.0 for k in kod}, index=gun)
    P["AAA"] = 100 * np.cumprod(np.r_[1, np.full(119, 1.01)])     # surekli yukselen
    P["BBB"] = 100 * np.cumprod(np.r_[1, np.full(119, 0.99)])     # surekli dusen
    V = pd.DataFrame(1000.0, index=gun, columns=kod)
    V.iloc[-20:, 0] = 5000.0                                        # AAA hacim payi son 20 gunde artar
    donem = {"2026Q1": {"uyeler": kod}, "2026Q2": {"uyeler": kod}}
    m = R.uyelik_maskesi(gun, donem, kod)
    sektor = {"AAA": "S1", "BBB": "S2", "CCC": "S3", "DDD": "S3"}
    return P, V, m, sektor


def test_sektor_olcumleri_isaret_ve_hacim():
    P, V, m, sektor = _veri()
    sat, hisse = R.sektor_olcumleri(P, V, m, sektor, len(P) - 1)
    assert sat["S1"]["RS20"] > 0 > sat["S2"]["RS20"]
    assert sat["S1"]["HP"] > 0 and sat["S3"]["HP"] < 0
    assert abs(sum(v["HP"] for v in sat.values())) < 0.05          # paylar toplami korunur
    assert hisse["AAA"]["RS20"] > 0 and sat["S3"]["n"] == 2


def test_uyelik_disi_pay_sayilmaz():
    P, V, m, sektor = _veri()
    m["BBB"] = False
    sat, hisse = R.sektor_olcumleri(P, V, m, sektor, len(P) - 1)
    assert "S2" not in sat and "BBB" not in hisse


def test_ucte_bir():
    sira = ["a", "b", "c", "d", "e", "f"]
    assert R.ucte_bir(sira, "a") == "ust" and R.ucte_bir(sira, "f") == "alt" and R.ucte_bir(sira, "c") == "orta"
    assert R.ucte_bir(sira, "z") is None


def test_yabanci_pay_yalniz_uyeler(tmp_path, monkeypatch):
    f = tmp_path / "y.json"
    f.write_text(json.dumps({"kayitlar": [
        {"tarih": "2026-11-20", "ayristi": True, "artan": [["THYAO", 0.5], ["XYZ", 1]], "azalan": [], "surekli_artan": [["THYAO", 8]]},
        {"tarih": "2026-11-21", "ayristi": True, "artan": [], "azalan": [["THYAO", -0.1]], "surekli_artan": [["THYAO", 9]]}]}))
    monkeypatch.setattr(R, "YABANCI", str(f))
    y = R.yabanci_pay({"THYAO"})
    assert y["bist100_gorunme"] == [["THYAO", {"artan": 1, "surekli": 2, "azalan": 1}]]
    assert y["son_surekli_artan"] == [["THYAO", 9]]


def test_kesif_baglanti_ve_sart_cumlesi():
    sayfa = '<a href="/x/rapor.pdf">PDF</a> <a href="/yasal-uyari">Yasal Uyarı</a>'
    b = K.baglantilar(sayfa, "https://ornek.com/a/")
    assert ("https://ornek.com/x/rapor.pdf", "PDF") in b
    assert any("yasal" in u for u, _ in b)
    m = K.SART_CUMLE.search("Bu rapor yazılı izin alınmaksızın çoğaltılamaz.")
    assert m


def test_kesif_robots_yasakta_istek_yok(monkeypatch, tmp_path):
    a = tmp_path / "a.json"
    a.write_text(json.dumps({"kayitlar": [{"tarih": "2026-12-09", "url": "https://ornek.com/r"}]}))
    monkeypatch.setattr(K, "ARSIV", str(a))
    monkeypatch.setattr(K, "CIKTI", str(tmp_path / "c"))
    monkeypatch.setattr(K, "robots", lambda u: False)
    monkeypatch.setattr(K.urllib.request, "urlopen", lambda *x, **k: (_ for _ in ()).throw(AssertionError("istek atildi")))
    K.main()
    s = json.load(open(tmp_path / "c" / "isyatirim_kesif.json"))
    assert s["durum"] == "ROBOTS_YASAK" and s["sartlar"] == "INSAN_OKUMALI"


def test_son_gun_eksikse_onceki_tam_gun_secilir(monkeypatch, tmp_path):
    import datetime as dt
    u = json.load(open(R.UYELIK))

    def sahte(kodlar, harita, bas):
        g = pd.bdate_range(bas, dt.date.today())
        rng = np.random.default_rng(3)
        P = pd.DataFrame({k: 100 * np.exp(np.cumsum(rng.normal(0, 0.02, len(g)))) for k in sorted(kodlar)}, index=g)
        P.iloc[-1, 1:] = np.nan                                     # son gun yalniz tek payin fiyati var
        V = pd.DataFrame({k: rng.uniform(1e6, 1e7, len(g)) for k in sorted(kodlar)}, index=g)
        return P, V
    monkeypatch.setattr(R, "fiyat_hacim", sahte)
    monkeypatch.setattr(R, "CIKTI", str(tmp_path))
    assert R.main() == 0
    s = json.load(open(tmp_path / "pano.json"))
    assert all(r.get("RS20") is not None for r in s["sektorler"])
    assert s["yabanci_pay"] is None                                # sartlar netlesene kadar kapali
