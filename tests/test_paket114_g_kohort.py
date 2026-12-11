import cikis_ailesi as CA

GUNLUK = {"olaylar": [
    {"tip": "ACILIS_BAKIYESI", "tarih_utc": "2026-07-17T00:00:00Z", "pozisyonlar": [{"sembol": "AKBNK", "adet": 100}]},
    {"tip": "ALIS", "tarih_utc": "2026-08-01T08:00:00Z", "sembol": "THYAO", "adet": 100},
    {"tip": "SATIS", "tarih_utc": "2026-08-05T08:00:00Z", "sembol": "THYAO", "adet": 40},     # kismi satis
    {"tip": "SATIS", "tarih_utc": "2026-08-10T08:00:00Z", "sembol": "THYAO", "adet": 60},     # tam kapanis
    {"tip": "ALIS", "tarih_utc": "2026-09-01T08:00:00Z", "sembol": "THYAO", "adet": 50},      # yeniden giris
    {"tip": "STOP_GUNCELLEME", "tarih_utc": "2026-08-02T00:00:00Z", "sembol": "THYAO"},
]}


def _o(s, t):
    return {"sembol": s, "zaman_utc": t}


def test_giris_kismi_tam_kapanis_yeniden_giris():
    c = CA.poz_cizelgesi(GUNLUK)
    assert not CA.g_kohortu(_o("THYAO", "2026-07-30T10:00:00Z"), c)      # girisden once
    assert CA.g_kohortu(_o("THYAO", "2026-08-03T10:00:00Z"), c)          # acik
    assert CA.g_kohortu(_o("THYAO", "2026-08-07T10:00:00Z"), c)          # kismi satis sonrasi hala acik
    assert not CA.g_kohortu(_o("THYAO", "2026-08-20T10:00:00Z"), c)      # tam kapanis sonrasi
    assert CA.g_kohortu(_o("THYAO", "2026-09-02T10:00:00Z"), c)          # yeniden giris
    assert CA.g_kohortu(_o("AKBNK", "2026-12-01T10:00:00Z"), c)          # milat pozisyonu
    assert not CA.g_kohortu(_o("GARAN", "2026-12-01T10:00:00Z"), c)


def test_gercek_gunluk_okunur():
    import json
    c = CA.poz_cizelgesi(json.load(open("data/islem_gunlugu.json", encoding="utf-8")))
    assert CA.g_kohortu(_o("ASTOR", "2026-08-01T10:00:00Z"), c)          # portfoy.json'da giris tarihi yoktu
    assert not CA.g_kohortu(_o("ASTOR", "2026-08-20T10:00:00Z"), c)
