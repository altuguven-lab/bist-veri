# Akşam denetimi — 2026-12-29 (üretim 2026-12-30 15:03 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'OK': 49}

- Sorun yok.

## (b) Başarısız çalışmalar (1)

- 15:19 E-posta Denemesi (workflow_dispatch): deneme / Bilerek basarisiz bitir [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/52519211942)

Bilgi: schedule / workflow_run çalışmaları: Aday tablosu (schedule) 1, Aksam Denetimi (schedule) 2, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 3, Açığa Satış Topla (schedule) 2, BIST Resmi Veri (schedule) 1, BIST Veri Guncelleme (schedule) 1, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H16 Alarm Rejim (schedule) 1, H4 Golge Izleme (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 3, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 1, KAP PDF Ozet (schedule) 1, KAP ikincil (schedule) 3, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 1, Kopru Sessizlik Izleyici (schedule) 3, Kopru oz testi (schedule) 1, Kuresel Gosterge (schedule) 4, Kurum Taramasi (schedule) 3, Makro Akim Reel (schedule) 2, Makro Guncel Durum (workflow_run) 6, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 1, Senaryo Esik Kontrolu (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 4, TCMB Yayin Takibi (schedule) 4, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 4, Yabanci Oran Arsiv (schedule) 1, Yakalama orani (schedule) 1, Yatirilabilir referans (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 34 commit / 218 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '29.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 186 (GUNLUK_OZET hariç), EKLEME_ADAYI 1, IC_STOP 22, P2_ADAY 16, P3_HACIM_BEKLE 48, P3_RADAR 17, P3_SKOR_AL 20, P4_HAZIRLIK 53, TASIMA 9

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: KAP PDF ozetleri (son 2026-12-17 12:57)
- Bayat/yok: Takvim (takvim.json) (son 2026-12-21 00:00)
- Erişilemeyen: kurum_taramasi/tspb: robots.txt izin vermiyor
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: tspb: ERISILEMEDI (robots.txt izin vermiyor)
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: KAP arsivi: BAYAT_YA_DA_YOK (son gun None)
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-31 Stopaj kurallarinin bitisi (Resmi Gazete karari bekleniyor) - birincil kaynakla teyit edilmedi
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: Gelecek haftanin tek seferlik olaylari girilmemis (yalniz kurallar var)
- Erişilemeyen: arastirma/haber: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Erişilemeyen: arastirma/kurum_yayin_sayfalari: BOS
- Erişilemeyen: arastirma/kuresel_gorunum: ROBOTS news.google.com YASAK: robots.txt bu yolu yasakliyor - istek atilmadi
- Hedef/fiyat oranı tuhaf: MAVI Yatırım Finansman 2026-12-30 (oran 2.27)
- Hedef/fiyat oranı tuhaf: MGROS Yatırım Finansman 2026-12-30 (oran 2.35)
- Hedef/fiyat oranı tuhaf: OZKGY Yatırım Finansman 2026-12-30 (oran 2.24)
- Hedef/fiyat oranı tuhaf: ARCLK Yatırım Finansman 2026-12-30 (oran 2.31)
- Hedef/fiyat oranı tuhaf: YATAS Yatırım Finansman 2026-12-30 (oran 2.27)
- Hedef/fiyat oranı tuhaf: TRCAS Yatırım Finansman 2026-12-30 (oran 2.63)

Gözlem amaçlıdır, tavsiye değildir.
