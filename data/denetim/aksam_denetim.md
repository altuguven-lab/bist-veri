# Akşam denetimi — 2026-12-22 (üretim 2026-12-22 19:57 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'BEKLIYOR': 3, 'CALISIYOR': 1, 'OK': 45}

- 19:56 aksam_denetim_tetikle → Aksam Denetimi: **CALISIYOR** (in_progress, 19:57) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51116181880)

## (b) Başarısız çalışmalar (1)

- 01:45 Veri Arsivi Haber (repository_dispatch): arsiv / Commit [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50917637066)

Bilgi: schedule / workflow_run çalışmaları: Aday tablosu (schedule) 1, Aksam Denetimi (schedule) 2, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 2, Açığa Satış Topla (schedule) 2, BIST Resmi Veri (schedule) 1, BIST Veri Guncelleme (schedule) 1, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H16 Alarm Rejim (schedule) 1, H4 Golge Izleme (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 3, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, KAP PDF Ozet (schedule) 1, KAP ikincil (schedule) 2, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 1, Kopru Sessizlik Izleyici (schedule) 3, Kopru oz testi (schedule) 1, Kuresel Gosterge (schedule) 3, Kurum Taramasi (schedule) 3, Makro Akim Reel (schedule) 1, Makro Guncel Durum (workflow_run) 4, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 1, Senaryo Esik Kontrolu (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 2, TCMB Yayin Takibi (schedule) 2, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 4, Yabanci Oran Arsiv (schedule) 1, Yakalama orani (schedule) 1, Yatirilabilir referans (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 26 commit / 102 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '22.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 70 (GUNLUK_OZET hariç), ACIL_CIK 1, EKLEME_ADAYI 1, IC_STOP 11, P2_DIP_DONUS 2, P3_HACIM_BEKLE 12, P3_RADAR 3, P4_HAZIRLIK 12, SEKTOR_ROTASYONU 27, TASIMA 1
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (118 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: KAP PDF ozetleri (son 2026-12-17 12:57)
- Erişilemeyen: arastirma/haber: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Erişilemeyen: arastirma/kuresel_gorunum: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Hedef/fiyat oranı tuhaf: MGROS Tacirler Yatırım 2026-12-22 (oran 2.23)
- Hedef/fiyat oranı tuhaf: SAHOL Tacirler Yatırım 2026-12-22 (oran 2.37)
- Hedef/fiyat oranı tuhaf: ASTOR Tacirler Yatırım 2026-12-22 (oran 2.44)
- Hedef/fiyat oranı tuhaf: RGYAS Gedik Yatırım 2026-12-22 (oran 2.24)
- Hedef/fiyat oranı tuhaf: TURSG İş Yatırım 2026-12-18 (oran 2.36)
- Hedef/fiyat oranı tuhaf: TSKB Phillip Capital 2026-12-18 (oran 2.27)
- Hedef/fiyat oranı tuhaf: RGYAS Garanti BBVA Yatırım 2026-12-17 (oran 2.63)
- Hedef/fiyat oranı tuhaf: EKGYO Garanti BBVA Yatırım 2026-12-17 (oran 2.89)
- Hedef/fiyat oranı tuhaf: TURSG İş Yatırım 2026-12-17 (oran 2.36)
- Hedef/fiyat oranı tuhaf: KOTON İş Yatırım 2026-12-17 (oran 2.52)
- Hedef/fiyat oranı tuhaf: LILAK İş Yatırım 2026-12-17 (oran 2.42)
- Hedef/fiyat oranı tuhaf: HTTBT İş Yatırım 2026-12-17 (oran 2.34)
- Hedef/fiyat oranı tuhaf: SAHOL İş Yatırım 2026-12-17 (oran 2.33)
- Hedef/fiyat oranı tuhaf: MGROS İş Yatırım 2026-12-15 (oran 2.38)
- Hedef/fiyat oranı tuhaf: SOKM İş Yatırım 2026-12-15 (oran 2.79)

Gözlem amaçlıdır, tavsiye değildir.
