# Akşam denetimi — 2026-12-08 (üretim 2026-12-08 19:57 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'BEKLIYOR': 2, 'CALISIYOR': 1, 'HATA': 3, 'OK': 38}

- 09:04 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 09:05) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47999281251)
- 14:36 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 14:37) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48051485883)
- 18:44 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 18:45) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48097367532)
- 19:56 aksam_denetim_tetikle → Aksam Denetimi: **CALISIYOR** (in_progress, 19:57) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48112266534)

## (b) Başarısız çalışmalar (3)

- 18:45 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48097367532)
- 14:37 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48051485883)
- 09:05 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47999281251)

Bilgi: schedule / workflow_run çalışmaları: Aksam Denetimi (schedule) 2, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 2, Açığa Satış Topla (schedule) 1, BIST Resmi Veri (schedule) 1, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Faktor Portfoyu (schedule) 1, H12 P4 Hacimli (schedule) 1, H5 Alarm Filtresi (schedule) 1, Haber Akisi Guncelle (schedule) 2, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 1, Konsensus Topla (schedule) 1, Kopru Sessizlik Izleyici (schedule) 2, Kuresel Gosterge (schedule) 2, Kurum Taramasi (schedule) 2, Makro Akim Reel (schedule) 1, Makro Guncel Durum (workflow_run) 3, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Seans Kapanisi Paketi (schedule) 1, TCMB EVDS Veri (workflow_run) 2, TCMB Yayin Takibi (schedule) 2, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 1, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 2

## (c) Köprü ve alarmlar

- Köprü commit'leri: Pipedream TV sinyal 0, Cloudflare yedeği 24 commit / 118 kayıt (0 normal), Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '08.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 86 (GUNLUK_OZET hariç), IC_STOP 1, P3_HACIM_BEKLE 11, P3_RADAR 1, P4_HAZIRLIK 24, SEKTOR_ROTASYONU 49
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (104 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat dosya yok.
- Hedef/fiyat oranı tuhaf: DOAS Deniz Yatırım 2026-12-03 (oran 2.38)
- Hedef/fiyat oranı tuhaf: DOAS Gedik Yatırım 2026-12-02 (oran 2.41)
- Hedef/fiyat oranı tuhaf: FROTO Gedik Yatırım 2026-12-02 (oran 2.6)
- Hedef/fiyat oranı tuhaf: ARCLK Gedik Yatırım 2026-12-01 (oran 2.33)
- Hedef/fiyat oranı tuhaf: TSKB İş Yatırım 2026-12-01 (oran 2.31)

Gözlem amaçlıdır, tavsiye değildir.
