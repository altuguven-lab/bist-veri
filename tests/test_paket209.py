"""paket209: gosterge tek calismada dusunce gun sonu gecmisi silinmez."""
import json
import sys
import types

sys.modules.setdefault("yfinance", types.ModuleType("yfinance"))
import fetch_endeks as fe  # noqa: E402


def _v(son, gun="2026-12-29", onceki=None, tarih=None, kaynak="gunluk_seri"):
    return {"kod": "XU100.IS", "son": son, "bar_zamani": f"{gun} 12:15:00+03:00", "onceki_kapanis": onceki, "onceki_kapanis_tarihi": tarih,
            "onceki_kapanis_kaynak": kaynak, "seri": [{"t": f"{gun} 12:15:00+03:00", "k": son}], "uyari": None}


def test_dusen_gosterge_gecmisini_korur(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "data").mkdir()
    monkeypatch.setattr(fe, "GOSTERGELER", {"XU100": ("XU100.IS", None), "XU030": ("XU030.IS", None)})
    durum = {"dus": False, "gun": "2026-12-28"}
    monkeypatch.setattr(fe, "cek", lambda ad, k, y: None if ad == "XU100" and durum["dus"] else _v(100, durum["gun"]))

    def oku():
        return json.load(open("data/endeks_intraday.json"))
    fe.main()
    durum.update(dus=True, gun="2026-12-29")
    fe.main()
    fe.main()                                                        # iki calisma ust uste dusse de
    assert "XU100" not in oku()["gostergeler"] and oku()["eksik"] == ["XU100"]
    durum["dus"] = False
    fe.main()
    assert list(oku()["gostergeler"]["XU100"]["gun_sonlari"]) == ["2026-12-28", "2026-12-29"]


def test_gecmis_yoksa_tarihli_onceki_kapanisla_tamamlanir():
    v = fe.gun_sonu_kontrol("XU100", _v(11354.53, onceki=11043.3, tarih="2026-12-28"), {"gun_sonlari": {"2026-12-29": 11330.0}})
    assert v["gun_sonlari"] == {"2026-12-28": 11043.3, "2026-12-29": 11354.53} and v["degisim_guvenilir"]
    v = fe.gun_sonu_kontrol("XU100", _v(1, onceki=2, tarih="2026-12-28", kaynak="yahoo_previous_close"), {})
    assert list(v["gun_sonlari"]) == ["2026-12-29"]
    v = fe.gun_sonu_kontrol("XU100", _v(100, onceki=99, tarih="2026-12-28"), {"gun_sonlari": {"2026-12-28": 99.5}})
    assert v["gun_sonlari"]["2026-12-28"] == 99.5                    # var olan kayit ezilmez
