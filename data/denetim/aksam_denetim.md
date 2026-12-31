# Akşam denetimi — 2026-12-31 (üretim 2026-12-31 19:57 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'BEKLIYOR': 3, 'CALISIYOR': 1, 'OK': 45}

- 19:56 aksam_denetim_tetikle → Aksam Denetimi: **CALISIYOR** (in_progress, 19:57) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/53003871451)

## (b) Başarısız çalışmalar (0)

- (yok)

Bilgi: schedule / workflow_run çalışmaları: Aday tablosu (schedule) 1, Aksam Denetimi (schedule) 2, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 2, Açığa Satış Topla (schedule) 2, BIST Resmi Veri (schedule) 1, BIST Veri Guncelleme (schedule) 2, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H16 Alarm Rejim (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 3, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, KAP PDF Ozet (schedule) 1, KAP ikincil (schedule) 2, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 2, Kopru Sessizlik Izleyici (schedule) 3, Kopru oz testi (schedule) 1, Kuresel Gosterge (schedule) 2, Kurum Taramasi (schedule) 3, Makro Guncel Durum (workflow_run) 3, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 3, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 1, Senaryo Esik Kontrolu (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 1, TCMB Yayin Takibi (schedule) 1, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 4, Yabanci Oran Arsiv (schedule) 1, Yakalama orani (schedule) 1, Yatirilabilir referans (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 31 commit / 210 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '31.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 178 (GUNLUK_OZET hariç), EKLEME_ADAYI 2, IC_STOP 45, P2_ADAY 12, P2_DIP_DONUS 1, P3_HACIM_BEKLE 34, P3_RADAR 16, P3_SKOR_AL 18, P4_HAZIRLIK 38, TASIMA 12

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: KAP PDF ozetleri (son 2026-12-17 12:57)
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: KAP arsivi: BAYAT_YA_DA_YOK (son gun None)
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2027-01-01 Pay Senedi Repo Pazari'nda yalniz BIST 30 paylari - birincil kaynakla teyit edilmedi
- Erişilemeyen: arastirma/haber: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Erişilemeyen: arastirma/kuresel_gorunum: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Hedef/fiyat oranı tuhaf: MAVI Yatırım Finansman 2026-12-30 (oran 2.22)
- Hedef/fiyat oranı tuhaf: MGROS Yatırım Finansman 2026-12-30 (oran 2.28)
- Hedef/fiyat oranı tuhaf: OZKGY Yatırım Finansman 2026-12-30 (oran 2.21)
- Hedef/fiyat oranı tuhaf: ARCLK Yatırım Finansman 2026-12-30 (oran 2.23)
- Hedef/fiyat oranı tuhaf: TRCAS Yatırım Finansman 2026-12-30 (oran 2.44)

Gözlem amaçlıdır, tavsiye değildir.
