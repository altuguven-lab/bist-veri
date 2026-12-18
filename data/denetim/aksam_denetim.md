# Akşam denetimi — 2026-12-18 (üretim 2026-12-18 23:51 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'EKSIK': 2, 'OK': 49}

- 08:42 kap_ikincil_tetikle → KAP ikincil: **EKSIK**
- 12:42 kap_ikincil_tetikle → KAP ikincil: **EKSIK**

## (b) Başarısız çalışmalar (5)

- 23:08 Arastirma Akisi (schedule): topla / Run actions/checkout@v4 [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50378635976)
- 22:59 Kurum Taramasi (schedule): tara / Run actions/checkout@v4 [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50377084455)
- 16:59 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50310319177)
- 15:45 Veri Arsivi Haber (repository_dispatch): arsiv / Commit [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50297973369)
- 10:32 TCMB Yayin Takibi (workflow_dispatch): topla / Topla [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50248892067)

Bilgi: schedule / workflow_run çalışmaları: Aday tablosu (schedule) 1, Aksam Denetimi (schedule) 2, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 3, Açığa Satış Topla (schedule) 2, BIST Resmi Veri (schedule) 1, BIST Veri Guncelleme (schedule) 2, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H16 Alarm Rejim (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 4, Hafta Kapanisi Paketi (schedule) 1, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, KAP PDF Ozet (schedule) 1, KAP ikincil (schedule) 3, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 2, Kopru Sessizlik Izleyici (schedule) 3, Kopru oz testi (schedule) 1, Kuresel Gosterge (schedule) 3, Kurum Taramasi (schedule) 3, Likidite (schedule) 1, Makro Akim Reel (schedule) 1, Makro Guncel Durum (workflow_run) 4, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, Risk ve Saglik Paketi (schedule) 1, Rotasyon pano (schedule) 1, S1 yabanci (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 1, Senaryo Esik Kontrolu (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 2, TCMB Yayin Takibi (schedule) 3, TV Arsiv Birlestir (schedule) 3, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 7, Yabanci Oran Arsiv (schedule) 1, Yakalama orani (schedule) 1, Yatirilabilir referans (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 30 commit / 195 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '18.12 18:32'}
- Alarm sayımı (aylık arşiv, eventId tekil): 163 (GUNLUK_OZET hariç), IC_STOP 28, P2_ADAY 9, P3_HACIM_BEKLE 49, P3_RADAR 15, P3_SKOR_AL 6, P4_HAZIRLIK 50, SEKTOR_ROTASYONU 1, TASIMA 5
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (114 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: KAP PDF ozetleri (son 2026-12-17 12:57)
- Hedef/fiyat oranı tuhaf: TURSG İş Yatırım 2026-12-18 (oran 2.28)
- Hedef/fiyat oranı tuhaf: RGYAS Garanti BBVA Yatırım 2026-12-17 (oran 2.59)
- Hedef/fiyat oranı tuhaf: EKGYO Garanti BBVA Yatırım 2026-12-17 (oran 2.77)
- Hedef/fiyat oranı tuhaf: TURSG İş Yatırım 2026-12-17 (oran 2.28)
- Hedef/fiyat oranı tuhaf: KOTON İş Yatırım 2026-12-17 (oran 2.41)
- Hedef/fiyat oranı tuhaf: LILAK İş Yatırım 2026-12-17 (oran 2.25)
- Hedef/fiyat oranı tuhaf: HTTBT İş Yatırım 2026-12-17 (oran 2.33)
- Hedef/fiyat oranı tuhaf: SAHOL İş Yatırım 2026-12-17 (oran 2.31)
- Hedef/fiyat oranı tuhaf: MGROS İş Yatırım 2026-12-15 (oran 2.31)
- Hedef/fiyat oranı tuhaf: SOKM İş Yatırım 2026-12-15 (oran 2.68)
- Hedef/fiyat oranı tuhaf: MAVI Ak Yatırım 2026-12-11 (oran 2.39)
- Hedef/fiyat oranı tuhaf: AKGRT Deniz Yatırım 2026-12-11 (oran 2.54)
- Hedef/fiyat oranı tuhaf: ANSGR Deniz Yatırım 2026-12-11 (oran 2.34)

Gözlem amaçlıdır, tavsiye değildir.
