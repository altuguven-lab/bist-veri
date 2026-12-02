"""geriye_p3.py testleri (sentetik, ag yok)."""
import datetime as dt
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import geriye_p3 as g  # noqa: E402


def _b(kap=None):
    # 2021/12 .. 2022/12 USD ve TL tablo (TTM kar 100, ozkaynak 1000); KAP tarihi verilen donem icin onu kullanir
    def liste():
        out = []
        for y, p in ((2021, 12), (2022, 3), (2022, 6), (2022, 9), (2022, 12)):
            t = dt.date(y if p != 12 else y + 1, 3 if p == 12 else p + 2, 1)
            out.append({"tarih": t, "donem": f"{y}/{p:02d}", "ttm": 100.0 if p == 12 or y == 2022 else None, "oz": 1000.0})
        return out
    tl, us = liste(), liste()
    return {"tl": tl, "usd": us, "adet": 10.0}


def test_nokta_zaman_gelecek_bilanco_kullanilmaz():
    b = _b()
    b["usd"][-1]["ttm"] = 1e9            # 2022/12 (2023-03-01'de kullanilabilir) asiri kar
    b["tl"][-1]["ttm"] = 1e9
    m = g.olcu_pit(b, dt.date(2022, 12, 31), 50.0, 10.0)
    assert m["son_bilanco"] == "2022/09"
    assert m["ek_olculer"]["kazanc_getirisi"] == round(100 * 100.0 / 500.0, 2)   # 1e9 gorulmez


def test_kazanc_getirisi_ve_pddd():
    m = g.olcu_pit(_b(), dt.date(2023, 6, 30), 50.0, 10.0)
    e = m["ek_olculer"]
    assert e["kazanc_getirisi"] == 20.0            # 100 / (50*10)
    assert abs(e["roe_usd"] - 10.0) < 1e-9         # 100 / 1000
    assert abs(e["pddd_roe"] - (50 / 1000) / 0.10) < 1e-6


def test_yorum_kurallari():
    def s(p, fark, alt):
        return {"plasebo": {"P3_tam_yatirim": {"p": p}}, "olcu": {"P3": {"fark_nakit_puan": fark}},
                "alt_donem": {"a": {"P3": {"fark_nakit_puan": alt}}, "b": {"P3": {"fark_nakit_puan": alt}}}}
    assert g.yorum(s(0.6, 5, 5)) == "KIRMIZI"
    assert g.yorum(s(0.05, -1, 5)) == "KIRMIZI"
    assert g.yorum(s(0.05, 5, 5)) == "YESIL"
    assert g.yorum(s(0.05, 5, -1)) == "SARI"
    assert g.yorum(s(0.3, 5, 5)) == "SARI"
