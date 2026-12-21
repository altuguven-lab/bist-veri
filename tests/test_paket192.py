"""paket192 (21.12.2026): geri testler (yakin donem yaklasik tam kural, uzun donem yalniz fiyat). Bilgi; tavsiye degildir."""
import numpy as np
import pandas as pd
import yaml

import geri_test_uzun as U


def panel(n=80, k=40, tohum=1):
    rng = np.random.default_rng(tohum)
    gun = pd.bdate_range("2016-01-04", periods=n)
    kod = [f"H{i:02d}" for i in range(k)]
    r = rng.normal(0.001, 0.02, (n, k))
    C = pd.DataFrame(100 * np.exp(np.cumsum(r, axis=0)), index=gun, columns=kod)
    O = C.shift(1).fillna(C.iloc[0]) * (1 + rng.normal(0, 0.003, (n, k)))
    return C, O


def test_listeler_nokta_zaman_uyelik():
    C, O = panel()
    uy = {q: {"uyeler": list(C.columns[:35])} for q in ("2016Q1", "2016Q2")}
    s = U.seri_kur(C, O, 2e8)
    lst = U.listeler(s, uy)
    g = sorted(lst)[0]
    assert len(lst) == len(s) - U.RS and all(len(v["arastir"]) == 3 for v in lst.values())
    assert not set().union(*[set(v["arastir"]) for v in lst.values()]) - set(C.columns[:35])   # uye olmayan secilmez
    gunler = list(s)
    i = gunler.index(g)
    rs = {k: s[g][k][3] / s[gunler[i - 20]][k][3] - 1 for k in C.columns[:35]}
    assert lst[g]["arastir"] == sorted(rs, key=lambda k: (-rs[k], k))[:3]


def test_kos_iki_maliyet_ve_yillik(tmp_path):
    C, O = panel(n=300)
    uy = {f"2016Q{q}": {"uyeler": list(C.columns)} for q in (1, 2, 3, 4)} | {"2017Q1": {"uyeler": list(C.columns)}}
    faiz = {2016: 7.58, 2017: 8.0}
    s = U.kos(C, O, uy, {}, faiz)
    assert set(s) == {"TEMEL", "STRES"}
    t, st = s["TEMEL"]["ozet"], s["STRES"]["ozet"]
    assert t["islem"] > 10 and t["ort_pozisyon"] <= 3
    assert st["ort_islem_getiri_pct"] < t["ort_islem_getiri_pct"]          # daha yuksek kayma -> daha dusuk islem getirisi
    y = s["TEMEL"]["yillik"]
    assert y[0]["yil"] == "2016" and y[0]["hedef_faiz_arti20_pct"] == 27.58
    assert "KANIT DEĞİLDİR" in U.md({"uretim_utc": "x", "surum": "s", "veri": "v", "sonuc": s})


def test_faiz_config():
    f = yaml.safe_load(open("config/politika_faizi_yillik.yml", encoding="utf-8"))
    assert f["yillar"][2024] == 48.96 and "TP.BISPOLFAIZ.TUR" in f["kaynak"]
