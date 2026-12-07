"""paket83 (07.12.2026): veri kusurlari (delik ceyrek, resmi sektor, SPK sure, bedelsiz), alarm etiketi, zamanlama, oran golge."""
import datetime as dt
import glob
import json
import os
import sys

import pandas as pd

KOK = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, KOK)

import alarm_etiket as ae  # noqa: E402
import kurum_taramasi as kt  # noqa: E402
import oran_golge as og  # noqa: E402
import sektor_resmi as sr  # noqa: E402
import spk_suzgec as sz  # noqa: E402
import temel_delik as td  # noqa: E402


# ---------------------------------------------------------------- SPK sure
def test_sure_yaziyla_ve_rakamla():
    assert kt.sure_oku("altı ay süreyle tedbir uygulanmasına") == 6
    assert kt.sure_oku("6 (altı) ay süre ile") == 6
    assert kt.sure_oku("iki yıl süreyle işlem yasağı") == 24
    assert kt.sure_oku("on iki ay boyunca") == 12
    assert kt.sure_oku("6 aylık finansal tablolar") is None


def test_madde_ipuclari():
    assert kt.madde_ipuclari("SPKn 107/1 ve 128/1-b ile 106 ncı madde") == ["106", "107/1", "128/1-b"]


def test_suresiz_tedbire_ampirik_sure():
    K = [{"bulten_no": "2026/1", "tarih": "2026-01-10", "karar_kodlari": {"islem_yasagi+tedbir": ["AAAA", "BBBB"]},
          "kod_gerekce": {"AAAA": {"gerekce": ["islem_bazli_manipulasyon"], "sure_ay": 6}, "BBBB": {"gerekce": ["diger"], "sure_ay": 6}}},
         {"bulten_no": "2026/2", "tarih": "2026-05-01", "karar_kodlari": {"islem_yasagi+tedbir": ["CCCC"], "suc_duyurusu": ["DDDD"]},
          "kod_gerekce": {"CCCC": {"gerekce": ["islem_bazli_manipulasyon"], "sure_ay": None}, "DDDD": {"gerekce": ["diger"], "sure_ay": None}}}]
    assert sz.ampirik_tedbir_suresi(K) == 6
    yap, _ = sz.suz(K, dt.date(2026, 10, 1))           # 5 ay sonra: tedbir (varsayilan 6 ay) icerde, suc duyurusu (90 gun) disarda
    assert "CCCC" in yap and yap["CCCC"][0]["sure_kaynak"] == "varsayilan_ampirik"
    assert "DDDD" not in yap


def test_takvim_birincil_ve_fon_tarihi():
    T = {t["id"]: t for t in sz.takvim(dt.date(2026, 12, 7), os.path.join(KOK, "config/duzenleme_takvimi.yml"))}
    assert T["fon_portfoy_siniri_tam_uyum"]["tarih"] == "2027-01-31"
    assert all(t["teyit"] == "birincil" for t in T.values())
    json.dumps(list(T.values()))                         # tarih alanlari JSON'a yazilabilmeli


# ---------------------------------------------------------------- delik ceyrek
def _ham(degerler):
    return {"TRY": {"kalemler": {f"K{i}": {"v": dict(v)} for i, v in enumerate(degerler)}}}


def test_delik_ceyrek_bulunur_ve_null_olur():
    v = [{"2025/06": "10", "2025/09": "0", "2025/12": "12"} for _ in range(6)]
    h = _ham(v)
    r = td.onar(h)
    assert r == {"TRY": {"2025/09": [6, 6]}}
    assert all(x["v"]["2025/09"] is None for x in h["TRY"]["kalemler"].values())


def test_tek_sifir_kalem_delik_degil():
    v = [{"2025/06": "10", "2025/09": "11", "2025/12": "12"} for _ in range(9)] + [{"2025/06": "5", "2025/09": "0", "2025/12": "5"}]
    assert td.onar(_ham(v)) == {}


def test_depodaki_temel_veride_delik_yok():
    for yol in glob.glob(os.path.join(KOK, "data/temel/ham_*.json")):
        ham = json.load(open(yol, encoding="utf-8"))
        assert td.onar(ham) == {}, os.path.basename(yol)


# ---------------------------------------------------------------- resmi sektor
def test_resmi_sektor_alt_endeks_onceligi_ve_karsilastirma():
    uy = {"AAA": {"XU100", "XUMAL", "XBANK"}, "BBB": {"XUSIN", "XMADN"}, "CCC": {"XUHIZ"}, "DDD": {"XHOLD", "XUMAL"}}
    H = sr.harita_kur(uy)
    assert H["AAA"]["endeks"] == "XBANK" and H["CCC"]["endeks"] == "XUHIZ"
    K = {r["pay"]: r["sinif"] for r in sr.karsilastir(H, {"AAA": "Banka", "BBB": "Enerji", "CCC": "Saglik", "DDD": "Kimya", "EEE": "Banka"})}
    assert K == {"AAA": "uyumlu", "BBB": "resmi_farkli", "CCC": "resmi_alt_sektor_yok", "DDD": "holding_yapisi", "EEE": "resmi_kayit_yok"}


# ---------------------------------------------------------------- bedelsiz ek duzeltme
def test_bolunme_duzelt_kap_ek_duzeltme():
    import ma610_tarama as m
    eski = m._EK
    try:
        m._EK = {"ZZZ": [{"gun": "2026-01-05", "carpan": 1.1}]}
        c = pd.Series([110.0, 110.0, 100.0], index=pd.to_datetime(["2026-01-01", "2026-01-02", "2026-01-05"]))
        d, o = m.bolunme_duzelt(c, "ZZZ")
        assert list(d.round(6)) == [100.0, 100.0, 100.0] and o == [("2026-01-05", 1.1)]
        d2, o2 = m.bolunme_duzelt(c)
        assert list(d2) == list(c) and o2 == []
    finally:
        m._EK = eski


def test_fiyat_kontrol_siniflari():
    import fiyat_duzeltme_kontrol as fk
    idx = pd.bdate_range("2026-01-01", periods=30)
    xu = pd.Series(100.0, index=idx)
    c = pd.Series(50.0, index=idx)
    c.iloc[12:] = 45.5                                   # %9 dusus, endeks yatay -> esigin kacirdigi olasi bedelsiz
    s, a = fk.siniflandir(c, xu, str(idx[10].date()), {})
    assert s == "ESIK_KACIRIR" and a["oran"] == 0.91
    c2 = c.copy()
    c2.iloc[12:] = 25.0                                  # %50 -> esik yakalar
    assert fk.siniflandir(c2, xu, str(idx[10].date()), {})[0] == "ESIK_YAKALAR"
    assert fk.siniflandir(pd.Series(50.0, index=idx), xu, str(idx[10].date()), {})[0] == "IZ_YOK"


# ---------------------------------------------------------------- alarm etiketi
def test_alarm_etiket_kurali():
    karne = {"turler": {"A": {"hukum": "KALITELI", "olay": 40, "net_T3": {"ort": 1, "t_kume": 2.5}},
                        "B": {"hukum": "ADAY", "olay": 40, "net_T3": {}}, "C": {"hukum": "KENAR_YOK", "olay": 40, "net_T3": {}},
                        "D": {"hukum": "YETERSIZ_ORNEK", "olay": 3, "net_T3": {}}}}
    T = ae.tur_etiketleri(karne)
    assert {k: v["etiket"] for k, v in T.items()} == {"A": "AKSIYON", "B": "IZLE", "C": "BILGI", "D": "BILGI"}


def test_sembol_suzgeci_gerekce():
    s = {"gercek_para_haric": ["XXXX", "YYYY"],
         "yaptirimli_90g": {"XXXX": [{"tur": "suc_duyurusu", "gerekce": ["islem_bazli_manipulasyon"]}]}}
    S = ae.sembol_suzgeci(s)
    assert S["XXXX"] == ["islem_bazli_manipulasyon", "suc_duyurusu"] and S["YYYY"] == ["fon_krizi_ya_da_kapsam_disi_listesi"]


def test_kopru_etiket_tazeleme_zamanli_tetikte():
    js = open(os.path.join(KOK, "cloudflare/cloudflare_kopru.js"), encoding="utf-8").read()
    assert "etiketTazele(env, event.scheduledTime)" in js and "bildirimMetni(k, et)" in js


# ---------------------------------------------------------------- oran golge
def test_oran_golge_gecikmeli_oran_ve_hukum():
    idx = pd.bdate_range("2027-01-04", periods=5)
    xu = pd.Series([100, 110, 110, 121, 121.0], index=idx)
    faiz = pd.Series(0.0, index=idx)
    # 04.01 aksami (kapanistan sonra) uretilen kayit 05.01 getirisine; 05.01 aksami uretilen 06.01 getirisine uygulanir
    oranlar = [(pd.Timestamp("2027-01-04"), 1.0), (pd.Timestamp("2027-01-05"), 0.5)]
    D = og.simule(xu, faiz, oranlar, "2027-01-04")
    assert D["w"].iloc[1] == 1.0 and D["w"].iloc[2] == 0.5
    o = og.olcu(D)
    assert o["gun"] == 4 and og.hukum(o).startswith("BEKLIYOR")
    o2 = {"gun": 130, "ORAN-NAKIT": {"toplam_fark_pct": 1}, "ORAN-SABIT": {"toplam_fark_pct": 2}}
    assert og.hukum(o2) == "ILERI_TEYIT"
    o2["ORAN-SABIT"]["toplam_fark_pct"] = -1
    assert og.hukum(o2) == "KARISIK"


def test_oran_golge_onaysiz_taslak():
    metin = open(os.path.join(KOK, "ON_KAYIT_ORAN_GOLGE.md"), encoding="utf-8").read()
    assert not og.onay_satiri_var(metin)                 # onay Altug'da


def test_sembol_suzgeci_eski_bicim_ve_hesapla_dosya_yazmaz(tmp_path, monkeypatch):
    s = {"gercek_para_haric": ["ALKLC"], "yaptirimli_90g": {"ALKLC": ["2026/73 suc_duyurusu", "2026/73 islem_yasagi+tedbir"]}}
    assert ae.sembol_suzgeci(s) == {"ALKLC": ["suc_duyurusu"]}
    monkeypatch.chdir(tmp_path)
    out = sz.hesapla(dt.date(2026, 12, 7))
    assert "gercek_para_haric" in out and not (tmp_path / "data/spk_tedbir/suzgec.json").exists()


def test_spk_arsiv_yeniden_okuma_surumu(tmp_path, monkeypatch):
    """YENIDEN=1: okuma_surumu eski (ya da yok) olan bulten yeniden okunur; guncel olan atlanir."""
    import spk_arsiv as sa
    monkeypatch.chdir(tmp_path)
    os.makedirs("data/spk_tedbir")
    json.dump({"2026/1": {"bulten_no": "2026/1", "durum": "OK", "kod_gerekce": {}},
               "2026/2": {"bulten_no": "2026/2", "durum": "OK", "kod_gerekce": {}, "okuma_surumu": sa.OKUMA_SURUMU}},
              open("data/spk_tedbir/arsiv.json", "w"))
    okunan = []
    monkeypatch.setattr(sa, "YENIDEN", True)
    monkeypatch.setattr(sa, "BEKLEME", 0)
    monkeypatch.setattr(sa, "bilinen_kodlar_genis", lambda: set())
    monkeypatch.setattr(sa, "yil_bultenleri", lambda yil: [{"bulten_no": "2026/1", "url": "u1.pdf", "tarih": "2026-01-02"},
                                                          {"bulten_no": "2026/2", "url": "u2.pdf", "tarih": "2026-01-09"}] if yil == 2026 else [])
    import kurum_taramasi as kt2
    monkeypatch.setattr(kt2, "spk_pdf_ozet", lambda k, bilinen=None: okunan.append(k["bulten_no"]) or {"durum": "OK", "kod_gerekce": {}})
    monkeypatch.setenv("SPK_BAS_YIL", "2026")
    sa.main()
    assert okunan == ["2026/1"]
    assert json.load(open("data/spk_tedbir/arsiv.json"))["2026/1"]["okuma_surumu"] == sa.OKUMA_SURUMU
