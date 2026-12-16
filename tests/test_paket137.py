import datetime as dt
import makro_beklenti as m
import makro_aktivite as ma


def _aylik(bas_y, bas_m, n, f):
    out, y, a = [], bas_y, bas_m
    for i in range(n):
        out.append({"tarih": f"{y}-{a}", "deger": f(i)})
        a += 1
        if a > 12:
            y, a = y + 1, 1
    return out


def test_tarih_coz_bicimler():
    assert m.tarih_coz("2026-10") == dt.date(2026, 10, 1)
    assert m.tarih_coz("2026-Q3") == dt.date(2026, 7, 1)
    assert m.tarih_coz("15-12-2026") == dt.date(2026, 12, 15)


def test_beklenti_revizyon():
    s = m.seri(_aylik(2025, 1, 24, lambda i: 30.0 - i * 0.5))
    r = m.ozet_beklenti({"kod": "K", "ad": "k", "konu": "enflasyon"}, s)
    assert r["durum"] == "OK" and r["revizyon"] == -0.5 and r["yil_once"] == 30.0 - 11 * 0.5


def test_endeks_akim_oran():
    s = m.seri(_aylik(2024, 1, 30, lambda i: 100 * 1.02 ** i))
    r = m.ozet_gerceklesen({"kod": "E", "ad": "e", "tur": "endeks"}, s)
    assert abs(r["yillik_pct"] - (1.02 ** 12 - 1) * 100) < 0.05 and abs(r["aylik_pct"] - 2.0) < 0.01
    a = m.ozet_gerceklesen({"kod": "A", "ad": "a", "tur": "akim"}, m.seri(_aylik(2024, 1, 30, lambda i: 10.0)))
    assert a["toplam_12ay"] == 120.0 and a["toplam_12ay_onceki"] == 120.0 and a["yillik_pct"] == 0.0
    neg = m.ozet_gerceklesen({"kod": "B", "ad": "b", "tur": "akim"}, m.seri(_aylik(2024, 1, 30, lambda i: -5.0)))
    assert neg["yillik_pct"] is None                                  # negatif akimda yuzde degisim anlamsiz
    o = m.ozet_gerceklesen({"kod": "O", "ad": "o", "tur": "oran"}, m.seri(_aylik(2024, 1, 30, lambda i: 8.0 + i * 0.1)))
    assert o["fark_12ay_puan"] == 1.2


def test_surpriz_ve_ima_faiz():
    endeks = m.seri(_aylik(2026, 1, 11, lambda i: 100 * 1.02 ** i))  # her ay %2
    bek = m.seri(_aylik(2026, 2, 10, lambda i: 1.5))
    sp = m.surprizler(bek, endeks)
    assert sp and all(abs(x["surpriz_puan"] - 0.5) < 0.01 for x in sp)
    im = m.ima_faiz(m.seri([{"tarih": "2026-12", "deger": 36.0}]), m.seri([{"tarih": "15-12-2026", "deger": 39.0}]),
                    {"tarih": "2026-10-22", "politika_faizi": 36.0})
    assert im["beklenen_degisim_bp"] == 0 and im["fonlama_politika_farki_bp"] == 300   # 16.12 (paket140) duzeltme


def test_dagilim():
    kod = [f"D{i}" for i in range(11)]
    paylar = [5, 10, 15, 20, 20, 10, 5, 5, 4, 3, 3]
    v = {k: m.seri([{"tarih": "2026-11", "deger": float(p)}]) for k, p in zip(kod, paylar)}
    d = m.ozet_dagilim(kod, [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100], v)
    assert d["medyan_aralik"] == "30-39.99" and d["pay_50_ve_ustu"] == 30.0 and d["pay_30_alti"] == 30.0


def test_usd_serisinde_reel_yok():
    ham = [{"tarih": (dt.date(2025, 1, 3) + dt.timedelta(days=7 * i)).strftime("%d-%m-%Y"), "deger": 100.0 + i} for i in range(60)]
    tufe = [{"t": dt.date(2025 + (k // 12), k % 12 + 1, 1), "deger": 100 * 1.02 ** k} for k in range(20)]
    r = ma.ozet_seri({"kod": "Y", "ad": "y", "tur": "stok", "reel": False}, ham, tufe)
    assert r["tufe_yillik_pct"] is None and r["yillik_reel_4hafta_pct"] is None


def test_config_kodlari_benzersiz():
    import yaml
    c = yaml.safe_load(open("config/makro_beklenti.yml", encoding="utf-8"))
    kodlar = [t["kod"] for g in ("beklenti", "kredi_anketi", "gerceklesen") for t in c[g]] + c["dagilim"]["kodlar"]
    assert len(kodlar) == len(set(kodlar)) and len(c["dagilim"]["kodlar"]) == len(c["dagilim"]["alt_sinir"])
