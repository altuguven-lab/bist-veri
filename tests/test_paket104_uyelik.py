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
