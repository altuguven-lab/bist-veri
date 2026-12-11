"""paket91 (08.12.2026): V163.3 golge, golge_kiyas, karne rejim0, H10D kapanisi."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import golge_kiyas as gk  # noqa: E402
import alarm_karne as ak  # noqa: E402

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PINE = os.path.join(KOK, "V163.3_BIST_IRE_FOCUS_ADAY_GOLGE.txt")


def _k(sinyal, bar, sv="v163.2", sembol="ENJSA", **ek):
    d = {"sinyal": sinyal, "sembol": sembol, "interval": "15", "schemaVersion": sv,
         "eventId": f"{sembol}|15|{sinyal}|{bar}", "zaman_utc": bar.replace(":00Z", ":40.000Z")}
    d.update(ek)
    return d


def test_golge_yoksa_durum():
    assert gk.kiyasla([_k("P3_RADAR", "2026-12-10T08:00:00Z")], [])["durum"] == "GOLGE_VERISI_YOK"


def _oz(gun, sv="v163.2", sembol="ENJSA", **ek):
    return _k("GUNLUK_OZET", f"{gun}T14:45:00Z", sv, sembol, **ek)


def test_ortak_seans_yoksa():
    g = [_k("ACIL_CIK", "2026-12-10T08:00:00Z", "v163.3-golge")]
    assert gk.kiyasla([_oz("2026-12-10")], g)["durum"] == "ORTAK_SEANS_YOK"
def test_kayitlar_surum_ayrimi(tmp_path):
    import json
    p = tmp_path / "a.json"
    p.write_text(json.dumps({"sinyal_gecmisi": [_k("X", "2026-12-10T08:00:00Z"), _k("Y", "2026-12-10T08:00:00Z", "v163.3-golge")]}))
    assert [k["sinyal"] for k in gk.kayitlar([str(p)], str(tmp_path / "yok*"), False)] == ["X"]
    assert [k["sinyal"] for k in gk.kayitlar([str(p)], str(tmp_path / "yok*"), True)] == ["Y"]


def test_karne_rejim0_oncelikli():
    assert ak.rejim_degeri({"rejim": "0", "rejim0": "1"}) == "1"
    assert ak.rejim_degeri({"rejim": "0", "rejim0": "NaN"}) == "0"
    assert ak.rejim_degeri({"rejim": "2"}) == "2"


def test_pine_v163_3():
    s = open(PINE, encoding="utf-8").read()
    assert '"schemaVersion": "v163.3-golge"' in s
    ad = re.search(r'var _alAd = array\.from\((.*?)\)\n', s).group(1)
    kos = re.search(r'_alK = array\.from\((.*?)\)\n', s, re.S).group(1)
    assert ad.count('"') // 2 == len([x for x in kos.split(",") if x.strip()])
    assert "STOP_TEMAS" not in ad                                    # kural 7
    assert len(re.findall(r"request\.security\(", s)) <= 40
    for a in ("stop0", "rejim0", "pozsebep0", "bar_kapanis_utc"):
        assert f'"{a}"' in s
    xb = [l for l in s.splitlines() if 'BIST:XBANK", "60"' in l][0]
    assert "close[1], close[4]" in xb and "lookahead_on" in xb
    assert "htfTf,  close[1],            lookahead=barmerge.lookahead_off" not in s
    assert "_pozAzaltBekliyor := false   // [G3]" in s


def test_h10d_kapandi():
    s = open(os.path.join(KOK, "config", "arastirma_aileleri.yaml"), encoding="utf-8").read()
    satir = [l for l in s.splitlines() if "id: H10D" in l][0]
    assert "bekleyen: 0" in satir and "KAPANDI" in satir


def test_golge_yolu_canli_globlarina_girmez():
    import fnmatch
    js = open(os.path.join(KOK, "cloudflare", "cloudflare_kopru.js"), encoding="utf-8").read()
    yol = re.search(r'GOLGE_PATH = "([^"]+)"', js).group(1)
    ars = re.search(r'GOLGE_ARSIV = "([^"]+)"', js).group(1) + "_2026_12.json"
    for desen in ("data/tv_alerts_*.json", "data/tv_alerts_2*.json", "data/arsiv/*.json", "data/arsiv/tv_alerts*.json"):
        assert not fnmatch.fnmatch(yol, desen) and not fnmatch.fnmatch(ars, desen)


GS = "v163.3-golge"
TEL = dict(bar_kapanis_utc="2026-12-10T08:15:00Z", stop0="1", rejim0="1", rejim="0", pozsebep0="0")


def test_kapsam_kurulum_listesi_ve_ilk_tam_seans():
    # golge 09.12 (Car) ogleden sonra kuruldu -> ilk tam seans 10.12; 09.12 sayilmaz
    T4 = "acil:1/1/0/0|poz:0/0/0/0|gercek_kayip:0|gercek_bekleyen:0"
    bos = "acil:0/0/0/0|poz:0/0/0/0|gercek_kayip:0|gercek_bekleyen:0"
    canli = [_oz("2026-12-09"), _oz("2026-12-10"), _oz("2026-12-11"), _oz("2026-12-11", sembol="GARAN"),
             _k("ACIL_CIK", "2026-12-10T08:00:00Z"), _k("ACIL_CIK", "2026-12-11T08:00:00Z", sembol="GARAN")]
    golge = [_oz("2026-12-09", GS, risk_tel=bos), _oz("2026-12-10", GS, risk_tel=T4), _oz("2026-12-14", GS, risk_tel=bos),
             _k("ACIL_CIK", "2026-12-10T08:00:00Z", GS, acil_ilk_utc="2026-12-10T08:15:00Z", **TEL),
             _oz("2026-12-10", GS, sembol="GARAN", risk_tel=bos)]
    s = gk.kiyasla(canli, golge, semboller=["ENJSA", "GARAN", "ASELS"])
    v = s["kapsama_sembol"]
    assert v["ENJSA"]["ilk_tam_seans"] == "2026-12-10"
    assert v["ENJSA"]["ikisi_var"] == 1 and v["ENJSA"]["golge_eksik"] == 1 and v["ENJSA"]["canli_eksik"] == 1
    assert v["GARAN"]["ilk_tam_seans"] == "2026-12-11" and v["GARAN"]["golge_eksik"] == 1
    assert v["GARAN"]["ikisi_eksik"] == 1                       # 14.12: GARAN iki tarafta da sessiz
    assert s["kurulmayan"] == ["ASELS"] and s["sembol_basina_ortak_seans_min"] == 0
    assert s["risk"]["ACIL_CIK"]["yalniz_canli"] == 0             # GARAN 11.12 ortak degil
    assert s["telemetri"]["acil_gon"] == 1 and s["teslim_eksik"] == []
    assert s["risk_gecikme_dk_medyan"] == 0.0                      # ayni barda teyit -> 0 dk


def test_teslim_eventid_tekil_ve_bozuk_telemetri():
    canli = [_oz("2026-12-09"), _oz("2026-12-10"), _oz("2026-12-11")]
    a = _k("ACIL_CIK", "2026-12-11T08:00:00Z", GS, **TEL)
    a2 = dict(a, zaman_utc="2026-12-11T08:20:00.000Z")             # ayni olay, farkli kabul zamani
    golge = [_oz("2026-12-09", GS), _oz("2026-12-10", GS, risk_tel="bozuk"),
             _oz("2026-12-11", GS, risk_tel="acil:2/2/1/1|poz:1/1/0/0|gercek_kayip:1|gercek_bekleyen:1"), a, a2]
    s = gk.kiyasla(canli, golge, semboller=["ENJSA"])
    t = s["telemetri"]
    assert t["telemetrisiz_seans"] == 1 and t["gercek_kayip"] == 1 and t["gercek_bekleyen"] == 1 and t["acil_bekleyen"] == 1
    eks = {x["sinyal"]: x for x in s["teslim_eksik"]}
    assert eks["ACIL_CIK"]["arsive_ulasan"] == 1 and "POZ_AZALT" in eks
    assert s["kalici_yazim_beklenen"] == 1


def test_risk_tel_ayristir():
    assert gk.risk_tel("acil:3/2/1/1|poz:0/0/0/0|gercek_kayip:0|gercek_bekleyen:1") == {
        "acil": [3, 2, 1, 1], "poz": [0, 0, 0, 0], "gercek_kayip": 0, "gercek_bekleyen": 1}
    assert gk.risk_tel("acil:3/2/1|poz:0/0/0|gercek_kayip:0")["acil"] == [3, 2, 1, 0]   # paket92 bicimi
    assert gk.risk_tel("NaN") is None and gk.risk_tel("acil:1|poz:0/0/0|gercek_kayip:0") is None


def test_islem_gunleri_tatil():
    assert gk.islem_gunleri("2026-12-31", "2027-01-04", {"2027-01-01"}) == ["2026-12-31", "2027-01-04"]
    assert gk.sonraki_islem_gunu("2026-12-11") == "2026-12-14"


def test_pine_telemetri_ve_g7():
    s = open(PINE, encoding="utf-8").read()
    assert '"risk_tel": "acil:' in s and '"acil_ilk_utc"' in s and '"poz_ilk_utc"' in s
    assert "(canAlert or (portfolioPosition and barstate.isconfirmed)) and _urgentExitRaw" in s
    assert "_acilIlkT := time_close" in s and "_pozIlkT := time_close" in s
    assert "_tKayipGercek += _acilPozG ? 1 : 0" in s and "gercek_bekleyen:" in s
    js = open(os.path.join(KOK, "cloudflare", "cloudflare_kopru.js"), encoding="utf-8").read()
    assert '"risk_tel", "acil_ilk_utc", "poz_ilk_utc"' in js


# --- paket94 ---
def test_son_tamamlanmis_seans():
    from datetime import datetime, timezone
    u = lambda s_: datetime.fromisoformat(s_).replace(tzinfo=timezone.utc)  # noqa: E731
    assert gk.son_tamamlanmis_seans(u("2026-12-15T16:59")) == "2026-12-14"
    assert gk.son_tamamlanmis_seans(u("2026-12-15T17:10")) == "2026-12-15"
    assert gk.son_tamamlanmis_seans(u("2026-12-14T08:00")) == "2026-12-11"           # Pazartesi sabah -> Cuma
    assert gk.son_tamamlanmis_seans(u("2027-01-01T18:00"), {"2027-01-01"}) == "2026-12-31"


def test_susan_son_gunler_ve_istisna():
    canli = [_oz(g) for g in ("2026-12-09", "2026-12-10", "2026-12-11")]
    golge = [_oz(g, GS) for g in ("2026-12-09", "2026-12-10", "2026-12-11")]
    s = gk.kiyasla(canli, golge, semboller=["ENJSA"], son_gun="2026-12-15")
    v = s["kapsama_sembol"]["ENJSA"]
    assert v["ikisi_var"] == 2 and v["ikisi_eksik"] == 2 and v["ikisi_eksik_aciklanmamis"] == 2   # 14 ve 15.12 iki hat da sessiz
    s2 = gk.kiyasla(canli, golge, semboller=["ENJSA"], son_gun="2026-12-15", istisnalar={("ENJSA", "2026-12-14")})
    assert s2["kapsama_sembol"]["ENJSA"]["ikisi_eksik_aciklanmamis"] == 1


def test_teslim_iki_yonlu_ve_ozet_tekrari():
    canli = [_oz("2026-12-09"), _oz("2026-12-10")]
    a1 = _k("ACIL_CIK", "2026-12-10T08:00:00Z", GS, **TEL)
    a2 = _k("ACIL_CIK", "2026-12-10T09:00:00Z", GS, **TEL)
    oz1 = _oz("2026-12-10", GS, risk_tel="acil:1/1/0/0|poz:0/0/0/0|gercek_kayip:0|gercek_bekleyen:0")
    oz2 = dict(oz1, zaman_utc="2026-12-10T15:05:00.000Z")                           # ayni ozet tekrar geldi
    s = gk.kiyasla(canli, [_oz("2026-12-09", GS), oz1, oz2, a1, a2], semboller=["ENJSA"])
    assert s["telemetri"]["acil_gon"] == 1                                            # bir kez toplandi
    assert s["teslim_fazla_sayi"] == 1 and s["teslim_eksik_sayi"] == 0
    assert s["teslim_eksik"][0]["yon"] == "FAZLA"


def test_ortak_seans_yokken_kapsama_gorunur():
    golge = [_oz("2026-12-08", GS, sembol="AKBNK")]
    s = gk.kiyasla([_oz("2026-12-08", sembol="AKBNK")], golge, semboller=["AKBNK", "GARAN"], son_gun="2026-12-08")
    assert s["durum"] == "ORTAK_SEANS_YOK" and s["kurulu"] == ["AKBNK"] and s["kurulmayan"] == ["GARAN"]
    assert s["kapsama_sembol"]["AKBNK"]["ilk_tam_seans"] == "2026-12-09"
    assert "Kurulmayan (1): GARAN" in gk.md(s)


def test_istisna_golge_eksigi_aciklar():
    canli = [{"sembol": "PGSUS", "sinyal": "GUNLUK_OZET", "zaman_utc": f"2026-12-{d}T15:10:00Z"} for d in ("09", "10", "11")]
    golge = [{"sembol": "PGSUS", "sinyal": "GUNLUK_OZET", "zaman_utc": f"2026-12-{d}T15:10:00Z"} for d in ("08", "09")]
    kp = gk.kapsama(canli, golge, ["PGSUS"], son_gun="2026-12-11")
    v = kp["semboller"]["PGSUS"]
    assert v["golge_eksik"] == 2 and v["golge_eksik_aciklanmamis"] == 2
    kp = gk.kapsama(canli, golge, ["PGSUS"], son_gun="2026-12-11", istisnalar={("PGSUS", "2026-12-10"), ("PGSUS", "2026-12-11")})
    v = kp["semboller"]["PGSUS"]
    assert v["golge_eksik"] == 2 and v["golge_eksik_aciklanmamis"] == 0 and v["ikisi_var"] == 1
