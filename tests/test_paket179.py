"""paket179 (18.12.2026): robots.txt yeniden deneme, faiz tablosu git gecmisinden kurtarma, kurum notu ozeti,
KAP ikincil Cloudflare tetigi."""
import json
import os
import re
import urllib.error

import kurum_notu_ozet as KN
import tcmb_faiz_tablolari as TF
import tuik_takvim as TT

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class _Yanit:
    def __init__(self, metin):
        self.metin = metin

    def read(self):
        return self.metin.encode()

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def test_robots_ag_hatasinda_yeniden_dener(monkeypatch):
    sayac = {"n": 0}

    def sahte(req, timeout=20):
        sayac["n"] += 1
        if sayac["n"] < 3:
            raise urllib.error.URLError("zaman asimi")
        return _Yanit("User-agent: *\nDisallow: /gizli\n")
    monkeypatch.setattr(TT.urllib.request, "urlopen", sahte)
    monkeypatch.setattr(TT, "ROBOTS_BEKLEME", (0, 0))
    monkeypatch.setattr(TT, "_robots", {})
    assert TT.izinli("https://ornek.test/sayfa") is True
    assert TT.izinli("https://ornek.test/gizli/x") is False
    assert sayac["n"] == 3                                             # iki hata + bir basari; sonra onbellek


def test_robots_uc_denemede_okunamazsa_izin_yok_ve_neden(monkeypatch):
    def sahte(req, timeout=20):
        raise urllib.error.URLError("baglanti koptu")
    monkeypatch.setattr(TT.urllib.request, "urlopen", sahte)
    monkeypatch.setattr(TT, "ROBOTS_BEKLEME", (0, 0))
    monkeypatch.setattr(TT, "_robots", {})
    monkeypatch.setattr(TT, "ROBOTS_HATA", {})
    url = "https://ornek2.test/a"
    assert TT.izinli(url) is False
    assert TF._robots_neden(url).startswith("robots.txt okunamadi: URLError")
    assert "3. deneme" in TT.ROBOTS_HATA["https://ornek2.test"]


def test_faiz_onceki_dosya_hata_ise_gecmisten_kurtarir(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "data").mkdir()
    hata = {"uretim_utc": "2026-12-18T07:39:29+00:00", "sayfalar": {"bir_hafta_repo": {"durum": "HATA", "hata": "robots"}}}
    (tmp_path / "data" / "tcmb_faiz_tablolari.json").write_text(json.dumps(hata), encoding="utf-8")
    monkeypatch.setattr(TF, "izinli", lambda url: False)
    gecmis = {"bir_hafta_repo": {"durum": "OK", "ozet": {"son": {"tarih": "2026-10-23", "borc_verme": 36.0}},
                                 "uretim_utc": "2026-12-18T07:25:07+00:00", "yontem": "html", "commit": "ad2d4c079"},
              "reeskont_avans": {"durum": "OK", "ozet": {"son": {"tarih": "2026-12-17", "reeskont": 36.75, "avans": 37.75}},
                                 "uretim_utc": "2026-12-18T11:53:00+00:00", "yontem": "html", "commit": "abc123456"}}
    monkeypatch.setattr(TF, "gecmisten_son_basarili", lambda: gecmis)
    TF.main()
    d = json.load(open(tmp_path / "data" / "tcmb_faiz_tablolari.json", encoding="utf-8"))
    br = d["sayfalar"]["bir_hafta_repo"]
    assert br["durum"] == "HATA" and br["ozet_kaynagi"] == "son_basarili" and br["son_basarili"]["commit"] == "ad2d4c079"
    assert br["ozet"]["son"]["borc_verme"] == 36.0
    # paket175'te dosyaya yazilmayan ust duzey reeskont ozeti artik dosyada
    assert d["reeskont_avans"]["son"]["reeskont"] == 36.75 and d["reeskont_avans"]["ozet_kaynagi"] == "son_basarili"


def test_gecmisten_son_basarili_git_yoksa_bos(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)                                        # git deposu degil
    assert TF.gecmisten_son_basarili() == {}


ORNEK_NOT = """<html><head>
<meta property="article:published_time" content="2026-12-17T14:05:00+00:00">
<meta name="description" content="The ECB raised rates by 25bp and signalled a hawkish 2027.">
</head><body><nav><p>Menu 25bp yok sayilir</p></nav>
<p>The ECB raised its deposit rate by 25bp to 2.25%, as we expected. Lagarde kept options open.</p>
<p>We now expect one more hike in March. Markets price 40% probability of a cut by year-end.</p>
<p>Nothing numeric here at all, just words about the outlook.</p></body></html>"""


def test_sayfa_alanlari_kisa_ve_rakamli():
    a = KN.sayfa_alanlari(ORNEK_NOT)
    assert a["sayfa_tarihi"].startswith("2026-12-17")
    assert a["kurum_ozeti"].startswith("The ECB raised rates")
    assert a["rakamli_cumleler"][0].startswith("The ECB raised its deposit rate by 25bp")
    assert all(len(c) <= 220 for c in a["rakamli_cumleler"]) and len(a["rakamli_cumleler"]) <= 4
    assert not any("Menu" in c for c in a["rakamli_cumleler"])     # nav icerigi alinmaz


class _Robots:
    def __init__(self, yasak=()):
        self.yasak = yasak

    def izin(self, url):
        return ("YASAK", "robots.txt bu yolu yasakliyor") if any(y in url for y in self.yasak) else ("IZINLI", "izin")


def test_kurum_notu_main_robots_ve_onbellek(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "data").mkdir()
    kayit = [
        {"teyit": "birincil", "kurum": "ING", "tip": "kurum_yayini", "tarih": "2099-12-17", "link": "https://think.test/ecb",
         "baslik": "17 December ECB press conference sends hawkish signals"},
        {"teyit": "birincil", "kurum": "ING", "tip": "kurum_yayini", "tarih": "2099-12-17", "link": "https://think.test/dutch",
         "baslik": "Dutch construction volumes to stagnate"},                     # makro disi: secilmez
        {"teyit": "birincil", "kurum": "ING", "tip": "turkiye_notu", "tarih": "2099-12-16", "link": "https://think.test/gizli/tr",
         "baslik": "Monitoring Turkey"},
        {"teyit": "ikincil", "kurum": "HSBC", "tip": "kurum_yayini", "tarih": "2099-12-17", "link": "https://haber.test/x",
         "baslik": "HSBC Turkey outlook"}]                                        # ikincil: secilmez
    (tmp_path / "data" / "arastirma_akisi.json").write_text(json.dumps({"kayitlar_7gun": kayit}), encoding="utf-8")
    istenen = []

    def getirici(url):
        istenen.append(url)
        return 200, ORNEK_NOT
    monkeypatch.setattr(KN.time, "sleep", lambda s: None)
    monkeypatch.setattr(KN, "GUN", 100000)
    assert KN.main(robots=_Robots(yasak=("/gizli/",)), getirici=getirici) == 0
    assert istenen == ["https://think.test/ecb"]                       # yasakli yola ve makro disi nota istek yok
    d = json.load(open(tmp_path / "data" / "kurum_notlari.json", encoding="utf-8"))
    durum = {n["link"]: n["durum"] for n in d["notlar"]}
    assert durum == {"https://think.test/gizli/tr": "ROBOTS_YASAK", "https://think.test/ecb": "OK"}
    assert d["notlar"][0]["tip"] == "turkiye_notu"                    # Turkiye notu en basta
    md = open(tmp_path / "data" / "kurum_notlari.md", encoding="utf-8").read()
    assert "25bp" in md and "Gözlem amaçlıdır" in md
    istenen.clear()
    KN.main(robots=_Robots(yasak=("/gizli/",)), getirici=getirici)     # ikinci calisma: onbellekten, yeni istek yok
    assert istenen == []


def test_kap_ikincil_cloudflare_tetigi():
    js = open(os.path.join(KOK, "cloudflare", "cloudflare_kopru.js"), encoding="utf-8").read()
    for saat in ("05:42", "09:42", "15:42"):
        assert re.search(r'"' + saat + r'":\s*\["kap_ikincil_tetikle"\]', js)
    assert open(os.path.join(KOK, "cloudflare_kopru_js.txt"), encoding="utf-8").read() == js
    yml = open(os.path.join(KOK, ".github", "workflows", "kap_ikincil.yml"), encoding="utf-8").read()
    assert "types: [kap_ikincil_tetikle]" in yml


def test_is_akislari_yeni_adimlar():
    ar = open(os.path.join(KOK, ".github", "workflows", "arastirma_akisi.yml"), encoding="utf-8").read()
    assert "python kurum_notu_ozet.py" in ar and "data/kurum_notlari.md" in ar
    tc = open(os.path.join(KOK, ".github", "workflows", "tcmb_yayin.yml"), encoding="utf-8").read()
    assert "--deepen=400" in tc
