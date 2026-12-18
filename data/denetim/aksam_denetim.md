# Akşam denetimi — 2026-12-17 (üretim 2026-12-18 13:41 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'OK': 46}

- Sorun yok.

## (b) Başarısız çalışmalar (2)

- 03:54 Haber Akisi Guncelle (schedule): haber / Commit ve push [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49945675056)
- 01:45 Kurum Taramasi (repository_dispatch): tara / Commit [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49924113355)

Bilgi: schedule / workflow_run çalışmaları: Aday tablosu (schedule) 1, Aksam Denetimi (schedule) 3, Alarm Karnesi (schedule) 2, Arastirma Akisi (schedule) 4, Açığa Satış Topla (schedule) 3, BIST Resmi Veri (schedule) 2, BIST Veri Guncelleme (schedule) 2, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 2, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H16 Alarm Rejim (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 4, IP8 gunluk sinyal arsivi (schedule) 2, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, KAP PDF Ozet (schedule) 1, KAP ikincil (schedule) 1, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 2, Kopru Sessizlik Izleyici (schedule) 5, Kopru oz testi (schedule) 1, Kuresel Gosterge (schedule) 4, Kurum Taramasi (schedule) 4, Makro Akim Reel (schedule) 2, Makro Guncel Durum (workflow_run) 5, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 3, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 2, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 2, Senaryo Esik Kontrolu (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 3, TCMB Yayin Takibi (schedule) 4, TV Arsiv Birlestir (schedule) 2, VIOP Hisse Vadeli Özet (schedule) 3, Veri Arsivi Gunluk (schedule) 2, Veri Arsivi Haber (schedule) 6, Yabanci Oran Arsiv (schedule) 1, Yakalama orani (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 34 commit / 209 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '17.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 177 (GUNLUK_OZET hariç), ACIL_CIK 1, IC_STOP 14, P2_ADAY 7, P3_HACIM_BEKLE 54, P3_RADAR 14, P3_SKOR_AL 13, P4_HAZIRLIK 67, SEKTOR_ROTASYONU 3, TASIMA 4
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (114 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat dosya yok.
- Erişilemeyen: TCMB faiz tablosu bir_hafta_repo (Actions): robots.txt izin vermiyor ya da okunamadi
- Erişilemeyen: TCMB faiz tablosu gecelik (Actions): robots.txt izin vermiyor ya da okunamadi
- Erişilemeyen: TCMB faiz tablosu gec_likidite_penceresi (Actions): robots.txt izin vermiyor ya da okunamadi
- Erişilemeyen: TCMB faiz tablosu reeskont_avans (Actions): robots.txt izin vermiyor ya da okunamadi
- Erişilemeyen: TÜİK takvimi (Actions): durum KESIF (ayristirici kesif asamasinda)
- Hedef/fiyat oranı tuhaf: RGYAS Garanti BBVA Yatırım 2026-12-17 (oran 2.6)
- Hedef/fiyat oranı tuhaf: EKGYO Garanti BBVA Yatırım 2026-12-17 (oran 2.83)
- Hedef/fiyat oranı tuhaf: TURSG İş Yatırım 2026-12-17 (oran 2.31)
- Hedef/fiyat oranı tuhaf: KOTON İş Yatırım 2026-12-17 (oran 2.42)
- Hedef/fiyat oranı tuhaf: HTTBT İş Yatırım 2026-12-17 (oran 2.25)
- Hedef/fiyat oranı tuhaf: SAHOL İş Yatırım 2026-12-17 (oran 2.33)
- Hedef/fiyat oranı tuhaf: MGROS İş Yatırım 2026-12-15 (oran 2.31)
- Hedef/fiyat oranı tuhaf: SOKM İş Yatırım 2026-12-15 (oran 2.68)
- Hedef/fiyat oranı tuhaf: MAVI Ak Yatırım 2026-12-11 (oran 2.34)
- Hedef/fiyat oranı tuhaf: AKGRT Deniz Yatırım 2026-12-11 (oran 2.51)
- Hedef/fiyat oranı tuhaf: ANSGR Deniz Yatırım 2026-12-11 (oran 2.35)
- Hedef/fiyat oranı tuhaf: ANHYT Deniz Yatırım 2026-12-11 (oran 2.22)

Gözlem amaçlıdır, tavsiye değildir.
