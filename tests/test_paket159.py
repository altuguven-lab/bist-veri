import numpy as np

import yakalama as Y

G = [f"2026-{m:02d}-{d:02d}" for m in (10, 11, 12) for d in range(1, 29)]


def _seri(fn):
    uy = ["X"] + [f"U{i}" for i in range(25)]
    s = {g: {k: (fn(k, i - 1) if i else fn(k, 0), fn(k, i), 1.0) for k in uy} for i, g in enumerate(G)}
    return s, {"donemler": {"2026Q4": {"uyeler": uy[1:]}}, "2026Q3": {}}


def test_sabit_fiyatta_z_sifir_ve_kayit_getirisi_bilgi():
    s, u = _seri(lambda k, i: 100.0)
    o = Y.olay_ayristir(s, G, u, "X", 30, 35, "O", R=7.5)          # P2 kaydi farkli getiri + maliyet bildirse de
    assert o["olgun"] and abs(o["Z"]) < 1e-9 and o["R_kayit"] == 7.5 and abs(o["R"] + Y.MALIYET_PCT) < 1e-9


def test_blok_plasebo_ayni_gun_ayni_kaydirma():
    ol = [{"giris": "g1", "kaydirilmis": {str(j): float(j) for j in range(1, 21)}} for _ in range(3)]
    sim = Y.blok_plasebo(ol, np.random.default_rng(0), n=200)
    assert set(np.round(sim, 6)) <= {float(j) for j in range(1, 21)}       # gun ici ortalama = tek kaydirma degeri


def test_karar_kumesi_toplu_guncellemeden_bagimsiz(monkeypatch):
    monkeypatch.setitem(Y.MIN_OLAY, "P2a", 3)
    a = [{"olgun": True, "kod": "A", "giris": "2026-12-01"}, {"olgun": True, "kod": "B", "giris": "2026-12-02"},
         {"olgun": False, "kod": "C", "giris": "2026-12-03"}, {"olgun": True, "kod": "D", "giris": "2026-12-04"}]
    assert Y.karar_kumesi(a, "P2a") is None                        # ilk 3'ten biri olgun degil -> bekle (D'ye atlama yok)
    a[2]["olgun"] = True
    assert [o["kod"] for o in Y.karar_kumesi(a, "P2a")] == ["A", "B", "C"]


def test_yayin_kaniti_yok_dislanir():
    s, u = _seri(lambda k, i: 100.0)
    kay = {G[30]: {"gun": G[30], "arastir": ["X"], "uretim_utc": "x"}, G[31]: {"gun": G[31], "arastir": ["X"], "uretim_utc": "x"}}
    say = {}
    out = Y.aday_olaylari(s, G, u, kay, yz={G[31]: G[31] + "T17:37"}, sayac=say)
    assert say["yayin_kaniti_yok"] == 1 and len(out) == 1


def test_fon_ortusmeyen_ve_kalici_plasebo():
    import fon_getiri as fg
    s = [{"olusum": d, "fark": 1.0} for d in ("2026-12-16", "2027-01-15", "2027-03-17", "2027-04-16", "2027-06-16")]
    assert [x["olusum"] for x in fg.ortusmeyen(s)] == ["2026-12-16", "2027-03-17", "2027-06-16"]
    sat = [{"_uygun": ["A", "B", "C", "D"], "_u": [1, 1], "_a": [0, 0], "_ileri": {"A": 1.0, "B": 1.0, "C": 0.0, "D": 0.0}}] * 2
    sim = fg.kalici_plasebo(sat, np.random.default_rng(0), n=300)
    assert set(np.round(sim, 6)) <= {-1.0, 0.0, 1.0}
