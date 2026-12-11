# Portfoy kiyasi: XU030 + risk kurali <-> alarm sistemi

Uretim 2026-12-11T08:13 UTC | on kayit `353a13ceec5129a5` | kayit tarihi 2026-12-03

Salt olcum, tavsiye degildir, emir uretmez. Kurallar ON_KAYIT_PORTFOY_KIYAS.md'de.

## Asama A (gecmis, betimleyici)

| Portfoy | Gun | Toplam % | Yillik % | Vol % | Maks dusus % | CVaR5 % | Getiri/vol | Islem | Isabet % |
|---|---|---|---|---|---|---|---|---|---|
| P0 | 104 | -17.12 | -36.56 | 26.72 | -22.52 | -3.517 | -1.57 | - | - |
| P1 | 104 | -15.65 | -33.79 | 25.26 | -21.11 | -3.294 | -1.51 | - | - |
| P2a | 104 | 3.57 | 8.86 | 9.0 | -3.42 | -1.198 | 0.99 | 52 | 34.6 |
| P2b | 104 | 10.22 | 26.59 | 3.49 | -3.65 | -0.663 | 6.77 | 19 | 31.6 |

- Plasebo P2a: gercek %3.566 | plasebo medyan %10.403 (%5-%95: 4.917 / 15.625) | p=0.98 (n=1000)
- Plasebo P2b: gercek %10.219 | plasebo medyan %10.551 (%5-%95: 8.4 / 12.612) | p=0.608 (n=1000)

### Karar tablosu (bilgi; hukmu degistirmez)

| Portfoy | Olgun seans | Islem | Ort. hisse maruziyeti % | Toplam % | Nakit katkisi (puan) | Hisse katkisi (puan, yaklasik) | Esit maruziyetli XU030 % | Fark (puan) | Maliyet etkisi (puan) | 2x maliyetle fark (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| P2a | 104/120 | 52 | 22.6 | 3.566 | 11.766 | -8.2 | 14.14 | -10.574 | 1.123 | -11.046 |
| P2b | 104/120 | 19 | 4.3 | 10.219 | 14.497 | -4.278 | 12.039 | -1.82 | 0.435 | -2.13 |

Esit maruziyetli XU030: her gun P2'nin bir onceki gunku hisse payi kadar XU030, kalani nakit (TCMB politika faizi). 2x maliyet: tek yon %0,25 (kayma/komisyon temkini). Nakit katkisi toplamsal yaklasiktir.

## Asama B (ileri, baglayici)

| Portfoy | Gun | Toplam % | Yillik % | Vol % | Maks dusus % | CVaR5 % | Getiri/vol | Islem | Isabet % |
|---|---|---|---|---|---|---|---|---|---|
| P0 | 5 | -1.2 | -45.54 | 20.65 | -2.22 | -1.988 | -2.86 | - | - |
| P1 | 5 | -1.2 | -45.54 | 20.65 | -2.22 | -1.988 | -2.86 | - | - |
| P2a | 5 | 0.89 | 56.64 | 3.0 | -0.05 | -0.05 | 15.01 | 1 | 100.0 |
| P2b | 5 | 0.59 | 34.75 | 3.74 | -0.18 | -0.18 | 7.99 | 1 | 100.0 |
| P3 | 5 | -0.53 | -23.47 | 5.8 | -0.93 | -0.662 | -4.58 | - | - |
| P3_E100 | 5 | 0.14 | 7.21 | 1.75 | -0.15 | -0.139 | 3.99 | - | - |
| P5 | 5 | -0.25 | -11.64 | 6.41 | -0.73 | -0.729 | -1.9 | - | - |
| P6 | 5 | -0.51 | -22.66 | 5.15 | -0.75 | -0.593 | -4.97 | - | - |
| P7 | 5 | -1.42 | -51.3 | 6.97 | -1.42 | -0.823 | -10.29 | - | - |

- Plasebo P2a: gercek %0.894 | plasebo medyan %0.316 (%5-%95: -0.253 / 1.221) | p=0.101 (n=1000)
- Plasebo P2b: gercek %0.594 | plasebo medyan %0.634 (%5-%95: 0.258 / 1.09) | p=0.557 (n=1000)
- Plasebo P3: gercek %-0.529 | plasebo medyan %-0.557 (%5-%95: -1.201 / 0.17) | p=0.475 (n=1000)
- Plasebo P3_E100: gercek %0.138 | plasebo medyan %-0.047 (%5-%95: -0.408 / 0.373) | p=0.236 (n=1000)
- Plasebo P5: gercek %-0.245 | plasebo medyan %-0.621 (%5-%95: -1.274 / 0.139) | p=0.205 (n=1000)
- Plasebo P6: gercek %-0.509 | plasebo medyan %-0.621 (%5-%95: -1.274 / 0.139) | p=0.389 (n=1000)
- Plasebo P7: gercek %-1.417 | plasebo medyan %-0.621 (%5-%95: -1.274 / 0.139) | p=0.98 (n=1000)

### Karar tablosu (bilgi; hukmu degistirmez)

| Portfoy | Olgun seans | Islem | Ort. hisse maruziyeti % | Toplam % | Nakit katkisi (puan) | Hisse katkisi (puan, yaklasik) | Esit maruziyetli XU030 % | Fark (puan) | Maliyet etkisi (puan) | 2x maliyetle fark (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| P2a | 5/120 | 1 | 18.3 | 0.894 | 0.622 | 0.272 | 0.757 | 0.137 | 0.063 | 0.124 |
| P2b | 5/120 | 1 | 10.9 | 0.594 | 0.661 | -0.067 | 0.722 | -0.128 | 0.056 | -0.141 |

Esit maruziyetli XU030: her gun P2'nin bir onceki gunku hisse payi kadar XU030, kalani nakit (TCMB politika faizi). 2x maliyet: tek yon %0,25 (kayma/komisyon temkini). Nakit katkisi toplamsal yaklasiktir.

## Hukum (Asama B)

- P2a: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P2b: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P3: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P3_E100: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P5: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P6: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}
- P7: **BEKLIYOR** {"gun": 5, "gerekli": 120, "bilgi": {"durum": "VERI_YOK", "n": 5}}

### Bilgi (hukmu degistirmez; 09.12 paket99)

- P2a kapasite/sinir yuzunden yapilamayan giris: 16 {'fiyat_yok': 8, 'maks_pozisyon': 8}
- P2b kapasite/sinir yuzunden yapilamayan giris: 15 {'fiyat_yok': 8, 'maks_pozisyon': 7}
