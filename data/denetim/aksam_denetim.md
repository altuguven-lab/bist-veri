# Akşam denetimi — 2026-12-02 (üretim 2026-12-02 20:04 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'BEKLIYOR': 2, 'EKSIK': 9, 'OK': 33}

- 19:20 veri_arsivi_tetikle → Veri Arsivi Gunluk: **EKSIK**
- 19:30 bist_resmi_tetikle → BIST Resmi Veri: **EKSIK**
- 19:30 ip8_arsiv_tetikle → IP8 gunluk sinyal arsivi: **EKSIK**
- 19:32 sqz_tetikle → SQZ Skoru (VIOP Sikisma Radari): **EKSIK**
- 19:34 viop_hisse_tetikle → VIOP Hisse Vadeli Özet: **EKSIK**
- 19:40 alarm_karne_tetikle → Alarm Karnesi: **EKSIK**
- 19:42 aciga_satis_tetikle → Açığa Satış Topla: **EKSIK**
- 19:50 kopru_sessizlik_tetikle → Kopru Sessizlik Izleyici: **EKSIK**
- 19:56 aksam_denetim_tetikle → Aksam Denetimi: **EKSIK**

## (b) Başarısız çalışmalar (1)

- 12:27 TCMB Yayin Takibi (schedule): topla / Topla [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/46851134562)

Bilgi: schedule / workflow_run çalışmaları: Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 3, Açığa Satış Topla (schedule) 2, BIST Resmi Veri (schedule) 1, BIST Veri Guncelleme (schedule) 1, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, Gunluk Gozlem Cetveli (schedule) 1, H4 Golge Izleme (schedule) 1, H5 Alarm Filtresi (schedule) 1, H6 Golge Izleme (schedule) 1, Haber Akisi Guncelle (schedule) 1, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP PDF Ozet (schedule) 1, Konsensus Topla (schedule) 1, Kopru Sessizlik Izleyici (schedule) 3, Kuresel Gosterge (schedule) 3, Kurum Taramasi (schedule) 2, Makro Akim Reel (schedule) 1, Makro Guncel Durum (workflow_run) 4, Risk ve Saglik Paketi (schedule) 1, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Sabah Veri Paketi (schedule) 1, Seans Kapanisi Paketi (schedule) 1, TCMB EVDS Veri (schedule) 1, TCMB EVDS Veri (workflow_run) 2, TCMB Yayin Takibi (schedule) 3, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 2, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 2, Yabanci Oran Arsiv (schedule) 1

## (c) Köprü ve alarmlar

- Köprü commit'leri: Pipedream TV sinyal 132, Cloudflare yedeği 0 commit / 0 kayıt (0 normal), Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '02.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 124 (GUNLUK_OZET hariç), IC_STOP 9, P2_ADAY 3, P2_DIP_DONUS 1, P3_HACIM_BEKLE 32, P3_RADAR 14, P3_SKOR_AL 7, P4_HAZIRLIK 31, SEKTOR_ROTASYONU 24, TASIMA 3
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (98 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat dosya yok.
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-02 ABD ADP istihdam (Kasim) - birincil kaynakla teyit edilmedi
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-03 TUIK TUFE ve Yi-UFE (Kasim) - birincil kaynakla teyit edilmedi
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-03 TUIK TUFE (tahmini tarih) - birincil kaynakla teyit edilmedi
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-03 ABD ISM Hizmet PMI (Kasim) - birincil kaynakla teyit edilmedi
- Erişilemeyen: bilanco EKGYO 2026Q3: yasal son tarih 2026-11-09 gecti, KAP arsivinde aciklama yok
- Erişilemeyen: TÜİK takvimi (Actions): durum KESIF (ayristirici kesif asamasinda)
- Hedef/fiyat oranı tuhaf: DOAS Gedik Yatırım 2026-12-02 (oran 2.23)
- Hedef/fiyat oranı tuhaf: FROTO Gedik Yatırım 2026-12-02 (oran 2.42)
- Hedef/fiyat oranı tuhaf: SOKM Garanti BBVA Yatırım 2026-11-30 (oran 2.45)
- Hedef/fiyat oranı tuhaf: LMKDC Garanti BBVA Yatırım 2026-11-30 (oran 2.68)
- Hedef/fiyat oranı tuhaf: EKGYO Garanti BBVA Yatırım 2026-11-30 (oran 2.65)
- Hedef/fiyat oranı tuhaf: RGYAS Garanti BBVA Yatırım 2026-11-30 (oran 2.56)
- Bilanço son tarihi geçmiş, açıklama yok: [('EKGYO', '2026Q3')]

Gözlem amaçlıdır, tavsiye değildir.
