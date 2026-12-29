# Akşam denetimi — 2026-12-28 (üretim 2026-12-29 15:53 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'HATA': 3, 'OK': 46}

- 09:04 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 09:05) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/52236519008)
- 14:36 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 14:37) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/52286858544)
- 19:46 golge_oztest_tetikle → Kopru oz testi: **HATA** (cancelled, 19:47) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/52340295140)

## (b) Başarısız çalışmalar (3)

- 17:45 Kurum Taramasi (schedule): tara / Commit [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/52318364936)
- 14:37 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/52286858544)
- 09:05 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/52236519008)

Bilgi: schedule / workflow_run çalışmaları: Arastirma Akisi (schedule) 2, BIST Veri Guncelleme (schedule) 1, BIST100 Tarama (workflow_run) 1, BIST100 Uyelik Geri (schedule) 1, Bilanco Takvimi (schedule) 1, Deger Tarama (workflow_run) 1, Endeks KAP Topla (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 3, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, KAP PDF Ozet (schedule) 1, KAP ikincil (schedule) 2, Kopru Nabiz (schedule) 1, Kuresel Gosterge (schedule) 2, Kurum Taramasi (schedule) 1, Makro Guncel Durum (workflow_run) 3, PIT envanteri (schedule) 1, Paket83 Olcum (workflow_run) 1, Pazartesi Paketi (schedule) 1, Risk ve Saglik Paketi (schedule) 1, Sabah Veri Paketi (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 1, TCMB Yayin Takibi (schedule) 1, TV Arsiv Birlestir (schedule) 1, Temel Veri Topla (schedule) 1, Veri Arsivi Haber (schedule) 4, Yabanci Oran Arsiv (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 15 commit / 99 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '28.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 67 (GUNLUK_OZET hariç), IC_STOP 9, P2_ADAY 1, P3_HACIM_BEKLE 6, P3_SKOR_AL 1, P4_HAZIRLIK 9, SEKTOR_ROTASYONU 41

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: KAP PDF ozetleri (son 2026-12-17 12:57)
- Erişilemeyen: kurum_taramasi/tspb: robots.txt izin vermiyor
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: tspb: ERISILEMEDI (robots.txt izin vermiyor)
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: KAP arsivi: BAYAT_YA_DA_YOK (son gun None)
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: Gelecek haftanin tek seferlik olaylari girilmemis (yalniz kurallar var)
- Erişilemeyen: arastirma/haber: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Erişilemeyen: arastirma/kuresel_gorunum: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Hedef/fiyat oranı tuhaf: MGROS Tacirler Yatırım 2026-12-22 (oran 2.26)
- Hedef/fiyat oranı tuhaf: SAHOL Tacirler Yatırım 2026-12-22 (oran 2.41)
- Hedef/fiyat oranı tuhaf: ASTOR Tacirler Yatırım 2026-12-22 (oran 2.28)
- Hedef/fiyat oranı tuhaf: RGYAS Gedik Yatırım 2026-12-22 (oran 2.23)

Gözlem amaçlıdır, tavsiye değildir.
