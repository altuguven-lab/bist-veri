"""paket185 (21.12.2026): robots.txt kurali RFC 9309'a esitlendi (4xx -> izinli, 5xx/ag hatasi -> istek yok),
borsaistanbul.com okuyucularina robots kapisi, sayfa 401/403 tekrar denenmez. Gozlem amaclidir, tavsiye degildir."""
import re
import urllib.error

import pytest

import robots_onbellek as R


def test_rfc9309_durumlari():
    for kod, beklenen in ((401, "IZINLI"), (403, "IZINLI"), (404, "IZINLI"), (410, "IZINLI"),
                          (500, "OKUNAMADI"), (503, "OKUNAMADI")):
        r = R.RobotsOnbellek("x bist-veri", okuyucu=lambda u, k=kod: ("", k))
        assert r.izin("https://www.borsaistanbul.com/duyuru/15665/a")[0] == beklenen, kod

    def ag(u):
        raise TimeoutError("zaman asimi")
    assert R.RobotsOnbellek("x", okuyucu=ag).izin("https://a.org/b")[0] == "OKUNAMADI"
    kural = R.RobotsOnbellek("x", okuyucu=lambda u: ("User-agent: *\nDisallow: /viopdata/\n", 200))
    assert kural.izin("https://a.org/viopdata/viop_20261218.csv")[0] == "YASAK"


def test_kontrol_izin_yoksa_hata(monkeypatch):
    monkeypatch.setattr(R, "_ORTAK", {"ua": R.RobotsOnbellek("ua", okuyucu=lambda u: ("", 503))})
    with pytest.raises(PermissionError, match="ROBOTS_OKUNAMADI"):
        R.kontrol("https://www.borsaistanbul.com/", "ua")
    monkeypatch.setattr(R, "_ORTAK", {"ua": R.RobotsOnbellek("ua", okuyucu=lambda u: ("", 403))})
    assert "RFC 9309" in R.kontrol("https://www.borsaistanbul.com/", "ua")


def test_gorus_akisi_ayni_kural():
    import gorus_akisi as g
    for kod, beklenen in ((403, "IZINLI"), (401, "IZINLI"), (503, "OKUNAMADI")):
        assert g.robots_izin("https://x.org/a", lambda u, k=kod: ("", k))[0] == beklenen


def test_okunamazsa_kisit_yok_kalmadi():
    """Eski 'robots okunamazsa kisit yok' kalibi (except: rp.parse([])) hicbir okuyucuda kalmamali."""
    import glob
    for f in glob.glob("*.py"):
        t = open(f, encoding="utf-8").read()
        assert not re.search(r"except Exception:[^\n]*\n\s+(_?rp|_rp)\.parse\(\[\]\)", t), f


@pytest.mark.parametrize("dosya", ["endeks_uyelik_arsiv.py", "viop_hisse_topla.py", "kesif_viop_tur4.py", "fetch_viop.py",
                                   "viop_genis.py", "bist_resmi.py", "kesif_viop_gecmis.py", "kurum_taramasi.py",
                                   "kaynak_kesif2.py", "kesif_cds.py", "veri_kaynak_kesif.py", "isyatirim_erisim_kesif.py"])
def test_okuyucularda_ortak_robots_kapisi(dosya):
    t = open(dosya, encoding="utf-8").read()
    assert "robots_onbellek" in t


def test_fetch_viop_robots_yoksa_istek_atmaz(monkeypatch):
    import fetch_viop as F
    istek = []
    monkeypatch.setattr(R, "_ORTAK", {"Mozilla/5.0 (bist-veri fetch_viop)":
                                      R.RobotsOnbellek("u", okuyucu=lambda u: ("User-agent: *\nDisallow: /\n", 200))})
    monkeypatch.setattr(F.urllib.request, "urlopen", lambda *a, **k: istek.append(a))
    with pytest.raises(PermissionError):
        F.indir("https://www.borsaistanbul.com/viopdata/viop_20261218.csv")
    assert istek == []


def test_sayfa_403_tekrar_denenmez(monkeypatch):
    import veri_arsivi as V
    say = []

    def red(*a, **k):
        say.append(1)
        raise urllib.error.HTTPError("https://x", 403, "Forbidden", {}, None)
    monkeypatch.setattr(V.urllib.request, "urlopen", red)
    monkeypatch.setattr(V.time, "sleep", lambda s: None)
    with pytest.raises(urllib.error.HTTPError):
        V.getir("https://www.borsaistanbul.com/x", V.TARAYICI)
    assert len(say) == 1


def test_bist_resmi_durust_kimlik():
    import ast
    t = open("bist_resmi.py", encoding="utf-8").read()
    ua = re.search(r'BOT_UA = "([^"]+)"', t).group(1)
    assert "bist-veri" in ua and "Chrome/" not in ua and "robots_onbellek.kontrol(URL, BOT_UA)" in t
    ast.parse(t)
