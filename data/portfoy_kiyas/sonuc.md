# Portfoy kiyasi: XU030 + risk kurali <-> alarm sistemi

Uretim 2026-12-17T06:51 UTC | on kayit `353a13ceec5129a5` | kayit tarihi 2026-12-03

Salt olcum, tavsiye degildir, emir uretmez. Kurallar ON_KAYIT_PORTFOY_KIYAS.md'de.

## Asama A (gecmis, betimleyici)

| Portfoy | Seans | Islem | Toplam % | Maks dusus % | Yillik % | Vol % | CVaR5 % | Getiri/vol | Isabet % |
|---|---|---|---|---|---|---|---|---|---|
| P0 | 104 | - | -17.12 | -22.52 | -36.56 | 26.72 | -3.517 | -1.57 | - |
| P1 | 104 | - | -15.65 | -21.11 | -33.79 | 25.26 | -3.294 | -1.51 | - |
| P2a | 104 | 60 | 2.18 | -3.06 | 5.36 | 8.76 | -1.043 | 0.64 | 35.0 |
| P2b | 104 | 19 | 10.22 | -3.65 | 26.59 | 3.49 | -0.663 | 6.77 | 31.6 |

- Plasebo P2a: gercek %2.18 | plasebo medyan %4.645 (%5-%95: -0.258 / 10.177) | p=0.797 (n=1000)
- Plasebo P2b: gercek %10.219 | plasebo medyan %10.466 (%5-%95: 8.41 / 12.671) | p=0.579 (n=1000)

### Karar tablosu (bilgi; hukmu degistirmez)

| Portfoy | Olgun seans | Islem | Ort. hisse payi % | P2 toplam % | Nakit % | P1e maliyetsiz % | P1e maliyetli % | P2 - P1e maliyetli (puan) | P2 maliyet etkisi (puan) | 2x maliyetle P2 - P1e (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| P2a | - (gecmis; hukum yok) | 60 | 26.7 | 2.18 | 16.246 | 10.184 | 9.51 | -7.33 | 1.276 | -7.922 |
| P2b | - (gecmis; hukum yok) | 19 | 4.3 | 10.219 | 16.246 | 12.162 | 12.043 | -1.824 | 0.435 | -2.137 |

P1e: her gun P2'nin bir onceki gun kapanis hisse payi kadar XU030, kalani nakit (TCMB politika faizi). Tek hesap motoru (p2_ayristirma.esit_maruziyet): hisse ve nakit bakiyeleri ayri tasinir; maliyet, GERCEKLESEN agirliktan hedefe olan fark uzerinden. Maliyetli = tek yon %0,125; 2x = %0,25. Nakit katkisi (sonuc.json) toplamsal yaklasiktir. Toplamlar ayni tarih araligi icindir; kucuk orneklemde yilliklandirilmaz.

### 2x2 secim ve zamanlama (Asama A, gecmis; kesif - hukum yok)

Seans 104, sabit pay w = 0.226, P2a ortalama dinamik pay 0.2667. C'de P2a bos oldugu icin XU030'da beklenen gun: 18; C dengeleme: 51.

| | Sabit pay | Dinamik pay |
|---|---|---|
| Pasif XU030 | A %8.121 | B (P1e) %9.51 |
| Sistemin hisseleri | C %4.402 | D (P2a) %2.18 |

| Karsit | Toplam fark (puan, gunluk farklarin toplami) | NW t |
|---|---|---|
| B-A zamanlama | 1.317 | 0.42 |
| C-A secim (sabit pay) | -3.456 | -1.15 |
| D-B secim (dinamik pay) | -6.891 | -1.48 |
| D-B-C+A etkilesim | -3.435 | -1.22 |

Ana karsitlar C-A (secim) ve B-A (zamanlama); hukum yalniz Asama B'de, 120. seansta (ON_KAYIT_2X2). Gozlem amaclidir.

## Asama B (ileri, baglayici)

| Portfoy | Seans | Islem | Toplam % | Maks dusus % | Yillik % | Vol % | CVaR5 % | Getiri/vol | Isabet % |
|---|---|---|---|---|---|---|---|---|---|
| P0 | 8 | - | -1.91 | -2.22 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P1 | 8 | - | -1.91 | -2.22 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P2a | 8 | 3 | 0.85 | -0.05 | (n<60) | (n<60) | (n<60) | (n<60) | 66.7 |
| P2b | 8 | 2 | 0.12 | -0.63 | (n<60) | (n<60) | (n<60) | (n<60) | 50.0 |
| P3 | 8 | - | 0.22 | -0.93 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P3_E100 | 8 | - | 0.68 | -0.15 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P5 | 8 | - | 0.97 | -0.73 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P6 | 8 | - | 0.59 | -0.75 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P7 | 8 | - | 0.49 | -1.06 | (n<60) | (n<60) | (n<60) | (n<60) | - |

- Plasebo P2a: gercek %0.847 | plasebo medyan %0.757 (%5-%95: -0.34 / 2.038) | p=0.451 (n=1000)
- Plasebo P2b: gercek %0.121 | plasebo medyan %1.06 (%5-%95: 0.007 / 2.186) | p=0.925 (n=1000)
- Plasebo P3: gercek %0.221 | plasebo medyan %0.143 (%5-%95: -0.671 / 1.029) | p=0.442 (n=1000)
- Plasebo P3_E100: gercek %0.684 | plasebo medyan %0.636 (%5-%95: 0.161 / 1.184) | p=0.444 (n=1000)
- Plasebo P5: gercek %0.966 | plasebo medyan %0.199 (%5-%95: -0.639 / 1.178) | p=0.09 (n=1000)
- Plasebo P6: gercek %0.592 | plasebo medyan %0.199 (%5-%95: -0.639 / 1.178) | p=0.262 (n=1000)
- Plasebo P7: gercek %0.494 | plasebo medyan %0.199 (%5-%95: -0.639 / 1.178) | p=0.327 (n=1000)

### Karar tablosu (bilgi; hukmu degistirmez)

| Portfoy | Olgun seans | Islem | Ort. hisse payi % | P2 toplam % | Nakit % | P1e maliyetsiz % | P1e maliyetli % | P2 - P1e maliyetli (puan) | P2 maliyet etkisi (puan) | 2x maliyetle P2 - P1e (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| P2a | 8/120 | 3 | 26.5 | 0.847 | 1.189 | 0.741 | 0.672 | 0.175 | 0.107 | 0.137 |
| P2b | 8/120 | 2 | 22.1 | 0.121 | 1.189 | 0.615 | 0.558 | -0.437 | 0.081 | -0.462 |

P1e: her gun P2'nin bir onceki gun kapanis hisse payi kadar XU030, kalani nakit (TCMB politika faizi). Tek hesap motoru (p2_ayristirma.esit_maruziyet): hisse ve nakit bakiyeleri ayri tasinir; maliyet, GERCEKLESEN agirliktan hedefe olan fark uzerinden. Maliyetli = tek yon %0,125; 2x = %0,25. Nakit katkisi (sonuc.json) toplamsal yaklasiktir. Toplamlar ayni tarih araligi icindir; kucuk orneklemde yilliklandirilmaz.

### 2x2 secim ve zamanlama (Asama B, ileri; ON_KAYIT_2X2)

Seans 8, sabit pay w = 0.226, P2a ortalama dinamik pay 0.2651. C'de P2a bos oldugu icin XU030'da beklenen gun: 1; C dengeleme: 5.

| | Sabit pay | Dinamik pay |
|---|---|---|
| Pasif XU030 | A %0.49 | B (P1e) %0.672 |
| Sistemin hisseleri | C %0.884 | D (P2a) %0.847 |

| Karsit | Toplam fark (puan, gunluk farklarin toplami) | NW t |
|---|---|---|
| B-A zamanlama | 0.183 | None |
| C-A secim (sabit pay) | 0.391 | None |
| D-B secim (dinamik pay) | 0.17 | None |
| D-B-C+A etkilesim | -0.221 | None |

Ana karsitlar C-A (secim) ve B-A (zamanlama); hukum yalniz Asama B'de, 120. seansta (ON_KAYIT_2X2). Gozlem amaclidir.

## Hukum (Asama B)

- P2a: **BEKLIYOR** {"gun": 8, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 8}, "ardisik": {"test": "P2", "n": 8, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P2a", "resmi_bakislar": 0, "yeni_kayit": []}}
- P2b: **BEKLIYOR** {"gun": 8, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 8}, "ardisik": {"test": "P2", "n": 8, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P2b", "resmi_bakislar": 0, "yeni_kayit": []}}
- P3: **BEKLIYOR** {"gun": 8, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 8}, "ardisik": {"test": "P2", "n": 8, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P3", "resmi_bakislar": 0, "yeni_kayit": []}}
- P3_E100: **BEKLIYOR** {"gun": 8, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 8}, "ardisik": {"test": "P2", "n": 8, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P3_E100", "resmi_bakislar": 0, "yeni_kayit": []}}
- P5: **BEKLIYOR** {"gun": 8, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 8}, "ardisik": {"test": "P2", "n": 8, "N": 120, "birim": "islem gunu", "onayli": false, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "not": "grup-ardisik kapsami disi (yalniz P2a, P2b, P3, P3_E100); bilgi"}}
- P6: **BEKLIYOR** {"gun": 8, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 8}, "ardisik": {"test": "P2", "n": 8, "N": 120, "birim": "islem gunu", "onayli": false, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "not": "grup-ardisik kapsami disi (yalniz P2a, P2b, P3, P3_E100); bilgi"}}
- P7: **BEKLIYOR** {"gun": 8, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 8}, "ardisik": {"test": "P2", "n": 8, "N": 120, "birim": "islem gunu", "onayli": false, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "not": "grup-ardisik kapsami disi (yalniz P2a, P2b, P3, P3_E100); bilgi"}}

### Bilgi (hukmu degistirmez; 09.12 paket99)

- P2a kapasite/sinir yuzunden yapilamayan giris: 33 {'maks_pozisyon': 26, 'fiyat_yok': 7}
- P2b kapasite/sinir yuzunden yapilamayan giris: 31 {'maks_pozisyon': 25, 'fiyat_yok': 6}
