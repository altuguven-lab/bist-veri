# Akşam denetimi — 2026-12-04 (üretim 2026-12-05 16:33 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'OK': 46}

- Sorun yok.

## (b) Başarısız çalışmalar (5)

- 22:50 Risk ve Saglik Paketi (schedule): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47412505256)
- 10:56 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47293243191)
- 10:27 Testler (push): test / Workflow yazma denetimi (ayni dosyaya farkli grupla yazan workflow varsa hata) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47289351281)
- 10:25 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47289113739)
- 10:23 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/47288772400)

Bilgi: schedule / workflow_run çalışmaları: Aksam Denetimi (schedule) 1, Arastirma Akisi (schedule) 2, Açığa Satış Topla (schedule) 2, BIST Veri Guncelleme (schedule) 2, Bilanco Takvimi (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H12 P4 Hacimli (schedule) 2, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 2, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 2, KAP PDF Ozet (schedule) 1, Kopru Sessizlik Izleyici (schedule) 1, Kuresel Gosterge (schedule) 2, Kurum Taramasi (schedule) 2, Makro Guncel Durum (workflow_run) 3, Risk ve Saglik Paketi (schedule) 2, Sabah Veri Paketi (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 1, TCMB Yayin Takibi (schedule) 2, TV Arsiv Birlestir (schedule) 2, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Haber (schedule) 4, Yabanci Oran Arsiv (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri: Pipedream TV sinyal 106, Cloudflare yedeği 1 commit / 2 kayıt (0 normal), Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '04.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 88 (GUNLUK_OZET hariç), IC_STOP 1, P3_HACIM_BEKLE 17, P3_RADAR 3, P3_SKOR_AL 1, P4_HAZIRLIK 36, SEKTOR_ROTASYONU 29, TASIMA 1
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (101 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat dosya yok.
- Erişilemeyen: duzenleme takvimi kredili_ozkaynak_esnekligi_bitis: 2026-12-31 - birincil kaynakla teyit edilmedi
- Erişilemeyen: duzenleme takvimi fon_portfoy_siniri_tam_uyum: 2026-12-31 - birincil kaynakla teyit edilmedi
- Erişilemeyen: TÜİK takvimi (Actions): durum KESIF (ayristirici kesif asamasinda)
- Hedef/fiyat oranı tuhaf: DOAS Deniz Yatırım 2026-12-03 (oran 2.3)
- Hedef/fiyat oranı tuhaf: DOAS Gedik Yatırım 2026-12-02 (oran 2.33)
- Hedef/fiyat oranı tuhaf: FROTO Gedik Yatırım 2026-12-02 (oran 2.49)
- Hedef/fiyat oranı tuhaf: ARCLK Gedik Yatırım 2026-12-01 (oran 2.25)
- Hedef/fiyat oranı tuhaf: TSKB İş Yatırım 2026-12-01 (oran 2.24)
- Hedef/fiyat oranı tuhaf: SOKM Garanti BBVA Yatırım 2026-11-30 (oran 2.49)
- Hedef/fiyat oranı tuhaf: LMKDC Garanti BBVA Yatırım 2026-11-30 (oran 2.82)
- Hedef/fiyat oranı tuhaf: EKGYO Garanti BBVA Yatırım 2026-11-30 (oran 2.74)
- Hedef/fiyat oranı tuhaf: RGYAS Garanti BBVA Yatırım 2026-11-30 (oran 2.62)
- Hedef/fiyat oranı tuhaf: ULKER Deniz Yatırım 2026-11-27 (oran 2.26)

Gözlem amaçlıdır, tavsiye değildir.
