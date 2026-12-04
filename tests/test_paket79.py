"""paket79 (04.12.2026): PBO/CSCV, arastirma defteri, sonuc meta verisi, veri sozlesmesi, sinyal-islem tarihi (sentetik)."""
import json
import os
import sys

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import arastirma_defteri as ad  # noqa: E402
import pbo  # noqa: E402
import portfoy_kiyas as pk  # noqa: E402
import sonuc_meta as sm  # noqa: E402


def test_cscv_rastgele_kurallar_pbo_yuksek():
    rng = np.random.default_rng(1)
    M = rng.normal(0, 1, (160, 10))                     # hicbir kuralin gercek ustunlugu yok
    r = pbo.cscv(M, S=8)
    # tamamlayici yarilarda IS'teki sans OOS'ta tersine doner: saf gurultude PBO 0,5'in USTUNDE cikar
    assert r["pbo"] > 0.5 and r["bolunme"] == 70


def test_cscv_gercek_ustunluk_pbo_dusuk():
    rng = np.random.default_rng(2)
    M = rng.normal(0, 1, (160, 10))
    M[:, 3] += 0.8                                      # 3. kural gercekten iyi
    r = pbo.cscv(M, S=8)
    assert r["pbo"] < 0.10 and r["oos_kayip_olasiligi"] < 0.05


def test_pbo_sinif():
    assert [pbo.pbo_sinif(x) for x in (0.05, 0.2, 0.4, 0.6)] == ["GUCLU", "IZLENEBILIR", "ZAYIF", "CANLI_DISI"]


def test_risk_su_alti_ve_es():
    g = [10, -20, 5, 5, 5, 20, -5]
    r = pbo.risk(g, [0] * 7)
    assert r["en_uzun_su_alti_ay"] == 4 and r["maks_dusus_pct"] == -20.0
    assert r["es5_aylik_pct"] == -20.0


def test_yuruyen_secim_gecmise_bakar():
    idx = pd.period_range("2020-01", periods=60, freq="M").to_timestamp()
    F = pd.DataFrame({"A": [1.0] * 36 + [-1.0] * 24, "B": [-1.0] * 36 + [1.0] * 24}, index=idx)
    F += np.random.default_rng(3).normal(0, 0.01, F.shape)
    s, sec = pbo.yuruyen_secim(F, pencere=36, tutma=12)
    assert sec[0]["secilen"] == "A"                     # yalniz gecmis 36 aya bakti (gelecekteki donusu bilmiyor)
    assert s.iloc[:12].mean() < 0


def test_defter_kayit_say():
    L = [{"hukum": {"a": "KENAR_YOK", "b": "GECTI"}}, {"hukum": "ARA_RAPOR"}, {"hukum": "ZAYIF"}]
    assert ad.kayit_say(L) == (3, "ZAYIF")
    assert ad.kayit_say([{"hukum": "ARA_RAPOR"}])[0] == 0


def test_defter_kontrol_bagsiz_on_kayit(tmp_path):
    (tmp_path / "config").mkdir()
    (tmp_path / "data" / "h4").mkdir(parents=True)
    (tmp_path / "data" / "h4" / "deneme_kaydi.json").write_text(json.dumps({"denemeler": [{"hukum": "ZAYIF"}]}))
    (tmp_path / "ON_KAYIT_H4.md").write_text("x")
    (tmp_path / "ON_KAYIT_YENI.md").write_text("x")
    (tmp_path / "config" / "arastirma_aileleri.yaml").write_text("aileler:\n  - {id: P, on_kayit: ON_KAYIT_P.md, deneme: 4, bekleyen: 2}\n")
    assert ad.kontrol(str(tmp_path)) == ["ON_KAYIT_YENI.md"]
    assert ad.toplam_deneme(str(tmp_path)) == 5


def test_defter_depoda_butun_on_kayitlar_bagli():
    kok = os.path.join(os.path.dirname(__file__), "..")
    assert ad.kontrol(kok) == []
    assert ad.toplam_deneme(kok) >= 87


def test_panel_hash_ve_eksik_orani():
    P = pd.DataFrame({"A": [1.0, 2.0, np.nan], "B": [3.0, 4.0, 5.0]}, index=pd.bdate_range("2024-01-01", periods=3))
    h1 = sm.panel_hash(P)
    Q = P.copy()
    Q.iloc[0, 0] = 1.01
    assert h1 != sm.panel_hash(Q) and h1 == sm.panel_hash(P.copy())
    assert sm.eksik_orani(P) == round(1 / 6, 4)


def test_sozlesme():
    assert sm.sozlesme([("a", 0, 0, "ust"), ("b", 0.9, 0.8, "alt")])
    with pytest.raises(sm.SozlesmeIhlali):
        sm.sozlesme([("prim_eksik", 20, 0, "ust")])
    with pytest.raises(sm.SozlesmeIhlali):
        sm.sozlesme([("kapsama", None, 0.6, "alt")])


def test_meta_alanlari():
    m = sm.meta(fiyat_paneller=(pd.DataFrame({"A": [1.0]}),), eksik=0.01)
    for k in ("data_asof", "price_provider", "adjustment", "universe_asof", "fundamental_asof", "missing_rate", "source_hash", "code_commit"):
        assert k in m


def test_sinyal_ertesi_gun_acilisinda_uygulanir():
    """Kapanista olusan secim ayni kapanistan degil, ertesi islem gunu ACILISINDAN uygulanir."""
    takvim = pd.bdate_range("2024-01-01", periods=5)
    C = pd.DataFrame({"A": [100.0, 100.0, 120.0, 120.0, 120.0]}, index=takvim)
    O = pd.DataFrame({"A": [100.0, 100.0, 110.0, 120.0, 120.0]}, index=takvim)
    gf = pd.Series(0.0, index=takvim)
    eski = pk.YON_MALIYET
    pk.YON_MALIYET = 0.0
    try:
        nav, _ = pk.p3([{"fiyat_tarihi": str(takvim[1].date()), "secilen": ["A"], "agirlik_hisse_basi": 1.0}], C, O, takvim, gf, 0, 4)
    finally:
        pk.YON_MALIYET = eski
    # 2. gun kapanisinda secildi -> 3. gun acilisinda 110'dan alindi -> kapanis 120: +%9,09 (100'den alinsaydi +%20 olurdu)
    assert abs(nav.iat[2] / nav.iat[1] - 120 / 110) < 1e-9
