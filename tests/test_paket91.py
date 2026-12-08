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


def test_kiyas_risk_ve_alanlar():
    b1, b2 = "2026-12-10T08:00:00Z", "2026-12-10T09:00:00Z"
    ek = dict(bar_kapanis_utc="2026-12-10T08:15:00Z", stop0="1", rejim0="1", rejim="0", pozsebep0="0")
    canli = [_k("ACIL_CIK", b1), _k("P3_RADAR", b2)]
    golge = [_k("ACIL_CIK", b1, "v163.3-golge", **ek), _k("POZ_AZALT", b2, "v163.3-golge", **ek)]
    s = gk.kiyasla(canli, golge)
    assert s["bar_ortak"] == 2 and s["ortak_ayni_set_orani"] == 0.5
    assert s["risk"]["ACIL_CIK"]["yalniz_canli"] == 0
    assert s["risk"]["POZ_AZALT"]["yalniz_golge"] == 1
    assert s["ek_alan_eksik"] == {a: 0 for a in gk.EK_ALANLAR}
    assert s["rejim0_farkli"] == 2


def test_kapsam_disi_sembol_ve_tarih():
    golge = [_k("ACIL_CIK", "2026-12-10T08:00:00Z", "v163.3-golge")]
    canli = [_k("ACIL_CIK", "2026-12-09T08:00:00Z"), _k("ACIL_CIK", "2026-12-10T08:00:00Z", sembol="GARAN")]
    assert gk.kiyasla(canli, golge)["canli_kayit_kapsamda"] == 0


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
