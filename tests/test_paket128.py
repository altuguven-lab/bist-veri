import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd
import h_testleri as ht
import h2_ileri as hi
import pit_envanter as pe
import kayit_butunluk as kb


def _csv(tmp, satirlar):
    y = tmp / "o.csv"
    pd.DataFrame(satirlar).to_csv(y, index=False)
    return str(y)


def _olay(sembol, gun, saat, kayma, sinyal="P3_RADAR", yon="YUKARI"):
    return {"sembol": sembol, "sinyal": sinyal, "yon": yon, "zaman_utc": f"{gun}T{saat}:00Z", "taban_gun": gun, "giris_kaymasi_pct": kayma}


def test_h2_alarm_pencere_ve_tur(tmp_path):
    L = [_olay("A", "2026-10-27", "08:00", 1.0), _olay("A", "2026-10-28", "08:00", 1.0), _olay("B", "2026-10-28", "09:00", -1.0),
         _olay("C", "2026-10-30", "09:00", 0.5, "TASIMA"), _olay("D", "2026-10-30", "09:00", 0.5)]
    y = _csv(tmp_path, L)
    assert ht.h2_alarm(yol=y)["tum"]["n"] == 5
    a = ht.h2_alarm(bas="2026-10-28", yol=y)
    assert a["tum"]["n"] == 4 and a["aralik"][0] == "2026-10-28"
    assert ht.h2_alarm(bas="2026-10-28", turler=["P3_RADAR"], yol=y)["tum"]["n"] == 3


def test_h2_alarm_ilk_olay_ve_seans_disi(tmp_path):
    L = [_olay("A", "2026-11-02", "08:00", 1.0), _olay("A", "2026-11-02", "10:00", -5.0),     # ayni gun ikinci olay sayilmaz
         _olay("B", "2026-11-02", "05:00", 9.0), _olay("C", "2026-11-03", "08:00", 1.0), _olay("D", "2026-11-04", "08:00", 1.0)]
    a = ht.h2_alarm(yol=_csv(tmp_path, L))
    assert a["tum"]["n"] == 3                                   # B 08:00 TSI seans disi


def test_h2_ileri_hukum_ve_onay(tmp_path):
    assert hi.hukum({"tum": {"gun": 50}, "hukum": "ZAYIF"}, False) == "BEKLIYOR"
    assert hi.hukum({"tum": {"gun": 30}, "hukum": "GECTI"}, True) == "VERI_YETERSIZ"
    assert hi.hukum({"tum": {"gun": 50}, "hukum": "GECTI"}, True) == "GECTI"
    p = tmp_path / "o.md"
    p.write_text("**Durum: TASLAK 11.12.2026**")
    assert not hi.onayli(str(p))
    p.write_text("**Durum: ONAYLANDI 12.12.2026**")
    assert hi.onayli(str(p))


def test_h2_ileri_pencere_60_gun():
    bas, son, _ = hi.pencere()
    assert bas == "2026-10-28" and son == "2027-01-21"


def test_pit_evren_ileri_beyani():
    assert pe.evren_sinifi(open("h2_ileri.py", encoding="utf-8").read()) == "ILERI"
    assert pe.evren_sinifi("x = 1\n# EVREN: ILERI degil\n") != "ILERI"


def test_kume_kontrol_dusen_sinyali_yakalar():
    import pytest
    # 18.12 (paket178): git gecmisine dayanir; sig klonda (--depth 1, Actions varsayilani) gecmis yok -> atla
    if subprocess.run(["git", "rev-parse", "--is-shallow-repository"], capture_output=True, text=True).stdout.strip() == "true":
        pytest.skip("sig klon: git gecmisi yok")
    n, h = kb.kume_kontrol("data/arsiv/tv_alerts_2026_10.json", "sinyaller", yururluk="2026-10-01")
    assert any("409f2ed9" in x for x in h)
    n, h = kb.kume_kontrol("data/arsiv/tv_alerts_2026_10.json", "sinyaller")
    assert h == []


def test_h2_onay_talimat_metni_sayilmaz(tmp_path):
    # 14.12 (paket132; dis inceleme): Durum TASLAK iken talimattaki "ONAYLANDI <tarih>" onay sayilmaz
    p = tmp_path / "o.md"
    p.write_text('# x\n\n**Durum: TASLAK 11.12.2026** — Altuğ "ONAYLANDI 11.12.2026" ifadesini ... yapip\n', encoding="utf-8")
    assert not hi.onayli(str(p))
