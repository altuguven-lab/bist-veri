"""paket178c (18.12.2026): taranmis PDF icin OCR, onemli-oncelikli okuma sirasi."""
import datetime as dt
import shutil

import pytest

import resmi_gazete as RG


def test_yeniden_oku_kurali():
    assert RG.yeniden_oku(None)
    assert RG.yeniden_oku({"durum": 200, "alinti": []})                                   # surum 1
    assert RG.yeniden_oku({"durum": 200, "surum": 2, "tarama": True})                     # OCR'siz taranmis PDF
    assert not RG.yeniden_oku({"durum": 200, "surum": 3, "tarama": True, "ocr": False})   # 178c'de denendi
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
