"""paket104 (09.12): donem ici cikarim, config uretimi teyidi, fiyat kapsami."""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bist100_config_uret as cu  # noqa: E402
import bist100_uyelik_geri as b  # noqa: E402
import eski_uye_fiyat_kapsama as ek  # noqa: E402


def test_cikarim_ayni_ceyrek_yedegi():
    capa = {f"S{i:03d}" for i in range(99)} | {"Y1"}          # A 2026Q3'te alindi ama donem icinde cikti, yerine Y1 girdi
    deg = {"2026Q4": (set(), set()), "2026Q3": ({"A"}, {"OLD"})}
    M, u = b.kur(deg, "2026Q4", capa, {"2026Q3": ["Y1", "Y2"]}, [])
    assert "A" in M["2026Q3"] and "Y1" not in M["2026Q3"] and len(M["2026Q3"]) == 100
    assert "OLD" in M["2026Q2"] and "A" not in M["2026Q2"]
    assert b.kesinlik("2026Q3") == "CIKARIM" and b.kesinlik("2026Q2") == "DUYURU"
    assert not u


def test_baslik_olayi_geri_alinir():
    capa = {f"S{i:03d}" for i in range(99)} | {"Y1"}
    deg = {"2026Q4": (set(), set()), "2026Q3": ({"K"}, {"OLD"})}
    # K 2026Q3'te alindi; baslik olayi: K 2026-06-17'de (2026Q2) degil, 2026Q3 icinde cikti -> cikarim ile yakalanir
    M, _ = b.kur(deg, "2026Q4", capa, {"2026Q3": ["Y1"]}, [("2026-08-10", "K", "x")])
    assert "K" in M["2026Q3"] and len(M["2026Q3"]) == 100


def test_donem_ici_baslik_eslesme():
    d = [{"tur": "Endeks İçeriklerinde Yapılan Dönem İçi Değişiklikler", "tarih": "2026-06-17",
          "baslik": "KONTROLMATIK TEKNOLOJI Paylarının Yakın İzleme Pazarına Alınmasına Bağlı Olarak BIST Pay Endeksleri Kapsamında"},
         {"tur": "Endeks İçeriklerinde Yapılan Dönem İçi Değişiklikler", "tarih": "2026-06-12",
          "baslik": "KONTROLMATIK TEKNOLOJI paylarının BIST Kurumsal Yönetim Endeksi kapsamından çıkarılması hk."},
         {"tur": "Endeks İçeriklerinde Yapılan Dönem İçi Değişiklikler", "tarih": "2026-11-30",
          "baslik": "PRIZMA PRESS MATBAACILIK, SEKURO PLASTIK ve TUGCELIK Paylarının Yakın İzleme Pazarına Alınmasına Bağlı"}]
    ol, es = b.donem_ici_olaylar(d, {"KONTR": "KONTROLMATIK TEKNOLOJI", "PRZMA": "PRIZMA PRESS MATBAACILIK", "SEKUR": "SEKURO PLASTIK"})
    assert [o[1] for o in ol] == ["KONTR", "PRZMA", "SEKUR"] and any("TUGCELIK" in e for e in es)


def test_config_teyit():
    uy = {f"S{i:03d}" for i in range(98)} | {"A", "B"}
    duy = {"al": {"A", "B"}, "cik": {"X"}, "yedek": ["Y1", "Y2"], "adlar": {}}
    t, son, ug = cu.teyit_et(uy, {"S001": "ORNEK SIRKET"}, "2026Q4", duy, [], sorted(uy), "2026-12-09")
    assert all(v["gecti"] for v in t.values()) and son == uy and not ug
    t2, _, _ = cu.teyit_et(uy | {"X"}, {}, "2026Q4", duy, [], None, "2026-12-09")
    assert not t2["T1_100_pay"]["gecti"] and not t2["T2_donem_duyurusu"]["gecti"] and not t2["T4_gecmis_kurulum"]["gecti"]
    olay = [{"tur": "Endeks İçeriklerinde Yapılan Dönem İçi Değişiklikler", "tarih": "2026-11-30",
             "baslik": "ORNEK SIRKET Paylarının Yakın İzleme Pazarına Alınmasına Bağlı Olarak BIST Pay Endeksleri"}]
    t3, son3, ug3 = cu.teyit_et(uy, {"S001": "ORNEK SIRKET"}, "2026Q4", duy, olay, sorted(uy), "2026-12-09")
    assert "S001" not in son3 and "Y1" in son3 and len(son3) == 100 and ug3


def test_fiyat_kapsama():
    t = pd.bdate_range("2026-10-01", "2026-12-31")
    u = {"2026Q4": {"bas": "2026-10-01", "uyeler": ["A", "B"]}}
    c = ek.kapsama(u, {"A": pd.Series(1.0, index=t), "B": pd.Series(1.0, index=t[:10])}, t)
    assert c["2026Q4"]["fiyatsiz"] == ["B"] and c["2026Q4"]["oran"] == 0.5


def test_kap_metin_olaylari_ve_kod_degisikligi():
    liste = {"tum": {"1": {"publishDate": "19.10.2017 18:05:38", "relatedStocks": "HURGZ, NTHOL, NTTUR"},
                     "2": {"publishDate": "24.05.2018 09:35:50"},
                     "3": {"publishDate": "28.12.2017 17:52:04", "relatedStocks": "YAZIC"}},
             "metinler": {
                 "1": "Net Turizm'in BIST 100 Endeksi'nden çıkarılması nedeniyle, Hürriyet Gzt. 20.10.2017 tarihinden itibaren BIST 100, "
                      "BIST 100-30 endekslerine alınacak.",
                 "2": "24/05/2018 tarihinden itibaren SOKM.E payı BIST 100 ve BIST 30 Endekslerine dahil edilecek; DGATE.E payı BIST 100 "
                      "Endeksi'nden, OTKAR.E payı ise BIST 30 Endeksi'nden çıkarılacaktır.",
                 "3": "CLEBI.E, AGHOL.E (eski işlem kodu YAZIC.E) payları 02/01/2018 tarihinden itibaren BIST 100 Endeksi'nden çıkarılmıştır."}}
    ol, dg, coz = b.kap_metin_olaylari(liste, {"HURGZ": "HURRIYET GZT."})
    assert {(o["tarih"], tuple(o["al"]), tuple(o["cik"])) for o in ol} == {("2017-10-20", ("HURGZ",), ("NTTUR",)),
                                                                          ("2018-05-24", ("SOKM",), ("DGATE",))}
    assert ("2018-01-02", "YAZIC", "AGHOL", "KAP 3") in dg and not coz


def test_kur_kesin_olay_ve_kod_degisikligi():
    capa = {f"S{i:03d}" for i in range(97)} | {"SOKM", "AGHOL", "EFOR"}
    deg = {"2026Q4": (set(), set()), "2026Q3": (set(), set()), "2026Q2": ({"EFORC"}, {"OLD"})}
    kesin = [{"tarih": "2026-08-10", "al": {"SOKM"}, "cik": {"DGATE"}, "kaynak": "KAP x"}]
    kod = [("2026-07-15", "EFORC", "EFOR", "KAP y")]
    M, u = b.kur(deg, "2026Q4", capa, {}, [], kesin, kod)
    assert "DGATE" in M["2026Q3"] and "SOKM" not in M["2026Q3"]
    assert "EFORC" in M["2026Q2"] and "EFOR" not in M["2026Q2"] and "EFORC" not in M["2026Q1"] and "OLD" in M["2026Q1"]
    assert not u and all(len(v) == 100 for v in M.values())


def test_endeks_sirketlerinde_degisiklik_tablosu():
    liste = {"tum": {"9": {"publishDate": "07.02.2018 17:22:34", "subject": "Endeks Şirketlerinde Değişiklik",
                           "relatedStocks": "CRFSA, ENJSA, GOLTS, SKBNK"}},
             "metinler": {"9": "Pay Adı Kapsamına Dahil Edildiği Endeks ... ENERJISA ENERJI XU100 14/02/2018 ENERJISA ENERJI XU050 "
                               "14/02/2018 CARREFOURSA XTUMY 14/02/2018 CARREFOURSA XU100 14/02/2018 SEKERBANK XU030 14/02/2018"}}
    ol, _, coz = b.kap_metin_olaylari(liste, {"ENJSA": "ENERJISA ENERJI", "CRFSA": "CARREFOURSA"})
    assert len(ol) == 1 and ol[0]["degis"] == {"ENJSA", "CRFSA"} and ol[0]["tarih"] == "2018-02-14"
    capa = {f"S{i:03d}" for i in range(99)} | {"ENJSA"}
    M, u = b.kur({"2018Q2": (set(), set())}, "2018Q2", capa, {}, [], [dict(ol[0], tarih="2018-02-14")], [])
    assert "CRFSA" in M["2018Q1"] and "ENJSA" not in M["2018Q1"] and len(M["2018Q1"]) == 100
