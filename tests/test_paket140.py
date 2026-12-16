import vadeli_reel_faiz as v

EGRI = [{"vade": "2026-12-31", "kalan_gun": 16, "uzlasma": 51.881, "ap": 2522883.0, "hacim_tl": 15.1e9},
        {"vade": "2027-03-31", "kalan_gun": 106, "uzlasma": 55.906, "ap": 198018.0, "hacim_tl": 242e6},
        {"vade": "2027-11-30", "kalan_gun": 350, "uzlasma": 67.396, "ap": 1827.0, "hacim_tl": 0.0}]


def test_parite_ve_likidite():
    e = v.egri_hesapla(EGRI, 51.1574, 3.75)
    assert [x["likit"] for x in e] == [True, True, False]
    assert 35.5 < e[1]["ima_tl_faizi_basit_yillik_pct"] < 36.5
    # USD faizi sifir ve F=S ise TL faizi sifir
    assert v.egri_hesapla([{"vade": "x", "kalan_gun": 365, "uzlasma": 10.0, "ap": 1e6, "hacim_tl": 1e9}], 10.0, 0)[0]["ima_tl_faizi_basit_yillik_pct"] == 0


def test_reel_ve_tasima_primi_likit_vadeden():
    enf = {"piyasa_katilimcilari": {"pct": 24.11, "donem": "2026-12"}, "hanehalki": {"pct": 43.24, "donem": "2026-11"}}
    o = v.hesapla("2026-12-15", {"egri": EGRI}, 51.1574, "test", 3.75, "test", enf, {"deger": 61.8865, "donem": "2026-12"})
    assert o["durum"] == "OK" and o["gosterge"]["vade"] == "2027-03-31"
    assert o["gosterge"]["reel_faiz_pct"]["piyasa_katilimcilari"] > 0 > o["gosterge"]["reel_faiz_pct"]["hanehalki"]
    assert o["tasima_primi"]["gosterge_vade"] == "2027-03-31" and o["tasima_primi"]["fark_puan"] > 0


def test_likit_vade_yoksa_ve_arsiv(tmp_path):
    sig = [dict(EGRI[2])]
    o = v.hesapla("2026-12-15", {"egri": sig}, 51.0, "t", 3.75, "t", {}, None)
    assert o["durum"] == "LIKIT_VADE_YOK" and not v.arsive_ekle(o, kok=str(tmp_path))
    ok = v.hesapla("2026-12-15", {"egri": EGRI}, 51.1574, "t", 3.75, "t", {}, None)
    assert v.arsive_ekle(ok, kok=str(tmp_path)) and not v.arsive_ekle(ok, kok=str(tmp_path))


def test_usd_faizi_varsayim_acik_yazilir(monkeypatch):
    monkeypatch.setattr(v, "oku", lambda y: {"gostergeler": {}})
    pct, kaynak = v.usd_faizi()
    assert pct == v.USD_VARSAYIM and "VARSAYIM" in kaynak
