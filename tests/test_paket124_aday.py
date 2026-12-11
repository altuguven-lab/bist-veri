import numpy as np

import aday_tablosu as A


def _seri(n=40, kod=40, tohum=1):
    rng = np.random.default_rng(tohum)
    gun = [f"2026-10-{i:02d}" if i <= 31 else f"2026-11-{i - 31:02d}" for i in range(1, n + 1)]
    fiyat = {f"K{j:02d}": 100.0 for j in range(kod)}
    out = {}
    for g in gun:
        for k in fiyat:
            fiyat[k] *= 1 + rng.normal(0.001 if k < "K08" else 0, 0.01)
        out[g] = {k: (v, 1e6) for k, v in fiyat.items()}
    return out


def test_tablo_bagimsiz_oy_ve_celiski():
    s = _seri()
    gun = list(s)[-1]
    uy = list(s[gun])
    rs_ust = sorted(uy, key=lambda k: -(s[gun][k][0] / s[list(s)[-1 - A.RS_GUN]][k][0]))[0]
    t = A.tablo(gun, s, uy, temel={rs_ust, "K39"}, giris={"K39"}, risk=set(), spk=set())
    r = {x["kod"]: x for x in t["satirlar"]}
    assert r[rs_ust]["skor"] >= 2 and rs_ust in t["arastir"]
    assert r["K39"]["skor"] >= 2                                     # T + A
    t2 = A.tablo(gun, s, uy, temel={rs_ust}, giris={rs_ust}, risk={rs_ust}, spk=set())
    assert rs_ust not in t2["arastir"] and rs_ust in t2["izle"]       # celiski -> IZLE


def test_spk_eler_ve_bos_liste():
    s = _seri()
    gun = list(s)[-1]
    uy = list(s[gun])
    t = A.tablo(gun, s, uy, temel=set(), giris=set(), risk=set(), spk=set())
    assert t["arastir"] == []                                         # bos liste gecerli
    k = uy[0]
    t = A.tablo(gun, s, uy, temel={k}, giris={k}, risk=set(), spk={k})
    assert k not in t["arastir"] and k not in t["izle"]


def test_olcum_eslesmis_kontrol():
    s = _seri(n=40)
    gunler = list(s)
    gun = gunler[20]
    kay = {gun: {"arastir": ["K00", "K01"]}}
    sektor = {k: "S" for k in s[gun]}
    out = A.olc(kay, s, lambda g: list(s[g]), sektor)
    assert len(out) == 1 and out[0]["aday"] == 2 and out[0]["en_kotu_ara_pct"] is not None


def test_onaysiz(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "ON_KAYIT", str(tmp_path / "yok.md"))
    assert A.main() == 0
