# Akşam denetimi — 2026-12-09 (üretim 2026-12-10 09:28 TR)

Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.

## (a) Cloudflare zamanlı tetikleri: {'HATA': 2, 'OK': 42}

- 09:04 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 09:05) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48240907275)
- 14:36 risk_saglik_tetikle → Risk ve Saglik Paketi: **HATA** (failure, 14:37) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48293190888)

## (b) Başarısız çalışmalar (16)

- 16:56 Testler (push): test / Workflow yazma denetimi (ayni dosyaya farkli grupla yazan workflow varsa hata) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48317944684)
- 16:08 Testler (push): test / Workflow yazma denetimi (ayni dosyaya farkli grupla yazan workflow varsa hata) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48308951156)
- 16:06 Testler (push): test / Workflow yazma denetimi (ayni dosyaya farkli grupla yazan workflow varsa hata) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48308588360)
- 15:53 Testler (push): test / Workflow yazma denetimi (ayni dosyaya farkli grupla yazan workflow varsa hata) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48306373382)
- 15:50 Testler (push): test / Workflow yazma denetimi (ayni dosyaya farkli grupla yazan workflow varsa hata) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48305806135)
- 15:38 Testler (push): test / Workflow yazma denetimi (ayni dosyaya farkli grupla yazan workflow varsa hata) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48303665875)
- 15:21 BIST100 Uyelik Geri (workflow_dispatch): kur / Commit [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48300798520)
- 15:21 Testler (push): test / Workflow yazma denetimi (ayni dosyaya farkli grupla yazan workflow varsa hata) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48300679352)
- 15:11 Testler (push): test / Workflow yazma denetimi (ayni dosyaya farkli grupla yazan workflow varsa hata) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48299083875)
- 14:53 Testler (push): test / Workflow yazma denetimi (ayni dosyaya farkli grupla yazan workflow varsa hata) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48295985311)
- 14:51 Testler (push): test / Kayit butunlugu (ileri donem ve deneme kayitlari yalniz eklenebilir; paket80) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48295585590)
- 14:37 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48293190888)
- 12:03 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48266823503)
- 12:02 Testler (push): test / Testler (tests/ - pytest.ini) [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48266673268)
- 11:12 Aday Sinyaller (workflow_dispatch): olc / Calistir [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48258761929)
- 09:05 Risk ve Saglik Paketi (repository_dispatch): saglik / Saglik kontrolu [çalışma](https://github.com/altuguven-lab/bist-veri/actions/runs/48240907275)

Bilgi: schedule / workflow_run çalışmaları: Aksam Denetimi (schedule) 2, Alarm Karnesi (schedule) 1, Arastirma Akisi (schedule) 3, Açığa Satış Topla (schedule) 2, BIST Resmi Veri (schedule) 1, Bilanco Takvimi (schedule) 1, Dusuk Teyit x Yuksek Hareket Gozlem (schedule) 1, H12 P4 Hacimli (schedule) 1, H5 Alarm Filtresi (schedule) 1, Haber Akisi Guncelle (schedule) 2, IP8 gunluk sinyal arsivi (schedule) 1, KAP Bildirim Guncelle (schedule) 1, KAP Finansal Rapor Tarihleri (schedule) 1, KAP PDF Ozet (schedule) 1, Konsensus Topla (schedule) 1, Kopru Sessizlik Izleyici (schedule) 2, Kuresel Gosterge (schedule) 1, Kurum Taramasi (schedule) 3, Makro Akim Reel (schedule) 1, Makro Guncel Durum (workflow_run) 3, Paket83 Olcum (schedule) 1, Paket83 Olcum (workflow_run) 2, SQZ Skoru (VIOP Sikisma Radari) (schedule) 1, Seans Kapanisi Paketi (schedule) 1, TCMB EVDS Veri (workflow_run) 2, TCMB Yayin Takibi (schedule) 2, TV Arsiv Birlestir (schedule) 1, VIOP Hisse Vadeli Özet (schedule) 1, Veri Arsivi Gunluk (schedule) 1, Veri Arsivi Haber (schedule) 3

## (c) Köprü ve alarmlar

- Köprü commit'leri: Pipedream TV sinyal 0, Cloudflare yedeği 31 commit / 148 kayıt (0 normal), Piyasa günlük CF 1
- GUNLUK_OZET kapsaması: {'durum': 'TAM', 'beklenen': 32, 'gelen': 32, 'eksik': [], 'ana_surum': 'v163.2', 'denetim_tr': '09.12 18:31'}
- Alarm sayımı (aylık arşiv, eventId tekil): 116 (GUNLUK_OZET hariç), ACIL_CIK 1, IC_STOP 8, P2_ADAY 6, P3_HACIM_BEKLE 35, P3_RADAR 5, P3_SKOR_AL 6, P4_HAZIRLIK 43, SEKTOR_ROTASYONU 9, TASIMA 3
- Portföy kaydı: son güncelleme 2026-08-26T06:50:00.787081+00:00 (105 gün) ⚠ 7 günden eski

## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)

- Bayat dosya yok.
- Açık çelişki: XU500 2026-12-09 resmi degisim: borsaistanbul.com %3.5543641988e-05 ↔ Yahoo yok
- Açık çelişki: XU100 2026-12-09 resmi degisim: borsaistanbul.com %-1.9700023215e-05 ↔ Yahoo %1.42 (son 10816.8398)
- Açık çelişki: XU030 2026-12-09 resmi degisim: borsaistanbul.com %-1.5506754575e-05 ↔ Yahoo %1.64 (son 13635.0703)
- Açık çelişki: XK100 2026-12-09 resmi degisim: borsaistanbul.com %9.491860932e-06 ↔ Yahoo yok
- Açık çelişki: XUTUM 2026-12-09 resmi degisim: borsaistanbul.com %3.3869737566e-05 ↔ Yahoo yok
- Açık çelişki: XTUMY 2026-12-09 resmi degisim: borsaistanbul.com %-8.441863717e-06 ↔ Yahoo yok
- Açık çelişki: XLBNK 2026-12-09 resmi degisim: borsaistanbul.com %-3.1947181078e-05 ↔ Yahoo yok
- Açık çelişki: XBLSM 2026-12-09 resmi degisim: borsaistanbul.com %2.8731867212e-05 ↔ Yahoo yok
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-10 TCMB PPK faiz karari - birincil kaynakla teyit edilmedi
- Erişilemeyen: kurum_taramasi/kontrol_edilemeyen: takvim: Gelecek haftanin tek seferlik olaylari girilmemis (yalniz kurallar var)
- Erişilemeyen: TÜİK takvimi (Actions): durum KESIF (ayristirici kesif asamasinda)
- Hedef/fiyat oranı tuhaf: DOAS Deniz Yatırım 2026-12-03 (oran 2.4)

Gözlem amaçlıdır, tavsiye değildir.
