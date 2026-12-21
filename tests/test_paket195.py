"""paket195 (21.12.2026; dis inceleme 21.12): ortak yayin kaydi, golge defter pasif ikiz ve plan kaniti, Pine kontrol kosusu,
nokta-zaman faiz. Gozlem amaclidir, tavsiye degildir."""
import datetime as dt
import json

import aday_golge_kol as GK
import aday_tablosu as A
import fta_kiyas as F
import geri_test_uzun as U
import golge_defter as G
import pine_politika as P
from test_paket191 import GUNLER, seri_kur


def test_yayin_kaniti_uc_durum():
    k = {"gun": "2026-12-18", "uretim_utc": "2026-12-18T17:40", "yayin": "ZAMANINDA"}
    assert A.yayin_kaniti(k, {"2026-12-18": "2026-12-18T17:41"}) == "ZAMANINDA"
    assert A.yayin_kaniti(k, {"2026-12-18": "2026-12-21T07:30"}) == "GEC_YAYIN"      # uretim zamaninda, yayin acilistan sonra
    assert A.yayin_kaniti(k, {}) == "KANIT_YOK"                                       # uretim saati kanit degil
    assert A.yayin_kaniti(k, None) == "ZAMANINDA"                                     # git gecmisi yok: eski kural


def test_kabul_gec_yayin_her_olcumde_dislanir():
    """Acilistan once uretilip acilistan sonra yayimlanan kayit: aday, FTA, Pine ve golge kol olcumlerinin hepsinde dislanir."""
    from test_paket124_aday import _seri
    s = _seri(n=40)
    gunler = list(s)
    g = gunler[20]
    satir = [{"kod": k, "neden": [], "C": 0, "F": 1, "T": 1, "A": int(k == "K01"), "skor": 2 + int(k == "K01"),
              "rs20_puan": float(i), "kombinasyon": "F+T"} for i, k in enumerate(s[gunler[0]])]
    kay = {g: {"gun": g, "arastir": ["K00"], "satirlar": satir, "durum": "TAMAM", "uretim_utc": f"{g}T17:40", "yayin": "ZAMANINDA"}}
    gec = {g: "2099-01-01T00:00"}
    say = {}
    assert A.olc(kay, s, {k: "S" for k in s[gunler[0]]}, sayac=say, yz=gec) == [] and say["gec_yayin"] == 1
    sf = {}
    F.olc(kay, s, yz=gec, sayac=sf)
    assert sf.get("gec_yayin") == 1 or sf.get("fta_yok") == 1
    sp = {}
    seri_p = {d: {k: (v[0], 0, 0, v[1], v[2]) for k, v in x.items()} for d, x in s.items()}
    P.portfoy(kay, seri_p, None, yz=gec, sayac=sp)
    assert sp.get("gec_yayin") == 1
    gk = {g: {"gun": g, "kollar": {"ANA": ["K00"], "KAPSAM": ["K00"], "ICSTOPSUZ": ["K00"]}}}
    D, b = GK.olc(gk, seri_p, {}, yz=gec)
    assert all(not v for v in D.values()) and b["KAPSAM"]["gec_yayin"] == 1
    D2, b2 = GK.olc(gk, seri_p, {}, yz={})
    assert b2["KAPSAM"]["yayin_kaniti_yok"] == 1


def _calis(tmp_path, yayin_bul):
    G.BASLANGIC_KARAR = "2026-12-14"
    seri = seri_kur(lambda i, k: (100 + i, 100 + i))
    for g in seri:
        for j in range(30):
            seri[g][f"U{j:02d}"] = (100.0, 101.0, 99.0, 100.0 + GUNLER.index(g) * 0.1, 1e8)
    aday = {"2026-12-14": {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": ["AAA"]}}
    d = G.calistir(seri, {"AAA": "S1"}, kok=str(tmp_path), simdi=dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc),
                   aday_oku=lambda g: aday.get(g), faiz_bul=lambda g: 36.5, uyelik={"2026Q4": {"uyeler": [f"U{j:02d}" for j in range(30)]}},
                   yayin_bul=yayin_bul)
    return d, [json.loads(x) for x in open(tmp_path / "islemler.jsonl")] if (tmp_path / "islemler.jsonl").exists() else []


def test_plan_commit_kaniti(tmp_path):
    _, t = _calis(tmp_path / "a", lambda y: None)
    assert t[0]["tur"] == "PLAN_KANIT_YOK" and not [x for x in t if x["tur"] == "AL"]
    _, t = _calis(tmp_path / "b", lambda y: "2026-12-15T07:00")                 # 10:00 TR: acilistan sonra
    assert t[0]["tur"] == "PLAN_GEC"
    _, t = _calis(tmp_path / "c", lambda y: "2026-12-14T17:45")
    al = [x for x in t if x["tur"] == "AL"][0]
    assert al["kayma_tl"] > 0 and al["karar_fiyati"] and al["gerceklesen_tl"] > 0


def test_pasif_ikiz(tmp_path):
    d, _ = _calis(tmp_path, lambda y: "2026-12-14T17:45")
    x0, x1 = d["deger"][0], d["deger"][1]
    assert x0["ikiz_ozsermaye"] == G.SERMAYE
    beklenen = G.SERMAYE * (1 + G.piyasa_gunluk("2026-12-14", "2026-12-15") * 0 + 0.365 / 365)      # 14.12 kapanista hisse payi 0
    assert abs(x1["ikiz_ozsermaye"] - beklenen) < 1
    assert d["deger"][2]["hisse_payi_pct"] > 0                                  # 15.12 alimdan sonra pay > 0


def test_pine_kontrol_devir_ve_eksik():
    from test_paket124_aday import _seri
    s = _seri(n=40)
    gunler = list(s)
    seri_p = {d: {k: (v[0], 0, 0, v[1], v[2]) for k, v in x.items()} for d, x in s.items()}
    satir = [{"kod": k, "neden": [], "C": 0, "F": 1, "T": 1, "A": 1, "skor": 3, "rs20_puan": 1.0} for k in ("K00", "K01")]
    kay = {g: {"gun": g, "arastir": ["K00"], "satirlar": satir, "durum": "TAMAM"} for g in gunler[5:30]}
    sk = {}
    pk = P.portfoy_kontrol(kay, seri_p, gunler[5], yz=None, nakit_bul=lambda g: 36.5, sayac=sk)
    assert len(pk["Z"]) == len(pk["S"]) > 0
    del seri_p[gunler[12]]["K00"]
    sk2 = {}
    P.portfoy_kontrol(kay, seri_p, gunler[5], yz=None, nakit_bul=lambda g: 36.5, sayac=sk2)
    assert sk2.get("islem_yapilamadi", 0) > 0


def test_aylik_faiz_nokta_zaman():
    f = U.aylik_faiz_bul({"2024-12": 47.5, "2025-01": 45.0, "2025-02": 45.0, "2025-03": 42.5})
    assert f("2025-01-15") == 47.5 and f("2025-03-31") == 45.0 and f("2025-04-02") == 42.5 and f("2014-05-01") is None
