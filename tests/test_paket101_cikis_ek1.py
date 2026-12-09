"""paket101 (09.12): cikis_kurallari.py (EK-1) - sentetik arsivle."""
import datetime as dt
import gzip
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cikis_ailesi as ca  # noqa: E402
import cikis_kurallari as ck  # noqa: E402
from test_paket100_cikis import _arsiv, _gunler  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def _B(tmp_path, fiyat, n=40):
    g = _gunler(n)
    _arsiv(str(tmp_path), g, fiyat)
    return ca.Barlar(str(tmp_path)), g


def test_donguler(tmp_path):
    B, g = _B(tmp_path, lambda s, i, k: 100.0, 30)
    d = ck.donguler(B, [{"fiyat_tarihi": g[2], "secilen": ["AAA"]}, {"fiyat_tarihi": g[12], "secilen": ["BBB"]}], "P3")
    assert d[0][1:3] == (3, 12) and d[1][1] == 13 and d[1][2] == 29


def test_gg10_tetik(tmp_path):
    # AAA 5. gunden itibaren %15 duser, XU100 duz -> 5. gun tetik
    B, g = _B(tmp_path, lambda s, i, k: (85.0 if (s == "AAA" and i >= 5) else 100.0))
    assert ck.gg_tetik(B, "AAA", 1, 20) == 5
    assert ck.gg_tetik(B, "BBB", 1, 20) is None


def test_fark_eslestirilmis_kontrol(tmp_path):
    # AAA tetikten sonra dususe devam eder, kontroller duz -> fark pozitif
    B, g = _B(tmp_path, lambda s, i, k: (100.0 - 2 * max(0, i - 4) if s == "AAA" else 100.0))
    f, d = ck.fark(B, lambda gun: 0.0, "AAA", ["BBB", "CCC"], 10, None, 10)
    assert f > 15 and d > 15
    f2, _ = ck.fark(B, lambda gun: 0.0, "AAA", [], 10, None, 10)
    assert f2 is None                                   # kontrol yoksa olay sayilmaz


def test_kap_sozluk(tmp_path):
    kok = tmp_path / "kap" / "2026" / "12"
    kok.mkdir(parents=True)
    b = [{"publishDate": "10.12.2026 11:00:00", "subject": "Özel Durum Açıklaması (Genel)", "summary": "Şirket aleyhine dava açılmıştır",
          "stockCodes": "AAA"},
         {"publishDate": "10.12.2026 11:05:00", "subject": "Pay Bazında Devre Kesici Bildirimi", "summary": "tedbir", "relatedStocks": "BBB"},
         {"publishDate": "10.12.2026 12:00:00", "subject": "Ortaklık Aleyhine Dava Açılması veya Davaya İlişkin Gelişmeler", "summary": "",
          "stockCodes": "CCC.E"},
         {"publishDate": "10.12.2026 13:00:00", "subject": "Soruşturma hakkında", "summary": "", "stockCodes": "DDD"}]
    with gzip.open(kok / "10.json.gz", "wt") as fh:
        json.dump({"bildirimler": b}, fh)
    out, benzer = ck.kap_olaylari(str(tmp_path / "kap"))
    assert set(out) == {"AAA", "CCC"} and "BBB" not in out
    assert any("Soruşturma" in k for k in benzer)


def test_rapor_ara_ve_yetersiz():
    o = [{"kural": "GG10", "durum": "OLGUN", "f10": 1.0, "d10": 2.0, "f3": 0.1, "f20": 1.0, "gun": "2026-12-1" + str(i % 9),
          "pl10": [0.0, 0.1], "portfoy": "P3"} for i in range(10)]
    r = ck.rapor("GG10", o, 30, np.random.default_rng(1))
    assert r["hukum"] == "ARA_RAPOR" and r["olgun"] == 10
    assert ck.rapor("GG10", o, 250, np.random.default_rng(1))["hukum"] == "VERI_YETERSIZ"


def test_onaysiz_calismaz(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "ON_KAYIT_CIKIS_EK1.md").write_text("**Durum:** TASLAK\n")
    assert ck.main() == 0 and "ONAYLANDI degil" in capsys.readouterr().out
