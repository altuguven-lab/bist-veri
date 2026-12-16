import datetime as dt
import sabit_getiri as s

KURAL = {"dibs_tl": {"ad": "DIBS", "oran": 0, "bitis": "2026-12-31", "sonra": 10},
         "mevduat_tl_6ay": {"ad": "M", "oran": 17.5, "bitis": "2026-12-31", "sonra": None},
         "mevduat_doviz": {"ad": "D", "oran": 25, "bitis": None, "sonra": None}}
B = dt.date(2026, 12, 16)


def test_stopaj_ve_bitis_uyarisi():
    a = {"ad": "DIBS 2Y", "seri": "TR02Y", "kotasyon": "yillik_bilesik", "vade_gun": 730, "para_birimi": "TRY", "stopaj": "dibs_tl"}
    r = s.arac_hesapla(a, 38.0, "2026-12-15", KURAL, B)
    assert r["net_yillik_pct"] == 38.0 and r["stopaj_bitis"] == "2026-12-31" and r["bitis_sonrasi_net_yillik_pct"] == 34.2
    r2 = s.arac_hesapla(a, 38.0, "2027-01-05", KURAL, dt.date(2027, 1, 5))   # bitisten sonra varsayilan oran
    assert r2["stopaj_pct"] == 10 and r2["net_yillik_pct"] == 34.2


def test_basit_kotasyon_bilesige_ve_mevduat():
    a = {"ad": "TL 3ay", "seri": "X", "kotasyon": "basit", "vade_gun": 91, "para_birimi": "TRY", "stopaj": "mevduat_tl_6ay"}
    r = s.arac_hesapla(a, 40.0, "04-12-2026", KURAL, B)
    assert r["net_basit_pct"] == 33.0 and r["net_yillik_pct"] > 33.0 and "bitis_sonrasi_net_yillik_pct" not in r


def test_senaryo_ve_basabas():
    tl = s.arac_hesapla({"ad": "TL", "seri": "a", "kotasyon": "yillik_bilesik", "vade_gun": 365, "para_birimi": "TRY", "stopaj": "dibs_tl"},
                        30.0, "x", KURAL, B)
    usd = s.arac_hesapla({"ad": "USD", "seri": "b", "kotasyon": "yillik_bilesik", "vade_gun": 365, "para_birimi": "USD", "stopaj": "mevduat_doviz"},
                         4.0, "x", KURAL, B)
    sen = {"anket": {"deger_kaybi_pct": 20.0, "kaynak": "t"}}
    sira = s.karsilastir([tl, usd], sen, {"pct": 25.0, "donem": "x"})
    assert usd["net_yillik_pct"] == 3.0 and usd["senaryo"]["anket"]["tl_pct"] == 23.6
    assert round(usd["basabas_deger_kaybi_pct"], 1) == 26.2 and sira["anket"][0] == "TL"
    assert tl["senaryo"]["anket"]["tl_reel_pct"] == 4.0


def test_veri_yok_ve_belirsiz_stopaj():
    r = s.arac_hesapla({"ad": "E", "seri": "e", "kotasyon": "basit", "vade_gun": 91, "para_birimi": "USD", "stopaj": "yok"}, None, None, KURAL, B)
    assert r["durum"] == "VERI_YOK"
    r2 = s.arac_hesapla({"ad": "E", "seri": "e", "kotasyon": "yillik_bilesik", "vade_gun": 365, "para_birimi": "USD", "stopaj": "yok"}, 6.0, "x", KURAL, B)
    # 16.12 (paket155): belirsiz stopajda net hesaplanmaz, siralama disi; brut yalniz bilgi
    assert r2["durum"] == "STOPAJ_BELIRSIZ" and r2["brut_yillik_pct"] == 6.0 and "belirsiz" in r2["not"]


def test_config_tutarli():
    import yaml
    c = yaml.safe_load(open("config/sabit_getiri.yml", encoding="utf-8"))
    k = yaml.safe_load(open("config/stopaj_kurallari.yml", encoding="utf-8"))["kurallar"]
    assert all(a["stopaj"] in k for a in c["araclar"])
    assert all(v.get("bitis") is None or dt.date.fromisoformat(v["bitis"]) for v in k.values())
