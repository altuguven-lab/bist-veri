# Akşam denetimi — 2026-12-07 (üretim 2026-12-07 19:57 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'BEKLIYOR': 2, 'CALISIYOR': 1, 'HATA': 3, 'OK': 38}

- 09:04 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 09:05) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47761018484)
- 14:36 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 14:37) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47811864964)
- 18:44 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 18:45) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47857870308)
- 19:56 aksam_denetim_tetikle → Aksam Denetimi: **CALISIYOR** (in_progress, 19:57) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47872723548)

## (b) Başarısız çalışmalar (6)

- 18:45 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47857870308)
- 15:29 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47820670898)
- 15:05 Paket83 Olcum (workflow_dispatch): olc / Alarm etiketi [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47816428242)
- 14:53 Paket83 Olcum (workflow_dispatch): olc / Alarm etiketi [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47814599701)
- 14:37 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47811864964)
- 09:05 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47761018484)

Bilgi: schedule / workflow_run çalışmaları: Deger Tarama (workflow_run) 1, Faktor Portfoyu (schedule) 1, Haber Akisi Guncelle (schedule) 3, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, Makro Guncel Durum (workflow_run) 2, Paket83 Olcum (workflow_run) 1, TCMB EVDS Veri (workflow_run) 1, Temel Veri Topla (schedule) 1, Veri Arsivi Haber (schedule) 2

## (c) Köprü ve alarmlar

- Köprü commit'leri: Pipedream TV sinyal 0, Cloudflare yedeği 25 commit / 100 kayıt (0 normal), Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '07.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 68 (GUNLUK_OZET hariç), IC_STOP 5, P2_ADAY 2, P3_HACIM_BEKLE 10, P3_RADAR 1, P4_HAZIRLIK 10, SEKTOR_ROTASYONU 39, TASIMA 1
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (103 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat/yok: Endeks/kur (Yahoo) (son 2026-12-04 18:44)
- Erişilemeyen: duzenleme takvimi kredili_ozkaynak_esnekligi_bitis: 2026-12-31 - birincil kaynakla teyit edilmedi
- Erişilemeyen: duzenleme takvimi fon_portfoy_siniri_tam_uyum: 2026-12-31 - birincil kaynakla teyit edilmedi
- Hedef/fiyat oranı tuhaf: DOAS Deniz Yatırım 2026-12-03 (oran 2.35)
- Hedef/fiyat oranı tuhaf: DOAS Gedik Yatırım 2026-12-02 (oran 2.38)
- Hedef/fiyat oranı tuhaf: FROTO Gedik Yatırım 2026-12-02 (oran 2.56)
- Hedef/fiyat oranı tuhaf: ARCLK Gedik Yatırım 2026-12-01 (oran 2.32)
- Hedef/fiyat oranı tuhaf: TSKB İş Yatırım 2026-12-01 (oran 2.3)
- Hedef/fiyat oranı tuhaf: MGROS Garanti BBVA Yatırım 2026-11-30 (oran 2.21)
- Hedef/fiyat oranı tuhaf: SOKM Garanti BBVA Yatırım 2026-11-30 (oran 2.54)
- Hedef/fiyat oranı tuhaf: LMKDC Garanti BBVA Yatırım 2026-11-30 (oran 2.87)
- Hedef/fiyat oranı tuhaf: EKGYO Garanti BBVA Yatırım 2026-11-30 (oran 2.79)
- Hedef/fiyat oranı tuhaf: RGYAS Garanti BBVA Yatırım 2026-11-30 (oran 2.69)

Gözlem amaçlıdır, tavsiye değildir.
