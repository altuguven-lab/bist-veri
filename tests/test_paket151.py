import yaml

import kesif_fon_evreni as k

SAYFA = '''<a href="https://spk.gov.tr/x">SPK</a><a href="https://www.ornekportfoy.com.tr/tr">Ornek Portfoy Yonetimi A.S.</a>
<a href="https://www.ornekportfoy.com.tr/en">tekrar</a><a href="https://twitter.com/spk">tw</a><a href="https://www.kap.org.tr/">kap</a>
<a href="http://ikinci.com/">Ikinci Portfoy</a>'''


def test_pys_siteleri_dis_ve_tekil():
    s = k.pys_siteleri(SAYFA)
    assert [x["site"] for x in s] == ["https://www.ornekportfoy.com.tr/", "http://ikinci.com/"]


def test_site_erisim_robots_yoksa_istek_yok():
    cagri = []
    r = k.site_erisim("https://a.com/", okuyucu=lambda u: (_ for _ in ()).throw(ConnectionResetError("reset")),
                      istek=lambda *a, **kw: cagri.append(a))
    assert r["robots"] == "OKUNAMADI" and r["ana_sayfa"] == "ISTENMEDI" and not cagri


def test_site_erisim_acik():
    r = k.site_erisim("https://a.com/", okuyucu=lambda u: ("User-agent: *\nAllow: /", 200),
                      istek=lambda *a, **kw: ("HTTP 200", b"<html>", "text/html"))
    assert r["erisim"] == "ACIK"


def test_config_evren_kurali_ve_roller():
    c = yaml.safe_load(open("config/fon_izleme.yml", encoding="utf-8"))
    assert c["evren_kurali"]["sirket_basina"] == 1 and c["otomatik_indirme"] is False
    roller = {f["kod"]: f["rol"] for f in c["fonlar"]}
    assert roller == {"AFT": "kisisel_izleme", "ICZ": "evren_adayi"}
