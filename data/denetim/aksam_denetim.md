# Akşam denetimi — 2026-12-11 (üretim 2026-12-11 19:57 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'BEKLIYOR': 3, 'CALISIYOR': 1, 'HATA': 1, 'OK': 42}

- 09:10 h6_golge_tetikle → H6 Golge Izleme: **HATA** (failure, 09:11) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48726296869)
- 19:56 aksam_denetim_tetikle → Aksam Denetimi: **CALISIYOR** (in_progress, 19:57) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48830723684)

## (b) Başarısız çalışmalar (3)

- 15:34 A4 PIT (workflow_dispatch): olc / Yayinla [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48783640655)
- 09:11 H6 Golge Izleme (repository_dispatch): golge / H6 golge [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48726296869)
- 02:31 H6 Golge Izleme (schedule): golge / H6 golge [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48673199328)

Bilgi: schedule / workflow_run çalışmaları: Aksam Denetimi (schedule) 1, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 3, Açığa Satış Topla (schedule) 2, BIST Resmi Veri (schedule) 1, BIST Veri Guncelleme (schedule) 1, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 2, IP8 gunluk sinyal arsivi (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 1, KAP PDF Ozet (schedule) 1, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 1, Kopru Sessizlik Izleyici (schedule) 3, Kuresel Gosterge (schedule) 3, Kurum Taramasi (schedule) 3, Makro Akim Reel (schedule) 1, Makro Guncel Durum (workflow_run) 4, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 2, TCMB Yayin Takibi (schedule) 3, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 2, Yabanci Oran Arsiv (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 33 commit / 154 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '11.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 122 (GUNLUK_OZET hariç), IC_STOP 7, P2_ADAY 4, P3_HACIM_BEKLE 19, P3_RADAR 6, P3_SKOR_AL 1, P4_HAZIRLIK 34, SEKTOR_ROTASYONU 48, TASIMA 3
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (107 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: Takvim (takvim.json) (son 2026-12-01 12:00)
- Açık çelişki: MAVI hedef (Ak Yatırım): 63.0 TL (2026-12-11), 51.0 TL (2026-12-11) ↔ ayni kurum, 7 gun
- Açık çelişki: MAVI hedef (İş Yatırım): 57.14 TL (2026-12-10), 57.0 TL (2026-12-10) ↔ ayni kurum, 7 gun
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: Gelecek haftanin tek seferlik olaylari girilmemis (yalniz kurallar var)
- Hedef/fiyat oranı tuhaf: MAVI Ak Yatırım 2026-12-11 (oran 2.33)
- Hedef/fiyat oranı tuhaf: AKGRT Deniz Yatırım 2026-12-11 (oran 2.5)
- Hedef/fiyat oranı tuhaf: ANSGR Deniz Yatırım 2026-12-11 (oran 2.43)
- Hedef/fiyat oranı tuhaf: ANHYT Deniz Yatırım 2026-12-11 (oran 2.32)
- Hedef/fiyat oranı tuhaf: MAVI Ziraat Yatırım 2026-12-10 (oran 2.5)
- Hedef/fiyat oranı tuhaf: MAVI Deniz Yatırım 2026-12-10 (oran 2.33)
- Hedef/fiyat oranı tuhaf: MGROS J. P. Morgan 2026-12-10 (oran 2.56)
- Hedef/fiyat oranı tuhaf: SOKM J. P. Morgan 2026-12-10 (oran 2.32)
- Hedef/fiyat oranı tuhaf: MAVI Gedik Yatırım 2026-12-10 (oran 2.34)

Gözlem amaçlıdır, tavsiye değildir.
