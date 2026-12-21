"""paket190 (21.12.2026): C1 aday gun ici kapsami, C2 acilis boslugu, C3 alarm->simdi, C4/C5 golge kollar. Gozlem amaclidir."""
import datetime as dt
import json
import sys
import types

import acilis_boslugu as B
import aday_golge_kol as G
import alarm_anlik as M


def test_aday_ek_semboller(tmp_path, monkeypatch):
    sys.modules.setdefault("yfinance", types.ModuleType("yfinance"))
    import fetch_bist as F
    (tmp_path / "2026-12-18.json").write_text(json.dumps({"arastir": ["DOHOL", "ALARK"], "izle": ["CCOLA", "AKBNK"]}))
    assert F.aday_ek_semboller({"ALARK", "AKBNK"}, kok=str(tmp_path)) == ["DOHOL", "CCOLA"]
    assert F.aday_ek_semboller(set(), kok=str(tmp_path / "yok")) == []


def test_alarm_anlik_kur():
    canli = [{"zaman_utc": "2026-12-21T07:00:00Z", "sembol": "ISCTR", "sinyal": "P3_SKOR_AL", "karar": "ADAY AL", "fiyat": "11.17"},
             {"zaman_utc": "2026-12-21T07:15:00Z", "sembol": "ISCTR", "sinyal": "P3_SKOR_AL", "karar": "ADAY AL", "fiyat": "11.30"},
             {"zaman_utc": "2026-12-21T07:30:00Z", "sembol": "ASELS", "sinyal": "IC_STOP", "karar": "ADAY AL", "fiyat": "358"},
             {"zaman_utc": "2026-12-21T07:30:00Z", "sembol": "MGROS", "sinyal": "P4_HAZIRLIK", "karar": "PAS GEC", "fiyat": "1"}]
    intraday = {"seriler": {"ISCTR": [{"t": "2026-12-21 11:45:00+03:00", "k": 11.46}], "ASELS": [{"t": "x", "k": 357.0}]}}
    o = M.kur("2026-12-21", canli, intraday, {"ISCTR": 11.09, "ASELS": 354.25}, {"gun": "2026-12-18", "arastir": ["ISCTR"], "izle": []})
    assert [(r["kod"], r["tip"], r["saat_tr"]) for r in o["alarmlar"]] == [("ISCTR", "giris", "10:00"), ("ASELS", "risk", "10:30")]
    assert o["alarmlar"][0]["alarmdan_pct"] == 2.6 and o["adaylar"][0]["gun_ici_pct"] == 3.34
    assert "KANIT YOK" in M.md(dict(o, onceki_kapanis_gunu="2026-12-18"))


def test_acilis_boslugu():
    seri = {"2026-12-17": {"A": (10, 10, 1), "B": (10, 10, 1), "C": (10, 10, 1)},
            "2026-12-18": {"A": (10.5, 10.2, 1), "B": (10.1, 10.0, 1), "C": (13.0, 13.0, 1)}}
    uyelik = {"2026Q4": {"uyeler": ["A", "B", "C"]}}
    alarm = lambda g: ({"A": {"saat_tr": "10:15", "sinyal": "P3_SKOR_AL", "fiyat": "10.6"}}, 5)
    s, gunluk = B.hesapla(seri, uyelik, {"A"}, alarm_bul=alarm, aday_bul=lambda g: {"satirlar": [{"kod": "A", "durum": "IZLE"}]})
    assert [r["kod"] for r in s] == ["A", "C"] and s[0]["alarm_1030_oncesi"] and s[1]["olasi_sermaye_islemi"]
    z = B.ozet(s)
    assert z["yukari"] == 1 and z["yukari_pine_evreninde"] == 1 and z["yukari_onceki_gun_izle"] == 1


SATIR = [{"kod": "DOHOL", "skor": 2, "rs20_puan": 16, "C": 0, "neden": []},
         {"kod": "TOASO", "skor": 2, "rs20_puan": 22, "C": 1, "neden": ["CELISKI"]},
         {"kod": "ALARK", "skor": 2, "rs20_puan": 9, "C": 0, "neden": []},
         {"kod": "ASTOR", "skor": 2, "rs20_puan": 17, "C": 1, "neden": ["SPK", "CELISKI"]},
         {"kod": "CCOLA", "skor": 2, "rs20_puan": 8, "C": 0, "neden": []},
         {"kod": "BRSAN", "skor": 1, "rs20_puan": 18, "C": 0, "neden": ["SKOR<2"]}]


def test_golge_kollar():
    k = G.kollar({"arastir": ["DOHOL", "ALARK", "CCOLA"], "satirlar": SATIR}, ["TOASO", "ALARK", "ASTOR"], set())
    assert k["ANA"] == ["DOHOL", "ALARK", "CCOLA"]
    assert k["KAPSAM"] == ["ALARK"]                                    # TOASO veto, ASTOR SPK
    assert k["ICSTOPSUZ"] == ["TOASO", "DOHOL", "ALARK"]              # yeni C bos -> TOASO uygun; SPK kalir
    assert k["VETOSUZ"] == k["ICSTOPSUZ"]
    k2 = G.kollar({"arastir": [], "satirlar": SATIR}, [], {"TOASO"})
    assert k2["ICSTOPSUZ"] == ["DOHOL", "ALARK", "CCOLA"]


def test_kayit_degismez_ve_hukum_onaysiz(tmp_path):
    simdi = dt.datetime(2026, 12, 21, 18, tzinfo=dt.timezone.utc)
    k = {"durum": "TAMAM", "arastir": ["DOHOL"], "satirlar": SATIR}
    assert G.kaydet("2026-12-18", k, ["ALARK"], simdi, kok=str(tmp_path), risk_bul=lambda g: set())
    assert G.kaydet("2026-12-18", k, ["X"], simdi, kok=str(tmp_path), risk_bul=lambda g: set()) is None
    D = {kol: [(f"2027-01-{i:02d}", 1.0 + (i % 3) * 0.1) for i in range(1, 31)] * 3 for kol in G.KOLLAR}
    assert G.hukum(D, None, simdi, kok=str(tmp_path)) == {}
    h = G.hukum({kol: sorted(v) for kol, v in D.items()}, "2026-12-22", simdi, kok=str(tmp_path))
    assert set(h) == set(G.KOLLAR) and h["KAPSAM"]["hukum"] == "KOL_LEHINE" and G.ESIK == 2.24


def test_on_kayit_durum_satiri():
    """Onay yalniz Durum satiriyla (TASLAK ya da ONAYLANDI GG.AA.YYYY); onaydan sonra da test gecer (paket190b)."""
    import re
    ilk = open("ON_KAYIT_ADAY_KAPSAM.md", encoding="utf-8").read().splitlines()[2]
    assert re.match(r"\*\*Durum: (TASLAK|ONAYLANDI) \d{2}\.\d{2}\.\d{4}\*\*", ilk)
    t = open("config/arastirma_aileleri.yaml", encoding="utf-8").read()
    assert "ADAY_KAPSAM" in t and "ON_KAYIT_ADAY_KAPSAM.md" in t
