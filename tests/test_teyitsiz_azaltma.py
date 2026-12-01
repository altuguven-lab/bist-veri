"""01.12 teyitsiz azaltma paketinin birim testleri (ag erisimi yok)."""
import datetime as dt
import gzip
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import bilanco_takvimi as bt  # noqa: E402
import kap_pdf_ozet as kp  # noqa: E402
import makro_bulten as mb  # noqa: E402


def _b(idx, konu, ozet, baslik, related="", stock=""):
    return {"disclosureIndex": idx, "subject": konu, "summary": ozet, "kapTitle": baslik,
            "relatedStocks": related, "stockCodes": stock, "publishDate": "01.12.2026 10:00:00"}


def test_kap_kritik_kurum_uyelikten_bagimsiz():
    bl = [_b(1, "Pay İşlem Sırası Kapatma / Açma", "Pay Sırasının İşleme Kapatılması", "BORSA İSTANBUL A.Ş.", "TRHOL"),
          _b(2, "Temerrüt İşlemi", "İşleme Açılan Temerrüt Sırası", "İSTANBUL TAKAS VE SAKLAMA BANKASI A.Ş.", "KARTN"),
          _b(3, "Pay Bazında Devre Kesici Bildirimi", "devre kesici", "BORSA İSTANBUL A.Ş.", "TRHOL")]
    secilen = {b["disclosureIndex"]: p for p, b, _ in kp.sec(bl, {"AKBNK"})}
    assert secilen == {1: -1, 2: -1}


def test_kap_izlenen_kod_sirket_bildirimi():
    b = _b(4, "Özel Durum Açıklaması (Genel)", "x", "ANEL ELEKTRİK", stock="ANELE")
    assert kp.sec([b], {"AKBNK"}) == []
    assert [x[2] for x in kp.sec([b], {"AKBNK"}, {"ANELE"})] == ["sirket"]


def test_bilanco_gunluk_arsiv_ve_ek_sure(tmp_path, monkeypatch):
    kok = tmp_path / "kap"
    for gun, bildirimler in {
        "2026/11/07": [{"subject": "Finansal Rapor", "stockCodes": "EKGYO", "publishDate": "07.11.2026 01:00:57",
                        "disclosureIndex": 1694499}],
        "2026/11/30": [{"subject": "Finansal Rapor Ek Süre Taleplerine İlişkin SPK Değerlendirmesi",
                        "relatedStocks": "PAPIL", "publishDate": "30.11.2026 15:36:08", "disclosureIndex": 1703700}]}.items():
        yol = kok / gun
        yol.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(str(yol) + ".json.gz", "wt", encoding="utf-8") as f:
            json.dump({"bildirimler": bildirimler}, f)
    monkeypatch.setattr(bt, "KAP_GUNLUK", str(kok))
    donem = {"2026Q3": {"donem_sonu": "2026-09-30", "son_tarih_konsolide": "2026-11-09"}}
    eksik = [{"sembol": s, "donem": "2026Q3", "son_tarih": "2026-11-09"} for s in ("EKGYO", "PAPIL", "XYZ")]
    kalan, bulunan, ek = bt.gunluk_arsiv_kontrol(eksik, donem, dt.date(2026, 12, 1))
    assert [x["sembol"] for x in bulunan] == ["EKGYO"] and bulunan[0]["tarih"] == "2026-11-07"
    assert [x["sembol"] for x in ek] == ["PAPIL"]
    assert [x["sembol"] for x in kalan] == ["XYZ"]


def test_makro_cumle_ve_pmi():
    c = mb.cumleler("Gayrisafi yurt içi hasıla III. çeyrekte %3,0 arttı. İSO Türkiye İmalat PMI Kasım ayında 46,8 "
                    "seviyesine geriledi. Kısa.")
    assert c[0].startswith("Gayrisafi yurt içi hasıla III. çeyrekte")
    assert float(mb.PMI_DEGER.search(c[1]).group(1).replace(",", ".")) == 46.8
