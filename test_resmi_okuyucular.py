"""
03.12.2026 (paket66) testleri: TUIK bulten listesi/degerleri, TCMB faiz tablosu ayristiricisi, KAP PDF ozet tur
duzeltmesi ve Cloudflare ZAMANLI tablosunun is akislariyla tutarliligi. Ag erisimi gerektirmez.

Not: TUIK ana sayfa ornegi depodaki gercek kayittir (data/tuik_ham/https_www_tuik_gov_tr.html, 03.12 Actions okumasi).
TUFE cumlesi ve TCMB tablo HTML'i SENTETIK orneklerdir (TUIK/TCMB bicimine gore yazildi; degerler gercek degildir).
"""
import glob
import os
import re
import unittest

import kap_pdf_ozet as kap
import tcmb_faiz_tablolari as tf
import tuik_bulten as tb

KOK = os.path.dirname(os.path.abspath(__file__))


class TuikBulten(unittest.TestCase):
    def test_karusel_gercek_ana_sayfa(self):
        yol = os.path.join(KOK, "data/tuik_ham/https_www_tuik_gov_tr.html")
        if not os.path.exists(yol):
            self.skipTest("ana sayfa kaydi yok")
        L = tb.karusel_ayikla(open(yol, encoding="utf-8").read())
        self.assertGreaterEqual(len(L), 3)
        for b in L:
            self.assertRegex(b["url"], r"^https://veriportali\.tuik\.gov\.tr/[a-z]{2}/press/\d+$")
            self.assertTrue(b["baslik"])
        self.assertEqual(len({b["press_no"] for b in L}), len(L))     # tekil

    def test_karusel_sentetik(self):
        h = ("<a onclick=\"SliderUrl('https://veriportali.tuik.gov.tr/tr/press/123', event)\"><div class=\"col-8\">"
             "<div class=\"d-block hbranabaslik text-tuik-blue\">T&#xFC;ketici Fiyat Endeksi</div>"
             "<div class=\"d-block hbraltbaslik text-tuik-red\">Kas&#x131;m 2026</div></div></a>")
        self.assertEqual(tb.karusel_ayikla(h), [{"press_no": 123, "url": "https://veriportali.tuik.gov.tr/tr/press/123",
                                                 "baslik": "Tüketici Fiyat Endeksi", "donem": "Kasım 2026"}])

    def test_tufe_cumlesi(self):
        t = ("Tüketici Fiyat Endeksi, Kasım 2026 Sayı: 12345 3 Aralık 2026, saat 10:00 "
             "TÜFE'de (2003=100) 2026 yılı Kasım ayında bir önceki aya göre %1,23, bir önceki yılın Aralık ayına göre "
             "%25,40, bir önceki yılın aynı ayına göre %29,99 ve on iki aylık ortalamalara göre %31,05 artış gerçekleşti.")
        d = tb.degerleri_ayikla(t)
        self.assertEqual((d["aylik_yuzde"], d["yil_basina_gore_yuzde"], d["yillik_yuzde"], d["oniki_ay_ort_yuzde"]),
                         (1.23, 25.4, 29.99, 31.05))
        self.assertEqual(d["bulten_sayi"], "12345")
        self.assertEqual((d["bulten_tarihi"], d["bulten_saati"]), ("3 Aralık 2026", "10:00"))

    def test_bos_metin(self):
        self.assertEqual(tb.degerleri_ayikla("JavaScript Gerekli"), {})


class TcmbFaiz(unittest.TestCase):
    HTML = """<table><tr><th>Tarih</th><th>Borç Alma</th><th>Borç Verme</th></tr>
              <tr><td>11.09.26</td><td>35,50</td><td>40,00</td></tr>
              <tr><td>23.10.26</td><td>34,50</td><td>39,00</td></tr></table>
              <table><tr><td>Not</td></tr></table>"""

    def test_tablo(self):
        o = tf.ozet(tf.tablolari_ayikla(self.HTML))
        self.assertEqual(o["satir_sayisi"], 2)
        self.assertEqual(o["son"]["tarih"], "2026-10-23")
        self.assertEqual((o["son"]["borc_alma"], o["son"]["borc_verme"]), (34.5, 39.0))

    def test_tire_ve_dort_haneli_yil(self):
        o = tf.ozet(tf.tablolari_ayikla("<table><tr><th>Tarih</th><th>Borç Alma</th><th>Borç Verme</th></tr>"
                                        "<tr><td>23.10.2026</td><td>-</td><td>36,00</td></tr></table>"))
        self.assertIsNone(o["son"]["borc_alma"])
        self.assertEqual(o["son"]["borc_verme"], 36.0)

    def test_tablosuz(self):
        self.assertIsNone(tf.ozet(tf.tablolari_ayikla("<p>yok</p>")))

    def test_ppk_karsilastirma(self):
        ppk = {"son_karar": {"tarih": "2026-10-22", "duyuru_no": "2026-45", "politika_faizi": 36.0,
                             "gecelik_borc_verme": 39.0, "gecelik_borc_alma": 34.5}}
        s = lambda a, v: {"ozet": {"son": {"tarih": "2026-10-23", "borc_alma": a, "borc_verme": v, "degerler": {}}}}
        self.assertEqual(tf.ppk_karsilastir({"bir_hafta_repo": s(None, 36.0), "gecelik": s(34.5, 39.0)}, ppk)["durum"], "UYUMLU")
        self.assertEqual(tf.ppk_karsilastir({"bir_hafta_repo": s(None, 37.0), "gecelik": s(34.5, 39.0)}, ppk)["durum"], "FARK_VAR")
        self.assertEqual(tf.ppk_karsilastir({}, ppk)["durum"], "TABLO_YOK")
        # kararlar sozluk bicimi (data/tcmb_ppk.json) ve son_karar yok
        self.assertEqual(tf.ppk_karsilastir({"bir_hafta_repo": s(None, 36.0)},
                                            {"kararlar": {"2026-10-22": ppk["son_karar"]}})["durum"], "UYUMLU")


class KapTur(unittest.TestCase):
    def test_oyakc_nakit_kar_payi(self):
        yazi = ("hisse başına 0,50 TL brüt olmak üzere, geçmiş yıl karlarından toplam 2.430.827.892 TL brüt kar payının "
                "tek seferde dağıtılmasına karar verilmiştir. Kâr Payı Dağıtım Tablosu ... Bedelsiz Hisse ... 0")
        a = kap.alanlar(yazi, "Kar Payı Dağıtım İşlemlerine İlişkin Bildirim")
        self.assertEqual(a["tur"], "kar_payi")
        self.assertEqual(a["brut_kar_payi_tl"], "0,50")

    def test_bolunmemis_yol_birlesme_degil(self):
        self.assertEqual(kap.tur_belirle("İhale Süreci / Sonucu", "Orta Refüjü Fiziki Ayırıcıyla Bölünmemiş yollar"), "ihale")
        self.assertIsNone(kap.tur_belirle("Özel Durum Açıklaması (Genel)", "Bölünmemiş yollardaki otokorkuluk"))

    def test_odeme_tarihi(self):
        self.assertEqual(kap.alanlar("Ödeme Tarihi: 15.12.2026", "Kar Payı")["odeme_tarihi"], "15.12.2026")
        self.assertEqual(kap.alanlar("kar payının 10 Aralık 2026 tarihinde ödenmesine", "Kar Payı")["odeme_tarihi"],
                         "10 Aralık 2026")

    def test_tutarlar(self):
        t = kap.metindeki_tutarlar("İhale bedeli 228.000.000,00 TL olup hisse başına 0,50 TL")
        self.assertEqual([x["tutar"] for x in t], ["228.000.000,00"])


class CloudflareZamanli(unittest.TestCase):
    """ZAMANLI tablolarinda yinelenen anahtar (JS'te sessizce ustune yazar) ve karsiligi olmayan olay turu olmamali."""

    def _bloklar(self):
        js = open(os.path.join(KOK, "cloudflare/cloudflare_kopru.js"), encoding="utf-8").read()
        return {ad: govde for ad, govde in re.findall(r"export const (ZAMANLI\w*) = \{(.*?)\n\};", js, re.S)}

    def test_yinelenen_anahtar_yok(self):
        for ad, govde in self._bloklar().items():
            anahtarlar = re.findall(r'^\s*"(\d{2}:\d{2})"\s*:', govde, re.M)
            self.assertEqual(len(anahtarlar), len(set(anahtarlar)), f"{ad} icinde yinelenen anahtar")

    def test_aciga_satis_aksam_slotu(self):
        self.assertRegex(self._bloklar()["ZAMANLI"], r'"16:42":\s*\["aciga_satis_tetikle"\]')

    def test_her_olayin_is_akisi_var(self):
        turler = set()
        for y in glob.glob(os.path.join(KOK, ".github/workflows/*.yml")):
            m = re.search(r"repository_dispatch:\s*\n\s*types:\s*\[([^\]]*)\]", open(y, encoding="utf-8").read())
            if m:
                turler |= {x.strip().strip("'\"") for x in m.group(1).split(",")}
        olaylar = set()
        for govde in self._bloklar().values():
            for liste in re.findall(r":\s*\[([^\]]*)\]", govde):
                olaylar |= {x.strip().strip("'\"") for x in liste.split(",") if x.strip()}
        self.assertEqual(sorted(olaylar - turler), [], "is akisi olmayan olay turu")


if __name__ == "__main__":
    unittest.main()
