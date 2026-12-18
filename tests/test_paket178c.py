"""paket178c (18.12.2026): taranmis PDF icin OCR, onemli-oncelikli okuma sirasi."""
import datetime as dt
import shutil

import pytest

import resmi_gazete as RG


def test_yeniden_oku_kurali():
    assert RG.yeniden_oku(None)
    assert RG.yeniden_oku({"durum": 200, "alinti": []})                                   # surum 1
    assert RG.yeniden_oku({"durum": 200, "surum": 2, "tarama": True})                     # OCR'siz taranmis PDF
    assert not RG.yeniden_oku({"durum": 200, "surum": 3, "tarama": True, "ocr": False})   # 178c'de denendi (htm baglami)
    # 178d: eski surumlu PDF kaydi, yururluk yok, OCR yok -> yeniden (18.12 TMSF karari 'tarama' isaretsiz kalmisti)
    assert RG.yeniden_oku({"durum": 200, "surum": 2, "alinti": []}, "https://x/20261218-12.pdf")
    assert not RG.yeniden_oku({"durum": 200, "surum": 4, "alinti": []}, "https://x/20261218-12.pdf")
    assert not RG.yeniden_oku({"durum": 200, "surum": 2, "yururluk": "MADDE 2- ...", "alinti": ["x"]}, "https://x/a.pdf")
    assert not RG.yeniden_oku({"durum": 200, "surum": 2, "alinti": ["x"]})


def test_onemli_once_okunur_ve_ocr_cagrilir(monkeypatch):
    okunan = []
    monkeypatch.setattr(RG, "izinli", lambda u: True)
    monkeypatch.setattr(RG, "getir", lambda u: (okunan.append(u), (200, u, "application/pdf", b"%PDF"))[1])
    monkeypatch.setattr(RG, "pdf_metin", lambda g: "   \n  ")
    monkeypatch.setattr(RG, "ocr_metin", lambda g: "KURUL KARARI Tasarruf Mevduatı Sigorta Fonundan: Sigortaya tabi mevduat "
                                                   "tutarı 2027 takvim yılı başından itibaren 1.600.000 TL olarak belirlenmiştir.")
    monkeypatch.setattr(RG.time, "sleep", lambda s: None)
    gun = [{"gun": "2026-12-18", "ogeler": [
        {"baslik": "–– Defterdarlıkların Kuruluş ve Görev Yönetmeliği", "link": "https://x/1.pdf", "bolum": None},
        {"baslik": "–– Tasarruf Mevduatı Sigorta Fonu Fon Kurulunun Kararı", "link": "https://x/2.pdf", "bolum": None}]}]
    ob = {}
    RG.icerik_oku(gun, ob, dt.date(2026, 12, 18), dt.datetime(2026, 12, 18, 12))
    assert okunan[0] == "https://x/2.pdf"                                                  # onemli once
    assert ob["https://x/2.pdf"]["ocr"] and any("1.600.000 TL" in a for a in ob["https://x/2.pdf"]["alinti"])
    assert ob["https://x/1.pdf"]["tarama"] and "ocr" not in ob["https://x/1.pdf"]          # onemsiz: OCR yok
    assert ob["https://x/1.pdf"]["durum"] == "METIN_YOK"


@pytest.mark.skipif(not (shutil.which("tesseract") and shutil.which("pdftoppm")), reason="OCR araclari yok")
def test_ocr_gercek_tarama(tmp_path):
    from PIL import Image, ImageDraw, ImageFont
    import subprocess
    if "tur" not in subprocess.run(["tesseract", "--list-langs"], capture_output=True, text=True).stdout.split():
        pytest.skip("tesseract tur dil paketi yok")
    img = Image.new("L", (1700, 500), 255)
    try:
        f = ImageFont.truetype("DejaVuSans.ttf", 40)
    except OSError:
        pytest.skip("yazi tipi yok")
    ImageDraw.Draw(img).text((60, 120), "Sigorta limiti 1.600.000 TL olarak belirlenmistir.", font=f, fill=0)
    y = tmp_path / "t.pdf"
    img.save(y, "PDF", resolution=200)
    assert "1.600.000" in RG.ocr_metin(y.read_bytes())


def test_karma_pdf_ocrlanir(monkeypatch):
    monkeypatch.setattr(RG, "izinli", lambda u: True)
    monkeypatch.setattr(RG, "getir", lambda u: (200, u, "application/pdf", b"%PDF"))
    monkeypatch.setattr(RG, "pdf_metin", lambda g: "CUMHURBAŞKANI KARARI Karar Sayısı: 12131 15 Aralık 2026 Cevdet YILMAZ "
                                                   "CUMHURBAŞKANI V . 16 Aralık 2026 ÇARŞAMBA Resmî Gazete Sayı : 33462 " * 2)
    monkeypatch.setattr(RG, "ocr_metin", lambda g: "MADDE 1- (1) Bazı mallara uygulanan vergi tutarı %25 oranında artırılmıştır. "
                                                   "MADDE 2- (1) Bu Karar yayımı tarihinde yürürlüğe girer.")
    monkeypatch.setattr(RG.time, "sleep", lambda s: None)
    gun = [{"gun": "2026-12-16", "ogeler": [{"baslik": "–– Bazı Mallara Uygulanan Özel Tüketim Vergisi Tutarları Hakkında Karar",
                                            "link": "https://x/20261216-1.pdf", "bolum": None}]}]
    ob = {}
    RG.icerik_oku(gun, ob, dt.date(2026, 12, 18), dt.datetime(2026, 12, 18, 12))
    k = ob["https://x/20261216-1.pdf"]
    assert k["ocr"] and k["yururluk"].startswith("MADDE 2-") and any("%25" in a for a in k["alinti"])


def test_uzun_parcada_deger_cevresi():
    uzun = ("KURUL KARARI Tasarruf Mevduatı Sigorta Fonundan: " + "Fon Kurulu Başkanlığının yazısının incelenmesi sonucunda " * 8 +
            "sigortaya tabi mevduat tutarının 2027 takvim yılı başından itibaren 1.600.000 TL olarak belirlenmesine karar verilmiştir.")
    a = RG.icerik_ayikla(uzun)["alinti"]
    assert any("1.600.000 TL" in x and x.startswith("…") and len(x) <= 302 for x in a)
