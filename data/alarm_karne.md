# Alarm Karnesi

Uretim: 2027-01-01T16:42 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 320 | 0.207 (1.03) | -0.087 | 0.082 (0.41 / 0.41) | 0.409 (2.18) | 0.292 (1.03) | 1.056 | 55.0 | 0.337 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 36 | 0.789 (0.7) | -0.408 | 0.539 (0.48 / 0.46) | 0.229 (0.21) | 0.512 (0.47) | 2.457 | 34.3 | 0.493 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 974 | -0.183 (-1.67) | -0.341 | -0.433 (-3.95 / -3.92) | -0.622 (-4.53) | -0.551 (-4.65) | -0.846 | 41.5 | -0.067 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 743 | -0.065 (-0.52) | -0.287 | -0.315 (-2.5 / -2.81) | -0.587 (-3.58) | -0.4 (-1.66) | -0.637 | 41.9 | 0.003 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 557 | -0.256 (-1.94) | -0.372 | -0.506 (-3.83 / -3.73) | -0.816 (-5.14) | -0.768 (-4.04) | -1.371 | 37.3 | 0.143 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 475 | -0.371 (-1.49) | -0.322 | -0.621 (-2.49 / -3.39) | -0.733 (-2.54) | -0.564 (-1.2) | 0.129 | 40.0 | -0.311 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 404 | -0.248 (-1.25) | -0.404 | -0.498 (-2.52 / -2.85) | -0.676 (-3.02) | -0.417 (-1.51) | -0.234 | 44.2 | -0.109 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 215 | 0.02 (0.07) | -0.29 | -0.23 (-0.76 / -0.79) | -0.143 (-0.42) | -0.421 (-1.12) | -0.639 | 45.0 | -0.412 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 94 | 0.176 (0.49) | -0.443 | -0.074 (-0.21 / -0.2) | -0.313 (-0.84) | -0.187 (-0.41) | -1.295 | 50.0 | 1.006 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 49 | -1.451 (-1.47) | -0.764 | -1.576 (-1.6 / -1.56) | -1.663 (-1.6) | -1.673 (-1.04) | 0.314 | 46.9 | 1.221 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| EKLEME_ADAYI | BILGI | YUKARI | 8 | 1.208 (1.4) | 0.828 | 0.958 (1.11 / 1.11) | 0.253 (0.25) | 1.17 (0.61) | 3.468 | 60.0 | 0.552 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 320 | 0.444 (0.98) | 0.207 (1.03) | -0.337 (-2.16) |
| ACIL_CIK | 49 | -1.551 (-1.55) | -1.451 (-1.47) | -1.221 (-1.26) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 33 / -0.647 | 33 / -2.371 | 14 / -0.532 | 34.7 |
| EKLEME_ADAYI | 0 / None | 5 / 0.958 | 4 / 0.878 | 1 / None | 87.5 |
| IC_STOP | 0 / None | 260 / 0.082 | 140 / 0.129 | 120 / 0.028 | 90.0 |
| P2_ADAY | 28 / -0.946 | 161 / -0.106 | 90 / -0.37 | 99 / -0.103 | 87.0 |
| P2_DIP_DONUS | 12 / 4.276 | 23 / -1.411 | 18 / 0.361 | 17 / 0.727 | 55.6 |
| P3_HACIM_BEKLE | 0 / None | 496 / -0.506 | 189 / -0.598 | 307 / -0.449 | 98.0 |
| P3_RADAR | 44 / -0.653 | 320 / -0.477 | 180 / -0.399 | 184 / -0.596 | 82.2 |
| P3_SKOR_AL | 222 / -0.862 | 206 / -0.363 | 197 / -0.471 | 98 / 0.069 | 58.3 |
| P4_HAZIRLIK | 0 / None | 908 / -0.433 | 492 / -0.458 | 416 / -0.403 | 78.1 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 741 / -0.316 | 262 / -0.463 | 481 / -0.235 | 60.4 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 70 / -0.074 | 58 / -0.019 | 12 / -0.34 | 98.9 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir. Bu hafta (2026-W53) resmi bakis kaydedildi.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 224 | 29 | -0.558 | -2.56 | -0.406 | 0.326 | **DEVAM** |
| H14c_cikis_yonT3 | 281 | 36 | 0.185 | 0.85 | 0.44 | 0.92 | **DEVAM** |
| H14b_hacim_tetigi | 493 | 22 | -0.186 | 0.799 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 49 | 38 | -0.639 | -0.116 | -0.523 | 0.955 | OLCULEBILIR |
| ACIL_CIK | T3 | 49 | 38 | -1.451 | -0.22 | -1.23 | 0.987 | OLCULEBILIR |
| EKLEME_ADAYI | T1 | 6 | 6 | 1.078 | -0.04 | 1.117 | 0.083 | HUKUM YOK (<20 gun) |
| EKLEME_ADAYI | T3 | 5 | 5 | 1.208 | -0.16 | 1.369 | 0.131 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 295 | 37 | 0.038 | 0.153 | -0.115 | 0.865 | OLCULEBILIR |
| IC_STOP | T3 | 260 | 35 | 0.207 | 0.437 | -0.23 | 0.873 | OLCULEBILIR |
| P2_ADAY | T1 | 205 | 68 | -0.04 | 0.033 | -0.073 | 0.711 | OLCULEBILIR |
| P2_ADAY | T3 | 189 | 66 | 0.02 | 0.108 | -0.088 | 0.645 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 35 | 25 | -0.158 | 0.105 | -0.263 | 0.779 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 35 | 25 | 0.789 | 0.29 | 0.499 | 0.197 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 539 | 37 | -0.122 | -0.11 | -0.012 | 0.576 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 496 | 35 | -0.256 | -0.378 | 0.122 | 0.181 | OLCULEBILIR |
| P3_RADAR | T1 | 391 | 85 | -0.154 | 0.018 | -0.172 | 0.959 | OLCULEBILIR |
| P3_RADAR | T3 | 364 | 83 | -0.248 | 0.02 | -0.268 | 0.933 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 457 | 69 | -0.072 | 0.003 | -0.075 | 0.787 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 428 | 67 | -0.371 | -0.079 | -0.293 | 0.952 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 956 | 72 | -0.091 | -0.046 | -0.045 | 0.76 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 908 | 70 | -0.183 | -0.149 | -0.034 | 0.621 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.089 | -1.046 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.243 | -2.173 | 0.999 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 743 | 65 | -0.037 | -0.052 | 0.015 | 0.409 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 743 | 65 | -0.065 | -0.131 | 0.066 | 0.287 | OLCULEBILIR |
| TASIMA | T1 | 83 | 25 | -0.193 | -0.158 | -0.036 | 0.578 | OLCULEBILIR |
| TASIMA | T3 | 70 | 23 | 0.176 | -0.482 | 0.658 | 0.04 | OLCULEBILIR |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 17 | 11 | -0.455 | 0.054 | -0.509 | 0.844 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 17 | 11 | -0.74 | 0.268 | -1.009 | 0.921 | HUKUM YOK (<20 gun) |
| EKLEME_ADAYI | T1 | 5 | 5 | 1.024 | -0.03 | 1.054 | 0.091 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 295 | 37 | 0.038 | 0.155 | -0.117 | 0.879 | OLCULEBILIR |
| IC_STOP | T3 | 260 | 35 | 0.207 | 0.436 | -0.229 | 0.874 | OLCULEBILIR |
| P2_ADAY | T1 | 104 | 26 | 0.036 | -0.119 | 0.155 | 0.192 | OLCULEBILIR |
| P2_ADAY | T3 | 88 | 24 | 0.061 | -0.418 | 0.479 | 0.07 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 13 | 8 | -0.019 | 0.009 | -0.029 | 0.509 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 13 | 8 | -0.862 | -0.124 | -0.738 | 0.836 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 539 | 37 | -0.122 | -0.109 | -0.013 | 0.571 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 496 | 35 | -0.256 | -0.386 | 0.13 | 0.182 | OLCULEBILIR |
| P3_RADAR | T1 | 207 | 36 | -0.114 | -0.081 | -0.032 | 0.616 | OLCULEBILIR |
| P3_RADAR | T3 | 180 | 34 | -0.375 | -0.404 | 0.028 | 0.45 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 156 | 25 | -0.005 | -0.029 | 0.024 | 0.436 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 127 | 23 | -0.483 | -0.412 | -0.072 | 0.59 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 697 | 38 | -0.127 | -0.117 | -0.01 | 0.557 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 649 | 36 | -0.272 | -0.37 | 0.098 | 0.19 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.248 | 0.453 | 0.314 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.788 | 1.448 | 0.13 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 561 | 32 | -0.092 | -0.127 | 0.034 | 0.319 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 561 | 32 | -0.211 | -0.311 | 0.1 | 0.206 | OLCULEBILIR |
| TASIMA | T1 | 83 | 25 | -0.193 | -0.163 | -0.03 | 0.574 | OLCULEBILIR |
| TASIMA | T3 | 70 | 23 | 0.176 | -0.492 | 0.667 | 0.031 | OLCULEBILIR |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 49 / 38 | -1.576 (-1.6) | -0.382 (-0.57) | -0.257 (-0.38) | AYNI |
| EKLEME_ADAYI | 8 / 7 | 0.958 (1.11) | 0.878 (0.79) | 1.128 (1.02) | AYNI |
| IC_STOP | 320 / 316 | 0.082 (0.41) | 0.078 (0.38) | 0.203 (1.0) | AYNI |
| P2_ADAY | 215 / 189 | -0.23 (-0.76) | -0.28 (-0.83) | -0.03 (-0.09) | AYNI |
| P2_DIP_DONUS | 36 / 26 | 0.539 (0.48) | 0.285 (0.23) | 0.535 (0.42) | AYNI |
| P3_HACIM_BEKLE | 557 / 543 | -0.506 (-3.83) | -0.51 (-3.75) | -0.26 (-1.91) | AYNI |
| P3_RADAR | 404 / 370 | -0.498 (-2.52) | -0.483 (-2.25) | -0.233 (-1.09) | AYNI |
| P3_SKOR_AL | 475 / 409 | -0.621 (-2.49) | -0.513 (-1.83) | -0.263 (-0.94) | AYNI |
| P4_HAZIRLIK | 974 / 939 | -0.433 (-3.95) | -0.45 (-3.99) | -0.2 (-1.77) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 743 / 700 | -0.315 (-2.5) | -0.294 (-2.21) | -0.044 (-0.33) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 94 / 94 | -0.074 (-0.21) | -0.074 (-0.21) | 0.176 (0.49) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 178 | 32 | -0.064 (-0.21) | 43.8 | 0.216 (0.53) |
| ANA (10:15-12:30) | 1035 | 32 | -0.591 (-3.87) | 42.4 | -0.62 (-4.32) |
| KAPANIS (>=15:45) | 606 | 32 | -0.593 (-3.48) | 39.0 | -0.627 (-2.88) |
| OGLE (12:30-15:45) | 842 | 32 | -0.297 (-1.72) | 40.1 | -0.574 (-1.98) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 865 | 32 | -0.784 (-4.63) | 33.1 | -0.943 (-3.93) |
| OBV | 180 | 32 | -0.231 (-0.76) | 42.6 | -0.592 (-1.2) |
| RS | 76 | 29 | 0.378 (0.54) | 49.3 | -0.15 (-0.18) |
| SECTOR | 31 | 19 | -0.102 (-0.16) | 45.8 | -0.935 (-1.22) |
| TREND | 619 | 32 | -0.376 (-2.0) | 42.3 | -0.704 (-1.82) |

## Skor kalibrasyonu (hisse-gun basina ilk giris alarmi, XU100'e gore, maliyet oncesi %)

Skor yukseldikce sonuc iyilesmiyorsa skor yalniz gorsel bir puandir. Betimleyicidir, hukum vermez; esik secmek icin kullanilmaz.

| Skor | Alarm | Gun | T+5 ort | T+5 medyan | T+5 isabet % | T+10 ort | T+10 medyan | T+10 isabet % |
|---|---|---|---|---|---|---|---|---|
| 0-20 | 316 | 80 | 0.01 | -0.3 | 48 | -0.21 | -0.64 | 47 |
| 20-30 | 547 | 86 | -0.13 | -0.41 | 46 | -0.1 | -0.24 | 48 |
| 30-40 | 281 | 80 | 0.24 | -0.41 | 47 | 0.17 | 0.05 | 50 |
| 40-50 | 124 | 62 | -0.04 | -0.63 | 45 | 0.22 | -0.03 | 49 |
| 50-60 | 43 | 28 | -0.23 | 0.28 | 55 | 1.89 | 3.12 | 76 |
| 60-70 | 24 | 18 | -0.37 | -0.81 | 41 | 0.13 | 0.68 | 57 |
| 70+ | 30 | 18 | -0.74 | -0.53 | 44 | 0.28 | -0.18 | 50 |

- Gun ici skor-getiri sira iliskisi T5: -0.0137 (t -0.33, 78 gun; 0 = iliski yok, 1 = tam)
- Gun ici skor-getiri sira iliskisi T10: 0.0086 (t 0.19, 73 gun; 0 = iliski yok, 1 = tam)

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (17.12'ye kadar) + data/kap_liste/arsiv (istege bagli KAP listesi) + data/hak_yahoo.json (17.12 sonrasi, ikincil) - Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu.

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 49 / 3 | -1.576 (-1.6) | -1.673 (-1.62) |
| IC_STOP | 320 / 3 | 0.082 (0.41) | 0.058 (0.29) |
| P2_ADAY | 215 / 2 | -0.23 (-0.76) | -0.236 (-0.78) |
| P3_HACIM_BEKLE | 557 / 4 | -0.506 (-3.83) | -0.5 (-3.79) |
| P3_RADAR | 404 / 1 | -0.498 (-2.52) | -0.502 (-2.52) |
| P3_SKOR_AL | 475 / 2 | -0.621 (-2.49) | -0.621 (-2.48) |
| P4_HAZIRLIK | 974 / 12 | -0.433 (-3.95) | -0.404 (-3.69) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 743 / 15 | -0.315 (-2.5) | -0.303 (-2.35) |
| TASIMA | 94 / 1 | -0.074 (-0.21) | -0.037 (-0.1) |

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
