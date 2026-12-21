# Akşam denetimi — 2026-12-21 (üretim 2026-12-21 19:57 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'BEKLIYOR': 3, 'CALISIYOR': 1, 'HATA': 1, 'OK': 44}

- 09:04 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 09:05) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50740098484)
- 19:56 aksam_denetim_tetikle → Aksam Denetimi: **CALISIYOR** (in_progress, 19:57) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50851944509)

## (b) Başarısız çalışmalar (4)

- 09:51 BIST100 Uyelik Geri (workflow_dispatch): kur / config/bist100_uyeler.txt uret ve teyit et (09.12 paket104) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50746281384)
- 09:45 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50745437822)
- 09:05 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50740162597)
- 09:05 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50740098484)

Bilgi: schedule / workflow_run çalışmaları: Arastirma Akisi (schedule) 1, BIST Veri Guncelleme (schedule) 1, BIST100 Tarama (workflow_run) 1, BIST100 Uyelik Geri (schedule) 1, Bilanco Takvimi (schedule) 1, Deger Tarama (workflow_run) 1, Endeks KAP Topla (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 3, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, KAP PDF Ozet (schedule) 1, KAP ikincil (schedule) 1, Kuresel Gosterge (schedule) 1, Kurum Taramasi (schedule) 1, Makro Guncel Durum (workflow_run) 3, Paket83 Olcum (workflow_run) 1, Pazartesi Paketi (schedule) 1, Risk ve Saglik Paketi (schedule) 1, Sabah Veri Paketi (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 1, TCMB Yayin Takibi (schedule) 1, Temel Veri Topla (schedule) 1, Veri Arsivi Haber (schedule) 4, Yabanci Oran Arsiv (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 30 commit / 153 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '21.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 121 (GUNLUK_OZET hariç), IC_STOP 19, P2_ADAY 4, P3_HACIM_BEKLE 37, P3_RADAR 12, P3_SKOR_AL 7, P4_HAZIRLIK 31, TASIMA 11
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (117 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: KAP PDF ozetleri (son 2026-12-17 12:57)
- Erişilemeyen: arastirma/haber: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Erişilemeyen: arastirma/kuresel_gorunum: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Hedef/fiyat oranı tuhaf: TURSG İş Yatırım 2026-12-18 (oran 2.28)
- Hedef/fiyat oranı tuhaf: RGYAS Garanti BBVA Yatırım 2026-12-17 (oran 2.57)
- Hedef/fiyat oranı tuhaf: EKGYO Garanti BBVA Yatırım 2026-12-17 (oran 2.76)
- Hedef/fiyat oranı tuhaf: TURSG İş Yatırım 2026-12-17 (oran 2.28)
- Hedef/fiyat oranı tuhaf: KOTON İş Yatırım 2026-12-17 (oran 2.46)
- Hedef/fiyat oranı tuhaf: LILAK İş Yatırım 2026-12-17 (oran 2.32)
- Hedef/fiyat oranı tuhaf: HTTBT İş Yatırım 2026-12-17 (oran 2.29)
- Hedef/fiyat oranı tuhaf: SAHOL İş Yatırım 2026-12-17 (oran 2.27)
- Hedef/fiyat oranı tuhaf: MGROS İş Yatırım 2026-12-15 (oran 2.3)
- Hedef/fiyat oranı tuhaf: SOKM İş Yatırım 2026-12-15 (oran 2.71)

Gözlem amaçlıdır, tavsiye değildir.
