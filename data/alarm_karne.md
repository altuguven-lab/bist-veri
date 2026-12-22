# Alarm Karnesi

Uretim: 2026-12-22T16:42 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 232 | 0.28 (1.36) | -0.054 | 0.155 (0.76 / 0.81) | 0.505 (2.35) | 0.078 (0.39) | 0.677 | 54.2 | 0.35 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 33 | 0.966 (0.76) | -0.452 | 0.716 (0.56 / 0.55) | 0.395 (0.32) | 0.772 (0.68) | 2.457 | 38.7 | 0.828 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 838 | -0.21 (-1.73) | -0.343 | -0.46 (-3.78 / -3.86) | -0.668 (-4.4) | -0.527 (-4.0) | -0.646 | 42.3 | -0.109 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 658 | -0.037 (-0.26) | -0.279 | -0.287 (-2.03 / -2.41) | -0.575 (-3.03) | -0.34 (-1.26) | -0.423 | 43.7 | 0.028 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 417 | -0.404 (-1.57) | -0.334 | -0.654 (-2.54 / -3.47) | -0.766 (-2.57) | -0.493 (-0.98) | 0.463 | 39.9 | -0.36 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 343 | -0.302 (-1.48) | -0.426 | -0.552 (-2.7 / -3.02) | -0.706 (-3.01) | -0.26 (-0.96) | 0.19 | 45.0 | -0.166 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 182 | -0.063 (-0.19) | -0.352 | -0.313 (-0.95 / -1.02) | -0.226 (-0.6) | -0.409 (-0.97) | -0.363 | 45.6 | -0.62 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 65 | -0.281 (-0.71) | -0.628 | -0.531 (-1.34 / -1.28) | -0.718 (-1.82) | -0.308 (-0.97) | -0.389 | 50.0 | 0.822 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 48 | -1.377 (-1.38) | -0.848 | -1.502 (-1.5 / -1.46) | -1.64 (-1.61) | -1.441 (-0.84) | 0.574 | 46.8 | 1.125 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 437 | -0.394 (-2.64) | -0.403 | -0.644 (-4.32 / -4.54) | -0.999 (-5.52) | -0.922 (-4.75) | -1.326 | 38.1 | -0.026 | **TERS** |
| EKLEME_ADAYI | BILGI | YUKARI | 5 | 1.4 (1.29) | 1.121 | 1.15 (1.06 / 1.06) | 0.251 (0.19) | 1.96 (0.93) | 5.107 | 50.0 | 0.457 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 232 | 1.128 (2.76) | 0.28 (1.36) | -0.35 (-1.68) |
| ACIL_CIK | 48 | -1.435 (-1.42) | -1.377 (-1.38) | -1.125 (-1.14) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 31 / -0.475 | 31 / -2.31 | 14 / -0.532 | 33.3 |
| EKLEME_ADAYI | 0 / None | 4 / 1.15 | 3 / 1.106 | 1 / None | 80.0 |
| IC_STOP | 0 / None | 190 / 0.155 | 106 / 0.061 | 84 / 0.273 | 88.8 |
| P2_ADAY | 28 / -0.946 | 141 / -0.187 | 76 / -0.523 | 93 / -0.141 | 84.6 |
| P2_DIP_DONUS | 12 / 4.276 | 19 / -1.533 | 15 / 0.536 | 16 / 0.884 | 51.5 |
| P3_HACIM_BEKLE | 0 / None | 388 / -0.644 | 144 / -0.944 | 244 / -0.467 | 98.2 |
| P3_RADAR | 44 / -0.653 | 274 / -0.535 | 153 / -0.422 | 165 / -0.672 | 79.3 |
| P3_SKOR_AL | 222 / -0.862 | 182 / -0.401 | 173 / -0.527 | 98 / 0.069 | 52.5 |
| P4_HAZIRLIK | 0 / None | 790 / -0.46 | 431 / -0.511 | 359 / -0.4 | 75.5 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 636 / -0.288 | 220 / -0.59 | 418 / -0.128 | 59.3 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 50 / -0.531 | 40 / -0.582 | 10 / -0.328 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 176 | 22 | -0.735 | -2.94 | -0.36 | 0.718 | **DEVAM** |
| H14c_cikis_yonT3 | 209 | 29 | 0.276 | 1.2 | 0.448 | 0.816 | **DEVAM** |
| H14b_hacim_tetigi | 385 | 17 | -0.227 | 0.831 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 47 | 36 | -0.723 | -0.105 | -0.618 | 0.977 | OLCULEBILIR |
| ACIL_CIK | T3 | 47 | 36 | -1.377 | -0.262 | -1.115 | 0.979 | OLCULEBILIR |
| IC_STOP | T1 | 224 | 30 | 0.071 | 0.193 | -0.122 | 0.838 | OLCULEBILIR |
| IC_STOP | T3 | 190 | 28 | 0.28 | 0.437 | -0.157 | 0.786 | OLCULEBILIR |
| P2_ADAY | T1 | 182 | 63 | -0.102 | 0.026 | -0.128 | 0.802 | OLCULEBILIR |
| P2_ADAY | T3 | 169 | 61 | -0.063 | 0.215 | -0.278 | 0.867 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 31 | 22 | -0.202 | 0.101 | -0.303 | 0.8 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 31 | 22 | 0.966 | 0.372 | 0.594 | 0.166 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 427 | 30 | -0.153 | -0.144 | -0.009 | 0.551 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 388 | 28 | -0.394 | -0.384 | -0.011 | 0.536 | OLCULEBILIR |
| P3_RADAR | T1 | 340 | 79 | -0.176 | 0.01 | -0.186 | 0.958 | OLCULEBILIR |
| P3_RADAR | T3 | 318 | 77 | -0.302 | 0.091 | -0.392 | 0.986 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 417 | 64 | -0.084 | -0.004 | -0.079 | 0.78 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 404 | 62 | -0.404 | -0.056 | -0.348 | 0.969 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 828 | 65 | -0.093 | -0.055 | -0.038 | 0.709 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 790 | 63 | -0.21 | -0.118 | -0.092 | 0.797 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.099 | -1.056 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.26 | -2.191 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 639 | 60 | -0.029 | -0.046 | 0.017 | 0.406 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 638 | 59 | -0.037 | -0.122 | 0.085 | 0.246 | OLCULEBILIR |
| TASIMA | T1 | 64 | 20 | -0.378 | -0.217 | -0.162 | 0.77 | OLCULEBILIR |
| TASIMA | T3 | 50 | 18 | -0.281 | -0.458 | 0.176 | 0.333 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 15 | 9 | -0.694 | 0.084 | -0.778 | 0.921 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 15 | 9 | -0.414 | 0.312 | -0.726 | 0.83 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 224 | 30 | 0.071 | 0.198 | -0.127 | 0.856 | OLCULEBILIR |
| IC_STOP | T3 | 190 | 28 | 0.28 | 0.431 | -0.151 | 0.777 | OLCULEBILIR |
| P2_ADAY | T1 | 81 | 21 | -0.08 | -0.164 | 0.084 | 0.344 | OLCULEBILIR |
| P2_ADAY | T3 | 68 | 19 | -0.133 | -0.348 | 0.216 | 0.266 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.005 | -0.115 | 0.578 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.157 | -0.83 | 0.843 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 427 | 30 | -0.153 | -0.148 | -0.005 | 0.514 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 388 | 28 | -0.394 | -0.38 | -0.014 | 0.53 | OLCULEBILIR |
| P3_RADAR | T1 | 156 | 30 | -0.148 | -0.134 | -0.014 | 0.54 | OLCULEBILIR |
| P3_RADAR | T3 | 134 | 28 | -0.546 | -0.382 | -0.164 | 0.74 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 116 | 20 | -0.023 | -0.084 | 0.061 | 0.352 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 103 | 18 | -0.638 | -0.374 | -0.264 | 0.817 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 569 | 31 | -0.139 | -0.148 | 0.01 | 0.444 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 531 | 29 | -0.332 | -0.373 | 0.04 | 0.376 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.278 | 0.423 | 0.299 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.772 | 1.463 | 0.113 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 457 | 27 | -0.093 | -0.138 | 0.044 | 0.288 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 456 | 26 | -0.205 | -0.346 | 0.141 | 0.139 | OLCULEBILIR |
| TASIMA | T1 | 64 | 20 | -0.378 | -0.222 | -0.156 | 0.756 | OLCULEBILIR |
| TASIMA | T3 | 50 | 18 | -0.281 | -0.446 | 0.165 | 0.34 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 48 / 39 | -1.502 (-1.5) | -0.554 (-0.81) | -0.429 (-0.63) | AYNI |
| EKLEME_ADAYI | 5 / 4 | 1.15 (1.06) | 1.106 (0.72) | 1.356 (0.89) | AYNI |
| IC_STOP | 232 / 232 | 0.155 (0.76) | 0.155 (0.76) | 0.28 (1.36) | AYNI |
| P2_ADAY | 182 / 164 | -0.313 (-0.95) | -0.319 (-0.88) | -0.069 (-0.19) | AYNI |
| P2_DIP_DONUS | 33 / 28 | 0.716 (0.56) | 1.372 (0.97) | 1.622 (1.15) | AYNI |
| P3_HACIM_BEKLE | 437 / 437 | -0.644 (-4.32) | -0.644 (-4.32) | -0.394 (-2.64) | AYNI |
| P3_RADAR | 343 / 314 | -0.552 (-2.7) | -0.529 (-2.38) | -0.279 (-1.26) | AYNI |
| P3_SKOR_AL | 417 / 355 | -0.654 (-2.54) | -0.569 (-1.97) | -0.319 (-1.1) | AYNI |
| P4_HAZIRLIK | 838 / 815 | -0.46 (-3.78) | -0.479 (-3.86) | -0.229 (-1.85) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 658 / 636 | -0.287 (-2.03) | -0.263 (-1.81) | -0.013 (-0.09) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 65 / 65 | -0.531 (-1.34) | -0.531 (-1.34) | -0.281 (-0.71) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 147 | 29 | -0.387 (-1.13) | 43.1 | 0.122 (0.24) |
| ANA (10:15-12:30) | 845 | 32 | -0.658 (-3.87) | 42.5 | -0.59 (-3.63) |
| KAPANIS (>=15:45) | 533 | 32 | -0.527 (-2.89) | 40.4 | -0.605 (-2.52) |
| OGLE (12:30-15:45) | 725 | 32 | -0.367 (-1.93) | 41.4 | -0.495 (-1.51) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 706 | 32 | -0.864 (-4.79) | 33.7 | -1.144 (-5.11) |
| OBV | 155 | 32 | -0.242 (-0.69) | 45.1 | -0.564 (-0.95) |
| RS | 61 | 28 | -0.029 (-0.05) | 50.0 | -0.284 (-0.44) |
| SECTOR | 20 | 13 | -0.563 (-0.86) | 56.2 | -1.364 (-2.13) |
| TREND | 418 | 31 | -0.479 (-2.2) | 42.3 | -0.333 (-1.22) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (17.12'ye kadar) + data/kap_liste/arsiv (elle yuklenen KAP listesi; 17.12 sonrasi) - Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu.

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 48 / 3 | -1.502 (-1.5) | -1.599 (-1.52) |
| IC_STOP | 232 / 3 | 0.155 (0.76) | 0.124 (0.62) |
| P2_ADAY | 182 / 2 | -0.313 (-0.95) | -0.32 (-0.96) |
| P3_HACIM_BEKLE | 437 / 4 | -0.644 (-4.32) | -0.638 (-4.28) |
| P3_RADAR | 343 / 1 | -0.552 (-2.7) | -0.556 (-2.7) |
| P3_SKOR_AL | 417 / 2 | -0.654 (-2.54) | -0.654 (-2.53) |
| P4_HAZIRLIK | 838 / 12 | -0.46 (-3.78) | -0.427 (-3.5) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 658 / 15 | -0.287 (-2.03) | -0.273 (-1.87) |
| TASIMA | 65 / 1 | -0.531 (-1.34) | -0.489 (-1.19) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-22, 118 islem gunu; gunluk alarm medyani 23.0, GUNLUK_OZET medyani 27.0.
- Ham kayit 7917, eventId tekrari 256, tekil 7661.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 43, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-07 (25/0), 2026-10-05 (45/20), 2026-09-18 (3/4), 2026-09-17 (0/0), 2026-09-16 (0/0), 2026-09-15 (0/0), 2026-09-14 (0/0), 2026-09-11 (0/0), 2026-09-10 (0/0), 2026-09-09 (0/0), 2026-09-08 (0/0), 2026-09-07 (0/0), 2026-09-04 (6/0)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 7}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
