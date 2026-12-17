"""paket169 (17.12.2026): resmi bakislarin tekrarlanabilirligi (kurul degerlendirmesi, oncelik 1).
Kabul testi: ayni veri once gun gun, sonra toplu islendiginde ADAY_TAKVIM resmi bakislarinin istatistigi, ek kosulu (plasebo),
karari ve parmak izi birebir ayni olmali. Yakalama: her olay ilk gorundugu anda kalici kimlik; ilk N kumesi sonradan kaymaz."""
import json

import numpy as np
import pytest

import aday_tablosu as A
import ardisik_karar as ak


def _veri(T=70, tohum=5):
    rng = np.random.default_rng(tohum)
    kodlar = ["X", "Y", "Z", "W", "V", "U"]
    gun = [f"2027-{1 + i // 28:02d}-{1 + i % 28:02d}" for i in range(T)]
    fiyat = {k: 100 * np.exp(np.cumsum(rng.normal(0.004 if k == "X" else 0.0, 0.01, T))) for k in kodlar}
    seri = {g: {k: (float(fiyat[k][i] * 0.998), float(fiyat[k][i]), 1e6) for k in kodlar} for i, g in enumerate(gun)}
    satir = [{"kod": k, "neden": "", "C": 0} for k in kodlar]
    kay = {gun[i]: {"gun": gun[i], "arastir": ["X"] if i % 2 == 0 else ["X", "Y"], "satirlar": satir, "uretim_utc": gun[i] + "T17:37"}
           for i in range(1, T)}
    yz = {g: g + "T17:37" for g in kay}
    return gun, seri, kay, yz, {k: "s" for k in kodlar}


@pytest.fixture
def kucuk_plan(monkeypatch):
    plan = dict(ak.PLANLAR)
    plan["ADAY_TAKVIM"] = {"N": 40, "bakislar": [15, 27, 40], "alfa": 0.025, "birim": "aktif gun", "beyhude": False}
    monkeypatch.setattr(ak, "PLANLAR", plan)
    monkeypatch.setattr(ak, "_SINIR", {})
    monkeypatch.setattr(ak, "onayli", lambda *a, **k: True)


def _calistir(gun, seri, kay, yz, sek, t, kok):
    A._ADV.clear()
    A._TK_VEK.clear()
    s_t = {g: seri[g] for g in gun[:t]}
    k_t = {g: k for g, k in kay.items() if g in s_t}
    return A.takvim_hukum(k_t, s_t, sek, yz=yz, kok=kok, n_sim=60, onay=True)


def _kayitlar(kok):
    alan = ("bakis_n", "z", "esik", "ek_kosul", "durum", "veri_kesimi", "parmak_izi")
    return [{k: r.get(k) for k in alan} for r in map(json.loads, open(f"{kok}/ADAY_TAKVIM.jsonl", encoding="utf-8"))]


def test_gun_gun_ve_toplu_ayni_karar(kucuk_plan, tmp_path):
    gun, seri, kay, yz, sek = _veri()
    gg, tp = tmp_path / "gungun", tmp_path / "toplu"
    for t in range(12, len(gun) + 1):
        _calistir(gun, seri, kay, yz, sek, t, str(gg))
    tk, ard = _calistir(gun, seri, kay, yz, sek, len(gun), str(tp))
    a, b = _kayitlar(gg), _kayitlar(tp)
    assert [r["bakis_n"] for r in a] == [r["bakis_n"] for r in b] and len(a) >= 2
    assert a == b                                                      # istatistik, plasebo (ek_kosul), karar, parmak izi
    kaynak = [json.loads(s)["kaynak"] for s in open(f"{tp}/ADAY_TAKVIM.jsonl", encoding="utf-8")]
    assert "yeniden_kuruldu" in kaynak                                 # toplu yolda bakislar onekten kuruldu


def test_seri_onekleri_sonradan_degismez():
    gun, seri, kay, yz, sek = _veri()
    A._ADV.clear(); A._TK_VEK.clear()
    s1 = {g: seri[g] for g in gun[:40]}
    r1 = A.takvim_olcum({g: k for g, k in kay.items() if g in s1}, s1, sek, yz=yz)
    A._ADV.clear(); A._TK_VEK.clear()
    r2 = A.takvim_olcum(kay, seri, sek, yz=yz)
    assert r1["seri"] == r2["seri"][:len(r1["seri"])] and r1["kesinlesmemis_gun"] > 0


def test_plasebo_onek_sonraki_girislerden_bagimsiz():
    gun, seri, kay, yz, sek = _veri()
    A._ADV.clear(); A._TK_VEK.clear()
    tk = A.takvim_olcum(kay, seri, sek, yz=yz)
    son = tk["seri"][20][0]
    tum = A.takvim_plasebo(tk["_girisler"], seri, sek, 0.05, n=50, son_gun=son)
    az = A.takvim_plasebo([g for g in tk["_girisler"] if g[0] < 30], seri, sek, 0.05, n=50, son_gun=son)
    assert tum == az


def test_gunluk_seri_kayan_pencere_yok():
    import inspect
    src = inspect.getsource(A.main)
    assert "gunluk_seri()" in src and "son_n=260" not in src


# ---------------- yakalama: kalici kimlik ve OLCULEMEZ ----------------
import yakalama as Y


def _o(kod, gun, durum):
    return {"kimlik": f"{kod}|{gun}", "kod": kod, "kayit_gunu": gun, "giris": gun, "olgun": durum == "OLGUN", "durum": durum,
            "olgunluk_gunu": gun, "R": 1.0, "P": 0.0, "S": 0.0, "Z": 1.0, "tavan": 2.0, "yakalama": 0.5, "kaydirilmis": {"1": 0.0}}


def test_durumla_kimlik_ve_olculemez():
    G = [f"g{i:03d}" for i in range(100)]
    kim = {"kimlik": "X|g050", "kod": "X", "kayit_gunu": "g050", "giris": "g051"}
    b = Y._durumla({"olgun": False}, kim, G, 51, 60)                 # pencere 60+10+5=75 < 100 -> kalici
    assert b["durum"] == "OLCULEMEZ" and b["kimlik"] == "X|g050"
    c = Y._durumla({"olgun": False}, kim, G[:80], 51, 60)             # 75 < 80 -> kalici; 
    d = Y._durumla({"olgun": False}, kim, G[:74], 51, 60)             # 75 >= 74 -> bekliyor
    assert c["durum"] == "OLCULEMEZ" and d["durum"] == "BEKLIYOR" and d["kod"] == "X"
    assert Y._durumla(None, kim, G[:74], 51, 60)["fiyat_yok"] is True
    assert Y._durumla({"olgun": False}, kim, G, 5, 14)["durum"] == "OLCULEMEZ"   # pencere arsiv oncesine dusuyor


def test_ilk_n_kumesi_sonradan_kaymaz(monkeypatch):
    monkeypatch.setitem(Y.MIN_OLAY, "ADAY", 3)
    gunler = ["2027-01-01", "2027-01-02", "2027-01-03", "2027-01-04", "2027-01-05"]
    # erken olay (A) henuz BEKLIYOR: kume kurulmaz (eskiden kimliksiz oldugu icin atlanip sonraki olaylarla kume kurulabiliyordu)
    t1 = [_o("A", gunler[0], "BEKLIYOR"), _o("B", gunler[1], "OLGUN"), _o("C", gunler[2], "OLGUN"), _o("D", gunler[3], "OLGUN")]
    assert Y.karar_kumesi(t1, "ADAY") is None
    # A olgunlasirsa kume A,B,C; OLCULEMEZ olursa B,C,D - her iki durumda da kalici
    t2 = [_o("A", gunler[0], "OLGUN")] + t1[1:]
    t3 = [_o("A", gunler[0], "OLCULEMEZ")] + t1[1:]
    assert [o["kod"] for o in Y.karar_kumesi(t2, "ADAY")] == ["A", "B", "C"]
    assert [o["kod"] for o in Y.karar_kumesi(t3, "ADAY")] == ["B", "C", "D"]
    # sonradan gelen olay (E) kumeyi degistirmez
    assert [o["kod"] for o in Y.karar_kumesi(t2 + [_o("E", gunler[4], "OLGUN")], "ADAY")] == ["A", "B", "C"]


def test_p2_cikisa_gore_sira(monkeypatch):
    monkeypatch.setitem(Y.MIN_OLAY, "P2a", 2)
    a = dict(_o("UZUN", "2027-01-01", "OLGUN"), cikis="2027-01-20")
    b = dict(_o("K1", "2027-01-05", "OLGUN"), cikis="2027-01-08")
    c = dict(_o("K2", "2027-01-06", "OLGUN"), cikis="2027-01-09")
    assert [o["kod"] for o in Y.karar_kumesi([a, b, c], "P2a")] == ["K1", "K2"]


def test_yakalama_tam_arsiv():
    import inspect
    assert "son_n=400" not in inspect.getsource(Y.main)


def test_plasebo_onbellek_sirasindan_bagimsiz():
    gun, seri, kay, yz, sek = _veri()
    A._ADV.clear(); A._TK_VEK.clear()
    tk = A.takvim_olcum(kay, seri, sek, yz=yz)                        # onbellegi gercek olcumle doldurur
    p1 = A.takvim_plasebo(tk["_girisler"], seri, sek, 0.05, n=40, son_gun=tk["son_gun"])
    A._ADV.clear(); A._TK_VEK.clear()
    p2 = A.takvim_plasebo(tk["_girisler"], seri, sek, 0.05, n=40, son_gun=tk["son_gun"])
    assert p1 == p2
