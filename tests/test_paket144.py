import datetime as dt
import pandas as pd
import alarm_karne as ak
import h16_alarm_rejim as h


def _al(gun):
    return {"sinyal": "P3_SKOR_AL", "sembol": "TCELL", "_gun": gun, "_t_utc": pd.Timestamp(f"{gun}T08:00Z"),
            "zaman_utc": f"{gun}T08:00:00Z", "fiyat": 50.0}


def test_karne_eksik_islem_gunu_ileri_kaydirmaz():
    gun = pd.bdate_range("2026-12-01", "2026-12-31").drop(pd.Timestamp("2026-12-15"))   # XU serisinde 15.12 yok
    xu = pd.DataFrame({"Close": 100.0}, index=gun)
    df = pd.DataFrame({"Close": 50.0, "HamClose": 50.0, "HamHigh": 51.0, "HamLow": 49.0}, index=pd.bdate_range("2026-12-01", "2026-12-31"))
    ak.ATLANAN_TABAN.clear()
    o, _ = ak.olaylari_kur([_al(dt.date(2026, 12, 15))], {"TCELL": df}, xu)
    assert o == [] and ak.ATLANAN_TABAN == {"2026-12-15": 1}
    o2, _ = ak.olaylari_kur([_al(dt.date(2026, 12, 13))], {"TCELL": df}, xu)    # Pazar -> Pazartesi'ye tasinir
    assert o2 and o2[0]["taban_gun"] == "2026-12-14"


def _seri(n, s_fn, r1_fn):
    return [{"gun": f"g{i}", "S": s_fn(i), "D": s_fn(i), "r": 0.001 * ((i * 7) % 5 - 2), "R1": r1_fn(i), "R3": r1_fn(i)} for i in range(n)]


def test_h16_plasebo_guclu_ve_bos_etki():
    import math
    guclu = _seri(60, lambda i: math.sin(i * 1.3), lambda i: 0.01 * math.sin(i * 1.3) + 0.0005 * ((i * 3) % 7 - 3))
    r = h.iddia(guclu, "S", "R1", 0, sim=400)
    assert r["durum"] == "OK" and r["b"] > 0 and r["plasebo_p"] < 0.05
    bos = _seri(60, lambda i: math.sin(i * 1.3), lambda i: 0.001 * ((i * 11) % 9 - 4))
    assert h.iddia(bos, "S", "R1", 0, sim=400)["plasebo_p"] > 0.01
    assert h.iddia(guclu, "S", "R1", 0, yalniz_sayim=True) == {"n": 60, "durum": "ARA_SAYIM"}


def test_h16_karar_kurallari():
    assert h.karar({"n": 26, "plasebo_p": 0.0001}, "2026-12-31").startswith("DURUM_RAPORU")
    assert h.karar({"n": 41, "plasebo_p": 0.001}, "2027-01-29") == "ERKEN_GECTI"
    assert h.karar({"n": 41, "plasebo_p": 0.01}, "2027-01-29") == "DEVAM"
    assert h.karar({"n": 70, "plasebo_p": 0.03}, "2027-04-30") == "GECTI"
    assert h.karar({"n": 55, "plasebo_p": 0.001}, "2027-04-30") == "VERI_YETERSIZ"


def test_h16_resmi_bakis_takvimi():
    t = set()
    assert h.bekleyen_bakis(dt.date(2026, 12, 30), t, set()) is None
    assert h.bekleyen_bakis(dt.date(2027, 1, 1), t, set()) == "2026-12-31"
    assert h.bekleyen_bakis(dt.date(2027, 1, 4), t, {"2026-12-31"}) is None
    assert h.bekleyen_bakis(dt.date(2027, 2, 1), t, {"2026-12-31"}) == "2027-01-29"


def test_h16_kapsama_dislamasi():
    s = h.gunluk_seri([], ["2026-11-24", "2026-11-25"], {"2026-11-24": {"beklenen": 32, "gelen": 20}},
                      {"2026-11-24": 100.0, "2026-11-25": 101.0})
    assert s[0]["disarida"] == "kapsama_80_alti" and s[1]["disarida"] == "kapsama_kaydi_yok"
