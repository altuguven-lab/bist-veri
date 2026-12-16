# Alarm Karnesi

Uretim: 2026-12-16T07:47 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 174 | 0.138 (0.61) | -0.085 | 0.013 (0.06 / 0.06) | 0.447 (1.81) | 0.006 (0.03) | 0.194 | 52.0 | 0.257 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 31 | 0.966 (0.76) | -0.452 | 0.716 (0.56 / 0.55) | 0.395 (0.32) | 0.772 (0.68) | 2.782 | 38.7 | 0.828 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 747 | -0.172 (-1.42) | -0.329 | -0.422 (-3.48 / -3.27) | -0.627 (-3.78) | -0.472 (-2.91) | -0.604 | 42.3 | -0.132 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 611 | -0.004 (-0.02) | -0.294 | -0.254 (-1.66 / -1.98) | -0.545 (-2.73) | -0.259 (-0.86) | -0.088 | 43.9 | 0.051 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 390 | -0.378 (-1.35) | -0.341 | -0.628 (-2.24 / -3.09) | -0.701 (-2.18) | -0.371 (-0.68) | 0.523 | 40.2 | -0.352 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 354 | -0.387 (-2.28) | -0.406 | -0.637 (-3.76 / -3.84) | -1.042 (-4.82) | -0.928 (-3.66) | -1.112 | 37.7 | -0.013 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 308 | -0.185 (-0.88) | -0.433 | -0.435 (-2.06 / -2.24) | -0.574 (-2.36) | -0.086 (-0.29) | 0.316 | 47.3 | -0.13 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 163 | -0.066 (-0.18) | -0.375 | -0.316 (-0.86 / -0.93) | -0.259 (-0.62) | -0.42 (-0.86) | -0.344 | 45.7 | -0.618 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 46 | -1.256 (-1.24) | -0.76 | -1.381 (-1.36 / -1.32) | -1.523 (-1.47) | -1.352 (-0.77) | 0.534 | 47.8 | 1.031 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 45 | -0.108 (-0.24) | -0.878 | -0.358 (-0.8 / -0.73) | -0.545 (-1.35) | -0.125 (-0.27) | 0.259 | 55.3 | 0.451 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| EKLEME_ADAYI | BILGI | YUKARI | 4 | 2.051 (1.68) | 1.05 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 174 | 1.423 (3.19) | 0.138 (0.61) | -0.257 (-1.17) |
| ACIL_CIK | 46 | -1.307 (-1.28) | -1.256 (-1.24) | -1.031 (-1.03) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 30 / -0.254 | 30 / -2.151 | 14 / -0.532 | 34.8 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 75.0 |
| IC_STOP | 0 / None | 152 / 0.013 | 86 / -0.198 | 66 / 0.289 | 89.1 |
| P2_ADAY | 28 / -0.946 | 123 / -0.172 | 64 / -0.57 | 87 / -0.129 | 83.4 |
| P2_DIP_DONUS | 12 / 4.276 | 19 / -1.533 | 15 / 0.536 | 16 / 0.884 | 51.6 |
| P3_HACIM_BEKLE | 0 / None | 310 / -0.637 | 116 / -0.903 | 194 / -0.477 | 98.3 |
| P3_RADAR | 44 / -0.653 | 248 / -0.397 | 133 / -0.172 | 159 / -0.656 | 76.9 |
| P3_SKOR_AL | 222 / -0.862 | 149 / -0.279 | 140 / -0.426 | 98 / 0.069 | 49.2 |
| P4_HAZIRLIK | 0 / None | 683 / -0.422 | 353 / -0.4 | 330 / -0.445 | 73.8 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 567 / -0.254 | 185 / -0.634 | 384 / -0.07 | 59.6 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 38 / -0.358 | 29 / -0.26 | 9 / -0.676 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 125 | 17 | -0.742 | -2.09 | -0.319 | 0.761 | **DEVAM** |
| H14c_cikis_yonT3 | 170 | 24 | 0.191 | 0.69 | 0.41 | 0.852 | **DEVAM** |
| H14b_hacim_tetigi | 274 | 12 | -0.204 | 0.734 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 46 | 35 | -0.635 | -0.131 | -0.504 | 0.949 | OLCULEBILIR |
| ACIL_CIK | T3 | 46 | 35 | -1.256 | -0.272 | -0.984 | 0.966 | OLCULEBILIR |
| IC_STOP | T1 | 161 | 25 | 0.04 | 0.144 | -0.104 | 0.772 | OLCULEBILIR |
| IC_STOP | T3 | 152 | 23 | 0.138 | 0.403 | -0.265 | 0.889 | OLCULEBILIR |
| P2_ADAY | T1 | 159 | 58 | -0.125 | 0.081 | -0.206 | 0.907 | OLCULEBILIR |
| P2_ADAY | T3 | 151 | 56 | -0.066 | 0.291 | -0.357 | 0.909 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 31 | 22 | -0.202 | 0.108 | -0.309 | 0.802 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 31 | 22 | 0.966 | 0.335 | 0.631 | 0.143 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 337 | 25 | -0.156 | -0.106 | -0.05 | 0.692 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 310 | 23 | -0.387 | -0.36 | -0.027 | 0.573 | OLCULEBILIR |
| P3_RADAR | T1 | 303 | 74 | -0.183 | 0.062 | -0.245 | 0.988 | OLCULEBILIR |
| P3_RADAR | T3 | 292 | 72 | -0.185 | 0.139 | -0.324 | 0.956 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 384 | 59 | -0.091 | 0.03 | -0.121 | 0.871 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 371 | 57 | -0.378 | -0.017 | -0.361 | 0.965 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 724 | 60 | -0.079 | -0.024 | -0.055 | 0.768 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 683 | 58 | -0.172 | -0.06 | -0.112 | 0.821 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.103 | -1.06 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.264 | -2.195 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 592 | 56 | -0.044 | -0.054 | 0.01 | 0.452 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 569 | 55 | -0.004 | -0.084 | 0.081 | 0.272 | OLCULEBILIR |
| TASIMA | T1 | 40 | 15 | -0.628 | -0.102 | -0.525 | 0.981 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 38 | 14 | -0.108 | -0.396 | 0.287 | 0.249 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 14 | 8 | -0.403 | 0.049 | -0.452 | 0.78 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 14 | 8 | 0.053 | 0.216 | -0.163 | 0.584 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 161 | 25 | 0.04 | 0.142 | -0.102 | 0.761 | OLCULEBILIR |
| IC_STOP | T3 | 152 | 23 | 0.138 | 0.395 | -0.256 | 0.891 | OLCULEBILIR |
| P2_ADAY | T1 | 58 | 16 | -0.136 | -0.098 | -0.038 | 0.557 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 50 | 14 | -0.167 | -0.311 | 0.144 | 0.356 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.014 | -0.125 | 0.596 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.13 | -0.857 | 0.85 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 337 | 25 | -0.156 | -0.108 | -0.048 | 0.686 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 310 | 23 | -0.387 | -0.355 | -0.032 | 0.582 | OLCULEBILIR |
| P3_RADAR | T1 | 119 | 25 | -0.156 | -0.051 | -0.106 | 0.738 | OLCULEBILIR |
| P3_RADAR | T3 | 108 | 23 | -0.29 | -0.347 | 0.057 | 0.411 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 83 | 15 | -0.033 | 0.035 | -0.068 | 0.616 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 70 | 13 | -0.607 | -0.328 | -0.279 | 0.791 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 465 | 26 | -0.127 | -0.122 | -0.005 | 0.52 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 424 | 24 | -0.301 | -0.336 | 0.035 | 0.409 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.264 | 0.437 | 0.288 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.78 | 1.456 | 0.121 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 410 | 23 | -0.123 | -0.159 | 0.036 | 0.338 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 387 | 22 | -0.186 | -0.324 | 0.138 | 0.17 | OLCULEBILIR |
| TASIMA | T1 | 40 | 15 | -0.628 | -0.113 | -0.515 | 0.974 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 38 | 14 | -0.108 | -0.404 | 0.295 | 0.252 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 46 / 37 | -1.381 (-1.36) | -0.378 (-0.56) | -0.253 (-0.37) | AYNI |
| EKLEME_ADAYI | 4 / 3 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 174 / 174 | 0.013 (0.06) | 0.013 (0.06) | 0.138 (0.61) | AYNI |
| P2_ADAY | 163 / 145 | -0.316 (-0.86) | -0.323 (-0.8) | -0.073 (-0.18) | AYNI |
| P2_DIP_DONUS | 31 / 26 | 0.716 (0.56) | 1.372 (0.97) | 1.622 (1.15) | AYNI |
| P3_HACIM_BEKLE | 354 / 354 | -0.637 (-3.76) | -0.637 (-3.76) | -0.387 (-2.28) | AYNI |
| P3_RADAR | 308 / 279 | -0.435 (-2.06) | -0.397 (-1.73) | -0.147 (-0.64) | AYNI |
| P3_SKOR_AL | 390 / 328 | -0.628 (-2.24) | -0.528 (-1.65) | -0.278 (-0.87) | AYNI |
| P4_HAZIRLIK | 747 / 724 | -0.422 (-3.48) | -0.442 (-3.57) | -0.192 (-1.55) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 611 / 589 | -0.254 (-1.66) | -0.225 (-1.42) | 0.025 (0.16) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 45 / 45 | -0.358 (-0.8) | -0.358 (-0.8) | -0.108 (-0.24) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 124 | 29 | -0.285 (-0.74) | 46.0 | 0.052 (0.1) |
| ANA (10:15-12:30) | 744 | 32 | -0.626 (-3.36) | 42.6 | -0.497 (-3.05) |
| KAPANIS (>=15:45) | 495 | 32 | -0.552 (-2.85) | 40.3 | -0.458 (-1.8) |
| OGLE (12:30-15:45) | 630 | 32 | -0.269 (-1.28) | 42.2 | -0.443 (-1.16) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 609 | 32 | -0.879 (-4.27) | 31.9 | -1.223 (-3.79) |
| OBV | 132 | 32 | -0.308 (-0.83) | 43.2 | -0.747 (-1.12) |
| RS | 49 | 28 | 0.257 (0.45) | 54.2 | -0.493 (-0.63) |
| SECTOR | 15 | 11 | -0.826 (-1.27) | 53.3 | -1.364 (-2.13) |
| TREND | 298 | 31 | -0.35 (-1.47) | 44.6 | -0.002 (-0.01) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu).

- Bayrakli olay (T+10 penceresinde): 137; V163 olaylarindan T+3 penceresinde: 34
- Son bayraklilar: BIMAS IC_STOP 2026-12-10 (hk 2026-12-16, +3), BIMAS P3_HACIM_BEKLE 2026-12-10 (hk 2026-12-16, +3), BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +2), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +2), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +1), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +1), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +1), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS TASIMA 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 46 / 3 | -1.381 (-1.36) | -1.471 (-1.38) |
| IC_STOP | 174 / 3 | 0.013 (0.06) | -0.001 (-0.0) |
| P2_ADAY | 163 / 2 | -0.316 (-0.86) | -0.317 (-0.86) |
| P3_HACIM_BEKLE | 354 / 5 | -0.637 (-3.76) | -0.638 (-3.76) |
| P3_RADAR | 308 / 1 | -0.435 (-2.06) | -0.435 (-2.06) |
| P3_SKOR_AL | 390 / 2 | -0.628 (-2.24) | -0.623 (-2.22) |
| P4_HAZIRLIK | 747 / 13 | -0.422 (-3.48) | -0.38 (-3.16) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 611 / 15 | -0.254 (-1.66) | -0.235 (-1.51) |
| TASIMA | 45 / 1 | -0.358 (-0.8) | -0.358 (-0.8) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-16, 113 islem gunu; gunluk alarm medyani 22, GUNLUK_OZET medyani 27.
- Ham kayit 7119, eventId tekrari 245, tekil 6874.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 43, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-07 (25/0), 2026-10-05 (45/20), 2026-09-18 (3/4), 2026-09-17 (0/0), 2026-09-16 (0/0), 2026-09-15 (0/0), 2026-09-14 (0/0), 2026-09-11 (0/0), 2026-09-10 (0/0), 2026-09-09 (0/0), 2026-09-08 (0/0), 2026-09-07 (0/0), 2026-09-04 (6/0)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 7}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
