"""paket206: alarm_uyum.py - sentetik veriyle her kontrolun hem gecmesi hem yakalamasi."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import alarm_uyum as u  # noqa: E402

GUN = [f"2026-11-{g:02d}" for g in range(1, 31)]
SAAT = ["10:00", "10:15", "10:30", "10:45", "11:00", "11:15", "11:30", "11:45", "12:00", "12:15", "12:30"]


def seri(kapanis_son=None, hacim_son=100):
    B = [(g, s, 100, 101, 99, 100, 100) for g in GUN for s in SAAT]
    if kapanis_son:
        B[-1] = (GUN[-1], SAAT[-1], 100, kapanis_son, 100, kapanis_son, hacim_son)
    return B


def alarm(sinyal, saat=SAAT[-1], gun=GUN[-1], **k):
    r = {"sembol": "X", "gun": gun, "saat": saat, "sinyal": sinyal, "fiyat": "102", "skor0": "40", "kgs0": "60", "relvol0": "1.5", "rejim": "1",
         "p3ozet": "1032", "stop": "98", "poz_kaynak": "NONE", "karar": "IZLE", "v112n": "10", "zaman_utc": "a"}
    r.update({a: b for a, b in k.items()})
    return r


def kos(A, B=None):
    return u.denetle(A, {"X": B or seri(102, 150)})


def test_uyumlu_p3():
    s, kotu, k4, *_ = kos([alarm("P3_SKOR_AL")])
    assert (s["K1_fiyat"]["uyumlu"], s["K2_relvol"]["uyumlu"], s["K3_p3_skor_al"]["uyumlu"]) == (1, 1, 1)
    assert k4 == {"bakilan_bar": 1, "p3_geldi": 1, "aday_eksik": 0} and not [x for x in kotu if x["kontrol"] != "K7_gunluk_ozet"]


def test_p3_her_kural_yakalanir():
    for degis, ad in (({"skor0": "31.9"}, "skor"), ({"relvol0": "1.1"}, "relvol"), ({"p3ozet": "1132"}, "defensive")):
        _, kotu, *_ = kos([alarm("P3_SKOR_AL", **degis)])
        assert any(x["kontrol"] == "K3_p3_skor_al" and ad in x["neden"] for x in kotu), ad
    for c, ad in ((100.2, "tepe"), (109, "kovalama"), (106, "stop_mesafe")):
        _, kotu, *_ = kos([alarm("P3_SKOR_AL", fiyat=str(c))], seri(c, 150))
        assert any(x["kontrol"] == "K3_p3_skor_al" and ad in x["neden"] for x in kotu), ad


def test_p3_gunde_tek_ve_fiyat_hacim_sapmasi():
    _, kotu, *_ = kos([alarm("P3_SKOR_AL", saat="12:15"), alarm("P3_SKOR_AL")])
    assert any("gunde_tek" in x["neden"] for x in kotu)
    s, *_ = kos([alarm("P4_HAZIRLIK", fiyat="103", relvol0="3")])
    assert s["K1_fiyat"]["uyumsuz"] == 1 and s["K2_relvol"]["uyumsuz"] == 1


def test_ic_stop():
    assert kos([alarm("IC_STOP", stop="100")])[0]["K5_ic_stop"]["uyumlu"] == 1
    assert kos([alarm("IC_STOP", stop="98")])[0]["K5_ic_stop"]["uyumsuz"] == 1


def test_bekleme_siniri():
    for saat, bozuk in (("11:45", 1), ("11:30", 0)):   # 3 bar yasak, 4 bar serbest
        assert kos([alarm("P4_HAZIRLIK", saat=saat), alarm("P3_HACIM_BEKLE")])[0]["K6_bekleme"]["uyumsuz"] == bozuk
    # GUNLUK_OZET / IC_STOP / P3_SKOR_AL beklemeye bagli degil
    assert kos([alarm("P4_HAZIRLIK", saat="12:15"), alarm("P3_SKOR_AL")])[0]["K6_bekleme"]["uyumsuz"] == 0


def test_mesaj_kurallari():
    for a in (alarm("P2_ADAY", karar="PAS GEC"), alarm("P4_HAZIRLIK", poz_kaynak="INTERNAL"), alarm("TASIMA"), alarm("P3_HACIM_BEKLE", karar="AL")):
        assert kos([a])[0]["K8_mesaj"]["uyumsuz"] == 1, a["sinyal"]


def test_durum():
    A = [alarm("P4_HAZIRLIK", saat="10:00", v112n="12"), alarm("P4_HAZIRLIK", saat="11:00", v112n="9"),
         alarm("P3_RADAR", saat="11:00", v112n="9", skor0="41")]
    d = u.durum(A)
    assert [x["sayac"] for x in d["yeniden_baslama"]] == [[12, 9]] and len(d["cift_kopya"]) == 1
    assert [(x["ilk_bar"], x["son_bar"]) for x in d["sessiz_dilim"]] == [("11:15", "18:00")]


def test_kapanis_bari_ve_bos_deger(tmp_path):
    import gzip
    import json
    y = tmp_path / "2026/11"
    y.mkdir(parents=True)
    with gzip.open(y / "02.json.gz", "wt") as fh:
        json.dump({"tarih": "2026-11-02", "veri": {"X": [["17:45", 1, 1, 1, 1, 5]]}}, fh)
    B = u.barlar(str(tmp_path))["X"]
    assert [b[1] for b in B] == ["17:45", "18:00"] and B[1][5] is None
    assert u.relvol_seri(B)[1] == (None, 0)
    s, *_ = u.denetle([alarm("GUNLUK_OZET", gun="2026-11-02", saat="18:00")], {"X": B})
    assert s["K1_fiyat"]["olculemedi"] == 1
