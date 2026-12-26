# Akşam denetimi — 2026-12-25 (üretim 2026-12-26 14:10 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'HATA': 1, 'OK': 50}

- 18:44 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 18:45) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51809213659)

## (b) Başarısız çalışmalar (2)

- 18:45 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51809213659)
- 17:35 BIST Veri Guncelleme (repository_dispatch): guncelle / Commit ve push [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/51800553683)

Bilgi: schedule / workflow_run çalışmaları: Aday tablosu (schedule) 1, Aksam Denetimi (schedule) 2, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 3, Açığa Satış Topla (schedule) 2, BIST Resmi Veri (schedule) 1, BIST Veri Guncelleme (schedule) 2, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H16 Alarm Rejim (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 4, Hafta Kapanisi Paketi (schedule) 1, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, KAP PDF Ozet (schedule) 1, KAP ikincil (schedule) 3, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 2, Kopru Sessizlik Izleyici (schedule) 3, Kopru oz testi (schedule) 1, Kuresel Gosterge (schedule) 3, Kurum Taramasi (schedule) 3, Likidite (schedule) 1, Makro Akim Reel (schedule) 1, Makro Guncel Durum (workflow_run) 4, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 1, Senaryo Esik Kontrolu (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 2, TCMB Yayin Takibi (schedule) 3, TV Arsiv Birlestir (schedule) 2, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 6, Yabanci Oran Arsiv (schedule) 1, Yakalama orani (schedule) 1, Yatirilabilir referans (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 13 commit / 78 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'EKSIK', 'beklenen': 32, 'gelen': 0, 'eksik': ['AKBNK', 'YKBNK', 'GARAN', 'ISCTR', 'SAHOL', 'KCHOL', 'THYAO', 'TAVHL', 'EREGL', 'ASELS', 'ASTOR', 'MGROS', 'BIMAS', 'TUPRS', 'TOASO', 'FROTO', 'ENKAI', 'TTKOM', 'AEFES', 'PGSUS', 'HALKB', 'VAKBN', 'OTKAR', 'PETKM', 'SISE', 'EKGYO', 'TRMET', 'ALARK', 'ENJSA', 'ULKER', 'TRALT', 'TCELL'], 'ana_surum': 'v163.2', 'denetim_tr': '26.12 09:21'}
- Alarm sayımı (aylık arşiv, eventId tekil): 78 (GUNLUK_OZET hariç), IC_STOP 4, P2_ADAY 2, P2_DIP_DONUS 1, P3_HACIM_BEKLE 19, P3_RADAR 2, P4_HAZIRLIK 14, SEKTOR_ROTASYONU 36

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: KAP PDF ozetleri (son 2026-12-17 12:57)
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: KAP arsivi: BAYAT_YA_DA_YOK (son gun None)
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: Gelecek haftanin tek seferlik olaylari girilmemis (yalniz kurallar var)
- Erişilemeyen: arastirma/haber: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Erişilemeyen: arastirma/kuresel_gorunum: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Hedef/fiyat oranı tuhaf: MGROS Tacirler Yatırım 2026-12-22 (oran 2.23)
- Hedef/fiyat oranı tuhaf: SAHOL Tacirler Yatırım 2026-12-22 (oran 2.35)
- Hedef/fiyat oranı tuhaf: ASTOR Tacirler Yatırım 2026-12-22 (oran 2.51)
- Hedef/fiyat oranı tuhaf: RGYAS Gedik Yatırım 2026-12-22 (oran 2.24)
- Hedef/fiyat oranı tuhaf: TURSG İş Yatırım 2026-12-18 (oran 2.3)

Gözlem amaçlıdır, tavsiye değildir.
