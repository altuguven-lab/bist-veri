"""paket174 (18.12.2026): robots.txt'e uyan dogrudan RSS kaynaklari ve sirket adiyla hisse eslestirme."""
import fetch_news as F


def test_yeni_kaynaklar_ve_engelliler_yok():
    ad = {k[0]: k[1] for k in F.KAYNAKLAR}
    assert ad["Haberturk Ekonomi"] == "https://www.haberturk.com/rss/ekonomi.xml"
    assert ad["TRT Haber Ekonomi"].startswith("https://www.trthaber.com/") and "TRT Haber Dunya" in ad
    assert not any("ntv.com.tr" in str(u) or "bigpara" in str(u) for u in ad.values())


def test_sirket_adi_eslesmesi():
    assert F.puanla("Türk Hava Yolları yeni uçak siparişi verdi", 2)[1] == ["THYAO"]
    assert F.puanla("BİM mağaza sayısını artırdı", 2)[1] == ["BIMAS"]
    assert F.puanla("Bimeks konkordato başvurusu", 2)[1] == []
    assert F.puanla("İş Bankası ve Akbank kâr açıkladı", 2)[1] == ["ISCTR", "AKBNK"] or set(F.puanla("İş Bankası ve Akbank kâr açıkladı", 2)[1]) == {"ISCTR", "AKBNK"}
    assert F.katla("Şişecam İHRACAT") == "sisecam ihracat"
