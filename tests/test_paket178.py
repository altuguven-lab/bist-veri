"""paket178 (18.12.2026): Resmi Gazete icerik okuma, genis filtre, sayi."""
import resmi_gazete as RG

UCRET = """18 Aralık 2026 CUMA
Resmî Gazete
Sayı : 33464
TEBLİĞ
Türkiye Cumhuriyet Merkez Bankasından:
FİNANSAL TÜKETİCİLERDEN ALINACAK ÜCRETLERE İLİŞKİN USUL VE ESASLAR HAKKINDA TEBLİĞDE DEĞİŞİKLİK YAPILMASINA DAİR TEBLİĞ (SAYI: 2026/15)
MADDE 1- Parasal sınırlar ve azami ücretler her yıl aralık ayında, Bankanın bir sonraki yıla ilişkin enflasyon hedefleri de dikkate alınarak belirlenir ve 1 Ocak 2027 tarihinden itibaren uygulanır.
MADDE 2- Bu Tebliğ yayımı tarihinde yürürlüğe girer.
MADDE 3- Bu Tebliğ hükümlerini Türkiye Cumhuriyet Merkez Bankası Başkanı yürütür.
"""

TMSF = """Resmî Gazete
Sayı : 33464
KURUL KARARI
Tasarruf Mevduatı Sigorta Fonundan:
Sigortaya tabi mevduat ve katılım fonu tutarı 2027 takvim yılı başından itibaren geçerli olmak üzere 1.600.000 TL olarak belirlenmiştir.
"""


def test_icerik_ayikla_kurum_sayi_alinti():
    k = RG.icerik_ayikla(UCRET)
    assert k["kurum"] == "Türkiye Cumhuriyet Merkez Bankasından" and k["sayi"] == "33464"
    assert "yayımı tarihinde yürürlüğe girer" in k["yururluk"]
    assert any("1 Ocak 2027" in a for a in k["alinti"])
    t = RG.icerik_ayikla(TMSF)
    assert t["kurum"].startswith("Tasarruf Mevduatı Sigorta") and any("1.600.000 TL" in a for a in t["alinti"])


def test_filtre_ucret_tebligi_ve_kurum():
    b1 = "–– Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usul ve Esaslar Hakkında Tebliğde Değişiklik Yapılmasına Dair Tebliğ (Sayı: 2026/15)"
    b2 = "–– Bankalarca Ticari Müşterilerden Alınabilecek Ücretlere İlişkin Usul ve Esaslar Hakkında Tebliğde Değişiklik (Sayı: 2026/16)"
    assert RG.onemli_mi(b1) and RG.onemli_mi(b2)
    nötr = "–– Defterdarlıkların Kuruluş ve Görev Yönetmeliği"
    assert not RG.onemli_mi(nötr)
    assert not RG.onemli_mi(nötr, "Hazine ve Maliye Bakanlığından")       # 178b: idari yonetmelik kurumla isaretlenmez
    assert RG.onemli_mi("–– Bazı Tebliğlerde Değişiklik", "Hazine ve Maliye Bakanlığından")   # kurum eslesmesi
    assert not RG.onemli_mi("–– Döviz Kurları ve Devlet İç Borçlanma Senetlerinin Günlük Değerleri")


def test_sayi_hesapla_capa():
    assert RG.sayi_hesapla("2026-12-18") == "33464"
    assert RG.sayi_hesapla("2026-12-17") == "33463"
    assert RG.sayi_hesapla("2026-11-24") == "33440" and RG.sayi_hesapla("2026-11-18") == "33434"


def test_icerik_oku_onbellek_ve_ilan_atlanir(monkeypatch):
    import datetime as dt
    cagri = []
    monkeypatch.setattr(RG, "izinli", lambda u: True)
    monkeypatch.setattr(RG, "getir", lambda u: (cagri.append(u), (200, u, "text/html", UCRET.encode()))[1])
    monkeypatch.setattr(RG.time, "sleep", lambda s: None)
    gun = [{"gun": "2026-12-18", "ogeler": [
        {"baslik": "a", "link": "https://x/1.htm", "bolum": "YÜRÜTME VE İDARE BÖLÜMÜ"},
        {"baslik": "b", "link": "https://x/2.pdf", "bolum": "İLAN BÖLÜMÜ"},
        {"baslik": "c", "link": "https://x/eski.htm", "bolum": None}]}]
    ob = {"https://x/eski.htm": {"gun": "2026-12-18", "durum": 200, "surum": 2}, "https://x/cok_eski.htm": {"gun": "2026-10-01"}}
    n = RG.icerik_oku(gun, ob, dt.date(2026, 12, 18), dt.datetime(2026, 12, 18, 12, 0))
    assert n == 1 and cagri == ["https://x/1.htm"] and ob["https://x/1.htm"]["sayi"] == "33464"
    assert "https://x/cok_eski.htm" not in ob                            # 30 gunden eski silinir


def test_is_akisi_pypdf_ve_onbellek():
    t = open(".github/workflows/tcmb_yayin.yml", encoding="utf-8").read()
    assert "pypdf" in t and "data/resmi_gazete_icerik.json" in t


def test_gecici_hata_onbellege_yazilmaz(monkeypatch):
    import datetime as dt
    monkeypatch.setattr(RG, "izinli", lambda u: "yasak" not in u)
    def patla(u):
        raise TimeoutError("zaman asimi")
    monkeypatch.setattr(RG, "getir", patla)
    monkeypatch.setattr(RG.time, "sleep", lambda s: None)
    gun = [{"gun": "2026-12-18", "ogeler": [{"baslik": "a", "link": "https://x/1.htm", "bolum": None},
                                           {"baslik": "b", "link": "https://yasak/2.htm", "bolum": None}]}]
    ob = {}
    RG.icerik_oku(gun, ob, dt.date(2026, 12, 18), dt.datetime(2026, 12, 18, 12, 0))
    assert ob == {} and gun[0]["ogeler"][0]["_gecici"]["durum"] == "HATA"
