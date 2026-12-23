"""paket203 (23.12.2026; dis inceleme 23.12): gecikmeli zaman cikisi, ayni pencere etiketi, ortak seans, kol yayin kaniti, hak kullanimi uyarisi."""
import datetime as dt
import json

import pandas as pd
import pytest

import aday_golge_kol as AK
import golge_defter as G
import golge_defter_kiyas as GK
import model_portfoy_mp2 as Z
import model_portfoy_takip as M
import yatirilabilir_referans as Y
from test_paket191 import GUNLER, calis, islemler, seri_kur

ADAY = {"2026-12-14": {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": ["AAA"]}}
D10 = GUNLER.index("2026-12-14") + 10                                          # 28.12


def _seri():
    return seri_kur(lambda i, k: (100 + i, 100 + i))


def _satis(tmp_path):
    return [x for x in islemler(tmp_path) if x["tur"] == "SAT"]


@pytest.mark.parametrize("eksik", [1, 2])
def test_d10_fiyati_yoksa_ilk_acilista_bir_kez_satilir(tmp_path, eksik):
    s = _seri()
    for j in range(eksik):
        del s[GUNLER[D10 + j]]["AAA"]
    d = calis(tmp_path, s, ADAY)
    x = _satis(tmp_path)
    assert [(i["gun"], i["neden"]) for i in x] == [(GUNLER[D10 + eksik], "ZAMAN_GECIKMELI")] and x[0]["fiyat_ham"] == 100 + D10 + eksik
    assert sum(i["tur"] == "ZAMAN_ERTELENDI" for i in islemler(tmp_path)) == 1 and not d["pozisyonlar"] and not d["bekleyen_cikis"]
    calis(tmp_path, s, ADAY)                                                   # yeniden calistirma tekrarlamaz
    assert len(_satis(tmp_path)) == 1


def test_fiyat_varsa_davranis_ayni(tmp_path):
    calis(tmp_path, _seri(), ADAY)
    assert [(i["gun"], i["neden"]) for i in _satis(tmp_path)] == [(GUNLER[D10], "ZAMAN")]


def test_acilis_sifirsa_satis_yazilmaz(tmp_path):
    s = _seri()
    del s[GUNLER[D10]]["AAA"]
    s[GUNLER[D10 + 1]]["AAA"] = (0.0, 1.0, 1.0, 130.0, 1e8)
    calis(tmp_path, s, ADAY)
    x = _satis(tmp_path)
    assert len(x) == 1 and x[0]["gun"] == GUNLER[D10 + 2] and x[0]["fiyat_ham"] > 100


def test_fiyatsiz_bekleyen_cikis_yer_bosaltmaz():
    s, g = _seri(), GUNLER[-1]
    poz = {k: {"karar_gun": GUNLER[0]} for k in ("X1", "X2", "X3")}
    d = {"nakit": 1e6, "pozisyonlar": {k: dict(v, adet=0, son_fiyat=1) for k, v in poz.items()}, "bekleyen_cikis": {"X1": "ZAMAN_GECIKMELI"}}
    kayit = {"durum": "TAMAM", "arastir": ["AAA"]}
    simdi = dt.datetime(2026, 12, 1)
    assert G.plan_kur(d, g, len(GUNLER) - 1, s, GUNLER, {}, kayit, simdi)["atlananlar"][0]["neden"] == "AZAMI_POZISYON"
    s[g]["X1"] = s[g]["AAA"]                                                    # fiyat donunce yer acilir
    assert G.plan_kur(d, g, len(GUNLER) - 1, s, GUNLER, {}, kayit, simdi)["emirler"]


def test_rapor_iki_farki_yan_yana_ve_ayni_sayi(tmp_path):
    d = calis(tmp_path, _seri(), ADAY)
    m = G.md(d, str(tmp_path))
    assert "defter − ikiz" in m and "aynı pencere sepeti" in m and "seçimin katkısı" not in m
    assert GK.sepet_farki(d, islemler(tmp_path)) == G.ayni_pencere(d, islemler(tmp_path))
    for y in ("golge_defter.py", "geri_test_uzun.py", "brifing_on_kontrol.py"):
        assert "seçimin katkısı" not in open(y, encoding="utf-8").read(), y


def test_takip_farki_son_ortak_seansta_biter():
    i = pd.to_datetime(["2026-12-18", "2026-12-21", "2026-12-22"])
    h, l = pd.Series([100.0, 102.0, 90.0], index=i), pd.Series([1.0, 1.0, 1.0], index=i)
    d = Y.donem(h, l, pd.Series([1000.0, 1010.0], index=i[:2]), None, .226, 0, 0)                      # BYF Sali, endeks Pazartesi bitiyor
    assert d["takip_son"] == "2026-12-21" and d["takip_farki_puan"] == 1.0 and d["takip_eksik_seans"] == ["2026-12-22"] and d["hisse_araci_pct"] == -10.0
    d = Y.donem(h, l, pd.Series([1000.0], index=i[:1]), None, .226, 0, 0)
    assert d["takip_farki_puan"] is None and d["xu030_pct"] is None


def test_resmi_xu030_okunur(tmp_path):
    y = tmp_path / "r.json"
    y.write_text(json.dumps({"2026-12-22": {"XU030": {"son": 2}}, "2026-12-21": {"XU030": {"son": 1}}, "x": {}}), encoding="utf-8")
    assert list(Y.resmi_xu030(str(y))) == [1.0, 2.0] and Y.resmi_xu030(str(tmp_path / "yok")) is None


def test_sonradan_kurulan_kol_sayilmaz():
    k = {"2026-12-14": {"ana_yayin": "ZAMANINDA", "kollar": {"ANA": ["A"], "KAPSAM": ["A"], "ICSTOPSUZ": ["A"], "VETOSUZ": ["A"]}}}
    s, yz = {"2026-12-14": {}}, {"2026-12-14": "2026-12-14T17:37"}

    def b(kol):
        x = AK.olc(k, s, {}, yz=yz, yz_kol=kol)[1]["KAPSAM"]
        return x["gec_yayin"], x["yayin_kaniti_yok"], x["ayni_secim"]
    assert b({"2026-12-14": "2026-12-21T17:37"}) == (1, 0, 0) and b({}) == (0, 1, 0) and b({"2026-12-14": "2026-12-14T17:38"}) == (0, 0, 1)
    assert "data/aday_golge_kol/yayin_zamani.json" in open(".github/workflows/aday_tablosu.yml", encoding="utf-8").read()


def test_hak_kullanimi_uyarisi(tmp_path):
    y = tmp_path / "h.json"
    y.write_text(json.dumps({"olaylar": {"AAA": [{"gun": g, "tur": "temettu", "deger": 2.0} for g in ("2026-12-23", "2026-12-28")]}}), encoding="utf-8")
    p = {"agirlik": {"AAA": 1.0}, "giris_gun": "2026-12-23"}
    assert len(M.hak_uyari(p, "2026-12-29", str(y))) == 1                       # giris gunundeki hak kullanimi kapanista zaten fiyatta
    assert not M.hak_uyari(dict(p, duzeltmeler=[{"gun": "2026-12-28", "kod": "AAA", "temettu_tl": 1.7}]), "2026-12-29", str(y))
    assert not M.hak_uyari(p, "2026-12-24", str(y))


def test_sepet_disi_gorunur():
    u = {"2026Q4": {"uyeler": ["A", "B"]}}
    s = {"2026-12-22": {"A": (1, 1, 1, 100.0, 1), "B": (1, 1, 1, 100.0, 1)}, "2026-12-23": {"A": (1, 1, 1, 50.0, 1), "B": (1, 1, 1, 109.9, 1)}}
    assert M.sepet_disi(s, u, *s) == ["A %-50.0"]


def test_mp2_fark_ayristirmasi_toplami_verir():
    import test_paket202 as T
    s = T.seri(lambda i: 100 + i)
    a, b = M.hesapla(T.P, s, T.UY, T.faiz), Z.yurut(T.P, s, T.faiz, {g: ("SAVUNMA", frozenset()) for g in T.GUN[3:]})
    fark, df = b["seyir"][-1]["toplam"] - a["seyir"][-1]["toplam"], b["faiz_tl"] - a["faiz_tl"]
    fiyat = sum(x["adet"] * (s[T.GUN[-1]][x["kod"]][3] - x["acilis"]) for x in b["islem"])       # ayri yoldan: degisen adet x (son - islem acilisi)
    assert fark == pytest.approx(fiyat + df - b["maliyet"], abs=0.1) and fiyat < 0 < df
