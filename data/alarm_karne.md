# Alarm Karnesi

Uretim: 2026-12-24T21:32 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 240 | 0.375 (1.81) | -0.104 | 0.25 (1.2 / 1.21) | 0.55 (2.74) | 0.091 (0.48) | 0.628 | 53.4 | 0.339 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 34 | 0.966 (0.76) | -0.455 | 0.716 (0.56 / 0.55) | 0.395 (0.32) | 0.772 (0.68) | 2.457 | 38.7 | 0.828 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 863 | -0.206 (-1.74) | -0.345 | -0.456 (-3.85 / -3.88) | -0.641 (-4.26) | -0.532 (-4.12) | -0.69 | 42.4 | -0.086 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 681 | -0.033 (-0.24) | -0.262 | -0.283 (-2.01 / -2.38) | -0.569 (-3.01) | -0.368 (-1.39) | -0.491 | 43.8 | 0.031 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 419 | -0.422 (-1.66) | -0.334 | -0.672 (-2.64 / -3.6) | -0.785 (-2.67) | -0.499 (-1.0) | 0.312 | 39.8 | -0.353 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 350 | -0.295 (-1.49) | -0.399 | -0.545 (-2.76 / -3.06) | -0.683 (-3.0) | -0.273 (-1.01) | 0.049 | 45.6 | -0.113 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 182 | -0.032 (-0.1) | -0.352 | -0.282 (-0.9 / -0.94) | -0.194 (-0.55) | -0.433 (-1.04) | -0.511 | 46.1 | -0.583 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 67 | -0.203 (-0.54) | -0.63 | -0.453 (-1.21 / -1.17) | -0.572 (-1.45) | -0.277 (-0.91) | -0.656 | 51.9 | 0.977 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 49 | -1.377 (-1.38) | -0.742 | -1.502 (-1.5 / -1.46) | -1.64 (-1.61) | -1.441 (-0.84) | 0.456 | 46.8 | 1.125 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 453 | -0.364 (-2.51) | -0.387 | -0.614 (-4.23 / -4.39) | -0.932 (-5.08) | -0.908 (-4.72) | -1.382 | 38.6 | 0.053 | **TERS** |
| EKLEME_ADAYI | BILGI | YUKARI | 5 | 1.4 (1.29) | 0.85 | 1.15 (1.06 / 1.06) | 0.251 (0.19) | 1.96 (0.93) | 5.107 | 50.0 | 0.457 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 240 | 1.196 (3.18) | 0.375 (1.81) | -0.339 (-1.78) |
| ACIL_CIK | 49 | -1.435 (-1.42) | -1.377 (-1.38) | -1.125 (-1.14) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 31 / -0.475 | 31 / -2.31 | 14 / -0.532 | 34.7 |
| EKLEME_ADAYI | 0 / None | 4 / 1.15 | 3 / 1.106 | 1 / None | 80.0 |
| IC_STOP | 0 / None | 208 / 0.25 | 112 / 0.265 | 96 / 0.231 | 89.2 |
| P2_ADAY | 28 / -0.946 | 150 / -0.158 | 83 / -0.449 | 95 / -0.135 | 84.6 |
| P2_DIP_DONUS | 12 / 4.276 | 19 / -1.533 | 15 / 0.536 | 16 / 0.884 | 52.9 |
| P3_HACIM_BEKLE | 0 / None | 407 / -0.614 | 152 / -0.893 | 255 / -0.448 | 98.2 |
| P3_RADAR | 44 / -0.653 | 285 / -0.528 | 159 / -0.381 | 170 / -0.698 | 79.7 |
| P3_SKOR_AL | 222 / -0.862 | 188 / -0.447 | 179 / -0.571 | 98 / 0.069 | 52.7 |
| P4_HAZIRLIK | 0 / None | 811 / -0.456 | 435 / -0.521 | 376 / -0.382 | 75.8 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 637 / -0.284 | 220 / -0.59 | 419 / -0.122 | 60.1 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 54 / -0.453 | 43 / -0.53 | 11 / -0.149 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 191 | 23 | -0.721 | -3.14 | -0.4 | 0.625 | **DEVAM** |
| H14c_cikis_yonT3 | 227 | 30 | 0.363 | 1.6 | 0.481 | 0.711 | **DEVAM** |
| H14b_hacim_tetigi | 410 | 18 | -0.322 | 0.904 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 48 | 37 | -0.617 | -0.126 | -0.491 | 0.941 | OLCULEBILIR |
| ACIL_CIK | T3 | 47 | 36 | -1.377 | -0.265 | -1.112 | 0.977 | OLCULEBILIR |
| EKLEME_ADAYI | T1 | 5 | 5 | 1.1 | -0.056 | 1.155 | 0.096 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 232 | 31 | 0.021 | 0.19 | -0.169 | 0.921 | OLCULEBILIR |
| IC_STOP | T3 | 208 | 29 | 0.375 | 0.468 | -0.093 | 0.661 | OLCULEBILIR |
| P2_ADAY | T1 | 182 | 63 | -0.102 | 0.027 | -0.128 | 0.814 | OLCULEBILIR |
| P2_ADAY | T3 | 178 | 62 | -0.032 | 0.151 | -0.183 | 0.762 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 33 | 23 | -0.205 | 0.111 | -0.317 | 0.826 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 31 | 22 | 0.966 | 0.37 | 0.596 | 0.161 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 437 | 31 | -0.137 | -0.144 | 0.007 | 0.469 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 407 | 29 | -0.364 | -0.405 | 0.041 | 0.384 | OLCULEBILIR |
| P3_RADAR | T1 | 343 | 80 | -0.149 | 0.01 | -0.159 | 0.924 | OLCULEBILIR |
| P3_RADAR | T3 | 329 | 78 | -0.295 | 0.058 | -0.353 | 0.97 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 417 | 64 | -0.084 | -0.002 | -0.081 | 0.781 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 410 | 63 | -0.422 | -0.063 | -0.358 | 0.975 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 838 | 66 | -0.095 | -0.054 | -0.041 | 0.743 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 811 | 64 | -0.206 | -0.137 | -0.07 | 0.731 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.118 | -1.075 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.236 | -2.167 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 658 | 61 | -0.012 | -0.051 | 0.039 | 0.293 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 639 | 60 | -0.033 | -0.13 | 0.097 | 0.212 | OLCULEBILIR |
| TASIMA | T1 | 65 | 21 | -0.38 | -0.211 | -0.17 | 0.777 | OLCULEBILIR |
| TASIMA | T3 | 54 | 19 | -0.203 | -0.505 | 0.303 | 0.227 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 16 | 10 | -0.378 | 0.058 | -0.436 | 0.802 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 15 | 9 | -0.414 | 0.346 | -0.76 | 0.831 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 232 | 31 | 0.021 | 0.189 | -0.168 | 0.924 | OLCULEBILIR |
| IC_STOP | T3 | 208 | 29 | 0.375 | 0.473 | -0.098 | 0.67 | OLCULEBILIR |
| P2_ADAY | T1 | 81 | 21 | -0.08 | -0.17 | 0.09 | 0.329 | OLCULEBILIR |
| P2_ADAY | T3 | 77 | 20 | -0.053 | -0.413 | 0.36 | 0.148 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 11 | 6 | -0.138 | 0.001 | -0.139 | 0.604 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.182 | -0.806 | 0.835 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 437 | 31 | -0.137 | -0.142 | 0.006 | 0.472 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 407 | 29 | -0.364 | -0.4 | 0.036 | 0.403 | OLCULEBILIR |
| P3_RADAR | T1 | 159 | 31 | -0.089 | -0.124 | 0.034 | 0.412 | OLCULEBILIR |
| P3_RADAR | T3 | 145 | 29 | -0.512 | -0.411 | -0.101 | 0.66 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 116 | 20 | -0.023 | -0.074 | 0.052 | 0.384 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 109 | 19 | -0.69 | -0.402 | -0.288 | 0.832 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 579 | 32 | -0.141 | -0.143 | 0.002 | 0.482 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 552 | 30 | -0.322 | -0.39 | 0.068 | 0.296 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.255 | 0.447 | 0.29 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.706 | 1.53 | 0.11 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 476 | 28 | -0.068 | -0.135 | 0.067 | 0.204 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 457 | 27 | -0.2 | -0.344 | 0.144 | 0.143 | OLCULEBILIR |
| TASIMA | T1 | 65 | 21 | -0.38 | -0.21 | -0.17 | 0.776 | OLCULEBILIR |
| TASIMA | T3 | 54 | 19 | -0.203 | -0.496 | 0.294 | 0.233 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 49 / 40 | -1.502 (-1.5) | -0.554 (-0.81) | -0.429 (-0.63) | AYNI |
| EKLEME_ADAYI | 5 / 4 | 1.15 (1.06) | 1.106 (0.72) | 1.356 (0.89) | AYNI |
| IC_STOP | 240 / 240 | 0.25 (1.2) | 0.25 (1.2) | 0.375 (1.81) | AYNI |
| P2_ADAY | 182 / 164 | -0.282 (-0.9) | -0.284 (-0.83) | -0.034 (-0.1) | AYNI |
| P2_DIP_DONUS | 34 / 29 | 0.716 (0.56) | 1.372 (0.97) | 1.622 (1.15) | AYNI |
| P3_HACIM_BEKLE | 453 / 453 | -0.614 (-4.23) | -0.614 (-4.23) | -0.364 (-2.51) | AYNI |
| P3_RADAR | 350 / 321 | -0.545 (-2.76) | -0.522 (-2.44) | -0.272 (-1.27) | AYNI |
| P3_SKOR_AL | 419 / 357 | -0.672 (-2.64) | -0.591 (-2.07) | -0.341 (-1.19) | AYNI |
| P4_HAZIRLIK | 863 / 840 | -0.456 (-3.85) | -0.475 (-3.93) | -0.225 (-1.86) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 681 / 659 | -0.283 (-2.01) | -0.259 (-1.78) | -0.009 (-0.06) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 67 / 67 | -0.453 (-1.21) | -0.453 (-1.21) | -0.203 (-0.54) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 148 | 29 | -0.297 (-0.87) | 44.4 | 0.066 (0.13) |
| ANA (10:15-12:30) | 863 | 32 | -0.645 (-3.91) | 42.7 | -0.594 (-3.71) |
| KAPANIS (>=15:45) | 544 | 32 | -0.523 (-2.94) | 40.8 | -0.603 (-2.56) |
| OGLE (12:30-15:45) | 746 | 32 | -0.38 (-2.06) | 41.4 | -0.503 (-1.54) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 738 | 32 | -0.831 (-4.68) | 34.1 | -1.125 (-4.98) |
| OBV | 156 | 32 | -0.22 (-0.66) | 44.4 | -0.504 (-0.84) |
| RS | 65 | 28 | -0.086 (-0.16) | 50.9 | -0.75 (-0.96) |
| SECTOR | 22 | 14 | -0.345 (-0.53) | 58.8 | -1.364 (-2.13) |
| TREND | 430 | 31 | -0.502 (-2.53) | 43.5 | -0.343 (-1.26) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (17.12'ye kadar) + data/kap_liste/arsiv (istege bagli KAP listesi) + data/hak_yahoo.json (17.12 sonrasi, ikincil) - Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu.

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 49 / 3 | -1.502 (-1.5) | -1.599 (-1.52) |
| IC_STOP | 240 / 3 | 0.25 (1.2) | 0.222 (1.08) |
| P2_ADAY | 182 / 2 | -0.282 (-0.9) | -0.288 (-0.91) |
| P3_HACIM_BEKLE | 453 / 4 | -0.614 (-4.23) | -0.608 (-4.19) |
| P3_RADAR | 350 / 1 | -0.545 (-2.76) | -0.549 (-2.76) |
| P3_SKOR_AL | 419 / 2 | -0.672 (-2.64) | -0.672 (-2.63) |
| P4_HAZIRLIK | 863 / 12 | -0.456 (-3.85) | -0.424 (-3.57) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 681 / 15 | -0.283 (-2.01) | -0.269 (-1.85) |
| TASIMA | 67 / 1 | -0.453 (-1.21) | -0.412 (-1.06) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-24, 120 islem gunu; gunluk alarm medyani 23.5, GUNLUK_OZET medyani 27.0.
- Ham kayit 8321, eventId tekrari 256, tekil 8065.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 43, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-07 (25/0), 2026-10-05 (45/20), 2026-09-18 (3/4), 2026-09-17 (0/0), 2026-09-16 (0/0), 2026-09-15 (0/0), 2026-09-14 (0/0), 2026-09-11 (0/0), 2026-09-10 (0/0), 2026-09-09 (0/0), 2026-09-08 (0/0), 2026-09-07 (0/0), 2026-09-04 (6/0)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 7}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
