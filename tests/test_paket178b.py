"""paket178b (18.12.2026): RG metninde satir kirilmasi, atif tarihleri, kurum ve idari gurultu."""
import resmi_gazete as RG

GIB = """18 Aralık 2026 CUMA
Resmî Gazete
Sayı : 33464
TEBLİĞ
Hazine ve Maliye Bakanlığı (Gelir İdaresi
Başkanlığı)’ndan:
GELİR VERGİSİ GENEL TEBLİĞİ (SERİ NO: 309)’NDE
DEĞİŞİKLİK YAPILMASINA DAİR TEBLİĞ
(SERİ NO: 336)
MADDE 1- 3/12/2019 tarihli ve 30967 sayılı Resmî Gazete’de
yayımlanan Gelir Vergisi Genel Tebliği (Seri No: 309)’nin 1 inci maddesine “veya taksi ile yolcu taşımacılığı” ibaresi eklenmiştir.
(2) Bu kapsamda ettikleri gayrisafi hasılatlarının (25/10/1984 tarihli ve 3065 sayılı Katma
Değer Vergisi Kanunu uyarınca hesaplanan katma değer vergisi dâhil tutarın) %10’u bu faaliyetlerine ilişkin vergiye
tabi kazanç olarak kabul edilir.
MADDE 8- Bu Tebliğ yayımı tarihinde yürürlüğe girer.
MADDE 9- Bu Tebliğ hükümlerini Hazine ve Maliye Bakanı yürütür.
"""

KK = """Resmî Gazete
Sayı : 33464
TEBLİĞ
Türkiye Cumhuriyet Merkez Bankasından:
MADDE 1- 31/10/2020 tarihli ve 31290 sayılı Resmî Gazete’de yayımlanan
Tebliğ (Sayı: 2020/16)’in 4 üncü maddesinin (a) bendinde yer alan “otuz bin” ibaresi “kırk bin”, (b) bendinde yer alan
“yüz seksen bin” ibaresi “iki yüz bin” şeklinde değiştirilmiştir.
MADDE 2- Aynı Tebliğe aşağıdaki fıkra eklenmiştir.
“(4) 17/12/2026 tarihli ve
11619 sayılı Kurul Kararı kapsamında yapılandırılan borçlara, Bankaca ilan
edilen ve 1/12/2026 ile 31/12/2026 tarihleri arasında geçerli olan aylık referans faiz oranı uygulanır.”
MADDE 3- Bu Tebliğin; a) 1 inci maddesi 1/1/2027 tarihinde, b) Diğer maddeleri yayımı tarihinde, yürürlüğe girer.
"""


def test_satir_kirilmasi_ve_kurum():
    r = RG.icerik_ayikla(GIB)
    assert r["kurum"] == "Hazine ve Maliye Bakanlığı (Gelir İdaresi Başkanlığı)’ndan"
    assert r["yururluk"] == "MADDE 8- Bu Tebliğ yayımı tarihinde yürürlüğe girer."
    assert len(r["alinti"]) == 1 and "%10’u" in r["alinti"][0] and r["surum"] >= 2
    assert not any(a.startswith("MADDE 1- 3/12/2019") for a in r["alinti"])   # yalniz atif tarihi -> deger degil


def test_yaziyla_tutar_ve_kapanis_tirnagi():
    r = RG.icerik_ayikla(KK)
    assert r["yururluk"].startswith("MADDE 3- Bu Tebliğin; a) 1 inci maddesi 1/1/2027")
    assert any("“kırk bin”" in a for a in r["alinti"])
    assert any("31/12/2026 tarihleri arasında" in a and "MADDE 3" not in a for a in r["alinti"])


def test_idari_yonetmelik_kurumla_isaretlenmez():
    assert not RG.onemli_mi("–– Ticaret Bakanlığı Taşra Teşkilatı Hakkında Yönetmelikte Değişiklik", "Ticaret Bakanlığından")
    assert not RG.onemli_mi("–– Defterdarlıkların Kuruluş ve Görev Yönetmeliği", "Hazine ve Maliye Bakanlığından")
    assert RG.onemli_mi("–– Bazı Tebliğlerde Değişiklik", "Sermaye Piyasası Kurulundan")


def test_bos_ayristirma_teshis_ve_yeniden_okuma(monkeypatch):
    import datetime as dt
    r = RG.icerik_ayikla("tamamen ilgisiz metin parcasi")
    assert r["ornek_bas"].startswith("tamamen")
    monkeypatch.setattr(RG, "izinli", lambda u: True)
    monkeypatch.setattr(RG, "getir", lambda u: (200, u, "text/html", KK.encode()))
    monkeypatch.setattr(RG.time, "sleep", lambda s: None)
    ob = {"https://x/eski.htm": {"gun": "2026-12-18", "durum": 200, "alinti": []}}          # surum 1 -> yeniden okunur
    gun = [{"gun": "2026-12-18", "ogeler": [{"baslik": "a", "link": "https://x/eski.htm", "bolum": None}]}]
    assert RG.icerik_oku(gun, ob, dt.date(2026, 12, 18), dt.datetime(2026, 12, 18, 12)) == 1
    assert ob["https://x/eski.htm"]["surum"] >= 2
