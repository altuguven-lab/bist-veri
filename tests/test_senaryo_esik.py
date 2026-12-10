"""senaryo_esik_kontrol.py icin birim testleri (ag erisimi yok)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import senaryo_esik_kontrol as sek  # noqa: E402

CFG = {
    "senaryolar": {"p": {"ad": "Petrol"}, "t": {"ad": "Turkiye"}},
    "esikler": [
        {"id": "b", "senaryo": "p", "kaynak": "endeks", "seri": "BRENT", "yon": "ust", "esik": 95, "seviye": "sari"},
        {"id": "a", "senaryo": "p", "kaynak": "endeks", "seri": "ONS_ALTIN", "yon": "alt", "esik": 3500, "seviye": "sari"},
        {"id": "d", "senaryo": "t", "kaynak": "evds_ardisik_negatif", "seri": "dibs", "hafta": 4, "seviye": "sari"},
        {"id": "x", "senaryo": "t", "kaynak": "endeks", "seri": "YOK", "yon": "ust", "esik": 1, "seviye": "sari"},
    ],
}


def _calis(brent, altin, dibs):
    endeks = {"gostergeler": {"BRENT": {"son": brent}, "ONS_ALTIN": {"son": altin}}}
    evds = {"seriler": {"dibs": {"gozlem": [{"tarih": str(i), "deger": v} for i, v in enumerate(dibs)]}}}
    return {s["id"]: s["durum"] for s in sek.kontrol(CFG, endeks, evds)}


def test_tetik_ve_normal():
    r = _calis(96, 3400, [-1, -2, -3, -4])
    assert r == {"b": "TETIK", "a": "TETIK", "d": "TETIK", "x": "veri yok"}


def test_yakin_ve_ardisik_kirilma():
    r = _calis(94, 3800, [-1, -2, 5, -4])
    assert r["b"] == "YAKIN"  # 94, 95'e %2'den yakin
    assert r["a"] == "normal"
    assert r["d"] == "normal"  # son hafta disinda kirilma var


def test_issue_yalniz_kirmizi_tetik():
    satirlar = [
        {"id": "s", "durum": "TETIK", "seviye": "sari"},
        {"id": "k", "durum": "TETIK", "seviye": "kirmizi"},
        {"id": "y", "durum": "YAKIN", "seviye": "kirmizi"},
    ]
    assert [s["id"] for s in sek.issue_adaylari(satirlar)] == ["k"]


def test_issue_tokensiz_ag_cagrisi_yapmaz(monkeypatch):
    monkeypatch.setattr(sek, "TOKEN", None)
    cagri = []
    monkeypatch.setattr(sek, "github_api", lambda *a, **k: cagri.append(a))
    sek.issue_ac(CFG, [{"id": "k", "durum": "TETIK", "seviye": "kirmizi", "senaryo": "p", "seri": "BRENT",
                        "deger": 101.0, "esik": 100, "yon": "ust", "tarih": "x", "gerekce": ""}])
    assert cagri == []


def test_config_yuklenir_ve_alanlar_tam():
    import yaml
    with open(sek.CONFIG, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    for es in cfg["esikler"]:
        assert es["senaryo"] in cfg["senaryolar"]
        assert es["seviye"] in ("sari", "kirmizi")
        assert es["kaynak"] in ("endeks", "evds", "evds_ardisik_negatif")
