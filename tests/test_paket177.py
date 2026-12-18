"""paket177 (18.12.2026): KAP sayfasindan kopyala-yapistir Excel bicimi."""
import datetime as dt
import json

import kap_liste as KL


def _kopya(tmp_path, ad="KAP_18.12.2026.xlsx"):
    import openpyxl
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["Gösterim"])
    ws.append([None, "#", "Tarih", "Kod", "Şirket", "Tip", "Konu", "Özet Bilgi", "İlgili Şirketler", "Yıl", "Periyot", "İşlemler"])
    ws.append(["checkbox", 4859, "Bugün", "ASELS", "ASELSAN ELEKTRONİK", "ÖDA", "Özel Durum Açıklaması (Genel)", "Yeni sözleşme", "-", "-", "-"])
    ws.append([None, None, dt.time(14, 18)])
    ws.append(["checkbox", 4855, "Bugün", None, "BORSA İSTANBUL BISTECH DEVRE KESİCİ UYGULAMASI", "DKB",
               "Pay Bazında Devre Kesici Bildirimi", "CEOEM.E işlem sırasında ...", "CEOEM", "-", "-"])
    ws.append([None, None, dt.time(9, 5)])
    ws.append(["checkbox", 4700, "Dün", "THYAO", "TÜRK HAVA YOLLARI", "ÖDA", "Özel Durum Açıklaması (Genel)", "A", "-", "-", "-"])
    ws.append([None, None, dt.time(18, 0)])
    ws.append(["checkbox", 4699, "Dün", "THYAO", "TÜRK HAVA YOLLARI", "ÖDA", "Özel Durum Açıklaması (Genel)", "B", "-", "-", "-"])
    ws.append([None, None, dt.time(18, 0)])
    y = tmp_path / ad
    wb.save(y)
    return y


def test_kopya_bicimi(tmp_path):
    y = _kopya(tmp_path)
    ref, kaynak = KL.referans_gun(str(y), {})
    assert ref == dt.date(2026, 12, 18) and kaynak == "dosya adi"
    b = KL.ayristir(KL.satirlar_oku(str(y)), ref)
    assert [x["tarih"] for x in b] == ["2026-12-18T14:18", "2026-12-18T09:05", "2026-12-17T18:00", "2026-12-17T18:00"]
    assert [x["kod"] for x in b] == ["ASELS", "CEOEM", "THYAO", "THYAO"]
    assert b[0]["tip"] == "ÖDA" and b[0]["konu"].startswith("Özel Durum") and "ilgili" not in b[0]
    assert len({KL.anahtar(x) for x in b}) == 4                    # ayni dakika, farkli ozet -> iki kayit


def test_referans_ilk_gorulme_sabit(tmp_path):
    y = _kopya(tmp_path, ad="liste.xlsx")
    kayit = {"liste.xlsx": "2026-12-10"}
    ref, kaynak = KL.referans_gun(str(y), kayit)
    assert ref == dt.date(2026, 12, 10) and kaynak == "ilk gorulme gunu"
    yeni = {}
    KL.referans_gun(str(y), yeni)
    assert "liste.xlsx" in yeni


def test_bugun_referanssiz_atlanir(tmp_path):
    y = _kopya(tmp_path)
    assert KL.ayristir(KL.satirlar_oku(str(y))) == []


def test_md_dkb_yalniz_izlenen():
    son = [{"tarih": "2026-12-18T09:05", "kod": "CEOEM", "tip": "DKB", "konu": "Pay Bazında Devre Kesici Bildirimi"},
           {"tarih": "2026-12-18T09:06", "kod": "ODINE", "tip": "DKB", "konu": "Pay Bazında Devre Kesici Bildirimi"},
           {"tarih": "2026-12-18T08:52", "kod": "AKSA", "tip": "DKB", "konu": "Pay Alım Satım Bildirimi"}]
    m = KL.md(son, {"ODINE": "fon krizi"}, [], [])
    assert "ODINE (fon krizi)" in m and "| CEOEM |" not in m and "1 pay bazinda devre kesici" in m
    assert "| AKSA |" in m                                              # duzenleyici kurum bildirimi gizlenmez


def test_is_akisi_referansi_yayinlar():
    assert "data/kap_liste/referans.json" in open(".github/workflows/kap_liste.yml", encoding="utf-8").read()
