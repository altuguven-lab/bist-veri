import json

import numpy as np

import aday_tablosu as A


def _seri(n=40, kod=40, tohum=1):
    rng = np.random.default_rng(tohum)
    gun = [f"2026-10-{i:02d}" if i <= 31 else f"2026-11-{i - 31:02d}" for i in range(1, n + 1)]
    fiyat = {f"K{j:02d}": 100.0 for j in range(kod)}
    out = {}
    for g in gun:
        out[g] = {}
        for k in fiyat:
            ac = fiyat[k]
            fiyat[k] *= 1 + rng.normal(0.001 if k < "K08" else 0, 0.01)
            out[g][k] = (ac, fiyat[k], 1e6)
    return out


def test_tablo_bagimsiz_oy_celiski_ve_tum_evren():
    s = _seri()
    gun = list(s)[-1]
    uy = list(s[gun])
    rs_ust = sorted(uy, key=lambda k: -(s[gun][k][1] / s[list(s)[-1 - A.RS_GUN]][k][1]))[0]
    t = A.tablo(gun, s, uy, temel={rs_ust, "K39"}, giris={"K39"}, risk=set(), spk=set())
    r = {x["kod"]: x for x in t["satirlar"]}
    assert len(t["satirlar"]) == len(uy)                              # tum evren saklanir
    assert rs_ust in t["arastir"] and r[rs_ust]["kombinasyon"].startswith("F+T")
    t2 = A.tablo(gun, s, uy, temel={rs_ust}, giris={rs_ust}, risk={rs_ust}, spk=set())
    assert rs_ust not in t2["arastir"] and rs_ust in t2["izle"]


def test_bos_liste_ve_spk():
    s = _seri()
    gun = list(s)[-1]
    uy = list(s[gun])
    assert A.tablo(gun, s, uy, set(), set(), set(), set())["arastir"] == []
    k = uy[0]
    t = A.tablo(gun, s, uy, {k}, {k}, set(), {k})
    assert k not in t["arastir"] and k not in t["izle"]


def test_seans_eventid_bar_zamanindan():
    x = {"eventId": "THYAO|15|P2_ADAY|2026-12-10T14:45:00Z", "zaman_utc": "2026-12-11T06:00:00Z"}
    assert A.seans(x) == "2026-12-10"


def test_alarm_bilesenleri_tasima_giris_sayilmaz():
    k = [{"sembol": "ASELS", "sinyal": "TASIMA", "karar": "AL"}, {"sembol": "TOASO", "sinyal": "P2_ADAY", "karar": "ADAY AL"},
         {"sembol": "X", "sinyal": "GUNLUK_OZET", "karar": "ADAY AL"}, {"sembol": "ASELS", "sinyal": "IC_STOP", "karar": "IZLE"}]
    g, r, o = A.alarm_bilesenleri(k)
    assert g == {"TOASO"} and r == {"ASELS"} and o == {"X"}


def test_spk_ileriye_bakis_veri_eksik(tmp_path, monkeypatch):
    f = tmp_path / "s.json"
    f.write_text(json.dumps({"tarih": "2026-12-20", "gercek_para_haric": ["X"]}))
    monkeypatch.setattr(A, "SPK_YOL", str(f))
    k, _, eksik = A.spk_haric("2026-12-10")
    assert not k and eksik and "ileriye" in eksik[0]


def test_gerceklesebilir_olcum_ertesi_acilis():
    s = _seri(n=40)
    gunler = list(s)
    i = 20
    r = A.getiri(s, gunler, i, "K00", True)
    assert abs(r - (s[gunler[i + 10]]["K00"][1] / s[gunler[i + 1]]["K00"][0] - 1)) < 1e-12


def test_olc_veri_eksik_ve_onay_oncesi_dislanir():
    s = _seri(n=40)
    gunler = list(s)
    sektor = {k: "S" for k in s[gunler[0]]}
    satir = [{"kod": k, "neden": [], "C": 0, "kombinasyon": "F+T"} for k in s[gunler[0]]]
    kay = {gunler[20]: {"arastir": ["K00"], "satirlar": satir, "durum": "TAMAM"},
           gunler[21]: {"arastir": ["K01"], "satirlar": satir, "durum": "VERI_EKSIK"},
           gunler[19]: {"arastir": ["K02"], "satirlar": satir, "durum": "TAMAM"}}
    out = A.olc(kay, s, sektor, bas=gunler[20])
    assert [x["gun"] for x in out] == [gunler[20]]


def test_nw_ve_bootstrap():
    x = list(np.random.default_rng(3).normal(0.1, 1, 80))
    assert A.nw_t(x) is not None and len(A.blok_bootstrap(x)) == 2


def test_onaysiz(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "ON_KAYIT", str(tmp_path / "yok.md"))
    assert A.main() == 0
