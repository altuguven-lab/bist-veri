# Akşam denetimi — 2026-12-15 (üretim 2026-12-16 03:35 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'OK': 46}

- Sorun yok.

## (b) Başarısız çalışmalar (1)

- 01:31 BIST100 Uyelik Geri (schedule): kur / config/bist100_uyeler.txt uret ve teyit et (09.12 paket104) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49409433221)

Bilgi: schedule / workflow_run çalışmaları: Aday tablosu (schedule) 1, Aksam Denetimi (schedule) 1, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 3, Açığa Satış Topla (schedule) 1, BIST Resmi Veri (schedule) 1, BIST Veri Guncelleme (schedule) 1, BIST100 Tarama (workflow_run) 1, BIST100 Uyelik Geri (schedule) 1, Bilanco Takvimi (schedule) 1, Deger Tarama (workflow_run) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Endeks KAP Topla (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 2, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 1, KAP PDF Ozet (schedule) 1, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 1, Kopru Sessizlik Izleyici (schedule) 2, Kopru oz testi (schedule) 1, Kuresel Gosterge (schedule) 3, Kurum Taramasi (schedule) 3, Makro Akim Reel (schedule) 1, Makro Guncel Durum (workflow_run) 5, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, Pazartesi Paketi (schedule) 1, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 1, Senaryo Esik Kontrolu (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 3, TCMB Yayin Takibi (schedule) 3, TV Arsiv Birlestir (schedule) 1, Temel Veri Topla (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 1, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 2, Yabanci Oran Arsiv (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 32 commit / 180 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '15.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 148 (GUNLUK_OZET hariç), IC_STOP 20, P2_ADAY 5, P3_HACIM_BEKLE 30, P3_RADAR 7, P3_SKOR_AL 5, P4_HAZIRLIK 43, SEKTOR_ROTASYONU 32, TASIMA 6
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (111 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: TCMB yayin akisi (son 2026-12-15 17:22)
- Bayat/yok: TCMB duyuru metinleri (son 2026-12-15 17:22)
- Bayat/yok: TCMB PPK karar gecmisi (son 2026-12-15 17:22)
- Açık çelişki: MAVI hedef (Ak Yatırım): 63.0 TL (2026-12-11), 51.0 TL (2026-12-11) ↔ ayni kurum, 7 gun
- Açık çelişki: MAVI hedef (İş Yatırım): 57.0 TL (2026-12-10), 57.14 TL (2026-12-10) ↔ ayni kurum, 7 gun
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-17 ECB para politikasi karari (toplanti 16-17.12) - birincil kaynakla teyit edilmedi
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-17 TCMB PPK toplanti ozeti - birincil kaynakla teyit edilmedi
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: Gelecek haftanin tek seferlik olaylari girilmemis (yalniz kurallar var)
- Hedef/fiyat oranı tuhaf: MGROS İş Yatırım 2026-12-15 (oran 2.28)
- Hedef/fiyat oranı tuhaf: SOKM İş Yatırım 2026-12-15 (oran 2.6)
- Hedef/fiyat oranı tuhaf: MAVI Ak Yatırım 2026-12-11 (oran 2.4)
- Hedef/fiyat oranı tuhaf: AKGRT Deniz Yatırım 2026-12-11 (oran 2.48)
- Hedef/fiyat oranı tuhaf: ANSGR Deniz Yatırım 2026-12-11 (oran 2.37)
- Hedef/fiyat oranı tuhaf: ANHYT Deniz Yatırım 2026-12-11 (oran 2.27)
- Hedef/fiyat oranı tuhaf: MAVI Ziraat Yatırım 2026-12-10 (oran 2.57)
- Hedef/fiyat oranı tuhaf: MAVI Deniz Yatırım 2026-12-10 (oran 2.4)
- Hedef/fiyat oranı tuhaf: MGROS J. P. Morgan 2026-12-10 (oran 2.45)
- Hedef/fiyat oranı tuhaf: MAVI Gedik Yatırım 2026-12-10 (oran 2.4)

Gözlem amaçlıdır, tavsiye değildir.
