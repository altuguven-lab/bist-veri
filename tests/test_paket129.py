import gzip, json, os, sys, types, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# CI test ortaminda feedparser kurulu degil; arastirma_akisi yalniz modul basinda import ediyor, test edilen islevler kullanmiyor
sys.modules.setdefault("feedparser", types.ModuleType("feedparser"))
import pandas as pd
import hak_kullanimi as hk
import h6_golge as h6
import arastirma_akisi as aa
import brifing_on_kontrol as bok
import alarm_karne as ak


def _kap(tmp, gun, bildirimler):
    y = tmp / "2026" / gun[5:7]
    y.mkdir(parents=True, exist_ok=True)
    with gzip.open(y / f"{gun[8:10]}.json.gz", "wt") as f:
        json.dump({"tarih": gun, "bildirimler": bildirimler}, f)


def test_hak_kullanim_gunleri(tmp_path, monkeypatch):
    monkeypatch.setattr(hk, "YAHOO", str(tmp_path / "yok.json"))   # paket201: canli veri dosyasi testi etkilemesin
    _kap(tmp_path, "2026-12-09", [
        {"publishDate": "09.12.2026 09:05:59", "kapTitle": "BORSA İSTANBUL A.Ş.", "relatedStocks": "TCELL", "summary": "Hak Kullanımı"},
        {"publishDate": "09.12.2026 10:00:00", "kapTitle": "TURKCELL", "relatedStocks": "TCELL", "summary": "Hak Kullanımı"},
        {"publishDate": "09.12.2026 11:00:00", "kapTitle": "BORSA İSTANBUL A.Ş.", "relatedStocks": "AKBNK, GARAN", "summary": "Volatilite Bazlı Tedbir"}])
    g = hk.hak_kullanim_gunleri(str(tmp_path))
    assert g == {"TCELL": ["2026-12-09"]}


def test_karne_hk_bayragi():
    gun = pd.bdate_range("2026-12-01", "2026-12-31")
    xu = pd.DataFrame({"Close": 100.0}, index=gun)
    df = pd.DataFrame({"Close": 50.0, "HamClose": 50.0, "HamHigh": 51.0, "HamLow": 49.0}, index=gun)
    al = [{"sinyal": "P3_SKOR_AL", "sembol": "TCELL", "_gun": dt.date(2026, 12, 8), "_t_utc": pd.Timestamp("2026-12-08T08:00Z"),
           "zaman_utc": "2026-12-08T08:00:00Z", "fiyat": 50.0}]
    o, _ = ak.olaylari_kur(al, {"TCELL": df}, xu, {"TCELL": ["2026-12-09"]})
    assert o[0]["hk_tarih"] == "2026-12-09" and o[0]["hk_ofset"] == 1
    o, _ = ak.olaylari_kur(al, {"TCELL": df}, xu, {"TCELL": ["2027-02-01"]})
    assert "hk_tarih" not in o[0]


def test_h6_degisiklik2_onay(tmp_path):
    p = tmp_path / "o.md"
    p.write_text("## Değişiklik 2 — TASLAK 14.12.2026 (kurul)\n", encoding="utf-8")
    assert not h6.degisiklik2_onayli(str(p))
    p.write_text("## Değişiklik 2 — ONAYLANDI 15.12.2026 (kurul)\n", encoding="utf-8")
    assert h6.degisiklik2_onayli(str(p))
    assert h6.EKIM_KESIN["G1"]["net_ew"] == 0.191 and h6.EKIM_KESIN["kesin"]


def test_h6_arsiv_kontrol_ekim():
    if not os.path.exists("data/arsiv/gunluk/2026/11/30.json.gz"):
        return
    k = json.load(open("data/h6/golge.json", encoding="utf-8"))["aylar"]["2026-10"]
    assert h6.arsiv_getiri(k["G1"], "2026-10-30", "2026-11-30")["ort"] == 1.183


def test_yayin_tarihi():
    b = dt.date(2026, 12, 14)
    assert aa.yayin_tarihi("Quick take Turkey 10 December 2026, 12:15 CBRT holds", b) == \
        aa.yayin_tarihi("Quick take Turkey 10 December CBRT holds", b) == ("2026-12-10", "Quick take Turkey 10 December CBRT holds")
    assert aa.yayin_tarihi("Turkey 31 December x", b)[0] == "2025-12-31"
    assert aa.yayin_tarihi("no date here", b) == (None, "no date here")


def test_etkin_revizyon_supheli():
    r = aa.etkin_revizyon({"hedef_tl": 100, "kurumun_belirttigi_onceki_hedef": 226.8, "revizyon": {"yon": "YENI_KAYIT"}})
    assert r["yon"] == "ASAGI" and r["supheli"]
    r = aa.etkin_revizyon({"hedef_tl": 110, "kurumun_belirttigi_onceki_hedef": 100})
    assert r["yon"] == "YUKARI" and "supheli" not in r


def test_xu100_haftalik():
    g = {d: {"XU100": {"son": v}} for d, v in [("2026-12-04", 100.0), ("2026-12-07", 98.0), ("2026-12-11", 99.0)]}
    x = bok.xu100_haftalik(g)
    assert x["taban_gun"] == "2026-12-04" and x["degisim_yuzde"] == -1.0
    assert bok.xu100_haftalik({"2026-12-07": {"XU100": {"son": 1}}}) is None
