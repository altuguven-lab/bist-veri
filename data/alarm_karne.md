# Alarm Karnesi

Uretim: 2026-12-31T22:13 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 295 | 0.21 (1.02) | -0.14 | 0.085 (0.41 / 0.42) | 0.407 (2.11) | 0.297 (1.01) | 0.9 | 54.5 | 0.343 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 35 | 0.789 (0.7) | -0.408 | 0.539 (0.48 / 0.46) | 0.229 (0.21) | 0.512 (0.47) | 2.457 | 34.3 | 0.493 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 956 | -0.181 (-1.63) | -0.341 | -0.431 (-3.89 / -3.87) | -0.617 (-4.45) | -0.552 (-4.51) | -0.797 | 41.4 | -0.063 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 743 | -0.048 (-0.37) | -0.287 | -0.298 (-2.32 / -2.59) | -0.568 (-3.37) | -0.401 (-1.62) | -0.621 | 42.3 | -0.0 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 539 | -0.258 (-1.93) | -0.384 | -0.508 (-3.8 / -3.71) | -0.815 (-5.08) | -0.78 (-4.03) | -1.327 | 37.1 | 0.138 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 457 | -0.379 (-1.52) | -0.324 | -0.629 (-2.52 / -3.43) | -0.738 (-2.55) | -0.533 (-1.11) | 0.262 | 39.8 | -0.318 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 391 | -0.248 (-1.25) | -0.41 | -0.498 (-2.52 / -2.85) | -0.676 (-3.02) | -0.372 (-1.29) | -0.096 | 44.2 | -0.109 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 205 | 0.004 (0.01) | -0.308 | -0.246 (-0.81 / -0.84) | -0.153 (-0.45) | -0.413 (-1.08) | -0.574 | 44.7 | -0.43 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 83 | 0.176 (0.49) | -0.335 | -0.074 (-0.21 / -0.2) | -0.313 (-0.84) | -0.301 (-0.75) | -1.036 | 50.0 | 1.006 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 49 | -1.451 (-1.47) | -0.764 | -1.576 (-1.6 / -1.56) | -1.663 (-1.6) | -1.673 (-1.04) | 0.456 | 46.9 | 1.221 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| EKLEME_ADAYI | BILGI | YUKARI | 6 | 1.208 (1.4) | 0.828 | 0.958 (1.11 / 1.11) | 0.253 (0.25) | 1.17 (0.61) | 3.468 | 60.0 | 0.552 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 295 | 0.633 (1.52) | 0.21 (1.02) | -0.343 (-2.14) |
| ACIL_CIK | 49 | -1.551 (-1.55) | -1.451 (-1.47) | -1.221 (-1.26) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 33 / -0.647 | 33 / -2.371 | 14 / -0.532 | 34.7 |
| EKLEME_ADAYI | 0 / None | 5 / 0.958 | 4 / 0.878 | 1 / None | 83.3 |
| IC_STOP | 0 / None | 253 / 0.085 | 133 / 0.137 | 120 / 0.028 | 89.5 |
| P2_ADAY | 28 / -0.946 | 160 / -0.123 | 89 / -0.405 | 99 / -0.103 | 86.3 |
| P2_DIP_DONUS | 12 / 4.276 | 23 / -1.411 | 18 / 0.361 | 17 / 0.727 | 54.3 |
| P3_HACIM_BEKLE | 0 / None | 491 / -0.508 | 186 / -0.613 | 305 / -0.444 | 98.0 |
| P3_RADAR | 44 / -0.653 | 320 / -0.477 | 180 / -0.399 | 184 / -0.596 | 81.8 |
| P3_SKOR_AL | 222 / -0.862 | 205 / -0.378 | 196 / -0.487 | 98 / 0.069 | 56.7 |
| P4_HAZIRLIK | 0 / None | 900 / -0.431 | 487 / -0.451 | 413 / -0.407 | 77.7 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 719 / -0.298 | 253 / -0.471 | 468 / -0.204 | 60.4 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 70 / -0.074 | 58 / -0.019 | 12 / -0.34 | 98.8 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 222 | 28 | -0.587 | -2.68 | -0.402 | 0.366 | **DEVAM** |
| H14c_cikis_yonT3 | 274 | 35 | 0.187 | 0.84 | 0.443 | 0.907 | **DEVAM** |
| H14b_hacim_tetigi | 487 | 21 | -0.211 | 0.818 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 49 | 38 | -0.639 | -0.116 | -0.523 | 0.955 | OLCULEBILIR |
| ACIL_CIK | T3 | 49 | 38 | -1.451 | -0.22 | -1.23 | 0.987 | OLCULEBILIR |
| EKLEME_ADAYI | T1 | 6 | 6 | 1.078 | -0.04 | 1.117 | 0.083 | HUKUM YOK (<20 gun) |
| EKLEME_ADAYI | T3 | 5 | 5 | 1.208 | -0.16 | 1.369 | 0.131 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 274 | 36 | -0.015 | 0.152 | -0.167 | 0.943 | OLCULEBILIR |
| IC_STOP | T3 | 253 | 34 | 0.21 | 0.439 | -0.229 | 0.875 | OLCULEBILIR |
| P2_ADAY | T1 | 199 | 67 | -0.058 | 0.03 | -0.088 | 0.741 | OLCULEBILIR |
| P2_ADAY | T3 | 188 | 65 | 0.004 | 0.116 | -0.111 | 0.682 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 35 | 25 | -0.158 | 0.122 | -0.279 | 0.805 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 35 | 25 | 0.789 | 0.329 | 0.46 | 0.205 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 519 | 36 | -0.134 | -0.108 | -0.027 | 0.637 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 491 | 34 | -0.258 | -0.389 | 0.131 | 0.169 | OLCULEBILIR |
| P3_RADAR | T1 | 379 | 84 | -0.16 | 0.022 | -0.182 | 0.968 | OLCULEBILIR |
| P3_RADAR | T3 | 364 | 83 | -0.248 | 0.017 | -0.266 | 0.941 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 448 | 68 | -0.074 | 0.013 | -0.087 | 0.823 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 427 | 66 | -0.379 | -0.084 | -0.295 | 0.948 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 933 | 71 | -0.091 | -0.044 | -0.047 | 0.774 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 900 | 69 | -0.181 | -0.15 | -0.031 | 0.611 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.11 | -1.066 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.253 | -2.184 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 743 | 65 | -0.037 | -0.051 | 0.014 | 0.416 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 721 | 64 | -0.048 | -0.125 | 0.077 | 0.254 | OLCULEBILIR |
| TASIMA | T1 | 76 | 24 | -0.085 | -0.165 | 0.08 | 0.351 | OLCULEBILIR |
| TASIMA | T3 | 70 | 23 | 0.176 | -0.509 | 0.684 | 0.037 | OLCULEBILIR |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 17 | 11 | -0.455 | 0.054 | -0.509 | 0.844 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 17 | 11 | -0.74 | 0.268 | -1.009 | 0.921 | HUKUM YOK (<20 gun) |
| EKLEME_ADAYI | T1 | 5 | 5 | 1.024 | -0.03 | 1.054 | 0.091 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 274 | 36 | -0.015 | 0.155 | -0.17 | 0.948 | OLCULEBILIR |
| IC_STOP | T3 | 253 | 34 | 0.21 | 0.442 | -0.232 | 0.89 | OLCULEBILIR |
| P2_ADAY | T1 | 98 | 25 | 0.004 | -0.105 | 0.109 | 0.285 | OLCULEBILIR |
| P2_ADAY | T3 | 87 | 23 | 0.028 | -0.414 | 0.441 | 0.084 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 13 | 8 | -0.019 | 0.012 | -0.032 | 0.518 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 13 | 8 | -0.862 | -0.07 | -0.793 | 0.848 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 519 | 36 | -0.134 | -0.106 | -0.028 | 0.638 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 491 | 34 | -0.258 | -0.391 | 0.134 | 0.157 | OLCULEBILIR |
| P3_RADAR | T1 | 195 | 35 | -0.122 | -0.077 | -0.045 | 0.643 | OLCULEBILIR |
| P3_RADAR | T3 | 180 | 34 | -0.375 | -0.399 | 0.024 | 0.446 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 147 | 24 | -0.006 | -0.027 | 0.021 | 0.437 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 126 | 22 | -0.511 | -0.407 | -0.104 | 0.641 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 674 | 37 | -0.128 | -0.119 | -0.009 | 0.557 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 641 | 35 | -0.27 | -0.372 | 0.102 | 0.201 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.309 | 0.392 | 0.32 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.71 | 1.525 | 0.108 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 561 | 32 | -0.092 | -0.129 | 0.037 | 0.318 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 539 | 31 | -0.194 | -0.319 | 0.125 | 0.165 | OLCULEBILIR |
| TASIMA | T1 | 76 | 24 | -0.085 | -0.164 | 0.079 | 0.33 | OLCULEBILIR |
| TASIMA | T3 | 70 | 23 | 0.176 | -0.484 | 0.659 | 0.035 | OLCULEBILIR |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 49 / 38 | -1.576 (-1.6) | -0.382 (-0.57) | -0.257 (-0.38) | AYNI |
| EKLEME_ADAYI | 6 / 5 | 0.958 (1.11) | 0.878 (0.79) | 1.128 (1.02) | AYNI |
| IC_STOP | 295 / 291 | 0.085 (0.41) | 0.081 (0.39) | 0.206 (0.98) | AYNI |
| P2_ADAY | 205 / 179 | -0.246 (-0.81) | -0.298 (-0.88) | -0.048 (-0.14) | AYNI |
| P2_DIP_DONUS | 35 / 25 | 0.539 (0.48) | 0.285 (0.23) | 0.535 (0.42) | AYNI |
| P3_HACIM_BEKLE | 539 / 525 | -0.508 (-3.8) | -0.512 (-3.72) | -0.262 (-1.9) | AYNI |
| P3_RADAR | 391 / 357 | -0.498 (-2.52) | -0.483 (-2.25) | -0.233 (-1.09) | AYNI |
| P3_SKOR_AL | 457 / 391 | -0.629 (-2.52) | -0.522 (-1.86) | -0.272 (-0.97) | AYNI |
| P4_HAZIRLIK | 956 / 921 | -0.431 (-3.89) | -0.448 (-3.93) | -0.198 (-1.74) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 743 / 700 | -0.298 (-2.32) | -0.275 (-2.02) | -0.025 (-0.18) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 83 / 83 | -0.074 (-0.21) | -0.074 (-0.21) | 0.176 (0.49) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 169 | 32 | -0.064 (-0.21) | 43.8 | 0.291 (0.64) |
| ANA (10:15-12:30) | 1002 | 32 | -0.591 (-3.87) | 42.4 | -0.617 (-4.1) |
| KAPANIS (>=15:45) | 587 | 32 | -0.588 (-3.41) | 39.1 | -0.594 (-2.72) |
| OGLE (12:30-15:45) | 825 | 32 | -0.307 (-1.76) | 39.6 | -0.573 (-1.94) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 857 | 32 | -0.79 (-4.62) | 32.8 | -0.984 (-4.16) |
| OBV | 177 | 32 | -0.203 (-0.66) | 43.1 | -0.559 (-1.1) |
| RS | 75 | 29 | 0.4 (0.57) | 50.0 | 0.02 (0.02) |
| SECTOR | 27 | 18 | -0.102 (-0.16) | 45.8 | -0.935 (-1.22) |
| TREND | 557 | 32 | -0.392 (-2.08) | 41.9 | -0.643 (-1.54) |

## Skor kalibrasyonu (hisse-gun basina ilk giris alarmi, XU100'e gore, maliyet oncesi %)

Skor yukseldikce sonuc iyilesmiyorsa skor yalniz gorsel bir puandir. Betimleyicidir, hukum vermez; esik secmek icin kullanilmaz.

| Skor | Alarm | Gun | T+5 ort | T+5 medyan | T+5 isabet % | T+10 ort | T+10 medyan | T+10 isabet % |
|---|---|---|---|---|---|---|---|---|
| 0-20 | 315 | 79 | 0.0 | -0.3 | 48 | -0.14 | -0.61 | 48 |
| 20-30 | 538 | 85 | -0.12 | -0.38 | 47 | -0.09 | -0.21 | 48 |
| 30-40 | 271 | 79 | 0.29 | -0.33 | 48 | 0.3 | 0.1 | 52 |
| 40-50 | 118 | 61 | -0.06 | -0.63 | 45 | 0.24 | 0.01 | 50 |
| 50-60 | 42 | 27 | -0.23 | 0.28 | 55 | 1.89 | 3.12 | 76 |
| 60-70 | 24 | 18 | -0.37 | -0.81 | 41 | 0.13 | 0.68 | 57 |
| 70+ | 29 | 17 | -0.74 | -0.53 | 44 | 0.28 | -0.18 | 50 |

- Gun ici skor-getiri sira iliskisi T5: -0.0132 (t -0.31, 77 gun; 0 = iliski yok, 1 = tam)
- Gun ici skor-getiri sira iliskisi T10: 0.0112 (t 0.24, 72 gun; 0 = iliski yok, 1 = tam)

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (17.12'ye kadar) + data/kap_liste/arsiv (istege bagli KAP listesi) + data/hak_yahoo.json (17.12 sonrasi, ikincil) - Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu.

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 49 / 3 | -1.576 (-1.6) | -1.673 (-1.62) |
| IC_STOP | 295 / 3 | 0.085 (0.41) | 0.06 (0.3) |
| P2_ADAY | 205 / 2 | -0.246 (-0.81) | -0.252 (-0.82) |
| P3_HACIM_BEKLE | 539 / 4 | -0.508 (-3.8) | -0.502 (-3.76) |
| P3_RADAR | 391 / 1 | -0.498 (-2.52) | -0.502 (-2.52) |
| P3_SKOR_AL | 457 / 2 | -0.629 (-2.52) | -0.629 (-2.5) |
| P4_HAZIRLIK | 956 / 12 | -0.431 (-3.89) | -0.401 (-3.63) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 743 / 15 | -0.298 (-2.32) | -0.285 (-2.16) |
| TASIMA | 83 / 1 | -0.074 (-0.21) | -0.037 (-0.1) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-31, 125 islem gunu; gunluk alarm medyani 26, GUNLUK_OZET medyani 27.
- Ham kayit 9150, eventId tekrari 256, tekil 8894.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 46, son 30 gunde 1. En yeni 15 (alarm/ozet): 2026-12-25 (78/0), 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-07 (25/0), 2026-10-05 (45/20), 2026-09-21 (12/25), 2026-09-18 (3/4), 2026-09-17 (0/0), 2026-09-16 (0/0), 2026-09-15 (0/0), 2026-09-14 (0/0), 2026-09-11 (0/0), 2026-09-10 (0/0), 2026-09-09 (0/0), 2026-09-08 (0/0)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 7}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
