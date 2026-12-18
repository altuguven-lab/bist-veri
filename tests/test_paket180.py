"""paket180 (18.12.2026): kurum notu ozetinde sayfa tarihi (yedek kaynaklar + teshis) ve paylasim yazisi temizligi."""
import json

import kurum_notu_ozet as KN

# 18.12 ilk Actions calismasinda gorulen bicim: tarih meta etikette yok, paylasim yazisi paragrafin basinda
ING_BENZERI = """<html><head><meta name="description" content="A 25bp hike has provided a little support to the yen">
<script type="application/ld+json">{"@type":"Article","headline":"FX Daily","datePublished":"2026-12-18T07:41:00+00:00"}</script>
</head><body><p>Share X LinkedIn E-mail Copy link Share X LinkedIn E-mail Copy link Download The Bank of Japan has just
delivered another hawkish rate hike, lifting the policy rate to 1.50%.</p>
<p><h3>Yen gets some support</h3>Today's 7-2 vote for a 25bp hike from the Bank of Japan has provided a little support.</p>
</body></html>"""


def test_json_ld_tarihi_ve_paylasim_temizligi():
    a = KN.sayfa_alanlari(ING_BENZERI)
    assert a["sayfa_tarihi"] == "2026-12-18" and a["sayfa_tarihi_kaynagi"] == "json-ld"
    assert a["rakamli_cumleler"][0] == "The Bank of Japan has just delivered another hawkish rate hike, lifting the policy rate to 1.50%."
    assert not any("LinkedIn" in c or "Share" in c for c in a["rakamli_cumleler"])
    assert any(c.startswith("Today's 7-2 vote") for c in a["rakamli_cumleler"])   # ara baslik cumleye yapismaz
    assert a["ayristirici_surum"] == KN.AYRISTIRICI_SURUM


def test_satir_ici_vurgu_cumleyi_bolmez():
    a = KN.sayfa_alanlari("<p>The CBT kept the policy rate flat at <strong>36%</strong>, as expected.</p>")
    assert a["rakamli_cumleler"] == ["The CBT kept the policy rate flat at 36%, as expected."]


def test_tarih_yedekleri():
    assert KN.sayfa_tarihi('<span itemprop="datePublished" content="2026-12-16">x</span>') == ("2026-12-16", "itemprop")
    assert KN.sayfa_tarihi('<time datetime="2026-12-10T10:00">10 Dec</time>') == ("2026-12-10", "time")
    assert KN.sayfa_tarihi("<body><nav>1 January 2020</nav><h1>Monitoring Turkey</h1><span>16 December 2026</span></body>") \
        == ("2026-12-16", "sayfa_metni")                              # menu tarihi atlanir
    assert KN.sayfa_tarihi("<body><p>tarih yok</p></body>") == (None, None)


def test_uzun_cumle_kelime_sinirinda_kesilir():
    c = KN._temiz_cumle("The 10yr yield " + "will trade in a range " * 20 + "at 5%.")
    assert len(c) <= 220 and c.endswith("…") and not c[:-1].endswith(" ")


class _Robots:
    def izin(self, url):
        return ("IZINLI", "izin")


def test_eski_surum_tarihsiz_kayit_bir_kez_yeniden_okunur_ve_teshis(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "data" / "arastirma" / "not_ozet").mkdir(parents=True)
    kayit = [{"teyit": "birincil", "kurum": "ING", "tip": "turkiye_notu", "tarih": None,
              "link": "https://think.test/snaps/turkish-central-bank", "baslik": "Quick take Turkey", "ilk_gorulme": "2099-12-14T05:21+00:00"},
             {"teyit": "birincil", "kurum": "ING", "tip": "kurum_yayini", "tarih": "2099-12-18",
              "link": "https://think.test/articles/fx-daily", "baslik": "FX Daily: BoJ hike"}]
    (tmp_path / "data" / "arastirma_akisi.json").write_text(json.dumps({"kayitlar_7gun": kayit}), encoding="utf-8")
    eski = [{"link": k["link"], "durum": "OK", "sayfa_tarihi": None, "rakamli_cumleler": ["Share X LinkedIn E-mail ..."]}
            for k in kayit]                                           # paket179 kayitlari: surum alani yok, tarih yok
    (tmp_path / "data" / "arastirma" / "not_ozet" / "2026-12.jsonl").write_text(
        "\n".join(json.dumps(e) for e in eski) + "\n", encoding="utf-8")
    sayfalar = {kayit[0]["link"]: "<html><body><p>The CBT kept the policy rate flat at 36%, as expected.</p></body></html>",
                kayit[1]["link"]: ING_BENZERI}
    istenen = []

    def getirici(url):
        istenen.append(url)
        return 200, sayfalar[url]
    monkeypatch.setattr(KN.time, "sleep", lambda s: None)
    monkeypatch.setattr(KN, "GUN", 100000)
    KN.main(robots=_Robots(), getirici=getirici)
    assert sorted(istenen) == sorted(sayfalar)                         # iki eski kayit da yeniden okundu
    d = json.load(open(tmp_path / "data" / "kurum_notlari.json", encoding="utf-8"))
    n = {r["link"]: r for r in d["notlar"]}
    assert n[kayit[1]["link"]]["sayfa_tarihi"] == "2026-12-18"
    assert n[kayit[0]["link"]]["sayfa_tarihi"] is None
    teshis = list((tmp_path / "data" / "arastirma" / "not_ozet" / "teshis").glob("*.json"))
    assert len(teshis) == 1 and "turkish-central-bank" in teshis[0].name   # yalniz tarihi bulunamayana teshis
    assert set(json.load(open(teshis[0], encoding="utf-8"))) == {"meta", "json_ld", "time", "tarih_benzeri"}
    istenen.clear()
    KN.main(robots=_Robots(), getirici=getirici)                       # ikinci calisma: yeni surumle okunanlar tekrar istenmez
    assert istenen == []
    md = open(tmp_path / "data" / "kurum_notlari.md", encoding="utf-8").read()
    assert "(json-ld)" in md and "sayfada bulunamadı" in md and "LinkedIn" not in md


def test_brifing_on_kontrol_main_arguman_degiskeni_golgelenmez():
    """18.12: paket178'deki 'for a in alinti' dongusu argparse sonucunu (a) eziyordu; hazirlik .md yazilamiyordu."""
    import ast
    import os
    yol = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "brifing_on_kontrol.py")
    agac = ast.parse(open(yol, encoding="utf-8").read())
    main = next(f for f in agac.body if isinstance(f, ast.FunctionDef) and f.name == "main")
    hedefler = [n.id for d in ast.walk(main) if isinstance(d, ast.For)            # liste ifadeleri kendi kapsaminda
                for n in ast.walk(d.target) if isinstance(n, ast.Name)]
    atamalar = [n.id for d in ast.walk(main) if isinstance(d, ast.Assign) for t in d.targets
                for n in ast.walk(t) if isinstance(n, ast.Name)]
    assert "a" not in hedefler and atamalar.count("a") == 1
