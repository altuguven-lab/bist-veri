# Alarm Karnesi

Uretim: 2026-12-19T07:41 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 190 | 0.145 (0.67) | -0.09 | 0.02 (0.09 / 0.1) | 0.414 (1.76) | 0.034 (0.18) | 0.584 | 53.4 | 0.278 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 31 | 0.966 (0.76) | -0.452 | 0.716 (0.56 / 0.55) | 0.395 (0.32) | 0.772 (0.68) | 2.457 | 38.7 | 0.828 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 790 | -0.16 (-1.3) | -0.321 | -0.41 (-3.33 / -3.3) | -0.617 (-3.84) | -0.496 (-3.4) | -0.658 | 42.7 | -0.107 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 638 | -0.029 (-0.19) | -0.277 | -0.279 (-1.85 / -2.23) | -0.547 (-2.83) | -0.268 (-0.94) | -0.283 | 43.8 | 0.055 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 404 | -0.398 (-1.47) | -0.326 | -0.648 (-2.4 / -3.28) | -0.744 (-2.38) | -0.45 (-0.86) | 0.449 | 40.1 | -0.376 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 318 | -0.233 (-1.13) | -0.432 | -0.483 (-2.34 / -2.56) | -0.631 (-2.65) | -0.174 (-0.63) | 0.136 | 46.2 | -0.139 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 169 | -0.058 (-0.17) | -0.357 | -0.308 (-0.88 / -0.95) | -0.238 (-0.6) | -0.409 (-0.9) | -0.359 | 45.9 | -0.587 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 50 | -0.128 (-0.3) | -0.801 | -0.378 (-0.89 / -0.8) | -0.472 (-1.22) | -0.254 (-0.72) | -0.327 | 55.0 | 0.443 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 47 | -1.256 (-1.24) | -0.76 | -1.381 (-1.36 / -1.32) | -1.523 (-1.47) | -1.441 (-0.84) | 0.574 | 47.8 | 1.031 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 388 | -0.37 (-2.2) | -0.378 | -0.62 (-3.69 / -3.96) | -0.991 (-4.86) | -0.915 (-4.02) | -1.336 | 38.0 | -0.014 | **TERS** |
| EKLEME_ADAYI | BILGI | YUKARI | 4 | 1.4 (1.29) | 1.121 | 1.15 (1.06 / 1.06) | 0.251 (0.19) | 2.662 (0.96) | 5.107 | 50.0 | 0.457 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 190 | 1.383 (3.26) | 0.145 (0.67) | -0.278 (-1.33) |
| ACIL_CIK | 47 | -1.307 (-1.28) | -1.256 (-1.24) | -1.031 (-1.03) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 30 / -0.254 | 30 / -2.151 | 14 / -0.532 | 34.0 |
| EKLEME_ADAYI | 0 / None | 4 / 1.15 | 3 / 1.106 | 1 / None | 75.0 |
| IC_STOP | 0 / None | 161 / 0.02 | 91 / -0.148 | 70 / 0.24 | 90.0 |
| P2_ADAY | 28 / -0.946 | 131 / -0.172 | 70 / -0.541 | 89 / -0.126 | 84.0 |
| P2_DIP_DONUS | 12 / 4.276 | 19 / -1.533 | 15 / 0.536 | 16 / 0.884 | 51.6 |
| P3_HACIM_BEKLE | 0 / None | 337 / -0.62 | 129 / -0.927 | 208 / -0.43 | 98.5 |
| P3_RADAR | 44 / -0.653 | 259 / -0.454 | 143 / -0.28 | 160 / -0.664 | 77.7 |
| P3_SKOR_AL | 222 / -0.862 | 162 / -0.356 | 153 / -0.495 | 98 / 0.069 | 51.0 |
| P4_HAZIRLIK | 0 / None | 724 / -0.41 | 388 / -0.39 | 336 / -0.433 | 74.4 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 590 / -0.28 | 196 / -0.6 | 396 / -0.121 | 59.6 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 40 / -0.378 | 31 / -0.292 | 9 / -0.676 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir. Bu hafta (2026-W51) resmi bakis kaydedildi.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 146 | 19 | -0.754 | -2.5 | -0.236 | 0.886 | **DEVAM** |
| H14c_cikis_yonT3 | 179 | 26 | 0.195 | 0.74 | 0.389 | 0.84 | **DEVAM** |
| H14b_hacim_tetigi | 314 | 14 | -0.288 | 0.87 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 46 | 35 | -0.635 | -0.131 | -0.504 | 0.949 | OLCULEBILIR |
| ACIL_CIK | T3 | 46 | 35 | -1.256 | -0.272 | -0.984 | 0.966 | OLCULEBILIR |
| IC_STOP | T1 | 179 | 27 | 0.035 | 0.13 | -0.095 | 0.767 | OLCULEBILIR |
| IC_STOP | T3 | 161 | 25 | 0.145 | 0.385 | -0.24 | 0.864 | OLCULEBILIR |
| P2_ADAY | T1 | 164 | 60 | -0.107 | 0.073 | -0.18 | 0.868 | OLCULEBILIR |
| P2_ADAY | T3 | 159 | 58 | -0.058 | 0.274 | -0.333 | 0.9 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 31 | 22 | -0.202 | 0.128 | -0.329 | 0.818 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 31 | 22 | 0.966 | 0.379 | 0.586 | 0.16 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 366 | 27 | -0.128 | -0.096 | -0.032 | 0.639 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 337 | 25 | -0.37 | -0.321 | -0.049 | 0.627 | OLCULEBILIR |
| P3_RADAR | T1 | 309 | 76 | -0.182 | 0.055 | -0.237 | 0.985 | OLCULEBILIR |
| P3_RADAR | T3 | 303 | 74 | -0.233 | 0.136 | -0.369 | 0.975 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 391 | 61 | -0.076 | 0.026 | -0.102 | 0.836 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 384 | 59 | -0.398 | 0.001 | -0.399 | 0.986 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 761 | 62 | -0.071 | -0.023 | -0.048 | 0.769 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 724 | 60 | -0.16 | -0.057 | -0.102 | 0.813 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.105 | -1.062 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.266 | -2.197 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 635 | 58 | -0.027 | -0.046 | 0.018 | 0.395 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 592 | 56 | -0.029 | -0.095 | 0.066 | 0.302 | OLCULEBILIR |
| TASIMA | T1 | 46 | 17 | -0.551 | -0.101 | -0.45 | 0.971 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 40 | 15 | -0.128 | -0.403 | 0.274 | 0.234 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 14 | 8 | -0.403 | 0.049 | -0.452 | 0.78 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 14 | 8 | 0.053 | 0.216 | -0.163 | 0.584 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 179 | 27 | 0.035 | 0.13 | -0.095 | 0.776 | OLCULEBILIR |
| IC_STOP | T3 | 161 | 25 | 0.145 | 0.389 | -0.243 | 0.87 | OLCULEBILIR |
| P2_ADAY | T1 | 63 | 18 | -0.089 | -0.096 | 0.007 | 0.486 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 58 | 16 | -0.133 | -0.26 | 0.127 | 0.368 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.014 | -0.124 | 0.599 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.203 | -0.784 | 0.815 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 366 | 27 | -0.128 | -0.095 | -0.033 | 0.619 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 337 | 25 | -0.37 | -0.323 | -0.048 | 0.606 | OLCULEBILIR |
| P3_RADAR | T1 | 125 | 27 | -0.155 | -0.052 | -0.104 | 0.734 | OLCULEBILIR |
| P3_RADAR | T3 | 119 | 25 | -0.4 | -0.313 | -0.087 | 0.627 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 90 | 17 | 0.028 | 0.021 | 0.007 | 0.482 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 83 | 15 | -0.666 | -0.222 | -0.444 | 0.921 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 502 | 28 | -0.112 | -0.111 | -0.001 | 0.495 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 465 | 26 | -0.271 | -0.315 | 0.043 | 0.372 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.24 | 0.462 | 0.28 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.732 | 1.504 | 0.107 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 453 | 25 | -0.092 | -0.133 | 0.04 | 0.317 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 410 | 23 | -0.213 | -0.333 | 0.121 | 0.2 | OLCULEBILIR |
| TASIMA | T1 | 46 | 17 | -0.551 | -0.103 | -0.448 | 0.964 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 40 | 15 | -0.128 | -0.398 | 0.27 | 0.256 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 47 / 38 | -1.381 (-1.36) | -0.378 (-0.56) | -0.253 (-0.37) | AYNI |
| EKLEME_ADAYI | 4 / 3 | 1.15 (1.06) | 1.106 (0.72) | 1.356 (0.89) | AYNI |
| IC_STOP | 190 / 190 | 0.02 (0.09) | 0.02 (0.09) | 0.145 (0.67) | AYNI |
| P2_ADAY | 169 / 151 | -0.308 (-0.88) | -0.314 (-0.81) | -0.064 (-0.17) | AYNI |
| P2_DIP_DONUS | 31 / 26 | 0.716 (0.56) | 1.372 (0.97) | 1.622 (1.15) | AYNI |
| P3_HACIM_BEKLE | 388 / 388 | -0.62 (-3.69) | -0.62 (-3.69) | -0.37 (-2.2) | AYNI |
| P3_RADAR | 318 / 289 | -0.483 (-2.34) | -0.451 (-2.01) | -0.201 (-0.9) | AYNI |
| P3_SKOR_AL | 404 / 342 | -0.648 (-2.4) | -0.557 (-1.81) | -0.307 (-1.0) | AYNI |
| P4_HAZIRLIK | 790 / 767 | -0.41 (-3.33) | -0.429 (-3.41) | -0.179 (-1.42) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 638 / 616 | -0.279 (-1.85) | -0.253 (-1.62) | -0.003 (-0.02) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 50 / 50 | -0.378 (-0.89) | -0.378 (-0.89) | -0.128 (-0.3) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 130 | 29 | -0.326 (-0.91) | 44.7 | 0.183 (0.32) |
| ANA (10:15-12:30) | 786 | 32 | -0.63 (-3.54) | 43.0 | -0.545 (-3.41) |
| KAPANIS (>=15:45) | 512 | 32 | -0.502 (-2.61) | 40.9 | -0.586 (-2.3) |
| OGLE (12:30-15:45) | 672 | 32 | -0.31 (-1.52) | 41.5 | -0.44 (-1.21) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 670 | 32 | -0.864 (-4.16) | 32.9 | -1.132 (-3.76) |
| OBV | 144 | 32 | -0.172 (-0.47) | 46.8 | -0.732 (-1.17) |
| RS | 54 | 28 | 0.287 (0.51) | 55.1 | -0.349 (-0.51) |
| SECTOR | 16 | 11 | -0.826 (-1.27) | 53.3 | -1.364 (-2.13) |
| TREND | 326 | 31 | -0.395 (-1.71) | 43.0 | -0.227 (-0.89) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu).

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 47 / 3 | -1.381 (-1.36) | -1.471 (-1.38) |
| IC_STOP | 190 / 3 | 0.02 (0.09) | -0.008 (-0.04) |
| P2_ADAY | 169 / 2 | -0.308 (-0.88) | -0.316 (-0.89) |
| P3_HACIM_BEKLE | 388 / 4 | -0.62 (-3.69) | -0.613 (-3.64) |
| P3_RADAR | 318 / 1 | -0.483 (-2.34) | -0.487 (-2.35) |
| P3_SKOR_AL | 404 / 2 | -0.648 (-2.4) | -0.648 (-2.38) |
| P4_HAZIRLIK | 790 / 12 | -0.41 (-3.33) | -0.372 (-3.04) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 638 / 15 | -0.279 (-1.85) | -0.263 (-1.69) |
| TASIMA | 50 / 1 | -0.378 (-0.89) | -0.378 (-0.89) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-18, 116 islem gunu; gunluk alarm medyani 23.0, GUNLUK_OZET medyani 27.0.
- Ham kayit 7662, eventId tekrari 256, tekil 7406.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 43, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-07 (25/0), 2026-10-05 (45/20), 2026-09-18 (3/4), 2026-09-17 (0/0), 2026-09-16 (0/0), 2026-09-15 (0/0), 2026-09-14 (0/0), 2026-09-11 (0/0), 2026-09-10 (0/0), 2026-09-09 (0/0), 2026-09-08 (0/0), 2026-09-07 (0/0), 2026-09-04 (6/0)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 7}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
