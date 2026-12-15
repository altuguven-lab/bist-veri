# Akşam denetimi — 2026-12-14 (üretim 2026-12-15 16:04 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'OK': 46}

- Sorun yok.

## (b) Başarısız çalışmalar (1)

- 09:48 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49229970474)

Bilgi: schedule / workflow_run çalışmaları: Haber Akisi Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 1, Makro Guncel Durum (workflow_run) 2, PIT envanteri (schedule) 1, Paket83 Olcum (workflow_run) 1, SPK Arsiv (schedule) 1, TCMB EVDS Veri (workflow_run) 1, Veri Arsivi Haber (schedule) 2

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 32 commit / 142 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '14.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 110 (GUNLUK_OZET hariç), EKLEME_ADAYI 1, IC_STOP 8, P2_ADAY 6, P3_HACIM_BEKLE 36, P3_RADAR 6, P3_SKOR_AL 12, P4_HAZIRLIK 41
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (111 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat dosya yok.
- Açık çelişki: MAVI hedef (Ak Yatırım): 63.0 TL (2026-12-11), 51.0 TL (2026-12-11) ↔ ayni kurum, 7 gun
- Açık çelişki: MAVI hedef (İş Yatırım): 57.0 TL (2026-12-10), 57.14 TL (2026-12-10) ↔ ayni kurum, 7 gun
- Hedef/fiyat oranı tuhaf: MGROS İş Yatırım 2026-12-15 (oran 2.28)
- Hedef/fiyat oranı tuhaf: SOKM İş Yatırım 2026-12-15 (oran 2.58)
- Hedef/fiyat oranı tuhaf: MAVI Ak Yatırım 2026-12-11 (oran 2.32)
- Hedef/fiyat oranı tuhaf: AKGRT Deniz Yatırım 2026-12-11 (oran 2.45)
- Hedef/fiyat oranı tuhaf: ANSGR Deniz Yatırım 2026-12-11 (oran 2.32)
- Hedef/fiyat oranı tuhaf: ANHYT Deniz Yatırım 2026-12-11 (oran 2.28)
- Hedef/fiyat oranı tuhaf: MAVI Ziraat Yatırım 2026-12-10 (oran 2.49)
- Hedef/fiyat oranı tuhaf: MAVI Deniz Yatırım 2026-12-10 (oran 2.32)
- Hedef/fiyat oranı tuhaf: MGROS J. P. Morgan 2026-12-10 (oran 2.45)
- Hedef/fiyat oranı tuhaf: MAVI Gedik Yatırım 2026-12-10 (oran 2.33)

Gözlem amaçlıdır, tavsiye değildir.
