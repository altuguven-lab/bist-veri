# Portfoy kiyasi: XU030 + risk kurali <-> alarm sistemi

Uretim 2026-12-11T12:17 UTC | on kayit `353a13ceec5129a5` | kayit tarihi 2026-12-03

Salt olcum, tavsiye degildir, emir uretmez. Kurallar ON_KAYIT_PORTFOY_KIYAS.md'de.

## Asama A (gecmis, betimleyici)

| Portfoy | Seans | Islem | Toplam % | Maks dusus % | Yillik % | Vol % | CVaR5 % | Getiri/vol | Isabet % |
|---|---|---|---|---|---|---|---|---|---|
| P0 | 104 | - | -17.12 | -22.52 | -36.56 | 26.72 | -3.517 | -1.57 | - |
| P1 | 104 | - | -15.65 | -21.11 | -33.79 | 25.26 | -3.294 | -1.51 | - |
| P2a | 104 | 52 | 3.57 | -3.42 | 8.86 | 9.0 | -1.198 | 0.99 | 34.6 |
| P2b | 104 | 19 | 10.22 | -3.65 | 26.59 | 3.49 | -0.663 | 6.77 | 31.6 |

- Plasebo P2a: gercek %3.566 | plasebo medyan %10.29 (%5-%95: 4.939 / 15.663) | p=0.977 (n=1000)
- Plasebo P2b: gercek %10.219 | plasebo medyan %10.466 (%5-%95: 8.48 / 12.679) | p=0.576 (n=1000)

### Karar tablosu (bilgi; hukmu degistirmez)

| Portfoy | Olgun seans | Islem | Ort. hisse payi % | P2 toplam % | Nakit % | P1e maliyetsiz % | P1e maliyetli % | P2 - P1e maliyetli (puan) | P2 maliyet etkisi (puan) | 2x maliyetle P2 - P1e (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| P2a | - (gecmis; hukum yok) | 52 | 22.6 | 3.566 | 16.246 | 14.782 | 14.151 | -10.585 | 1.123 | -11.068 |
| P2b | - (gecmis; hukum yok) | 19 | 4.3 | 10.219 | 16.246 | 12.162 | 12.043 | -1.824 | 0.435 | -2.137 |

P1e: her gun P2'nin bir onceki gun kapanis hisse payi kadar XU030, kalani nakit (TCMB politika faizi). Tek hesap motoru (p2_ayristirma.esit_maruziyet): hisse ve nakit bakiyeleri ayri tasinir; maliyet, GERCEKLESEN agirliktan hedefe olan fark uzerinden. Maliyetli = tek yon %0,125; 2x = %0,25. Nakit katkisi (sonuc.json) toplamsal yaklasiktir. Toplamlar ayni tarih araligi icindir; kucuk orneklemde yilliklandirilmaz.

## Asama B (ileri, baglayici)

| Portfoy | Seans | Islem | Toplam % | Maks dusus % | Yillik % | Vol % | CVaR5 % | Getiri/vol | Isabet % |
|---|---|---|---|---|---|---|---|---|---|
| P0 | 5 | - | -0.49 | -2.22 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P1 | 5 | - | -0.49 | -2.22 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P2a | 5 | 1 | 1.16 | -0.05 | (n<60) | (n<60) | (n<60) | (n<60) | 100.0 |
| P2b | 5 | 1 | 0.63 | -0.06 | (n<60) | (n<60) | (n<60) | (n<60) | 100.0 |
| P3 | 5 | - | -0.31 | -0.93 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P3_E100 | 5 | - | 0.27 | -0.15 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P5 | 5 | - | -0.1 | -0.73 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P6 | 5 | - | -0.36 | -0.75 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P7 | 5 | - | -0.98 | -0.98 | (n<60) | (n<60) | (n<60) | (n<60) | - |

- Plasebo P2a: gercek %1.164 | plasebo medyan %0.569 (%5-%95: -0.401 / 1.723) | p=0.18 (n=1000)
- Plasebo P2b: gercek %0.628 | plasebo medyan %0.81 (%5-%95: -0.013 / 1.787) | p=0.627 (n=1000)
- Plasebo P3: gercek %-0.311 | plasebo medyan %-0.229 (%5-%95: -0.958 / 0.551) | p=0.567 (n=1000)
- Plasebo P3_E100: gercek %0.272 | plasebo medyan %0.099 (%5-%95: -0.26 / 0.494) | p=0.243 (n=1000)
- Plasebo P5: gercek %-0.097 | plasebo medyan %-0.37 (%5-%95: -0.988 / 0.34) | p=0.272 (n=1000)
- Plasebo P6: gercek %-0.359 | plasebo medyan %-0.37 (%5-%95: -0.988 / 0.34) | p=0.492 (n=1000)
- Plasebo P7: gercek %-0.982 | plasebo medyan %-0.37 (%5-%95: -0.988 / 0.34) | p=0.946 (n=1000)

### Karar tablosu (bilgi; hukmu degistirmez)

| Portfoy | Olgun seans | Islem | Ort. hisse payi % | P2 toplam % | Nakit % | P1e maliyetsiz % | P1e maliyetli % | P2 - P1e maliyetli (puan) | P2 maliyet etkisi (puan) | 2x maliyetle P2 - P1e (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| P2a | 5/120 | 1 | 23.3 | 1.164 | 0.692 | 0.926 | 0.87 | 0.294 | 0.069 | 0.282 |
| P2b | 5/120 | 1 | 16.7 | 0.628 | 0.692 | 0.809 | 0.758 | -0.13 | 0.063 | -0.143 |

P1e: her gun P2'nin bir onceki gun kapanis hisse payi kadar XU030, kalani nakit (TCMB politika faizi). Tek hesap motoru (p2_ayristirma.esit_maruziyet): hisse ve nakit bakiyeleri ayri tasinir; maliyet, GERCEKLESEN agirliktan hedefe olan fark uzerinden. Maliyetli = tek yon %0,125; 2x = %0,25. Nakit katkisi (sonuc.json) toplamsal yaklasiktir. Toplamlar ayni tarih araligi icindir; kucuk orneklemde yilliklandirilmaz.

## Hukum (Asama B)

- P2a: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P2b: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P3: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P3_E100: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P5: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P6: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P7: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}

### Bilgi (hukmu degistirmez; 09.12 paket99)

- P2a kapasite/sinir yuzunden yapilamayan giris: 5 {'maks_pozisyon': 5}
- P2b kapasite/sinir yuzunden yapilamayan giris: 4 {'maks_pozisyon': 4}
