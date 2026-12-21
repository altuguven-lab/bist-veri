"""paket183 (18.12.2026): aday karti + islem masasi alanlari; Pine politikasi golge defteri (ON_KAYIT_PINE_POLITIKA)."""
import datetime as dt
import json

import numpy as np

import aday_kart as AK
import pine_politika as PP


def _seri(n=40, kodlar=("AAA", "BBB", "CCC"), tavan_gun=None):
    gun = [(dt.date(2027, 1, 4) + dt.timedelta(days=i)).isoformat() for i in range(n)]
    seri = {}
    for i, g in enumerate(gun):
        seri[g] = {}
        for j, k in enumerate(kodlar):
            p = 100 * (1 + 0.001 * (j + 1)) ** i
            ac = p * (1.10 if tavan_gun is not None and i == tavan_gun and k == "AAA" else 1.0) / (1 + 0.001 * (j + 1))
            seri[g][k] = (ac, p * 1.02, p * 0.98, p, 1e6 * (j + 1))
    return gun, seri


def _kayit(g, a_kodlar=("AAA",), arastir=("AAA", "BBB")):
    sat = [{"kod": k, "F": 1, "T": 1, "A": 1 if k in a_kodlar else 0, "C": 0, "neden": [], "rs20_puan": rs, "kombinasyon": "F+T", "skor": 2}
           for k, rs in (("AAA", 3.0), ("BBB", 9.0), ("CCC", 5.0))]
    return {"gun": g, "satirlar": sat, "arastir": list(arastir), "yayin": "ZAMANINDA", "veri_kesimi": g, "karar_kesim_tr": g + " 18:10"}


def test_kart_karar_alanlari_gelecek_veri_kullanmaz():
    gun, seri = _seri()
    k = _kayit(gun[25])
    kisa = {g: seri[g] for g in gun[:26]}
    a = AK.karar_alanlari(k, "AAA", seri, gun, {"AAA": "s", "BBB": "s", "CCC": "s"}, {})
    b = AK.karar_alanlari(k, "AAA", kisa, gun[:26], {"AAA": "s", "BBB": "s", "CCC": "s"}, {})
    assert a == b and a["rs20_sira"] == 3 and a["sektor_rs20_medyan"] == 7.0 and a["sektore_gore_fark"] == -4.0
    assert a["likidite_dilimi"] == "orta" and a["kayma_varsayimi_tek_yon_pct"] == 0.10 and a["tez_iptal_seviyesi"] is not None


def test_masa_tavan_riski_ve_olgun_net():
    gun, seri = _seri(tavan_gun=11)
    kart = AK.karar_alanlari(_kayit(gun[10]), "AAA", seri, gun, {}, {})
    m = AK.masa_alanlari(kart, seri, gun)
    assert m["acilis_boslugu_pct"] >= 9.5 and "tavan" in m["limit_riski"] and m["durum"] == "OLGUN"
    assert m["net_getiri_pct"]["maliyet_1.0"] < m["net_getiri_pct"]["maliyet_0.25"] < m["brut_getiri_pct"]
    gecik = AK.masa_alanlari(dict(kart, yayin="GEC_YAYIN"), {g: seri[g] for g in gun[:11]}, gun[:11])
    assert "kacirildi" in gecik["ilk_uygulanabilir_islem"] and gecik["durum"] == "d+1 verisi bekleniyor"


def test_kart_arsivi_bir_kez(tmp_path):
    gun, seri = _seri()
    k = AK.karar_alanlari(_kayit(gun[25]), "AAA", seri, gun, {}, {})
    assert AK.arsivle([k], kok=str(tmp_path)) == 1 and AK.arsivle([dict(k, rs20_puan=99)], kok=str(tmp_path)) == 0
    satir = [json.loads(s) for s in open(tmp_path / f"{gun[25][:7]}.jsonl", encoding="utf-8")]
    assert len(satir) == 1 and satir[0]["rs20_puan"] == 3.0


def test_politikalar_z_ve_s():
    gun, _ = _seri(5)
    z, s = PP.politikalar(_kayit(gun[0]))
    assert z == ["AAA"] and s == ["AAA", "BBB", "CCC"]                          # S: once A, sonra RS20
    z2, s2 = PP.politikalar(_kayit(gun[0], a_kodlar=()))
    assert z2 == [] and s2 == ["BBB", "CCC", "AAA"]


def test_portfoy_nakit_ve_aktif_gun(monkeypatch):
    import aday_tablosu as A
    gun, seri = _seri(40)
    kay = {g: _kayit(g, a_kodlar=() if i % 2 else ("AAA",)) for i, g in enumerate(gun[:25])}
    pf, secim = PP.portfoy(kay, seri, gun[0], nakit_yillik=36.0)
    aktif = [x for x in pf["S"] if x[2]]
    assert len(aktif) == len(gun) - PP.H and sum(1 for s in secim.values() if not s["Z"]) == 12
    # Z nakit gunlerinde dilim nakit getirisi alir: Z ile S ayni degil
    assert any(abs(a[1] - b[1]) > 1e-9 for a, b in zip(pf["S"], pf["Z"]))


def test_kohort_maliyet_giris_cikis():
    gun, seri = _seri(20, kodlar=("AAA",))
    sabit = {g: {"AAA": (100.0, 100, 100, 100.0, 1e6)} for g in gun}
    r = PP.kohort_gunluk(sabit, gun, 0, ["AAA"], {}, maliyet_tek=0.125)
    assert len(r) == PP.H and r[0] == -0.125 and r[-1] == -0.125 and sum(r) == -0.25


def test_resmi_hukum_bir_kez_ve_yonler(tmp_path):
    simdi = dt.datetime(2027, 9, 1, tzinfo=dt.timezone.utc)
    rng = np.random.default_rng(0)
    D = list(rng.normal(0.3, 0.2, 130))
    g = [f"g{i}" for i in range(130)]
    r, yeni = PP.resmi_hukum(D, g, "2026-12-20", simdi, yol=str(tmp_path / "r.json"))
    assert yeni and r["hukum"] == "SIRALAMA_DESTEGI_LEHINE" and r["aktif_gun"] == 120
    r2, yeni2 = PP.resmi_hukum([-x for x in D], g, "2026-12-20", simdi, yol=str(tmp_path / "r.json"))
    assert not yeni2 and r2 == r                                               # bir kez yazilir
    assert PP.karar(-2.5) == "PINE_ZORUNLU_LEHINE" and PP.karar(1.0) == "FARK_GOSTERILEMEDI"
    assert PP.resmi_hukum(D, g, None, simdi, yol=str(tmp_path / "x.json")) == (None, False)
    o, _ = PP.resmi_hukum(D[:50], g, "2026-12-20", dt.datetime(2029, 1, 10, tzinfo=dt.timezone.utc), yol=str(tmp_path / "o.json"))
    assert o["hukum"] == "OLCULEMEDI"


def test_on_kayit_ve_is_akisi():
    import re
    t = open("ON_KAYIT_PINE_POLITIKA.md", encoding="utf-8").read()
    assert re.search(r"^\*\*Durum: (TASLAK|ONAYLANDI) \d{2}\.\d{2}\.\d{4}\*\*", t, re.M)
    w = open(".github/workflows/aday_tablosu.yml", encoding="utf-8").read()
    assert "aday_kart.py" in w and "pine_politika.py" in w and "data/pine_politika/resmi_hukum.json" in w
    assert "aday_tablosu/kart.json" in open("brifing_on_kontrol.py", encoding="utf-8").read()
    kaynak = open("aday_tablosu.py", encoding="utf-8").read()
    assert "aday_kart" not in kaynak and "pine_politika" not in kaynak          # olcume girmez
