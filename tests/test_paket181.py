"""paket181 (18.12.2026): aday tablosu bilgi katmani (KAP / Resmi Gazete); olcume girmez."""
import datetime as dt
import json

import aday_bilgi as AB


def _kur(tmp_path, monkeypatch):
    g = tmp_path / "gunluk"
    g.mkdir()
    (g / "2026-12-17.json").write_text(json.dumps({"gun": "2026-12-17", "arastir": ["ALARK"], "izle": ["GARAN", "TUPRS"]}))
    a = tmp_path / "arsiv"
    a.mkdir()
    (a / "2026-12.jsonl").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in [
        {"tarih": "2026-12-17T19:15", "kod": "GARAN, TGB", "tip": "ÖDA", "konu": "Payların Geri Alınmasına İlişkin Bildirim", "ozet": "x"},
        {"tarih": "2026-12-18T10:00", "kod": "GARAN", "tip": "DKB", "konu": "Pay Bazında Devre Kesici Bildirimi"},
        {"tarih": "2026-12-01T10:00", "kod": "ALARK", "tip": "ÖDA", "konu": "eski"}]) + "\n")
    rg = tmp_path / "rg.json"
    rg.write_text(json.dumps({"gunler": [{"gun": "2026-12-18", "ogeler": [
        {"baslik": "–– Bankalarca Ticari Müşterilerden Alınabilecek Ücretlere İlişkin Tebliğ", "link": "l1", "onemli": True},
        {"baslik": "–– Bazı Mallara Uygulanan Özel Tüketim Vergisi Tutarları (Akaryakıt)", "link": "l2", "onemli": True},
        {"baslik": "–– Defterdarlık Yönetmeliği", "link": "l3", "onemli": False}]}]}, ensure_ascii=False))
    monkeypatch.setattr(AB, "son_aday", lambda kok=None: AB.__dict__["_son_aday_orj"](str(g)))
    return a, rg


def test_kap_birincil_pencere_ve_devre_kesici(tmp_path):
    a, _ = _kur(tmp_path, type("M", (), {"setattr": lambda *x: None})())
    out = AB.kap_birincil(["GARAN", "ALARK"], "2026-12-14", kok=str(a))
    assert [b["konu"] for b in out["GARAN"]] == ["Payların Geri Alınmasına İlişkin Bildirim"]   # devre kesici yok
    assert out["ALARK"] == []                                                                    # pencere disi


def test_rg_sektor_eslesmesi(tmp_path):
    _, rg = _kur(tmp_path, type("M", (), {"setattr": lambda *x: None})())
    kur = AB.rg_kurallari()
    out = AB.rg_sektor(["GARAN", "TUPRS", "ALARK"], {"GARAN": "Banka", "TUPRS": "Kimya Petrol Plastik", "ALARK": "Holding ve Yatirim"},
                       "2026-12-14", kur, yol=str(rg))
    assert [b["link"] for b in out["GARAN"]] == ["l1"] and [b["link"] for b in out["TUPRS"]] == ["l2"] and out["ALARK"] == []


def test_aday_tablosu_bilgi_katmanini_okumaz():
    kaynak = open("aday_tablosu.py", encoding="utf-8").read()
    assert "aday_bilgi" not in kaynak and "bilgi.json" not in kaynak                 # olcume girmez


def test_is_akisi_ve_brifing():
    t = open(".github/workflows/aday_tablosu.yml", encoding="utf-8").read()
    assert "aday_bilgi.py" in t and "data/aday_tablosu/bilgi.md" in t
    assert "aday_tablosu/bilgi.json" in open("brifing_on_kontrol.py", encoding="utf-8").read()


def test_md_kanit_yok():
    d = {"uretim_utc": "x", "aday_gunu": "2026-12-17", "pencere_bas": "2026-12-14", "kap_liste_son_kayit": None,
         "satirlar": [{"kod": "ALARK", "durum": "ARASTIR", "sektor": "Holding ve Yatirim", "kap": [], "kap_ikincil": [], "resmi_gazete": []}]}
    m = AB.md(d)
    assert "KANIT YOK" in m and "kayit yok" in m and "tavsiye degildir" in m


AB._son_aday_orj = AB.son_aday
