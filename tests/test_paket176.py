"""paket176 (18.12.2026): faiz tablosunda son basarili okumanin korunmasi, Resmi Gazete sayi/isaret, hazirlik bolumleri."""
import json

import resmi_gazete as RG
import tcmb_faiz_tablolari as TF


def test_rg_sayi_ve_rutin():
    ham = ("<div>18 Aralık 2026&nbsp;CUMA</div><div><span>Sayı</span>&nbsp;:&nbsp;<b>33464</b></div>"
           "<a href='20261218-8.htm'>Kredi Kartı İşlemlerinde Uygulanacak Azami Faiz Oranları Hakkında Tebliğde Değişiklik</a>"
           "<a href='x-5.htm'>– T.C. Merkez Bankasınca Belirlenen Döviz Kurları ve Devlet İç Borçlanma Senetlerinin Günlük Değerleri</a>"
           "<a href='20261218-3.htm'>Doğal Çiçek Soğanlarının 2027 Yılı İhracat Listesi Hakkında Tebliğ</a>")
    sayi, o = RG.fihrist_ayikla(ham, "https://www.resmigazete.gov.tr/eskiler/2026/12/20261218.htm")
    assert sayi == "33464" and [x["onemli"] for x in o] == [True, False, False]


def test_faiz_son_basarili_korunur(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "data").mkdir()
    eski = {"uretim_utc": "2026-12-18T05:23:49+00:00", "sayfalar": {
        "bir_hafta_repo": {"durum": "OK", "yontem": "html", "ozet": {"son": {"tarih": "2026-10-23", "borc_verme": 36.0}}}}}
    (tmp_path / "data" / "tcmb_faiz_tablolari.json").write_text(json.dumps(eski), encoding="utf-8")
    monkeypatch.setattr(TF, "izinli", lambda url: False)                     # robots okunamadi
    TF.main()
    d = json.load(open(tmp_path / "data" / "tcmb_faiz_tablolari.json", encoding="utf-8"))
    br = d["sayfalar"]["bir_hafta_repo"]
    assert br["durum"] == "HATA" and br["ozet_kaynagi"] == "son_basarili" and br["ozet"]["son"]["borc_verme"] == 36.0
    assert br["son_basarili"]["uretim_utc"] == "2026-12-18T05:23:49+00:00"
    TF.main()                                                                # ikinci basarisiz kosu da eski degeri tasir
    d = json.load(open(tmp_path / "data" / "tcmb_faiz_tablolari.json", encoding="utf-8"))
    assert d["sayfalar"]["bir_hafta_repo"]["ozet"]["son"]["borc_verme"] == 36.0
