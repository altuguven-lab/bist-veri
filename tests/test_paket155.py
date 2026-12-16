import datetime as dt

import sabit_getiri as sg

A = {"ad": "x", "para_birimi": "TRY", "seri": "s", "kotasyon": "basit", "vade_gun": 91, "stopaj": "k", "kaynak": "evds"}


def test_stopaj_belirsiz_siralama_disi():
    r = sg.arac_hesapla(A, 40.0, "2026-12-04", {"k": {"ad": "k", "oran": None}}, dt.date(2026, 12, 16))
    assert r["durum"] == "STOPAJ_BELIRSIZ" and "net_yillik_pct" not in r and r["brut_yillik_pct"] > 40
    s = sg.karsilastir([r], {"anket": {"deger_kaybi_pct": 20, "kaynak": "-"}}, None)
    assert s == {"anket": []}


def test_bitis_sonrasi_bilinmeyen_oran_otomatik_disarida():
    k = {"k": {"ad": "k", "oran": 17.5, "bitis": "2026-12-31", "sonra": None}}
    assert sg.arac_hesapla(A, 40.0, "-", k, dt.date(2026, 12, 16))["durum"] == "OK"
    assert sg.arac_hesapla(A, 40.0, "-", k, dt.date(2027, 1, 4))["durum"] == "STOPAJ_BELIRSIZ"


def test_fiyat_turu():
    k = {"k": {"ad": "k", "oran": 0}}
    assert sg.arac_hesapla(A, 40.0, "-", k, dt.date(2026, 12, 16))["fiyat_turu"] == "ortalama"
    assert sg.arac_hesapla({**A, "kaynak": "piyasa_gunluk"}, 40.0, "-", k, dt.date(2026, 12, 16))["fiyat_turu"] == "gosterge"
    assert sg.arac_hesapla({**A, "ucret_pct": 1.5}, 40.0, "-", k, dt.date(2026, 12, 16))["fiyat_turu"] == "varsayim"
