"""paket100 (09.12): cikis_ailesi.py - sentetik 15 dk arsiviyle, ag yok."""
import datetime as dt
import gzip
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cikis_ailesi as ca  # noqa: E402


def _arsiv(kok, gunler, fiyat):
    """fiyat(sembol, gun_i, bar_k) -> acilis; kapanis = acilis * 1.001. Barlar 10:00..17:45 (32 bar) + 09:45 hacimsiz."""
    for i, g in enumerate(gunler):
        veri = {}
        for s in ("AAA", "BBB", "CCC", "DDD", "XU100"):
            b = [["09:45", 1, 1, 1, 1, 0]]
            for k in range(32):
                m = 600 + 15 * k
                o = fiyat(s, i, k)
                b.append([f"{m // 60:02d}:{m % 60:02d}", o, o * 1.002, o * 0.998, o * 1.001, 1000])
            veri[s] = b
        yol = os.path.join(kok, g[:4], g[5:7])
        os.makedirs(yol, exist_ok=True)
        with gzip.open(os.path.join(yol, g[8:10] + ".json.gz"), "wt") as fh:
            json.dump({"tarih": g, "veri": veri}, fh)


def _gunler(n=90):
    out, d = [], dt.date(2026, 8, 3)
    while len(out) < n:
        if d.weekday() < 5:
            out.append(d.isoformat())
        d += dt.timedelta(days=1)
    return out


def test_giris_birincil_karar_sonrasi_ilk_bar(tmp_path):
    g = _gunler(5)
    _arsiv(str(tmp_path), g, lambda s, i, k: 100 + i * 10 + k)
    B = ca.Barlar(str(tmp_path))
    assert B.gunler == g
    # karar 11:37 -> 11:45 bari (k=7) acilisi; hacimsiz 09:45 bari atlanir
    p, i, s, c = ca.giris_birincil(B, "AAA", 0, 11 * 60 + 37)
    assert (p, i, s) == (107, 0, 11 * 60 + 45)
    # seans sonrasi karar -> ertesi gunun ilk islem bari
    p, i, s, c = ca.giris_birincil(B, "AAA", 0, 18 * 60 + 5)
    assert (p, i) == (110, 1)
    assert ca.giris_ertesi_acilis(B, "AAA", 0) == (110, 1)


def test_deger_nakit_eksi_hisse_eksi_maliyet(tmp_path):
    g = _gunler(15)
    _arsiv(str(tmp_path), g, lambda s, i, k: 100.0 if i < 5 else 90.0)
    B = ca.Barlar(str(tmp_path))
    v = ca.deger(B, lambda gun: 0.0, "AAA", (100.0, 0), 10, 0.125)
    # hisse: 90*1.001/100 - 1 = -9.91% ; nakit 0 -> deger = 9.91 - 0.125
    assert abs(v - (9.91 - 0.125)) < 1e-6
    assert ca.deger(B, lambda gun: 0.0, "AAA", (100.0, 10), 10, 0.125) is None     # olgunlasmadi


def test_tekrar_eden_alarm_ilki_sayilir_ve_baslangic_oncesi_girmez(tmp_path):
    g = _gunler(30)
    _arsiv(str(tmp_path), g, lambda s, i, k: 100.0)
    B = ca.Barlar(str(tmp_path))
    z = lambda gun, saat: f"{gun}T{saat}:00.000Z"  # noqa: E731
    ham = [{"sembol": "AAA", "sinyal": "ACIL_CIK", "zaman_utc": z(g[2], "08:10")},
           {"sembol": "AAA", "sinyal": "ACIL_CIK", "zaman_utc": z(g[5], "08:10")},          # 3 gun sonra: atlanir
           {"sembol": "AAA", "sinyal": "ACIL_CIK", "zaman_utc": z(g[13], "08:10")},         # 11 gun sonra: sayilir
           {"sembol": "AAA", "sinyal": "IC_STOP", "zaman_utc": z(g[0], "08:10")}]           # baslangictan once
    o = ca.olaylari_kur(ham, B, g[1])
    assert [(x["sinyal"], x["gun"]) for x in o] == [("ACIL_CIK", g[2]), ("ACIL_CIK", g[13])]
    assert o[0]["karar_dk"] == 11 * 60 + 10


def test_plasebo_yalniz_gecmis_ve_alarmsiz_gunler():
    rng = np.random.default_rng(91)
    o = {"gun_i": 70}
    pl = ca.plasebo_gunleri(o, {65, 30}, rng)
    assert len(pl) == 20 and all(10 <= 70 - j <= 60 for j in pl) and 30 not in pl
    assert ca.plasebo_gunleri({"gun_i": 5}, set(), rng) == []


def test_olay_olc_poz_azalt_yarim_ve_bayrak(tmp_path):
    g = _gunler(90)
    _arsiv(str(tmp_path), g, lambda s, i, k: 100.0 if i < 70 else 80.0)
    B = ca.Barlar(str(tmp_path))
    o = {"sembol": "AAA", "sinyal": "POZ_AZALT", "gun_i": 69, "gun": g[69], "karar_dk": 11 * 60, "olay_bar_dk": 10 * 60 + 45,
         "poz_kaynak": "MANUAL", "surum": "v163.2", "zaman_utc": g[69] + "T08:00:00Z"}
    pl = ca.plasebo_gunleri(o, set(), np.random.default_rng(91))
    r = ca.olay_olc(o, B, lambda gun: 0.0, pl, {})
    assert r["durum"] == "OLGUN" and not r["bayrak"]
    assert 9 < r["d10"] / 0.5 < 21                       # dusus kacinildi; deger payin yarisi
    assert all(abs(x) < 1 for x in r["pl10"])            # plasebo gunlerinde fiyat duz
    r2 = ca.olay_olc(dict(o, sembol="YOK"), B, lambda gun: 0.0, pl, {})
    assert r2["bayrak"] and r2["durum"] == "FIYAT_YOK"


def test_hukum_kurallari():
    km = {"ort": 1.0, "t": 3.0, "G": 40}
    assert ca.hukum_ver(km, 0.01, 0.2, 60, 30, 100, 0.1) == "GECTI"
    assert ca.hukum_ver(km, 0.2, 0.2, 60, 30, 100, 0.1) == "KENAR_YOK"
    assert ca.hukum_ver({"ort": 1.0, "t": 2.0, "G": 40}, 0.01, 0.2, 60, 30, 100, 0.1) == "ZAYIF"
    assert ca.hukum_ver({"ort": -1.0, "t": -3.0, "G": 40}, 0.9, -0.2, 60, 30, 100, 0.1) == "TERS"
    assert ca.hukum_ver(km, 0.01, 0.2, 59, 30, 100, 0.1) == "ARA_RAPOR"
    assert ca.hukum_ver(km, 0.01, 0.2, 59, 30, 250, 0.1) == "VERI_YETERSIZ"
    assert ca.hukum_ver(km, 0.01, 0.2, 60, 30, 100, 0.25) == "VERI_YETERSIZ"


def test_g_kohortu_dogrulanamazsa_girmez():
    # 11.12 (paket114): G kohortu islem gunlugu cizelgesinden; gunlukte olmayan sembol G'ye girmez
    o = {"sembol": "AKBNK", "zaman_utc": "2026-12-10T08:00:00Z"}
    c = ca.poz_cizelgesi({"olaylar": [{"tip": "ACILIS_BAKIYESI", "tarih_utc": "2026-07-17T00:00:00Z",
                                       "pozisyonlar": [{"sembol": "AKBNK", "adet": 10}]}]})
    assert ca.g_kohortu(o, c)
    assert not ca.g_kohortu(dict(o, sembol="ASTOR"), c)


def test_ek_olculer():
    assert ca.azami_dusus_kumulatif([1, -2, -1, 3]) == -3.0
    assert ca.carpiklik([1, 1, 1]) is None
    assert ca.carpiklik([0, 0, 0, 10]) > 0


def test_onaysiz_calismaz(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "ON_KAYIT_CIKIS.md").write_text("**Durum:** TASLAK.\n")
    assert ca.main() == 0
    assert "ONAYLANDI degil" in capsys.readouterr().out
