# Akşam denetimi — 2026-12-24 (üretim 2026-12-24 19:57 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'BEKLIYOR': 3, 'CALISIYOR': 1, 'OK': 45}

- 19:56 aksam_denetim_tetikle → Aksam Denetimi: **CALISIYOR** (in_progress, 19:57) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51629509670)

## (b) Başarısız çalışmalar (3)

- 16:20 TCMB EVDS Veri (workflow_run): veri / Veriyi cek [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51593594484)
- 16:20 Makro Akim Reel (workflow_dispatch): cek / Commit [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51593569915)
- 15:45 Kurum Taramasi (repository_dispatch): tara / Commit [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51587743604)

Bilgi: schedule / workflow_run çalışmaları: Aday tablosu (schedule) 1, Aksam Denetimi (schedule) 2, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 2, Açığa Satış Topla (schedule) 2, BIST Veri Guncelleme (schedule) 1, Bilanco Takvimi (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H16 Alarm Rejim (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 3, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, KAP PDF Ozet (schedule) 1, KAP ikincil (schedule) 2, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 1, Kopru Sessizlik Izleyici (schedule) 2, Kopru oz testi (schedule) 1, Kuresel Gosterge (schedule) 2, Kurum Taramasi (schedule) 2, Makro Guncel Durum (workflow_run) 5, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Senaryo Esik Kontrolu (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 3, TCMB Yayin Takibi (schedule) 1, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 4, Yabanci Oran Arsiv (schedule) 1, Yakalama orani (schedule) 1, Yatirilabilir referans (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 35 commit / 209 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '24.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 177 (GUNLUK_OZET hariç), IC_STOP 11, P2_ADAY 5, P3_HACIM_BEKLE 53, P3_RADAR 18, P3_SKOR_AL 8, P4_HAZIRLIK 59, SEKTOR_ROTASYONU 19, TASIMA 4

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: KAP PDF ozetleri (son 2026-12-17 12:57)
- Erişilemeyen: arastirma/haber: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Erişilemeyen: arastirma/kuresel_gorunum: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Hedef/fiyat oranı tuhaf: MGROS Tacirler Yatırım 2026-12-22 (oran 2.21)
- Hedef/fiyat oranı tuhaf: SAHOL Tacirler Yatırım 2026-12-22 (oran 2.34)
- Hedef/fiyat oranı tuhaf: ASTOR Tacirler Yatırım 2026-12-22 (oran 2.47)
- Hedef/fiyat oranı tuhaf: RGYAS Gedik Yatırım 2026-12-22 (oran 2.26)
- Hedef/fiyat oranı tuhaf: TURSG İş Yatırım 2026-12-18 (oran 2.27)
- Hedef/fiyat oranı tuhaf: RGYAS Garanti BBVA Yatırım 2026-12-17 (oran 2.66)
- Hedef/fiyat oranı tuhaf: EKGYO Garanti BBVA Yatırım 2026-12-17 (oran 2.87)
- Hedef/fiyat oranı tuhaf: TURSG İş Yatırım 2026-12-17 (oran 2.27)
- Hedef/fiyat oranı tuhaf: KOTON İş Yatırım 2026-12-17 (oran 2.47)
- Hedef/fiyat oranı tuhaf: LILAK İş Yatırım 2026-12-17 (oran 2.34)
- Hedef/fiyat oranı tuhaf: HTTBT İş Yatırım 2026-12-17 (oran 2.24)
- Hedef/fiyat oranı tuhaf: SAHOL İş Yatırım 2026-12-17 (oran 2.3)

Gözlem amaçlıdır, tavsiye değildir.
