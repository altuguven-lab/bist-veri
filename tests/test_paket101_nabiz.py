"""paket101 (09.12): kopru nabzi - ag yok."""
import datetime as dt
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kopru_nabiz as kn  # noqa: E402

TR = dt.timezone(dt.timedelta(hours=3))


def test_durum_adresi_anahtari_korur():
    u = kn.durum_adresi("https://ornek.workers.dev/?k=ABC")
    assert "k=ABC" in u and "durum=1" in u
    assert kn.durum_adresi("https://ornek.workers.dev").endswith("?durum=1")


def test_erisilemezlik_her_zaman_raporlanir():
    s = kn.degerlendir(None, "URLError", dt.datetime(2026, 12, 12, 3, 0, tzinfo=TR))   # Cumartesi gece
    assert len(s) == 1 and "erisilemiyor" in s[0][0] and "URLError" in s[0][1]


def test_takilan_kuyruk_yalniz_seansta():
    d = {"kuyruk": {"ev": {"bekleyen": 3, "en_eski_dk": 45}, "gv": {"bekleyen": 0, "en_eski_dk": None},
                    "pg": {"bekleyen": 1, "en_eski_dk": 5}}}
    seans = dt.datetime(2026, 12, 10, 11, 23, tzinfo=TR)
    s = kn.degerlendir(d, None, seans)
    assert len(s) == 1 and "canli sinyal" in s[0][0]
    assert kn.degerlendir(d, None, dt.datetime(2026, 12, 10, 20, 0, tzinfo=TR)) == []
    assert kn.degerlendir(d, None, seans, {"2026-12-10"}) == []


def test_url_yoksa_atlar(monkeypatch, capsys):
    monkeypatch.delenv("KOPRU_URL", raising=False)
    assert kn.main() == 0 and "atlandi" in capsys.readouterr().out


def test_hata_metni_adres_icermez(monkeypatch):
    def patla(*a, **k):
        raise ValueError("https://gizli.workers.dev/?k=SIR")
    monkeypatch.setattr(kn.urllib.request, "urlopen", patla)
    d, h = kn.cek("https://gizli.workers.dev/?k=SIR", deneme=1)
    assert d is None and "SIR" not in h and "gizli" not in h
