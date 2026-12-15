import datetime as dt
import json
import makro_aktivite as m


def _haftalik(bas, n, f):
    t = dt.date.fromisoformat(bas)
    return [{"tarih": (t + dt.timedelta(days=7 * i)).strftime("%d-%m-%Y"), "deger": f(i)} for i in range(n)]


def test_yillik_akim_ve_ivme():
    ham = _haftalik("2025-01-03", 60, lambda i: 100.0 if i < 52 else 130.0)
    tufe = [{"t": dt.date(2025 + (k // 12), k % 12 + 1, 1), "deger": 100 * 1.02 ** k} for k in range(20)]
    r = m.ozet_seri({"kod": "X", "ad": "x", "tur": "akim", "hisseler": ["BIMAS"]}, ham, tufe)
    assert r["durum"] == "OK" and r["yillik_nominal_pct"] == 30.0 and r["yillik_4hafta_ort_pct"] == 30.0
    assert r["tufe_yillik_pct"] is not None and r["yillik_reel_4hafta_pct"] < 30.0


def test_stok_buyume():
    ham = _haftalik("2025-01-03", 60, lambda i: 100.0 * 1.005 ** i)
    r = m.ozet_seri({"kod": "K", "ad": "k", "tur": "stok"}, ham, [])
    assert 29 < r["yillik_nominal_pct"] < 30 and r["buyume_13hafta_yilliklandirilmis_pct"] is not None


def test_vintage_ilk_deger_ve_revizyon(tmp_path):
    ham = [{"tarih": "04-12-2026", "deger": 10.0}]
    assert m.vintage_yaz("S", ham, "2026-12-15T13:00", kok=str(tmp_path)) == (1, 0)
    assert m.vintage_yaz("S", ham, "2026-12-16T13:00", kok=str(tmp_path)) == (0, 0)
    assert m.vintage_yaz("S", [{"tarih": "04-12-2026", "deger": 11.0}], "2026-12-17T13:00", kok=str(tmp_path)) == (0, 1)
    satir = [json.loads(x) for x in open(tmp_path / "2026.jsonl", encoding="utf-8")]
    assert satir[0]["deger"] == 10.0 and satir[1]["revizyon"] and satir[1]["onceki"] == 10.0
