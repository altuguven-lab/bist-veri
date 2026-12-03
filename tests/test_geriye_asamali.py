"""geriye_asamali.py yardimci fonksiyon testleri (sentetik, ag yok) - paket77."""
import datetime as dt
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import faktor_portfoy as fp  # noqa: E402
import geriye_asamali as ga  # noqa: E402
import geriye_p3 as g  # noqa: E402


def test_uyeler_oncesi_ve_nokta_zaman():
    u = {"2016-07-01": {"XU030": ["A"], "XU100": ["A", "B"]}, "2017-01-02": {"XU030": ["B"], "XU100": ["B", "C"]},
         "ONCESI_2016-07-01": {"XU030": ["Z"], "XU100": ["Z", "Y"]}}
    assert ga.uyeler(u, dt.date(2016, 6, 30), "XU030") == ["Z"]
    assert ga.uyeler(u, dt.date(2016, 12, 30), "XU100") == ["A", "B"]
    assert ga.uyeler(u, dt.date(2017, 1, 2), "XU030") == ["B"]


def test_oran_bilesen_canli_kuralla_ayni():
    prim, sig, hedef = 3.0, 0.40, 0.25
    taban, vc, oran = ga.oran_bilesen(prim, sig, hedef)
    beklenen = min(fp.ORAN_MAKS, max(fp.ORAN_MIN, fp.PRIM_TABAN + fp.PRIM_EGIM * prim))
    assert abs(taban - beklenen) < 1e-12 and abs(vc - 0.625) < 1e-12 and abs(oran - beklenen * 0.625) < 1e-12
    assert ga.oran_bilesen(None, 0.1, 0.25)[0] == 0.5 and ga.oran_bilesen(None, 0.1, 0.25)[1] == 1.0


def test_blok_permutasyon_ayni_degerler():
    rng = np.random.default_rng(3)
    v = list(range(10))
    p = ga.blok_permutasyon(v, 3, rng)
    assert sorted(p) == v and len(p) == 10
    # bloklar butun kalir
    bloklar = [p[i:i + 3] for i in range(0, len(p))]
    assert any(b == [0, 1, 2] for b in bloklar)


def test_max5():
    gun = pd.bdate_range("2024-01-01", periods=40)
    c = pd.Series(100.0, index=gun)
    c.iloc[30] = 110.0          # +%10 sonra -%9,09
    assert abs(ga.max5(c, gun[-1]) - 0.10 / 5) < 1e-9
    assert ga.max5(c.iloc[:5], gun[4]) is None


def test_varlik_kodu_ad_ile():
    assert ga.varlik_kodu({"1BL": {"ad": "x"}}) == "1BL"
    assert ga.varlik_kodu({"9Q": {"ad": "  TOPLAM VARLIKLAR"}}) == "9Q"
    assert ga.varlik_kodu({"9Q": {"ad": "Toplam varlıklar"}}) == "9Q"
    assert ga.varlik_kodu({"2N": {"ad": "Özkaynaklar"}}) is None


def test_buyume_pit_kullanilabilirlik():
    ham = {"TRY": {"kalemler": {"1BL": {"ad": "TOPLAM VARLIKLAR", "v": {"2023/06": 100, "2024/03": 150, "2024/06": 120}}}}}
    # 2024/06 donemi 70 gun gecikmeyle Eylul'de bilinir; 31.07'de en son bilinen 2024/03 -> onceki yil 2023/03 yok
    assert ga.buyume_pit(ham, "X", dt.date(2024, 7, 31), {}) is None
    assert abs(ga.buyume_pit(ham, "X", dt.date(2024, 10, 1), {}) - 0.2) < 1e-12
    # KAP tarihi varsa o kullanilir; ek gecikme kaydirir
    kapt = {("X", "2024/06"): "2024-08-01"}
    assert abs(ga.buyume_pit(ham, "X", dt.date(2024, 8, 2), kapt) - 0.2) < 1e-12
    assert ga.buyume_pit(ham, "X", dt.date(2024, 8, 2), kapt, ek=91) is None


def test_tercile_fark_yon():
    skor = pd.Series(range(12), index=list("abcdefghijkl"), dtype=float)
    ret = skor * 1.0
    assert ga.tercile_fark(skor, ret, 1) > 0 and ga.tercile_fark(skor, ret, -1) < 0
    assert ga.tercile_fark(skor.iloc[:5], ret.iloc[:5]) is None


def test_duzeltme_karsilastir():
    eski = {"TRY": {"kalemler": {"3Z": {"v": {"2025/09": 100.0, "2025/06": 50.0}}, "2O": {"v": {"2025/09": 10.0}}}}}
    yeni = {"TRY": {"kalemler": {"3Z": {"v": {"2025/09": 130.0, "2025/06": 50.2}}, "2O": {"v": {"2025/09": 0.0}}}}}
    n, deg, ornek, sif = ga.duzeltme_karsilastir(eski, yeni)
    assert n == 3 and deg == 2 and sif == 1 and len(ornek) == 2


def test_yorum1_karar_agaci():
    def s(fark, sik, t, mal, p, oran):
        return {"olcu": {"P6_sistem": {"fark_nakit_puan": fark}, "Oran_kurali_XU030": {"fark_nakit_puan": oran}},
                "alt_donem": {"sikilasma donemi": {"P6_sistem": {"fark_nakit_puan": sik}}},
                "xu030_kiyas": {"P6_sistem-Oran_kurali_XU030": {"t": t}},
                "maliyet": {"P6_sistem@0.0025": {"fark_nakit_puan": mal}}, "plasebo": {"oran_permutasyon": {"p": p}}}
    assert ga.yorum1(s(5, 2, 2.0, 4, 0.05, 3))["sonuc"] == "SISTEM_DESTEKLI"
    assert ga.yorum1(s(5, -2, 2.0, 4, 0.05, 3))["sonuc"] == "SECIM_KATKILI_NAKIT_RISKI"
    assert ga.yorum1(s(5, -2, 1.0, 4, 0.05, 3))["sonuc"] == "ENDEKS_YETER"
    assert ga.yorum1(s(-1, -2, 1.0, -4, 0.30, 3))["sonuc"] == "NAKIT"


def test_yorum2_ve_yorum3():
    s = {"plasebo": {"F1_duz": {"p": 0.01}, "F1_eslesmeli": {"p": 0.02}, "F2_duz": {"p": 0.01}, "F3_duz": {"p": 0.5}},
         "ozel": {"F1": {"ucte_bir_fark": {"t": 2.5}, "dsr": {"dsr": 0.97}}, "F2": {"ucte_bir_fark": {"t": 2.5}}}}
    y = ga.yorum2(s)
    assert y["F1"]["sonuc"] == "ADAY" and y["F2"]["sonuc"] == "ZAYIF_ADAY" and y["F3"]["sonuc"] == "YOK"
    assert ga.yorum3({"veri_yetersiz": "x"})["sonuc"] == "VERI_YETERSIZ"
    s3 = {"plasebo": {"P6_tam_duz": {"p": 0.01}, "oran_permutasyon": {"p": 0.5}}, "evren_fark": {"P6": {"t": 2.0}, "F2": {"durum": "secim yok"}},
          "olcu": {"Oran_kurali_XU030": {"fark_nakit_puan": 3}}}
    y3 = ga.yorum3(s3)["sonuc"]
    assert y3["P6"] == "BAGIMSIZ_TEYIT" and y3["F2"] == "TEYIT_YOK" and y3["Oran_kurali"] == "TEYIT_YOK"


def test_ham_yol_temel_dizin(tmp_path, monkeypatch):
    d = tmp_path / "genis"
    d.mkdir()
    (d / "ham_ZZZZ.json").write_text("{}")
    monkeypatch.setenv("TEMEL_DIZIN", str(d))
    assert g.ham_yol("ZZZZ") == f"{d}/ham_ZZZZ.json"
    assert g.ham_yol("YOKBOYLE") == "data/temel/ham_YOKBOYLE.json"
    monkeypatch.delenv("TEMEL_DIZIN")
    assert g.ham_yol("ZZZZ") == "data/temel/ham_ZZZZ.json"


def test_ek_gecikme_varsayilan_sifir():
    assert g.EK_GECIKME_GUN == 0


def test_maliyetli_geri_yukler():
    import portfoy_kiyas as pk
    eski = pk.YON_MALIYET
    assert ga.maliyetli(lambda: pk.YON_MALIYET, 0.005) == 0.005
    assert pk.YON_MALIYET == eski


def test_endeks_oranli_sabit_oran_nakit():
    gun = pd.bdate_range("2024-01-01", periods=60)
    xu = pd.DataFrame({"Close": np.linspace(100, 130, 60), "Open": np.linspace(100, 130, 60)}, index=gun)
    gf = pd.Series(0.0, index=gun)
    nav0 = g.endeks_oranli(xu, gun, gf, 0, 59, {str(gun[0].date()): 0.0})
    assert abs(nav0.iat[-1] - 1.0) < 1e-12


def test_evds_parcali_1000_siniri(monkeypatch):
    """EVDS tek istekte son ~1000 gozlemi verir; parcali cekim butun araligi kapsamali (paket77b)."""
    import makro_akim_reel

    def sahte_cek(seri, bas, bit, anahtar):
        gunler = pd.bdate_range(bas, bit)[-1000:]
        return [{"tarih": x.strftime("%d-%m-%Y"), "deger": 10.0} for x in gunler]
    monkeypatch.setattr(makro_akim_reel, "cek", sahte_cek)
    tek = sahte_cek("X", dt.date(2020, 9, 1), dt.date(2026, 12, 1), "k")
    assert tek[0]["tarih"].endswith("2023")          # sorunun kendisi: bas tarihi kayboluyor
    p = g.evds_parcali("X", dt.date(2020, 9, 1), dt.date(2026, 12, 1), "k")
    assert p[0]["tarih"] == "01-09-2020" and p[-1]["tarih"] == "01-12-2026"
    assert len(p) == len(pd.bdate_range("2020-09-01", "2026-12-01"))
    monkeypatch.setenv("TCMB_EVDS_API_KEY", "k")
    f = g.fonlama_aylik()
    assert (2020, 9) in f and (2026, 12) in f
    a = ga.evds_aylik("X", dt.date(2015, 6, 1))
    assert (2015, 6) in a
