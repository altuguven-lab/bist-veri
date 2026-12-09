# Akşam denetimi — 2026-12-08 (üretim 2026-12-09 05:11 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'HATA': 3, 'OK': 41}

- 09:04 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 09:05) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47999281251)
- 14:36 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 14:37) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48051485883)
- 18:44 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 18:45) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48097367532)

## (b) Başarısız çalışmalar (4)

- 21:56 Risk ve Saglik Paketi (schedule): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48136239640)
- 18:45 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48097367532)
- 14:37 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48051485883)
- 09:05 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47999281251)

Bilgi: schedule / workflow_run çalışmaları: Aksam Denetimi (schedule) 2, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 3, Açığa Satış Topla (schedule) 2, BIST Resmi Veri (schedule) 1, BIST Veri Guncelleme (schedule) 1, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Faktor Portfoyu (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 1, H4 Golge Izleme (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 2, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 1, KAP PDF Ozet (schedule) 1, Konsensus Topla (schedule) 1, Kopru Sessizlik Izleyici (schedule) 3, Kuresel Gosterge (schedule) 4, Kurum Taramasi (schedule) 3, Makro Akim Reel (schedule) 1, Makro Guncel Durum (workflow_run) 4, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 2, TCMB Yayin Takibi (schedule) 3, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 3, Yabanci Oran Arsiv (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri: Pipedream TV sinyal 0, Cloudflare yedeği 24 commit / 118 kayıt (0 normal), Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '08.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 86 (GUNLUK_OZET hariç), IC_STOP 1, P3_HACIM_BEKLE 11, P3_RADAR 1, P4_HAZIRLIK 24, SEKTOR_ROTASYONU 49
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (104 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat dosya yok.
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-10 TCMB PPK faiz karari - birincil kaynakla teyit edilmedi
- Erişilemeyen: TÜİK takvimi (Actions): durum KESIF (ayristirici kesif asamasinda)
- Hedef/fiyat oranı tuhaf: DOAS Deniz Yatırım 2026-12-03 (oran 2.38)
- Hedef/fiyat oranı tuhaf: DOAS Gedik Yatırım 2026-12-02 (oran 2.41)
- Hedef/fiyat oranı tuhaf: FROTO Gedik Yatırım 2026-12-02 (oran 2.6)

Gözlem amaçlıdır, tavsiye değildir.
