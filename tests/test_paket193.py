"""paket193 (21.12.2026): golge defter surum 1.1 - nakit faizi ve piyasaya gore fark (yalniz hesap). Tavsiye degildir."""
import datetime as dt
import json

import golge_defter as G
from test_paket191 import GUNLER, seri_kur


def test_nakit_faizi_ve_kiyas(tmp_path):
    G.BASLANGIC_KARAR = "2026-12-14"
    seri = seri_kur(lambda i, k: (100 + i, 100 + i))
    for g in seri:                                      # kiyas icin >= 30 uye
        for j in range(30):
            seri[g][f"U{j:02d}"] = (100.0, 101.0, 99.0, 100.0, 1e8)
    uyelik = {"2026Q4": {"uyeler": [f"U{j:02d}" for j in range(30)] + ["AAA"]}}
    aday = {"2026-12-14": {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": ["AAA"]}}
    d = G.calistir(seri, {"AAA": "S1"}, kok=str(tmp_path), simdi=dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc),
                   aday_oku=lambda g: aday.get(g), faiz_bul=lambda g: 36.5, uyelik=uyelik)
    assert d["faiz_tl"] > 0
    # 14.12 -> 15.12 bir takvim gunu: tam nakit * %36,5 / 365
    assert abs(d["deger"][1]["faiz_tl"] - G.SERMAYE * 0.365 / 365) < 1
    sat = [json.loads(x) for x in open(tmp_path / "islemler.jsonl") if '"SAT"' in x][0]
    assert sat["kiyas_pct"] is not None and abs(sat["fazla_pct"] - (sat["getiri_pct"] - sat["kiyas_pct"])) < 1e-6


def test_repo_faizi_nokta_zaman(tmp_path):
    y = tmp_path / "f.json"
    y.write_text(json.dumps({"sayfalar": {"bir_hafta_repo": {"ozet": {"son_satirlar": [
        {"tarih": "2026-10-23", "borc_verme": 36.0}, {"tarih": "2026-01-23", "borc_verme": 37.0}]}}}}))
    f = G.repo_faizi(str(y))
    assert f("2026-12-21") == 36.0 and f("2026-06-01") == 37.0 and f("2025-01-01") is None
    assert G.repo_faizi(str(tmp_path / "yok.json"))("2026-12-21") is None


def test_surum_ve_belge():
    assert "surum 1.3" in G.SURUM
    assert "Sürüm 1.1" in open("GOLGE_DEFTER_KURALLARI.md", encoding="utf-8").read()
