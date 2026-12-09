"""paket98 (09.12.2026): aday ailesi ileri donem (A2, A4) ve golge."""
import gzip
import os
import sys
import datetime as dt

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import aday_ileri as i  # noqa: E402
from tests.test_paket97 import _panel  # noqa: E402

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _agirlik_dosyasi(yol, tarih, kodlar):
    satir = ["TARIH;ENDEKS KODU;ENDEKSLER;ENDEKSLERIN INGILIZCE ISIMLERI;ENDEKS KUR TURU;ENDEKS KURU;DUZELTME ONCESI/DUZELTME SONRASI/YENI GUN;PAY KUR TURU;PAY KURU;PAY KODU;PAY ADI;TOPLAM PAY SAYISI;KAPANIS/AOF;FIYAT;FIILI DOLASIMDAKI PAY ORANI;KATSAYI;AGIRLIK (%)",
             "DATE;INDEX CODE;X;X;X;X;X;X;X;EQUITY CODE;X;TOTAL;X;X;X;X;X"]
    for j, k in enumerate(kodlar):
        satir.append(f"{tarih};XU100;BIST 100;BIST 100;TRY;1;AFTER ADJUSTMENT/DUZELTME SONRASI;TRY;1;{k}.E;AD;{(j + 1) * 1e6};CLOSE;1;0.3;1;1")
        satir.append(f"{tarih};XU030;BIST 30;BIST 30;TRY;1;AFTER ADJUSTMENT/DUZELTME SONRASI;TRY;1;{k}.E;AD;1;CLOSE;1;0.3;1;1")
    with gzip.open(yol, "wt", encoding="utf-8") as f:
        f.write("\n".join(satir))


def test_agirlik_oku_yalniz_xu100(tmp_path):
    y = tmp_path / "a.csv.gz"
    _agirlik_dosyasi(y, "30/09/2026", ["AAA", "BBB"])
    t, p = i.agirlik_oku(str(y))
    assert t == dt.date(2026, 9, 30) and p == {"AAA": 1e6, "BBB": 2e6}


def test_gecerli_agirlik_ileriye_bakmaz():
    ar = [(dt.date(2026, 9, 30), {"A": 1}), (dt.date(2026, 12, 31), {"B": 1})]
    assert i.gecerli_agirlik(ar, dt.date(2026, 12, 15)) == {"A": 1}
    assert i.gecerli_agirlik(ar, dt.date(2026, 9, 30)) is None


def test_a2_kucuk_kantil_ve_maliyet():
    C, O, _ = _panel(n_gun=200, n_s=50)
    ar = [(dt.date(2017, 12, 1), {k: float(j + 1) for j, k in enumerate(C.columns)})]
    d = i.a2_donemleri(C, O, ar, "2018-02-01", "2018-09-28")
    assert d and len(d[0]["secilen"]) == 10
    x = d[0]
    t = C.index.get_loc(pd.Timestamp(x["tarih"]))
    r = O.iloc[t + 1 + 10] / O.iloc[t + 1] - 1
    assert abs(x["fark"] - (r[x["secilen"]].mean() - 0.0025 - r.mean())) < 1e-12


def test_a4_hukum_ve_golge():
    r = np.random.default_rng(3)
    q = r.normal(0, 0.05, 30)
    p = np.maximum(q, -0.03)
    assert i.a4_hukum(list(zip(p, q)))["hukum"] == "GECTI"
    C, O, _ = _panel(n_gun=60, n_s=3)
    g = i.golge_stop(C)
    assert set(g["hisseler"]) == set(C.columns) and all(v["stop_mesafe_yuzde"] > 0 for v in g["hisseler"].values())


def test_ileri_baslangic_onaydan_sonra():
    assert i.ILERI_BAS == "2026-12-10" and i.HUKUM_DONEM == 25
