# Portfoy kiyasi: XU030 + risk kurali <-> alarm sistemi

Uretim 2026-12-12T23:22 UTC | on kayit `353a13ceec5129a5` | kayit tarihi 2026-12-03

Salt olcum, tavsiye degildir, emir uretmez. Kurallar ON_KAYIT_PORTFOY_KIYAS.md'de.

## Asama A (gecmis, betimleyici)

| Portfoy | Seans | Islem | Toplam % | Maks dusus % | Yillik % | Vol % | CVaR5 % | Getiri/vol | Isabet % |
|---|---|---|---|---|---|---|---|---|---|
| P0 | 104 | - | -17.12 | -22.52 | -36.56 | 26.72 | -3.517 | -1.57 | - |
| P1 | 104 | - | -15.65 | -21.11 | -33.79 | 25.26 | -3.294 | -1.51 | - |
| P2a | 104 | 52 | 3.57 | -3.42 | 8.86 | 9.0 | -1.198 | 0.99 | 34.6 |
| P2b | 104 | 19 | 10.22 | -3.65 | 26.59 | 3.49 | -0.663 | 6.77 | 31.6 |

- Plasebo P2a: gercek %3.566 | plasebo medyan %10.205 (%5-%95: 5.328 / 16.153) | p=0.98 (n=1000)
- Plasebo P2b: gercek %10.219 | plasebo medyan %10.409 (%5-%95: 8.445 / 12.636) | p=0.56 (n=1000)

### Karar tablosu (bilgi; hukmu degistirmez)

| Portfoy | Olgun seans | Islem | Ort. hisse payi % | P2 toplam % | Nakit % | P1e maliyetsiz % | P1e maliyetli % | P2 - P1e maliyetli (puan) | P2 maliyet etkisi (puan) | 2x maliyetle P2 - P1e (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| P2a | - (gecmis; hukum yok) | 52 | 22.6 | 3.566 | 16.246 | 14.782 | 14.151 | -10.585 | 1.123 | -11.068 |
| P2b | - (gecmis; hukum yok) | 19 | 4.3 | 10.219 | 16.246 | 12.162 | 12.043 | -1.824 | 0.435 | -2.137 |

P1e: her gun P2'nin bir onceki gun kapanis hisse payi kadar XU030, kalani nakit (TCMB politika faizi). Tek hesap motoru (p2_ayristirma.esit_maruziyet): hisse ve nakit bakiyeleri ayri tasinir; maliyet, GERCEKLESEN agirliktan hedefe olan fark uzerinden. Maliyetli = tek yon %0,125; 2x = %0,25. Nakit katkisi (sonuc.json) toplamsal yaklasiktir. Toplamlar ayni tarih araligi icindir; kucuk orneklemde yilliklandirilmaz.

## Asama B (ileri, baglayici)

| Portfoy | Seans | Islem | Toplam % | Maks dusus % | Yillik % | Vol % | CVaR5 % | Getiri/vol | Isabet % |
|---|---|---|---|---|---|---|---|---|---|
| P0 | 5 | - | -0.94 | -2.22 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P1 | 5 | - | -0.94 | -2.22 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P2a | 5 | 2 | 0.75 | -0.05 | (n<60) | (n<60) | (n<60) | (n<60) | 50.0 |
| P2b | 5 | 2 | 0.06 | -0.62 | (n<60) | (n<60) | (n<60) | (n<60) | 50.0 |
| P3 | 5 | - | -0.56 | -0.93 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P3_E100 | 5 | - | 0.19 | -0.15 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P5 | 5 | - | -0.13 | -0.73 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P6 | 5 | - | -0.56 | -0.75 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P7 | 5 | - | -1.06 | -1.06 | (n<60) | (n<60) | (n<60) | (n<60) | - |

- Plasebo P2a: gercek %0.748 | plasebo medyan %0.283 (%5-%95: -0.774 / 1.455) | p=0.263 (n=1000)
- Plasebo P2b: gercek %0.059 | plasebo medyan %0.542 (%5-%95: -0.355 / 1.61) | p=0.813 (n=1000)
- Plasebo P3: gercek %-0.556 | plasebo medyan %-0.48 (%5-%95: -1.222 / 0.286) | p=0.56 (n=1000)
- Plasebo P3_E100: gercek %0.187 | plasebo medyan %0.006 (%5-%95: -0.359 / 0.404) | p=0.226 (n=1000)
- Plasebo P5: gercek %-0.13 | plasebo medyan %-0.533 (%5-%95: -1.162 / 0.171) | p=0.181 (n=1000)
- Plasebo P6: gercek %-0.56 | plasebo medyan %-0.533 (%5-%95: -1.162 / 0.171) | p=0.526 (n=1000)
- Plasebo P7: gercek %-1.061 | plasebo medyan %-0.533 (%5-%95: -1.162 / 0.171) | p=0.9 (n=1000)

### Karar tablosu (bilgi; hukmu degistirmez)

| Portfoy | Olgun seans | Islem | Ort. hisse payi % | P2 toplam % | Nakit % | P1e maliyetsiz % | P1e maliyetli % | P2 - P1e maliyetli (puan) | P2 maliyet etkisi (puan) | 2x maliyetle P2 - P1e (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| P2a | 5/120 | 2 | 22.5 | 0.748 | 0.692 | 0.722 | 0.665 | 0.083 | 0.087 | 0.051 |
| P2b | 5/120 | 2 | 15.8 | 0.059 | 0.692 | 0.627 | 0.576 | -0.517 | 0.081 | -0.549 |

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

- P2a kapasite/sinir yuzunden yapilamayan giris: 14 {'maks_pozisyon': 14}
- P2b kapasite/sinir yuzunden yapilamayan giris: 13 {'maks_pozisyon': 13}
