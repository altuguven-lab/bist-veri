"""portfoy_kiyas.py muhasebe testleri (sentetik veri, ag erisimi yok)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import portfoy_kiyas as pk  # noqa: E402

TAKVIM = pd.bdate_range("2026-07-01", periods=40)
SEKTOR = {"AAA": "Banka", "BBB": "Banka", "CCC": "Banka", "DDD": "Sanayi", "EEE": "Enerji", "FFF": "Perakende",
          "GGG": "Holding", "HHH": "Icecek"}


def _fiyat(artis=None):
    C = pd.DataFrame(100.0, index=TAKVIM, columns=list(SEKTOR))
    for s, (i, oran) in (artis or {}).items():
        C.loc[TAKVIM[i]:, s] = 100.0 * (1 + oran)
    O = C.copy()
    return C, O


def _alarm(satirlar):
    return pd.DataFrame(satirlar, columns=["sembol", "sinyal", "taban_gun", "zaman_utc", "karar"])


def test_nakit_faizi_alarm_yoksa():
    C, O = _fiyat()
    gf = pk.gun_faiz(TAKVIM, pd.Series(36.5, index=TAKVIM))
    nav, isl = pk.p2(_alarm([]), C, O, TAKVIM, gf, 0, 9, SEKTOR)
    gun = (TAKVIM[9] - TAKVIM[0]).days
    assert len(isl) == 0 and abs(nav.iat[-1] - (1 + 0.365 / 365) ** gun) < 1e-3


def test_giris_ertesi_acilis_ve_zaman_stopu():
    C, O = _fiyat({"DDD": (5, 0.10)})
    gf = pd.Series(0.0, index=TAKVIM)
    a = _alarm([["DDD", "P3_SKOR_AL", str(TAKVIM[2].date()), "2026-07-03T08:00:00Z", ""]])
    nav, isl = pk.p2(a, C, O, TAKVIM, gf, 0, 30, SEKTOR)
    assert len(isl) == 1 and isl.iloc[0]["giris"] == str(TAKVIM[3].date()) and isl.iloc[0]["neden"] == "zaman_stopu"
    assert isl.iloc[0]["cikis"] == str(TAKVIM[12].date())
    assert abs(isl.iloc[0]["getiri_pct"] - (110 * (1 - pk.YON_MALIYET) / (100 * (1 + pk.YON_MALIYET)) - 1) * 100) < 1e-3
    assert nav.iat[-1] > 1.0


def test_sektor_ve_banka_holding_siniri():
    C, O = _fiyat()
    gf = pd.Series(0.0, index=TAKVIM)
    g = str(TAKVIM[1].date())
    a = _alarm([[s, "P3_SKOR_AL", g, f"2026-07-02T08:0{i}:00Z", ""] for i, s in enumerate(["AAA", "BBB", "CCC", "GGG"])])
    _, isl = pk.p2(a, C, O, TAKVIM, gf, 0, 15, SEKTOR)
    assert sorted(isl["sembol"]) == ["AAA", "BBB", "GGG"]   # ucuncu banka sektor siniri; GGG ile banka+holding %30


def test_cikis_alarmi_ve_sadece_al():
    C, O = _fiyat()
    gf = pd.Series(0.0, index=TAKVIM)
    a = _alarm([["DDD", "P2_ADAY", str(TAKVIM[1].date()), "2026-07-02T08:00:00Z", ""],
                ["EEE", "P2_ADAY", str(TAKVIM[1].date()), "2026-07-02T08:01:00Z", "ADAY AL"],
                ["DDD", "IC_STOP", str(TAKVIM[4].date()), "2026-07-07T08:00:00Z", ""]])
    _, isl = pk.p2(a, C, O, TAKVIM, gf, 0, 20, SEKTOR)
    assert set(isl["sembol"]) == {"DDD", "EEE"}
    assert isl.set_index("sembol").loc["DDD", "neden"] == "cikis_alarmi"
    _, isl_b = pk.p2(a, C, O, TAKVIM, gf, 0, 20, SEKTOR, sadece_al=True)
    assert list(isl_b["sembol"]) == ["EEE"]


def test_p1_yuksek_oynaklikta_agirlik_duser():
    rng = np.random.default_rng(3)
    r = np.r_[rng.normal(0, 0.005, 200), rng.normal(0, 0.04, 60)]
    idx = pd.bdate_range("2025-01-01", periods=260)
    xu = pd.DataFrame({"Close": 100 * np.exp(np.cumsum(r))}, index=idx)
    sig = pk.ewma_vol(xu["Close"])
    assert sig.iat[-1] > 3 * sig.iat[199]


def test_plasebo_ayni_gun_ayni_tur_rastgele_sembol():
    # 02.12 (paket66): plasebo giris sembolunu degistirir; gun, tur ve cikis alarmlari ayni kalir
    a = _alarm([["DDD", "P3_SKOR_AL", "2026-07-02", "2026-07-02T08:00:00Z", ""],
                ["EEE", "P2_ADAY", "2026-07-02", "2026-07-02T08:01:00Z", "ADAY AL"],
                ["DDD", "IC_STOP", "2026-07-07", "2026-07-07T08:00:00Z", ""]])
    pa = pk.plasebo_alarm(a, list(SEKTOR), np.random.default_rng(1))
    assert list(pa["sinyal"]) == list(a["sinyal"]) and list(pa["taban_gun"]) == list(a["taban_gun"])
    assert pa.iloc[2]["sembol"] == "DDD" and set(pa["sembol"]) <= set(SEKTOR)
    pb = pk.plasebo_alarm(a, list(SEKTOR), np.random.default_rng(1), sadece_al=True)
    assert list(pb["sinyal"]) == ["P2_ADAY", "IC_STOP"]


def test_plasebo_p_degeri_secim_becerisini_olcer():
    # Yalniz DDD yukseliyor; alarm hep DDD'yi secerse plasebo (rastgele sembol) cogunlukla geride kalir -> p kucuk
    C, O = _fiyat({"DDD": (3, 0.20)})
    gf = pd.Series(0.0, index=TAKVIM)
    a = _alarm([["DDD", "P3_SKOR_AL", str(TAKVIM[1].date()), "2026-07-02T08:00:00Z", ""]])
    nav, _ = pk.p2(a, C, O, TAKVIM, gf, 0, 20, SEKTOR)
    pl = pk.plasebo(a, C, O, TAKVIM, gf, 0, 20, SEKTOR, nav, n=200, tohum=5)
    assert pl["gercek_toplam_pct"] > 1.5 and pl["p"] < 0.3
    assert pk.hukum(nav, nav, pl)["hukum"] == "BEKLIYOR"   # 20 gun < 120


def test_p3_dengeleme_ertesi_acilis_ve_nakit():
    # 02.12 (paket66): P3 kayit gunu kapanisindan sonraki ilk acilista hedef agirliga gecer; kalan nakit faiz kazanir
    C, O = _fiyat({"DDD": (6, 0.10)})
    gf = pd.Series(0.0, index=TAKVIM)
    sec = [{"fiyat_tarihi": str(TAKVIM[2].date()), "secilen": ["DDD", "EEE"], "agirlik_hisse_basi": 0.2}]
    nav, devir = pk.p3(sec, C, O, TAKVIM, gf, 0, 20)
    assert abs(nav.iat[2] - 1.0) < 1e-12                      # kayit gunu henuz nakit
    assert abs(devir - 0.4) < 1e-9
    beklenen = 1 - 0.4 * pk.YON_MALIYET + 0.2 * 0.10           # DDD %10 yukseldi, agirlik %20
    assert abs(nav.iat[-1] - beklenen) < 1e-3


def test_p3_plasebo_sinirlari_korur():
    rng = np.random.default_rng(0)
    sec = [{"fiyat_tarihi": "2026-07-02", "secilen": list("ABCDE"), "agirlik_hisse_basi": 0.1}]
    for _ in range(50):
        r = pk.p3_plasebo_secim(sec, list(SEKTOR), SEKTOR, rng)[0]["secilen"]
        sek = [SEKTOR[s] for s in r]
        assert len(r) == 5 and max(sek.count(x) for x in set(sek)) <= 2
        assert sum(x in ("Banka", "Holding") for x in sek) <= 4


def test_p3_fiyatsiz_gun_son_fiyatla_degerlenir():
    # 02.12 (paket70): hissede fiyat olmayan gun (tatil) portfoy 0 degerlenmemeli
    C, O = _fiyat()
    C.loc[TAKVIM[8]:TAKVIM[9], "DDD"] = np.nan
    O.loc[TAKVIM[8]:TAKVIM[9], "DDD"] = np.nan
    gf = pd.Series(0.0, index=TAKVIM)
    sec = [{"fiyat_tarihi": str(TAKVIM[2].date()), "secilen": ["DDD"], "agirlik_hisse_basi": 0.5}]
    nav, _ = pk.p3(sec, C, O, TAKVIM, gf, 0, 15)
    assert nav.pct_change().abs().max() < 0.01


def test_calistir_ikincil_e100(monkeypatch):
    # 03.12 (paket71): ek (BIST 100) secim kaydi varsa P3_E100 ayri nav ve plasebo olarak raporlanir
    C, O = _fiyat({"DDD": (6, 0.10)})
    xu = pd.DataFrame({"Open": 100.0, "Close": 100.0}, index=TAKVIM)
    monkeypatch.setattr(pk, "HEDEF_PENCERE", (str(TAKVIM[0].date()), str(TAKVIM[-1].date())))
    kararlar = {"2026-06-01": {"politika_faizi": 36.0}}
    ek = {"C": C, "O": O, "sektor": SEKTOR,
          "secimler": [{"fiyat_tarihi": str(TAKVIM[3].date()), "secilen": ["DDD", "EEE"], "agirlik_hisse_basi": 0.2}]}
    X = pk.calistir(xu, C, O, _alarm([]), kararlar, SEKTOR, str(TAKVIM[1].date()), plasebo_n=20, ek=ek)
    assert "P3_E100" in X["navs"] and "P3_E100" in X["plasebo"] and "P3" not in X["navs"]
    assert X["plasebo"]["P3_E100"]["n"] == 20


def test_calistir_p3_ana_olcum_olcu_hatasiz(monkeypatch):
    # 03.12 (paket71): P3 islem listesi "dengeleme" kolonludur; olcu() getiri_pct aramamali (paket66'daki hata)
    C, O = _fiyat({"DDD": (6, 0.10)})
    xu = pd.DataFrame({"Open": 100.0, "Close": 100.0}, index=TAKVIM)
    monkeypatch.setattr(pk, "HEDEF_PENCERE", (str(TAKVIM[0].date()), str(TAKVIM[-1].date())))
    sec = [{"fiyat_tarihi": str(TAKVIM[3].date()), "secilen": ["DDD"], "agirlik_hisse_basi": 0.2}]
    X = pk.calistir(xu, C, O, _alarm([]), {"2026-06-01": {"politika_faizi": 36.0}}, SEKTOR, str(TAKVIM[1].date()),
                    plasebo_n=10, secimler=sec)
    assert X["olcu"]["P3"]["dengeleme"] == 1


def test_onay_satiri_yalniz_satir_basinda():
    # 03.12 (paket72): TASLAK satirindaki `**Durum:** ONAYLANDI` aciklamasi onay sayilmamali
    taslak = "# Baslik\n**Durum:** TASLAK. Onay icin bu satir `**Durum:** ONAYLANDI` yapilir.\n"
    onayli = "# Baslik\n**Durum:** ONAYLANDI. Onay icin bu satir `**Durum:** ONAYLANDI` yapilir.\n"
    assert not pk.onay_satiri_var(taslak) and pk.onay_satiri_var(onayli)


def test_kayit_gunu_secimi_ilk_acilista_dengelenir(monkeypatch):
    # 03.12 (paket72): onay gunu (kayit tarihi) kapanisindaki P3 secimi ileri donemin ilk acilisinda uygulanir
    C, O = _fiyat({"DDD": (8, 0.10)})
    xu = pd.DataFrame({"Open": 100.0, "Close": 100.0}, index=TAKVIM)
    monkeypatch.setattr(pk, "HEDEF_PENCERE", (str(TAKVIM[0].date()), str(TAKVIM[-1].date())))
    kt = TAKVIM[4]
    sec = [{"fiyat_tarihi": str(kt.date()), "secilen": ["DDD"], "agirlik_hisse_basi": 0.2}]
    X = pk.calistir(xu, C, O, _alarm([]), {"2026-06-01": {"politika_faizi": 36.0}}, SEKTOR,
                    str((kt + pd.Timedelta(days=1)).date()), plasebo_n=0, secimler=sec)
    assert "P3" in X["navs"] and X["navs"]["P3"].iat[-1] > 1.015
