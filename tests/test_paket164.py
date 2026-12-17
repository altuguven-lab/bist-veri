import pytest

import kap_erisim
import kap_liste as KL


def test_kap_kapisi_kapali():
    assert kap_erisim.kapali()
    with pytest.raises(PermissionError):
        kap_erisim.kontrol("https://www.kap.org.tr/tr/api/disclosure/members/byCriteria")
    kap_erisim.kontrol("https://www.haberturk.com/ekonomi/borsa/kap-haberleri")      # KAP degil -> serbest
    assert kap_erisim.kap_mi("https://kap.org.tr/x") and not kap_erisim.kap_mi("https://notkap.org.tr.evil.com/")


def test_okuyucular_istek_atmaz(monkeypatch):
    import urllib.request
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: (_ for _ in ()).throw(AssertionError("istek atildi")))
    import fetch_kap
    import kap_finansal_tarih_topla
    import endeks_kap_topla
    import kurum_taramasi
    assert fetch_kap.main() == 0 and endeks_kap_topla.main() == 0
    assert kurum_taramasi.izinli("https://www.kap.org.tr/tr/Bildirim/1") is False
    with pytest.raises(PermissionError):
        endeks_kap_topla.getir("https://www.kap.org.tr/tr/api/file/download/abc")


HTML = """<table><tr><td>KAP Bildirim Listesi</td></tr>
<tr><th>Yayın Tarihi</th><th>Kod</th><th>Şirket</th><th>Konu</th><th>Özet Bilgi</th></tr>
<tr><td>17.12.2026 18:05</td><td>ASELS</td><td>ASELSAN ELEKTRONİK</td><td>Özel Durum Açıklaması (Genel)</td><td>Yeni iş ilişkisi</td></tr>
<tr><td>17.12.2026 17:40</td><td>THYAO</td><td>TÜRK HAVA YOLLARI</td><td>Pay Alım Satım Bildirimi</td><td></td></tr>
<tr><td>17.12.2026 17:40</td><td>THYAO</td><td>TÜRK HAVA YOLLARI</td><td>Pay Alım Satım Bildirimi</td><td></td></tr></table>"""


def test_kap_liste_html_tablo_ve_arsiv(tmp_path, monkeypatch):
    y = tmp_path / "liste.xls"
    y.write_text(HTML, encoding="utf-8")
    b = KL.ayristir(KL.satirlar_oku(str(y)))
    assert [x["kod"] for x in b] == ["ASELS", "THYAO", "THYAO"] and b[0]["tarih"] == "2026-12-17T18:05"
    monkeypatch.setattr(KL, "ARSIV", str(tmp_path / "arsiv"))
    assert KL.arsivle(b, "liste.xls") == 2 and KL.arsivle(b, "liste.xls") == 0       # tekrarsiz
    assert KL.ONEMLI.search(b[0]["konu"])


def test_kap_liste_xlsx_sirketten_kod(tmp_path):
    import openpyxl
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["Tarih", "Şirket", "Başlık"])
    ws.append(["2026-12-17 10:00", "DOHOL / DOĞAN ŞİRKETLER GRUBU HOLDİNG", "Geri Alım Programı"])
    y = tmp_path / "a.xlsx"
    wb.save(y)
    b = KL.ayristir(KL.satirlar_oku(str(y)))
    assert b[0]["kod"] == "DOHOL" and b[0]["tarih"] == "2026-12-17T10:00"


def test_kap_ikincil_kodlar():
    import kap_ikincil as KI
    assert KI.kodlar("ASELS'ten yeni sözleşme: KAP açıklaması", "https://x/kaphaber/1-aselsan", {"ASELS": "aday"}) == ["ASELS"]
