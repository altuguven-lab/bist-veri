"""paket80 (04.12.2026): uygulanabilirlik simulasyonu, kapasite, meta v2, deneme senaryolari, model kapilari,
kayit butunlugu, sektor dogrulama, yuruyen secim gecis maliyeti (sentetik, ag yok)."""
import os
import sys

import numpy as np
import pandas as pd

KOK = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, KOK)
import arastirma_defteri as ad  # noqa: E402
import kapasite_anlik as ka  # noqa: E402
import kayit_butunluk as kb  # noqa: E402
import model_kapilari as mk  # noqa: E402
import pbo  # noqa: E402
import portfoy_kiyas as pk  # noqa: E402
import sektor_dogrulama as sd  # noqa: E402
import sonuc_meta as sm  # noqa: E402
import uygulanabilirlik as u  # noqa: E402


def _panel(n=12):
    takvim = pd.bdate_range("2024-01-01", periods=n)
    C = pd.DataFrame({"A": np.linspace(100, 111, n)}, index=takvim)
    O = C.shift(1).bfill()
    V = pd.DataFrame({"A": [1000.0] * n}, index=takvim)      # mn TL
    gf = pd.Series(0.0, index=takvim)
    return takvim, C, O, V, gf


def test_islem_maliyeti_bilesenleri_ve_artis():
    m1 = u.islem_maliyeti(1e5, 100.0, 1e9, 0.02)
    m2 = u.islem_maliyeti(1e7, 100.0, 1e9, 0.02)
    assert m2 > m1 > u.KOMISYON
    assert abs(m1 - (u.KOMISYON + 0.05 / 100 + 0.02 * (1e5 / 1e9) ** 0.5)) < 1e-12


def test_kilitli_tavan_taban():
    assert u.kilitli(110.0, 100.0, +1) and not u.kilitli(105.0, 100.0, +1)
    assert u.kilitli(90.0, 100.0, -1) and not u.kilitli(90.0, 100.0, +1)


def test_brut_simulasyon_p3_ile_ayni():
    takvim, C, O, V, gf = _panel()
    sec = [{"fiyat_tarihi": str(takvim[1].date()), "secilen": ["A"], "agirlik_hisse_basi": 0.5}]
    eski = pk.YON_MALIYET
    pk.YON_MALIYET = 0.0
    try:
        a, _ = pk.p3(sec, C, O, takvim, gf, 0, 11)
    finally:
        pk.YON_MALIYET = eski
    b, _ = u.simule(sec, C, O, V, takvim, gf, 0, 11, 1e6, mod="brut")
    assert np.allclose(a.values, b.values)


def test_tavan_acilista_alis_ertelenir():
    takvim, C, O, V, gf = _panel()
    O.iloc[2, 0] = C.iloc[1, 0] * 1.10                       # 3. gun tavandan acildi
    sec = [{"fiyat_tarihi": str(takvim[1].date()), "secilen": ["A"], "agirlik_hisse_basi": 1.0}]
    nav, ek = u.simule(sec, C, O, V, takvim, gf, 0, 11, 1e6, mod="uygulanabilir")
    assert ek["dolmayan_emir"] >= 1 and ek["gecikmeli_gun"] >= 1
    assert abs(nav.iat[2] - 1.0) < 1e-9                       # o gun hala nakit


def test_katilim_siniri_bolerek_alir():
    takvim, C, O, V, gf = _panel(30)
    V[:] = 1.0                                                # gunluk 1 mn TL hacim; %10 = 100 bin TL
    sec = [{"fiyat_tarihi": str(takvim[10].date()), "secilen": ["A"], "agirlik_hisse_basi": 1.0}]
    _, ek = u.simule(sec, C, O, V, takvim, gf, 0, 29, 1e6, mod="uygulanabilir")
    assert ek["gecikmeli_gun"] >= 4                            # 1 mn TL, gunde en fazla ~100 bin TL


def test_kapasite_fonksiyonu():
    sec = ["A", "B"]
    kap, satir = ka.portfoy_kapasite(sec, 1.0, {"A": 1000.0, "B": 10.0}, {"A": 50.0, "B": 50.0}, {"A": 0.02, "B": 0.02},
                                     buyuklukler=(0.1, 1.0, 10.0))
    assert kap == 0.1 and satir[-1]["en_sig_hisse"] == "B" and not satir[-1]["uygun"]


def test_meta_v2_alanlari_ve_dosya_hash(tmp_path):
    (tmp_path / "a.json").write_text("1")
    h1 = sm.dosya_hash(["a.json"], str(tmp_path))
    (tmp_path / "a.json").write_text("2")
    assert h1 != sm.dosya_hash(["a.json"], str(tmp_path)) and sm.dosya_hash(["yok*.json"], str(tmp_path)) is None
    m = sm.meta(aile="X")
    for k in ("veri_hashleri", "execution_model", "transaction_cost_model", "research_family", "trial_count", "code_commit"):
        assert k in m
    assert set(sm.kisa(m)["veri"]) == set(sm.VERI_KAYNAKLARI)


def test_deneme_senaryolari_sirali_ve_islem_listesi_sayilmaz():
    s = ad.senaryolar(KOK)
    assert s["alt"] <= s["merkez"] <= s["ust"] and s["ust"] == 2 * s["merkez"]
    islem = {"islem_detaylari": [{"sembol": "A", "giris_tarih": "x", "stop": 1}] * 500}
    izgara = {"grid": [{"esik": i, "pencere": 5} for i in range(12)]}
    assert ad.izgara_say(islem) == 0 and ad.izgara_say(izgara) == 12


def test_model_kapilari_sermaye_durumu_kapisiz_hata():
    m = {"id": "P6", "durum": "kucuk_sermaye", "pbo_anahtari": "P6_sistem", "ileri_kayit": None, "satis_kurali": "x",
         "sozlesme": "GECTI", "kapasite_mn_tl": 25, "ileri_hukum": None}
    pbo_ = {"cscv": {"pbo": 0.28}, "kural": {"P6_sistem": {"dsr": {"merkez@175": 0.38}}}}
    r = mk.degerlendir(m, pbo_, {"yorum": {"sonuc": {"P6": "TEYIT_YOK"}}}, "**P6** bilesik")
    assert not r["canli_aday"] and r["hata"] and r["kapilar"]["kapi1_veri"] and r["kapilar"]["kapi3_uygulanabilirlik"]
    m["durum"] = "golge"
    assert not mk.degerlendir(m, pbo_, None, "**P6**")["hata"]
    m["durum"] = "uydurma"
    assert mk.degerlendir(m, pbo_, None, "**P6**")["hata"]


def test_model_kapilari_depoda_hata_yok():
    eski = os.getcwd()
    os.chdir(KOK)
    try:
        assert mk.main(".") == 0
    finally:
        os.chdir(eski)


def test_yalniz_ekleme():
    assert kb.yalniz_ekleme([{"a": 1}], [{"a": 1}, {"b": 2}])
    assert not kb.yalniz_ekleme([{"a": 1}, {"b": 2}], [{"a": 1}])
    assert not kb.yalniz_ekleme([{"a": 1}], [{"a": 2}, {"b": 2}])
    assert kb.yalniz_ekleme(None, [{"a": 1}])


def test_sektor_dogrulama_yanlis_atamayi_bulur():
    rng = np.random.default_rng(4)
    f1, f2 = rng.normal(0, 1, 400), rng.normal(0, 1, 400)
    E = pd.DataFrame({"A1": f1 + rng.normal(0, .5, 400), "A2": f1 + rng.normal(0, .5, 400), "A3": f1 + rng.normal(0, .5, 400),
                      "B1": f2 + rng.normal(0, .5, 400), "B2": f2 + rng.normal(0, .5, 400), "TEK": rng.normal(0, 1, 400)})
    T = {r["sembol"]: r for r in sd.dogrula(E, {"A1": "A", "A2": "A", "A3": "B", "B1": "B", "B2": "B", "TEK": "C"})}
    assert T["A3"]["bayrak"] == "baska_sektore_yakin" and T["A3"]["en_yakin_sektor"] == "A"
    assert T["TEK"]["bayrak"] == "sektorunde_tek" and T["B1"]["bayrak"] is None


def test_yuruyen_secim_gecis_maliyeti():
    idx = pd.period_range("2020-01", periods=60, freq="M").to_timestamp()
    F = pd.DataFrame({"A": [1.0] * 36 + [-1.0] * 24, "B": [-1.0] * 36 + [1.0] * 24}, index=idx)
    s0, _ = pbo.yuruyen_secim(F, gecis_maliyeti=0.0)
    s1, sec = pbo.yuruyen_secim(F, gecis_maliyeti=0.5)
    gecis = sum(x["degisti"] for x in sec)
    assert abs((s0 - s1).sum() - 0.5 * gecis) < 1e-9
