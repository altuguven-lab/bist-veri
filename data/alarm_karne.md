# Alarm Karnesi

Uretim: 2026-12-16T23:16 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 173 | 0.139 (0.62) | -0.092 | 0.014 (0.06 / 0.07) | 0.448 (1.81) | 0.004 (0.02) | 0.205 | 52.6 | 0.256 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 31 | 0.966 (0.76) | -0.452 | 0.716 (0.56 / 0.55) | 0.395 (0.32) | 0.772 (0.68) | 2.782 | 38.7 | 0.828 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 746 | -0.172 (-1.42) | -0.33 | -0.422 (-3.49 / -3.27) | -0.627 (-3.78) | -0.47 (-2.88) | -0.607 | 42.3 | -0.127 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 611 | 0.001 (0.01) | -0.294 | -0.249 (-1.62 / -1.94) | -0.541 (-2.68) | -0.262 (-0.87) | -0.088 | 43.9 | 0.06 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 389 | -0.384 (-1.37) | -0.336 | -0.634 (-2.26 / -3.12) | -0.707 (-2.2) | -0.371 (-0.68) | 0.529 | 40.2 | -0.357 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 354 | -0.384 (-2.26) | -0.406 | -0.634 (-3.73 / -3.81) | -1.04 (-4.8) | -0.922 (-3.61) | -1.108 | 37.7 | -0.014 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 308 | -0.185 (-0.88) | -0.426 | -0.435 (-2.06 / -2.24) | -0.573 (-2.36) | -0.093 (-0.32) | 0.305 | 47.3 | -0.138 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 163 | -0.058 (-0.16) | -0.354 | -0.308 (-0.84 / -0.91) | -0.251 (-0.6) | -0.42 (-0.86) | -0.323 | 45.7 | -0.627 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 46 | -1.256 (-1.24) | -0.76 | -1.381 (-1.36 / -1.32) | -1.523 (-1.47) | -1.352 (-0.77) | 0.534 | 47.8 | 1.031 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 45 | -0.157 (-0.35) | -0.878 | -0.407 (-0.91 / -0.84) | -0.595 (-1.54) | -0.125 (-0.27) | 0.267 | 55.3 | 0.395 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| EKLEME_ADAYI | BILGI | YUKARI | 4 | 2.051 (1.68) | 1.121 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 173 | 1.425 (3.2) | 0.139 (0.62) | -0.256 (-1.16) |
| ACIL_CIK | 46 | -1.307 (-1.28) | -1.256 (-1.24) | -1.031 (-1.03) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 30 / -0.254 | 30 / -2.151 | 14 / -0.532 | 34.8 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 75.0 |
| IC_STOP | 0 / None | 152 / 0.014 | 86 / -0.172 | 66 / 0.257 | 89.0 |
| P2_ADAY | 28 / -0.946 | 123 / -0.163 | 64 / -0.565 | 87 / -0.119 | 83.4 |
| P2_DIP_DONUS | 12 / 4.276 | 19 / -1.533 | 15 / 0.536 | 16 / 0.884 | 51.6 |
| P3_HACIM_BEKLE | 0 / None | 310 / -0.634 | 116 / -0.918 | 194 / -0.465 | 98.3 |
| P3_RADAR | 44 / -0.653 | 248 / -0.396 | 133 / -0.173 | 159 / -0.654 | 76.9 |
| P3_SKOR_AL | 222 / -0.862 | 149 / -0.294 | 140 / -0.442 | 98 / 0.069 | 49.1 |
| P4_HAZIRLIK | 0 / None | 683 / -0.422 | 353 / -0.401 | 330 / -0.444 | 73.7 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 567 / -0.249 | 185 / -0.623 | 384 / -0.069 | 59.6 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 38 / -0.407 | 29 / -0.323 | 9 / -0.676 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 125 | 17 | -0.75 | -2.14 | -0.321 | 0.765 | **DEVAM** |
| H14c_cikis_yonT3 | 170 | 24 | 0.192 | 0.69 | 0.41 | 0.851 | **DEVAM** |
| H14b_hacim_tetigi | 274 | 12 | -0.241 | 0.75 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 46 | 35 | -0.635 | -0.131 | -0.504 | 0.949 | OLCULEBILIR |
| ACIL_CIK | T3 | 46 | 35 | -1.256 | -0.272 | -0.984 | 0.966 | OLCULEBILIR |
| IC_STOP | T1 | 161 | 25 | 0.033 | 0.144 | -0.112 | 0.793 | OLCULEBILIR |
| IC_STOP | T3 | 152 | 23 | 0.139 | 0.403 | -0.264 | 0.888 | OLCULEBILIR |
| P2_ADAY | T1 | 159 | 58 | -0.104 | 0.079 | -0.184 | 0.885 | OLCULEBILIR |
| P2_ADAY | T3 | 151 | 56 | -0.058 | 0.291 | -0.349 | 0.904 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 31 | 22 | -0.202 | 0.108 | -0.309 | 0.802 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 31 | 22 | 0.966 | 0.335 | 0.631 | 0.143 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 337 | 25 | -0.156 | -0.106 | -0.05 | 0.692 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 310 | 23 | -0.384 | -0.36 | -0.024 | 0.568 | OLCULEBILIR |
| P3_RADAR | T1 | 303 | 74 | -0.176 | 0.061 | -0.237 | 0.981 | OLCULEBILIR |
| P3_RADAR | T3 | 292 | 72 | -0.185 | 0.138 | -0.323 | 0.956 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 384 | 59 | -0.086 | 0.029 | -0.115 | 0.859 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 371 | 57 | -0.384 | -0.017 | -0.366 | 0.966 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 724 | 60 | -0.08 | -0.025 | -0.055 | 0.776 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 683 | 58 | -0.172 | -0.06 | -0.112 | 0.817 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.103 | -1.06 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.264 | -2.195 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 592 | 56 | -0.044 | -0.054 | 0.01 | 0.452 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 569 | 55 | 0.001 | -0.085 | 0.086 | 0.257 | OLCULEBILIR |
| TASIMA | T1 | 40 | 15 | -0.628 | -0.102 | -0.525 | 0.981 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 38 | 14 | -0.157 | -0.394 | 0.237 | 0.282 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 14 | 8 | -0.403 | 0.049 | -0.452 | 0.78 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 14 | 8 | 0.053 | 0.216 | -0.163 | 0.584 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 161 | 25 | 0.033 | 0.143 | -0.11 | 0.779 | OLCULEBILIR |
| IC_STOP | T3 | 152 | 23 | 0.139 | 0.395 | -0.256 | 0.889 | OLCULEBILIR |
| P2_ADAY | T1 | 58 | 16 | -0.079 | -0.101 | 0.022 | 0.461 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 50 | 14 | -0.143 | -0.314 | 0.171 | 0.322 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.014 | -0.125 | 0.596 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.13 | -0.857 | 0.85 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 337 | 25 | -0.156 | -0.109 | -0.047 | 0.69 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 310 | 23 | -0.384 | -0.355 | -0.029 | 0.572 | OLCULEBILIR |
| P3_RADAR | T1 | 119 | 25 | -0.138 | -0.052 | -0.086 | 0.693 | OLCULEBILIR |
| P3_RADAR | T3 | 108 | 23 | -0.289 | -0.347 | 0.059 | 0.41 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 83 | 15 | -0.008 | 0.032 | -0.04 | 0.558 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 70 | 13 | -0.639 | -0.328 | -0.311 | 0.812 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 465 | 26 | -0.129 | -0.123 | -0.006 | 0.524 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 424 | 24 | -0.301 | -0.337 | 0.035 | 0.404 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.264 | 0.437 | 0.288 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.78 | 1.456 | 0.121 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 410 | 23 | -0.123 | -0.159 | 0.036 | 0.338 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 387 | 22 | -0.179 | -0.325 | 0.145 | 0.159 | OLCULEBILIR |
| TASIMA | T1 | 40 | 15 | -0.628 | -0.113 | -0.515 | 0.974 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 38 | 14 | -0.157 | -0.402 | 0.245 | 0.281 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 46 / 37 | -1.381 (-1.36) | -0.378 (-0.56) | -0.253 (-0.37) | AYNI |
| EKLEME_ADAYI | 4 / 3 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 173 / 173 | 0.014 (0.06) | 0.014 (0.06) | 0.139 (0.62) | AYNI |
| P2_ADAY | 163 / 145 | -0.308 (-0.84) | -0.314 (-0.77) | -0.064 (-0.16) | AYNI |
| P2_DIP_DONUS | 31 / 26 | 0.716 (0.56) | 1.372 (0.97) | 1.622 (1.15) | AYNI |
| P3_HACIM_BEKLE | 354 / 354 | -0.634 (-3.73) | -0.634 (-3.73) | -0.384 (-2.26) | AYNI |
| P3_RADAR | 308 / 279 | -0.435 (-2.06) | -0.397 (-1.73) | -0.147 (-0.64) | AYNI |
| P3_SKOR_AL | 389 / 327 | -0.634 (-2.26) | -0.535 (-1.67) | -0.285 (-0.89) | AYNI |
| P4_HAZIRLIK | 746 / 723 | -0.422 (-3.49) | -0.442 (-3.57) | -0.192 (-1.55) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 611 / 589 | -0.249 (-1.62) | -0.22 (-1.38) | 0.03 (0.19) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 45 / 45 | -0.407 (-0.91) | -0.407 (-0.91) | -0.157 (-0.35) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 124 | 29 | -0.28 (-0.72) | 46.0 | 0.102 (0.19) |
| ANA (10:15-12:30) | 742 | 32 | -0.626 (-3.36) | 42.6 | -0.5 (-3.06) |
| KAPANIS (>=15:45) | 495 | 32 | -0.549 (-2.85) | 40.3 | -0.461 (-1.81) |
| OGLE (12:30-15:45) | 630 | 32 | -0.273 (-1.3) | 42.2 | -0.446 (-1.17) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 607 | 32 | -0.868 (-4.08) | 31.9 | -1.215 (-3.73) |
| OBV | 132 | 32 | -0.319 (-0.87) | 43.2 | -0.767 (-1.17) |
| RS | 49 | 28 | 0.263 (0.46) | 54.2 | -0.452 (-0.59) |
| SECTOR | 15 | 11 | -0.826 (-1.27) | 53.3 | -1.364 (-2.13) |
| TREND | 298 | 31 | -0.367 (-1.47) | 44.6 | -0.008 (-0.05) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu).

- Bayrakli olay (T+10 penceresinde): 110; V163 olaylarindan T+3 penceresinde: 22
- Son bayraklilar: TCELL P3_HACIM_BEKLE 2026-12-01 (hk 2026-12-09, +6), TCELL P3_SKOR_AL 2026-12-01 (hk 2026-12-09, +6), TCELL P2_ADAY 2026-12-01 (hk 2026-12-09, +6), TCELL SEKTOR_ROTASYONU 2026-12-02 (hk 2026-12-09, +5), TCELL P4_HAZIRLIK 2026-12-02 (hk 2026-12-09, +5), TCELL P3_HACIM_BEKLE 2026-12-02 (hk 2026-12-09, +5), TCELL SEKTOR_ROTASYONU 2026-12-03 (hk 2026-12-09, +4), TCELL P4_HAZIRLIK 2026-12-08 (hk 2026-12-09, +1), TCELL SEKTOR_ROTASYONU 2026-12-08 (hk 2026-12-09, +1), TCELL ACIL_CIK 2026-12-09 (hk 2026-12-09, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 46 / 3 | -1.381 (-1.36) | -1.471 (-1.38) |
| IC_STOP | 173 / 1 | 0.014 (0.06) | -0.016 (-0.07) |
| P2_ADAY | 163 / 1 | -0.308 (-0.84) | -0.309 (-0.83) |
| P3_HACIM_BEKLE | 354 / 4 | -0.634 (-3.73) | -0.627 (-3.69) |
| P3_SKOR_AL | 389 / 1 | -0.634 (-2.26) | -0.63 (-2.24) |
| P4_HAZIRLIK | 746 / 10 | -0.422 (-3.49) | -0.377 (-3.14) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 611 / 13 | -0.249 (-1.62) | -0.227 (-1.44) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-16, 114 islem gunu; gunluk alarm medyani 22.5, GUNLUK_OZET medyani 27.0.
- Ham kayit 7258, eventId tekrari 256, tekil 7002.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 43, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-07 (25/0), 2026-10-05 (45/20), 2026-09-18 (3/4), 2026-09-17 (0/0), 2026-09-16 (0/0), 2026-09-15 (0/0), 2026-09-14 (0/0), 2026-09-11 (0/0), 2026-09-10 (0/0), 2026-09-09 (0/0), 2026-09-08 (0/0), 2026-09-07 (0/0), 2026-09-04 (6/0)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 7}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
