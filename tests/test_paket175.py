"""paket175 (18.12.2026): TUIK yillik veri takvimi JSON'u, kurum eslestirme (Oyak != Ak), TCMB reeskont tablosu, Resmi Gazete fihristi."""
import datetime as dt

import arastirma_akisi as AA
import resmi_gazete as RG
import tcmb_faiz_tablolari as TF
import tuik_takvim as TT

CFG = {"yerli": [{"ad": "Ak Yatırım", "desen": "Ak Yatırım|Ak Yatirim", "kademe": "A"},
                 {"ad": "OYAK Yatırım", "desen": "OYAK Yatırım|Oyak Yatırım|Oyak Yatirim", "kademe": "A-"},
                 {"ad": "Gedik Yatırım", "desen": "Gedik", "kademe": "B"}],
       "yabanci": [{"ad": "Morgan Stanley", "desen": "Morgan Stanley"}]}


def test_yillik_liste_olaylari():
    veri = {"yayindaOlanlarList": [{"adi": "Tüketici Fiyat Endeksi", "donemi": "Kasım 2026", "gTarih": "2026-12-03T10:00:00",
                                    "sorumluKisaAd": "TÜİK", "link": "x"}],
            "yayinlanacaklarList": [{"adi": "Dış Ticaret İstatistikleri", "donemi": "Kasım 2026", "gTarih": "2026-12-28T00:00:00",
                                     "sorumluKisaAd": "TÜİK"}], "sayi": 3}
    o = TT.yillik_liste_olaylari(veri, "u")
    assert len(o) == 2 and o[0]["saat"] == "10:00" and o[0]["kurum"] == "TÜİK" and "(Kasım 2026)" in o[0]["ad"]
    assert o[1]["saat"] is None and o[1]["liste"] == "yayinlanacaklarList"


def test_kurum_kelime_basi_ve_ilk_gecen():
    assert AA.kurum_bul("Oyak Yatırım, MAVI - Mavi Giyim için hedef fiyatını 60 TL'den 51 TL'ye düşürdü", CFG)[0] == "OYAK Yatırım"
    assert AA.kurum_bul("Ak Yatırım, MAVI - Mavi Giyim için hedef fiyatını 68 TL'den 63 TL'ye düşürdü", CFG)[0] == "Ak Yatırım"
    assert AA.kurum_bul("Gedik Yatırım, Morgan Stanley'nin notuna atıfla ...", CFG)[0] == "Gedik Yatırım"


def test_kurum_duzelt_arsiv():
    g = {"kaynak": "hedeffiyat.com.tr", "kurum": "Ak Yatırım", "baslik": "Oyak Yatırım, MAVI - hedef 51 TL"}
    d = AA.kurum_duzelt(g, CFG)
    assert d["kurum"] == "OYAK Yatırım" and d["kurum_ilk"] == "Ak Yatırım" and d["kurum_duzeltildi"]
    assert AA.kurum_duzelt({"kaynak": "isyatirim", "kurum": "x", "baslik": "Oyak Yatırım"}, CFG)["kurum"] == "x"


def test_reeskont_tablosu():
    ham = ("<table><tr><th>Yürürlük Tarihi</th><th>Reeskont İşlemlerinde Uygulanan İskonto Oranı (%) (*)</th>"
           "<th>Avans İşlemlerinde Uygulanan Faiz Oranı (%)</th></tr>"
           "<tr><td>20.12.2025</td><td>38,75</td><td>39,75</td></tr><tr><td>17.12.2026</td><td>36,75</td><td>37,75</td></tr></table>")
    oz = TF.ozet(TF.tablolari_ayikla(ham))
    assert oz["son"]["tarih"] == "2026-12-17" and oz["son"]["reeskont"] == 36.75 and oz["son"]["avans"] == 37.75
    assert "reeskont_avans" in TF.EK_SAYFALAR and "reeskont_avans" not in TF.SAYFALAR


def test_resmi_gazete_fihrist():
    ham = ("<html><div>17 Aralık 2026 PERŞEMBE Sayı : 33463</div><div>YÜRÜTME VE İDARE BÖLÜMÜ</div>"
           "<div class='fihrist-item'><a href='20261217-4.pdf'>Reeskont ve Avans İşlemlerinde Uygulanacak Faiz Oranlarının Tespitine "
           "İlişkin Tebliğ</a></div><div><a href='20261217-5.htm'>Karayolları Trafik Yönetmeliğinde Değişiklik</a></div></html>")
    sayi, o = RG.fihrist_ayikla(ham, "https://www.resmigazete.gov.tr/eskiler/2026/12/20261217.htm")
    assert sayi == "33463" and len(o) == 2
    assert o[0]["onemli"] and not o[1]["onemli"]
    assert o[0]["link"] == "https://www.resmigazete.gov.tr/eskiler/2026/12/20261217-4.pdf"
