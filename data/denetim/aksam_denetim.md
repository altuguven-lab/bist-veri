# Akşam denetimi — 2026-12-03 (üretim 2026-12-03 21:32 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'OK': 44}

- Sorun yok.

## (b) Başarısız çalışmalar (0)

- (yok)

Bilgi: schedule / workflow_run çalışmaları: Aksam Denetimi (schedule) 1, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 3, Açığa Satış Topla (schedule) 2, BIST Resmi Veri (schedule) 1, BIST Veri Guncelleme (schedule) 1, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Faktor Portfoyu (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 1, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP PDF Ozet (schedule) 1, Kopru Sessizlik Izleyici (schedule) 3, Kuresel Gosterge (schedule) 3, Kurum Taramasi (schedule) 2, Makro Akim Reel (schedule) 1, Makro Guncel Durum (workflow_run) 4, Risk Raporu (schedule) 1, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 2, TCMB Yayin Takibi (schedule) 3, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 1, Yabanci Oran Arsiv (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri: Pipedream TV sinyal 120, Cloudflare yedeği 0 commit / 0 kayıt (0 normal), Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '03.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 111 (GUNLUK_OZET hariç), ACIL_CIK 1, IC_STOP 14, P2_ADAY 1, P3_HACIM_BEKLE 25, P3_RADAR 5, P3_SKOR_AL 1, P4_HAZIRLIK 31, SEKTOR_ROTASYONU 31, TASIMA 2
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (99 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat dosya yok.
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-03 TUIK TUFE ve Yi-UFE (Kasim) - birincil kaynakla teyit edilmedi
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-03 TUIK TUFE (tahmini tarih) - birincil kaynakla teyit edilmedi
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-03 ABD ISM Hizmet PMI (Kasim) - birincil kaynakla teyit edilmedi
- Hedef/fiyat oranı tuhaf: DOAS Deniz Yatırım 2026-12-03 (oran 2.29)
- Hedef/fiyat oranı tuhaf: DOAS Gedik Yatırım 2026-12-02 (oran 2.32)
- Hedef/fiyat oranı tuhaf: FROTO Gedik Yatırım 2026-12-02 (oran 2.51)
- Hedef/fiyat oranı tuhaf: ARCLK Gedik Yatırım 2026-12-01 (oran 2.24)
- Hedef/fiyat oranı tuhaf: SOKM Garanti BBVA Yatırım 2026-11-30 (oran 2.45)
- Hedef/fiyat oranı tuhaf: LMKDC Garanti BBVA Yatırım 2026-11-30 (oran 2.77)
- Hedef/fiyat oranı tuhaf: EKGYO Garanti BBVA Yatırım 2026-11-30 (oran 2.73)
- Hedef/fiyat oranı tuhaf: RGYAS Garanti BBVA Yatırım 2026-11-30 (oran 2.62)
- Hedef/fiyat oranı tuhaf: ULKER Deniz Yatırım 2026-11-27 (oran 2.23)

Gözlem amaçlıdır, tavsiye değildir.
