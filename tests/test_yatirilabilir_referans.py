"""paket171b (17.12.2026): yatirilabilir stratejik referans - gunluk kayit yalniz ekleme, referans portfoy, donem karsilastirmasi."""
import numpy as np
import pandas as pd
import yaml

import yatirilabilir_referans as Y


def test_gunluk_yalniz_ekleme(tmp_path):
    y = tmp_path / "g.csv"
    a = pd.DataFrame({"tarih": ["2026-12-18", "2026-12-21"], "k": [1, 2]})
    assert Y.gunluk_ekle(str(y), a) == 2
    b = pd.DataFrame({"tarih": ["2026-12-21", "2026-12-22"], "k": [99, 3]})            # 21.12 degismez
    assert Y.gunluk_ekle(str(y), b) == 1
    d = pd.read_csv(y, dtype=str)
    assert list(d["tarih"]) == ["2026-12-18", "2026-12-21", "2026-12-22"] and d.loc[1, "k"] == "2"


def test_referans_ve_donem():
    idx = pd.bdate_range("2026-12-18", periods=40)
    h = pd.Series(np.linspace(100, 110, 40), index=idx)
    l = pd.Series(np.linspace(1000, 1030, 40), index=idx)
    gf = pd.Series(0.36 / 365, index=idx)
    r = Y.referans(h, l, 0.226, 0.0)
    assert abs(r.iat[-1] - 1) < max(h.iat[-1] / h.iat[0], l.iat[-1] / l.iat[0]) - 1 + 1e-9
    d = Y.donem(h, l, h * 1.0, gf, 0.226, 0.00125, 17.5)
    assert d["takip_farki_puan"] == 0.0 and d["likidite_araci_net_senaryo_pct"] < d["likidite_araci_brut_pct"]
    assert d["referans_net_senaryo_pct"] < d["referans_brut_pct"] and d["model_nakit_pct"] > 0


def test_config_ve_md():
    cfg = yaml.safe_load(open(Y.CFG, encoding="utf-8"))
    assert cfg["hisse"]["kod"] == "ZPX30" and cfg["likidite"]["kod"] == "ZTLRK" and cfg["w_bilgi"] == 0.226
    m = Y.md({"uretim_utc": "x", "sembol": {"hisse": "ZPX30.IS", "likidite": None}, "donemler": {"Ileri": None}, "hata": "ZTLRK: veri yok"}, cfg)
    assert "stratejik agirlik degildir" in m and "Veri hatasi" in m and "tavsiye degildir" in m


def test_md_yetersiz_ve_veri_ozeti():
    cfg = yaml.safe_load(open(Y.CFG, encoding="utf-8"))
    m = Y.md({"uretim_utc": "x", "sembol": {"hisse": "ZPX30.IS", "likidite": "ZTLRK.IS"},
              "donemler": {"Ileri": {"yetersiz": "1 ortak gun (en az 2 gerekir)"}}, "hata": None,
              "veri_ozet": {"hisse": {"satir": 1}, "ortak": 1}}, cfg)
    assert "1 ortak gun" in m and "Veri ozeti" in m


def test_gunluk_birikir_ve_donem_ondan(monkeypatch, tmp_path):
    """Yahoo yalniz son gunu veriyor: her kosu 1 satir; donem biriken gunluk.csv'den hesaplanir."""
    monkeypatch.setattr(Y, "KOK", str(tmp_path))
    gunler = ["2026-12-18", "2026-12-21", "2026-12-22"]
    for i, g in enumerate(gunler):
        idx = pd.DatetimeIndex([g])

        def cek(adaylar, bas, _i=i, _idx=idx):
            if adaylar[0].startswith("ZPX30"):
                return pd.Series([200.0 + _i], index=_idx), "ZPX30.IS"
            if adaylar[0].startswith("ZTLRK"):
                return pd.Series([1500.0 + _i], index=_idx), "ZTLRK.IS"
            return None, "yok"
        monkeypatch.setattr(Y, "cek", cek)
        Y.main()
    import json
    s = json.load(open(tmp_path / "sonuc.json", encoding="utf-8"))
    d = s["donemler"]["Ileri (gunluk kayit)"]
    assert d["seans"] == 2 and d["hisse_araci_pct"] == 1.0 and "olculemez" in s["donemler"]["Portfoy kiyasi ileri donemi (bilgi)"]["yetersiz"]
    assert len(pd.read_csv(tmp_path / "gunluk.csv")) == 3
