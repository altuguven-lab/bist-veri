"""paket194 (21.12.2026): BIST 100 donem gecisi (duyuru listesi) ve brifinge golge defter / geri test satirlari. Tavsiye degildir."""
import json

import bist100_config_uret as B

U = [f"K{i:03d}" for i in range(100)]


def test_gecis_listesi():
    g = {"donemler": {"2027Q1": {"bas": "2027-01-01", "uyeler": U, "kaynak_id": 15665, "kesinlik": "DUYURU"},
                      "2026Q4": {"bas": "2026-10-01", "uyeler": U[:99] + ["X"], "kaynak_id": 15598}}}
    assert B.gecis_listesi(g, "2027-01-01")[0] == "2027Q1"
    assert B.gecis_listesi(g, "2026-12-31")[0] == "2026Q4"
    g["donemler"]["2027Q1"]["uyeler"] = U[:99]
    assert B.gecis_listesi(g, "2027-01-02") is None                  # 100 pay degilse gecis yok
    assert B.gecis_listesi({}, "2027-01-02") is None


def test_gecis_yaz(tmp_path, monkeypatch):
    monkeypatch.setattr(B, "YOL", str(tmp_path / "bist100_uyeler.txt"))
    monkeypatch.setattr(B, "TEYIT", str(tmp_path / "teyit.json"))
    B.gecis_yaz("2027Q1", set(U), {"kaynak_id": 15665, "kesinlik": "DUYURU", "alinan_sayi": 9, "cikarilan_sayi": 9}, "2027-01-01T05:17", set(U[:91]))
    t = open(tmp_path / "bist100_uyeler.txt", encoding="utf-8").read()
    assert t.startswith("# BIST 100 uyeleri - 2027Q1 donemi (GECIS") and len([l for l in t.splitlines() if not l.startswith("#")]) == 100
    k = json.load(open(tmp_path / "teyit.json"))
    assert k["gecis"] and k["hepsi_gecti"] and len(k["eski_listeye_gore"]["giren"]) == 9


def test_is_akisi_ilk_hafta():
    t = open(".github/workflows/bist100_uyelik_geri.yml", encoding="utf-8").read()
    assert '"17 5 1-7 1,4,7,10 *"' in t


def test_brifing_golge_satiri():
    t = open("brifing_on_kontrol.py", encoding="utf-8").read()
    assert "data/golge_defter/kural/durum.json" in t and "data/geri_test/uzun.json" in t
