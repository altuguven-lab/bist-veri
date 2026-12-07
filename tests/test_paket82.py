"""paket82 (07.12.2026): SPK kod baglami (gerekce/sure) ve suzgecin agir/uyari ayrimi (sentetik metin)."""
import datetime as dt
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import kurum_taramasi as kt  # noqa: E402
import spk_arsiv as sa  # noqa: E402
import spk_suzgec as sz  # noqa: E402

KOD_RE = r"\(([A-ZÇĞİÖŞÜ]{4,6})\)|\b([A-Z]{4,5})\.E\b"


def test_kod_baglam_islem_bazli_ve_sure():
    metin = ("3. Diğer Yaptırım, Tedbir ve İşlem Yasakları\n"
             "a) Örnek İletişim A.Ş. (AAAA) pay piyasasında belirli tarihte gerçekleşen işlemlerde\n"
             "SPKn'nun 107/1 maddesinde sayılan fiile ilişkin makul şüphe bulunması nedeniyle yapay piyasa\n"
             "oluşturmaya yönelik işlemlerin engellenmesi amacıyla 3 ay süre ile tedbir uygulanmasına karar verilmiştir.\n")
    b = kt.kod_baglam(metin, KOD_RE, {"AAAA"})
    assert b["AAAA"]["gerekce"] == ["islem_bazli_manipulasyon"] and b["AAAA"]["sure_ay"] == 3


def test_kod_baglam_bilgi_bazli_ve_yil():
    metin = ("Örnek Holding A.Ş. (BBBB) payında olağan dışı hareketler; sosyal medya hesabı üzerinden\n"
             "SPKn 107/2 kapsamında yanıltıcı bilgi yayıldığı şüphesiyle 2 (iki) yıl süre ile işlem yasağı getirilmiştir.\n")
    b = kt.kod_baglam(metin, KOD_RE, {"BBBB"})
    assert "bilgi_bazli_manipulasyon" in b["BBBB"]["gerekce"] and b["BBBB"]["sure_ay"] == 24


def test_kod_baglam_gerekcesiz_diger():
    b = kt.kod_baglam("Örnek A.Ş. (CCCC) hakkında idari işlem yapılmıştır.\n", KOD_RE, {"CCCC"})
    assert b["CCCC"] == {"gerekce": ["diger"], "sure_ay": None}


def test_suzgec_agir_ve_uyari_ayrimi_ve_sure_penceresi():
    bugun = dt.date(2026, 12, 7)
    K = [{"bulten_no": "2026/80", "tarih": "2026-11-01", "karar_kodlari": {"islem_yasagi+tedbir": ["AGIR", "HAFIF"]},
          "kod_gerekce": {"AGIR": {"gerekce": ["islem_bazli_manipulasyon"], "sure_ay": 3}, "HAFIF": {"gerekce": ["diger"], "sure_ay": None}}},
         {"bulten_no": "2026/20", "tarih": "2026-03-01", "karar_kodlari": {"islem_yasagi": ["UZUN"]},
          "kod_gerekce": {"UZUN": {"gerekce": ["bilgi_bazli_manipulasyon"], "sure_ay": 24}}},
         {"bulten_no": "2026/21", "tarih": "2026-03-01", "karar_kodlari": {"islem_yasagi": ["KISA"]},
          "kod_gerekce": {"KISA": {"gerekce": ["islem_bazli_manipulasyon"], "sure_ay": 3}}}]
    yap, _ = sz.suz(K, bugun)
    assert set(yap) == {"AGIR", "HAFIF", "UZUN"}                    # KISA: 3 ay doldu; UZUN: 24 ay suruyor
    agir = {k for k, v in yap.items() if any(set(x["gerekce"]) & sz.AGIR or "suc_duyurusu" in x["tur"] for x in v)}
    assert agir == {"AGIR", "UZUN"}


def test_yaptirim_tablosu_gerekce_tasir():
    arsiv = {"2017/7": {"bulten_no": "2017/7", "tarih": "2017-02-24", "durum": "OK", "karar_kodlari": {"islem_yasagi+tedbir": ["AAAA"]},
                        "kod_gerekce": {"AAAA": {"gerekce": ["islem_bazli_manipulasyon"], "sure_ay": 3}}}}
    t = sa.yaptirim_tablosu(arsiv)
    assert t["AAAA"][0]["gerekce"] == ["islem_bazli_manipulasyon"] and t["AAAA"][0]["sure_ay"] == 3
