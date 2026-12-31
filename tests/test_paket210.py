"""paket210: DIBS gosterge getirisi basit (yilda iki kupon); net yillik bilesige cevrilir."""
import copy
import datetime as dt

import yaml

import sabit_getiri as s

K = yaml.safe_load(open("config/stopaj_kurallari.yml", encoding="utf-8"))["kurallar"]
C = {a["seri"]: a for a in yaml.safe_load(open("config/sabit_getiri.yml", encoding="utf-8"))["araclar"]}


def test_cevrim_tahvil_tablosuyla_uyusur():
    # 25.12.2026 tahvil tablosu: (basit, bilesik)
    for basit, bilesik in ((38.03, 41.65), (37.74, 41.30), (37.46, 40.97), (36.14, 39.41), (35.05, 38.12)):
        assert abs(s.yillik_bilesik(basit, "yari_yillik_basit", 730) - bilesik) < 0.02


def test_dibs_satiri_ve_bitis_sonrasi():
    # 31.12 (paket220): istisna 12187 sayili kararla 31.12.2027'ye uzadi; hesap mantigi eski bitis tarihiyle sinanir
    K = copy.deepcopy(globals()["K"])
    K["dibs_tl"]["bitis"] = "2026-12-31"
    r = s.arac_hesapla(C["TR02Y"], 38.0, "2026-12-28", K, dt.date(2026, 12, 29))
    assert r["net_basit_pct"] == 38.0 and r["net_yillik_pct"] == 41.61 and r["bitis_sonrasi_net_yillik_pct"] == 37.12
    r = s.arac_hesapla(C["TR02Y"], 38.0, "2027-01-04", K, dt.date(2027, 1, 4))
    assert r["stopaj_pct"] == 10 and r["net_yillik_pct"] == 37.12


def test_uc_dibs_satiri_da_basit_digerleri_degismedi():
    assert {C[k]["kotasyon"] for k in ("TR02Y", "TR05Y", "TR10Y")} == {"yari_yillik_basit"}
    assert all(a["kotasyon"] == "basit" for k, a in C.items() if not k.startswith("TR0") and k != "TR10Y")
    assert round(s.yillik_bilesik(40 * .825, "basit", 91), 2) == round(((1 + .33 * 91 / 365) ** (365 / 91) - 1) * 100, 2)
