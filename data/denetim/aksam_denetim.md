# Akşam denetimi — 2026-12-16 (üretim 2026-12-16 19:57 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'BEKLIYOR': 3, 'CALISIYOR': 1, 'OK': 42}

- 19:56 aksam_denetim_tetikle → Aksam Denetimi: **CALISIYOR** (in_progress, 19:57) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49852661713)

## (b) Başarısız çalışmalar (7)

- 17:07 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49815480598)
- 17:06 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49815316923)
- 16:58 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49813783564)
- 16:43 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49810812574)
- 14:57 Kesif Fon Evreni (workflow_dispatch): kesif / Commit [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49790972197)
- 11:04 Makro Akim Reel (workflow_dispatch): cek / Commit [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49749644390)
- 05:33 Risk ve Saglik Paketi (schedule): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/49702577464)

Bilgi: schedule / workflow_run çalışmaları: Aday tablosu (schedule) 1, Aksam Denetimi (schedule) 3, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 4, Açığa Satış Topla (schedule) 2, BIST Resmi Veri (schedule) 1, BIST Veri Guncelleme (schedule) 1, Bilanco Takvimi (schedule) 2, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H4 Golge Izleme (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 1, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 2, KAP Finansal Rapor Tarihleri (schedule) 1, KAP PDF Ozet (schedule) 1, Konsensus Topla (schedule) 1, Kopru Nabiz (schedule) 1, Kopru Sessizlik Izleyici (schedule) 3, Kopru oz testi (schedule) 1, Kuresel Gosterge (schedule) 3, Kurum Taramasi (schedule) 4, Makro Akim Reel (schedule) 1, Makro Guncel Durum (workflow_run) 7, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 1, Senaryo Esik Kontrolu (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 5, TCMB Yayin Takibi (schedule) 3, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 3, Yabanci Oran Arsiv (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF 29 commit / 141 kayıt, Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '16.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 109 (GUNLUK_OZET hariç), IC_STOP 8, P2_ADAY 1, P3_HACIM_BEKLE 16, P3_RADAR 1, P3_SKOR_AL 2, P4_HAZIRLIK 25, SEKTOR_ROTASYONU 55, TASIMA 1
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (112 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat dosya yok.
- Açık çelişki: MAVI hedef (Ak Yatırım): 51.0 TL (2026-12-11), 63.0 TL (2026-12-11) ↔ ayni kurum, 7 gun
- Açık çelişki: MAVI hedef (İş Yatırım): 57.0 TL (2026-12-10), 57.14 TL (2026-12-10) ↔ ayni kurum, 7 gun
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-17 ECB para politikasi karari (toplanti 16-17.12) - birincil kaynakla teyit edilmedi
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-17 TCMB PPK toplanti ozeti - birincil kaynakla teyit edilmedi
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: Gelecek haftanin tek seferlik olaylari girilmemis (yalniz kurallar var)
- Erişilemeyen: arastirma/kurum_yayin_sayfalari: BOS
- Hedef/fiyat oranı tuhaf: MGROS İş Yatırım 2026-12-15 (oran 2.35)
- Hedef/fiyat oranı tuhaf: SOKM İş Yatırım 2026-12-15 (oran 2.7)
- Hedef/fiyat oranı tuhaf: MAVI Ak Yatırım 2026-12-11 (oran 2.4)
- Hedef/fiyat oranı tuhaf: AKGRT Deniz Yatırım 2026-12-11 (oran 2.51)
- Hedef/fiyat oranı tuhaf: ANSGR Deniz Yatırım 2026-12-11 (oran 2.33)
- Hedef/fiyat oranı tuhaf: ANHYT Deniz Yatırım 2026-12-11 (oran 2.25)
- Hedef/fiyat oranı tuhaf: MAVI Ziraat Yatırım 2026-12-10 (oran 2.58)
- Hedef/fiyat oranı tuhaf: MAVI Deniz Yatırım 2026-12-10 (oran 2.4)
- Hedef/fiyat oranı tuhaf: MGROS J. P. Morgan 2026-12-10 (oran 2.52)
- Hedef/fiyat oranı tuhaf: SOKM J. P. Morgan 2026-12-10 (oran 2.28)
- Hedef/fiyat oranı tuhaf: MAVI Gedik Yatırım 2026-12-10 (oran 2.41)

Gözlem amaçlıdır, tavsiye değildir.
