# Akşam denetimi — 2026-12-18 (üretim 2026-12-18 19:57 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'BEKLIYOR': 4, 'CALISIYOR': 1, 'EKSIK': 2, 'OK': 44}

- 08:42 kap_ikincil_tetikle → KAP ikincil: **EKSIK**
- 12:42 kap_ikincil_tetikle → KAP ikincil: **EKSIK**
- 19:56 aksam_denetim_tetikle → Aksam Denetimi: **CALISIYOR** (in_progress, 19:57) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50343751630)

## (b) Başarısız çalışmalar (3)

- 16:59 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50310319177)
- 15:45 Veri Arsivi Haber (repository_dispatch): arsiv / Commit [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50297973369)
- 10:32 TCMB Yayin Takibi (workflow_dispatch): topla / Topla [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/50248892067)

Bilgi: schedule / workflow_run çalışmaları: Aday tablosu (schedule) 1, Aksam Denetimi (schedule) 1, Arastirma Akisi (schedule) 2, Açığa Satış Topla (schedule) 1, BIST Veri Guncelleme (schedule) 1, Bilanco Takvimi (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H16 Alarm Rejim (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 3, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, KAP PDF Ozet (schedule) 1, KAP ikincil (schedule) 2, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 1, Kopru Sessizlik Izleyici (schedule) 1, Kopru oz testi (schedule) 1, Kuresel Gosterge (schedule) 2, Kurum Taramasi (schedule) 2, Makro Guncel Durum (workflow_run) 3, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 1, Risk ve Saglik Paketi (schedule) 1, Sabah Veri Paketi (schedule) 1, Senaryo Esik Kontrolu (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 1, TCMB Yayin Takibi (schedule) 2, TV Arsiv Birlestir (schedule) 2, VIOP Hisse Vadeli Özet (schedule) 1, Veri Arsivi Haber (schedule) 5, Yabanci Oran Arsiv (schedule) 1, Yakalama orani (schedule) 1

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
