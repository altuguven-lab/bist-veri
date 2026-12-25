# Akşam denetimi — 2026-12-25 (üretim 2026-12-25 19:57 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'BEKLIYOR': 4, 'CALISIYOR': 1, 'HATA': 1, 'OK': 45}

- 18:44 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 18:45) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51809213659)
- 19:56 aksam_denetim_tetikle → Aksam Denetimi: **CALISIYOR** (in_progress, 19:57) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51818085613)

## (b) Başarısız çalışmalar (2)

- 18:45 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51809213659)
- 17:35 BIST Veri Guncelleme (repository_dispatch): guncelle / Commit ve push [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51800553683)

Bilgi: schedule / workflow_run çalışmaları: Aday tablosu (schedule) 1, Aksam Denetimi (schedule) 2, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 2, Açığa Satış Topla (schedule) 2, BIST Veri Guncelleme (schedule) 1, Bilanco Takvimi (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H16 Alarm Rejim (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 3, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, KAP PDF Ozet (schedule) 1, KAP ikincil (schedule) 2, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 1, Kopru Sessizlik Izleyici (schedule) 2, Kopru oz testi (schedule) 1, Kuresel Gosterge (schedule) 2, Kurum Taramasi (schedule) 2, Makro Guncel Durum (workflow_run) 3, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Senaryo Esik Kontrolu (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 1, TCMB Yayin Takibi (schedule) 1, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 4, Yabanci Oran Arsiv (schedule) 1, Yakalama orani (schedule) 1, Yatirilabilir referans (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 13 commit / 78 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'EKSIK', 'beklenen': 32, 'gelen': 0, 'eksik': ['AKBNK', 'YKBNK', 'GARAN', 'ISCTR', 'SAHOL', 'KCHOL', 'THYAO', 'TAVHL', 'EREGL', 'ASELS', 'ASTOR', 'MGROS', 'BIMAS', 'TUPRS', 'TOASO', 'FROTO', 'ENKAI', 'TTKOM', 'AEFES', 'PGSUS', 'HALKB', 'VAKBN', 'OTKAR', 'PETKM', 'SISE', 'EKGYO', 'TRMET', 'ALARK', 'ENJSA', 'ULKER', 'TRALT', 'TCELL'], 'ana_surum': 'v163.2', 'denetim_tr': '25.12 19:51'}
- Alarm sayımı (aylık arşiv, eventId tekil): 78 (GUNLUK_OZET hariç), IC_STOP 4, P2_ADAY 2, P2_DIP_DONUS 1, P3_HACIM_BEKLE 19, P3_RADAR 2, P4_HAZIRLIK 14, SEKTOR_ROTASYONU 36

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: KAP PDF ozetleri (son 2026-12-17 12:57)
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: KAP arsivi: BAYAT_YA_DA_YOK (son gun None)
- Erişilemeyen: arastirma/haber: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Erişilemeyen: arastirma/kurum_yayin_sayfalari: BOS
- Erişilemeyen: arastirma/kuresel_gorunum: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Hedef/fiyat oranı tuhaf: MGROS Tacirler Yatırım 2026-12-22 (oran 2.23)
- Hedef/fiyat oranı tuhaf: SAHOL Tacirler Yatırım 2026-12-22 (oran 2.35)
- Hedef/fiyat oranı tuhaf: ASTOR Tacirler Yatırım 2026-12-22 (oran 2.51)
- Hedef/fiyat oranı tuhaf: RGYAS Gedik Yatırım 2026-12-22 (oran 2.24)
- Hedef/fiyat oranı tuhaf: TURSG İş Yatırım 2026-12-18 (oran 2.3)

Gözlem amaçlıdır, tavsiye değildir.
