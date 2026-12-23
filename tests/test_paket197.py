"""paket197 (23.12.2026): model portfoy takibi MP1 ve aksam denetiminde portfoy uyarisinin kaldirilmasi. Tavsiye degildir."""
import json

import pytest

import golge_defter as G
import model_portfoy_takip as M

GUN = ["2026-12-22", "2026-12-23", "2026-12-24", "2026-12-28"]
UY = {"2026Q4": {"uyeler": [f"U{j:02d}" for j in range(40)]}}


def _seri(**fiyat):
    s = {}
    for i, g in enumerate(GUN):
        s[g] = {f"U{j:02d}": (100, 100, 100, 100.0 * 1.01 ** i, 1e8) for j in range(40)}
        for k, v in fiyat.items():
            s[g][k] = (v[i], v[i], v[i], float(v[i]), 1e8)
    return s


def _p(**ek):
    return dict({"ad": "T", "giris_gun": GUN[1], "sermaye": 1_000_000, "hisse_orani": 0.4, "hedef_puan": 20, "agirlik": {"AAA": 0.5, "BBB": 0.5}}, **ek)


def _faiz(_g):
    return 36.5


def test_mp1_dosyasi_tutarli():
    p = json.load(open("data/model_portfoy/mp1.json", encoding="utf-8"))
    assert len(p["agirlik"]) == 10 and sum(p["agirlik"].values()) == pytest.approx(1) and p["giris_gun"] == "2026-12-23"


def test_elle_hesap():
    s = M.hesapla(_p(), _seri(AAA=[90, 100, 110, 105], BBB=[50, 50, 50, 50]), UY, _faiz, {GUN[1]: 10000, GUN[3]: 10100})
    kay = s["hisseler"][0]["maliyet"] / (s["hisseler"][0]["adet"] * 100 * (1 + G.KOMISYON)) - 1
    assert 0 <= kay <= 0.0026
    nak = 1_000_000 - sum(h["maliyet"] for h in s["hisseler"])
    nak1 = nak * (1 + 0.365 / 365) * (1 + 0.365 * 4 / 365)                      # 23->24: 1 gun; 24->28: 4 takvim gunu
    top = nak1 + s["hisseler"][0]["adet"] * 105 + s["hisseler"][1]["adet"] * 50
    e = s["seyir"][-1]
    assert e["toplam"] == pytest.approx(top, abs=0.05) and e["xu100_pct"] == 1.0
    assert e["hedef_pct"] == pytest.approx(56.5 * 5 / 365, abs=1e-3) and s["islem_gunu"] == 2 and not s["uyari"]
    assert s["hisse_kazanc_tl"] + s["faiz_tl"] == pytest.approx(e["toplam"] - 1_000_000, abs=0.05)


def test_giris_oncesi_fiyat_kullanilmaz_ve_bekler():
    s = _seri(AAA=[1, 100, 100, 100], BBB=[50, 50, 50, 50])
    assert M.hesapla(_p(), s, UY, _faiz)["hisseler"][0]["alis"] == 100
    assert M.hesapla(_p(giris_gun="2026-12-29"), s, UY, _faiz) is None
    assert "Bekliyor" in M.md(None, _p())


def test_bolunme_uyarisi_ve_duzeltme():
    s = _seri(AAA=[100, 100, 50, 50], BBB=[50, 50, 50, 50])
    a = M.hesapla(_p(), s, UY, _faiz)
    assert any("hak kullanimi" in u for u in a["uyari"])
    b = M.hesapla(_p(duzeltmeler=[{"gun": GUN[2], "kod": "AAA", "carpan": 2.0}]), s, UY, _faiz)
    assert not b["uyari"] and b["hisseler"][0]["getiri_pct"] == pytest.approx(0, abs=0.35)
    c = M.hesapla(_p(duzeltmeler=[{"gun": GUN[2], "kod": "AAA", "carpan": 2.0, "temettu_tl": 1.0}]), s, UY, _faiz)
    assert c["seyir"][-1]["toplam"] > b["seyir"][-1]["toplam"]


def test_md_calisir():
    s = M.hesapla(_p(), _seri(AAA=[90, 100, 110, 105], BBB=[50, 50, 50, 50]), UY, _faiz)
    m = M.md(s, _p())
    assert "Ara sonuç" in m and "KANIT YOK" in m


def test_is_akisi_ve_denetim():
    y = open(".github/workflows/aday_tablosu.yml", encoding="utf-8").read()
    assert "python model_portfoy_takip.py" in y and "data/model_portfoy/takip.md" in y
    assert "Portföy kaydı: son güncelleme" not in open("aksam_denetim.py", encoding="utf-8").read()
