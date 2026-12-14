# Alarm Karnesi

Uretim: 2026-12-14T16:42 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P2_DIP_DONUS | BILGI | YUKARI | 31 | 0.966 (0.76) | -0.452 | 0.716 (0.56 / 0.55) | 0.395 (0.32) | 0.772 (0.68) | 2.782 | 38.7 | 0.828 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 724 | -0.159 (-1.27) | -0.352 | -0.409 (-3.26 / -3.12) | -0.642 (-3.74) | -0.487 (-3.0) | -0.561 | 42.9 | -0.132 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 592 | -0.029 (-0.19) | -0.294 | -0.279 (-1.8 / -2.16) | -0.611 (-3.19) | -0.236 (-0.75) | -0.088 | 43.9 | 0.052 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 384 | -0.384 (-1.32) | -0.335 | -0.634 (-2.19 / -3.08) | -0.688 (-2.07) | -0.371 (-0.68) | 0.569 | 40.8 | -0.377 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 337 | -0.406 (-2.24) | -0.431 | -0.656 (-3.62 / -3.88) | -1.113 (-5.01) | -0.954 (-3.74) | -1.085 | 38.2 | -0.013 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 303 | -0.198 (-0.92) | -0.421 | -0.448 (-2.07 / -2.32) | -0.596 (-2.39) | -0.123 (-0.42) | 0.326 | 47.9 | -0.135 | **KENAR_YOK** |
| IC_STOP | KRITIK | ASAGI | 161 | 0.111 (0.48) | -0.053 | -0.014 (-0.06 / -0.07) | 0.426 (1.67) | -0.034 (-0.19) | 0.212 | 52.4 | 0.227 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 159 | -0.168 (-0.46) | -0.385 | -0.418 (-1.13 / -1.21) | -0.338 (-0.79) | -0.42 (-0.86) | -0.254 | 45.8 | -0.658 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 46 | -1.256 (-1.24) | -0.76 | -1.381 (-1.36 / -1.32) | -1.523 (-1.47) | -1.352 (-0.77) | 0.534 | 47.8 | 1.031 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 40 | -0.171 (-0.37) | -0.878 | -0.421 (-0.92 / -0.84) | -0.693 (-1.8) | -0.125 (-0.27) | 1.155 | 54.1 | 0.38 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| EKLEME_ADAYI | BILGI | YUKARI | 4 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 161 | 1.459 (3.18) | 0.111 (0.48) | -0.227 (-1.0) |
| ACIL_CIK | 46 | -1.307 (-1.28) | -1.256 (-1.24) | -1.031 (-1.03) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 30 / -0.254 | 30 / -2.151 | 14 / -0.532 | 34.8 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 75.0 |
| IC_STOP | 0 / None | 147 / -0.014 | 83 / -0.25 | 64 / 0.291 | 88.8 |
| P2_ADAY | 28 / -0.946 | 116 / -0.291 | 58 / -0.888 | 86 / -0.101 | 83.0 |
| P2_DIP_DONUS | 12 / 4.276 | 19 / -1.533 | 15 / 0.536 | 16 / 0.884 | 51.6 |
| P3_HACIM_BEKLE | 0 / None | 288 / -0.656 | 106 / -0.911 | 182 / -0.507 | 98.2 |
| P3_RADAR | 44 / -0.653 | 240 / -0.411 | 126 / -0.132 | 158 / -0.701 | 76.6 |
| P3_SKOR_AL | 222 / -0.862 | 136 / -0.263 | 127 / -0.424 | 98 / 0.069 | 48.4 |
| P4_HAZIRLIK | 0 / None | 657 / -0.409 | 333 / -0.351 | 324 / -0.469 | 72.9 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 551 / -0.279 | 181 / -0.653 | 372 / -0.097 | 58.6 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 37 / -0.421 | 28 / -0.34 | 9 / -0.676 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 105 | 16 | -0.946 | -2.55 | -0.283 | 0.948 | **DEVAM** |
| H14c_cikis_yonT3 | 165 | 23 | 0.168 | 0.59 | 0.405 | 0.872 | **DEVAM** |
| H14b_hacim_tetigi | 239 | 11 | -0.28 | 0.764 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 46 | 35 | -0.635 | -0.131 | -0.504 | 0.949 | OLCULEBILIR |
| ACIL_CIK | T3 | 46 | 35 | -1.256 | -0.272 | -0.984 | 0.966 | OLCULEBILIR |
| IC_STOP | T1 | 158 | 24 | 0.072 | 0.153 | -0.081 | 0.711 | OLCULEBILIR |
| IC_STOP | T3 | 147 | 22 | 0.111 | 0.395 | -0.284 | 0.907 | OLCULEBILIR |
| P2_ADAY | T1 | 154 | 57 | -0.135 | 0.068 | -0.204 | 0.899 | OLCULEBILIR |
| P2_ADAY | T3 | 144 | 55 | -0.168 | 0.328 | -0.496 | 0.967 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 31 | 22 | -0.202 | 0.112 | -0.314 | 0.815 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 31 | 22 | 0.966 | 0.371 | 0.595 | 0.154 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 319 | 24 | -0.181 | -0.126 | -0.055 | 0.716 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 288 | 22 | -0.406 | -0.339 | -0.067 | 0.666 | OLCULEBILIR |
| P3_RADAR | T1 | 297 | 73 | -0.171 | 0.057 | -0.228 | 0.97 | OLCULEBILIR |
| P3_RADAR | T3 | 284 | 71 | -0.198 | 0.158 | -0.356 | 0.966 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 372 | 58 | -0.085 | 0.019 | -0.104 | 0.828 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 358 | 56 | -0.384 | 0.006 | -0.39 | 0.976 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 704 | 59 | -0.102 | -0.036 | -0.066 | 0.798 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 657 | 57 | -0.159 | -0.039 | -0.12 | 0.844 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.108 | -1.065 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.23 | -2.161 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 592 | 56 | -0.044 | -0.054 | 0.01 | 0.453 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 553 | 54 | -0.029 | -0.067 | 0.038 | 0.383 | OLCULEBILIR |
| TASIMA | T1 | 40 | 15 | -0.628 | -0.107 | -0.521 | 0.979 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 37 | 13 | -0.171 | -0.403 | 0.232 | 0.299 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 14 | 8 | -0.403 | 0.049 | -0.452 | 0.78 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 14 | 8 | 0.053 | 0.216 | -0.163 | 0.584 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 158 | 24 | 0.072 | 0.152 | -0.08 | 0.714 | OLCULEBILIR |
| IC_STOP | T3 | 147 | 22 | 0.111 | 0.403 | -0.292 | 0.917 | OLCULEBILIR |
| P2_ADAY | T1 | 53 | 15 | -0.167 | -0.13 | -0.037 | 0.564 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 43 | 13 | -0.526 | -0.251 | -0.275 | 0.764 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.013 | -0.123 | 0.587 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.169 | -0.818 | 0.829 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 319 | 24 | -0.181 | -0.126 | -0.055 | 0.704 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 288 | 22 | -0.406 | -0.338 | -0.068 | 0.65 | OLCULEBILIR |
| P3_RADAR | T1 | 113 | 24 | -0.124 | -0.078 | -0.046 | 0.615 | OLCULEBILIR |
| P3_RADAR | T3 | 100 | 22 | -0.335 | -0.327 | -0.008 | 0.502 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 71 | 14 | 0.008 | -0.019 | 0.027 | 0.454 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 57 | 12 | -0.7 | -0.292 | -0.408 | 0.877 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 445 | 25 | -0.165 | -0.137 | -0.027 | 0.622 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 398 | 23 | -0.289 | -0.325 | 0.036 | 0.403 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.265 | 0.436 | 0.319 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.731 | 1.505 | 0.106 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 410 | 23 | -0.123 | -0.157 | 0.033 | 0.351 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 371 | 21 | -0.232 | -0.314 | 0.083 | 0.278 | OLCULEBILIR |
| TASIMA | T1 | 40 | 15 | -0.628 | -0.116 | -0.512 | 0.975 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 37 | 13 | -0.171 | -0.407 | 0.236 | 0.286 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 46 / 37 | -1.381 (-1.36) | -0.378 (-0.56) | -0.253 (-0.37) | AYNI |
| EKLEME_ADAYI | 4 / 3 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 161 / 161 | -0.014 (-0.06) | -0.014 (-0.06) | 0.111 (0.48) | AYNI |
| P2_ADAY | 159 / 141 | -0.418 (-1.13) | -0.44 (-1.07) | -0.19 (-0.46) | AYNI |
| P2_DIP_DONUS | 31 / 26 | 0.716 (0.56) | 1.372 (0.97) | 1.622 (1.15) | AYNI |
| P3_HACIM_BEKLE | 337 / 337 | -0.656 (-3.62) | -0.656 (-3.62) | -0.406 (-2.24) | AYNI |
| P3_RADAR | 303 / 274 | -0.448 (-2.07) | -0.41 (-1.73) | -0.16 (-0.68) | AYNI |
| P3_SKOR_AL | 384 / 322 | -0.634 (-2.19) | -0.531 (-1.59) | -0.281 (-0.84) | AYNI |
| P4_HAZIRLIK | 724 / 701 | -0.409 (-3.26) | -0.43 (-3.35) | -0.18 (-1.4) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 592 / 570 | -0.279 (-1.8) | -0.251 (-1.56) | -0.001 (-0.0) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 40 / 40 | -0.421 (-0.92) | -0.421 (-0.92) | -0.171 (-0.37) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 123 | 29 | -0.405 (-1.08) | 45.0 | -0.089 (-0.17) |
| ANA (10:15-12:30) | 724 | 32 | -0.664 (-3.56) | 42.8 | -0.501 (-3.03) |
| KAPANIS (>=15:45) | 486 | 32 | -0.494 (-2.44) | 41.9 | -0.443 (-1.72) |
| OGLE (12:30-15:45) | 605 | 32 | -0.271 (-1.24) | 42.7 | -0.461 (-1.2) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 565 | 32 | -1.014 (-5.72) | 32.1 | -1.256 (-3.89) |
| OBV | 126 | 32 | -0.422 (-1.16) | 42.5 | -0.964 (-1.5) |
| RS | 49 | 28 | 0.2 (0.35) | 53.2 | -0.4 (-0.51) |
| SECTOR | 15 | 11 | -0.826 (-1.27) | 53.3 | -1.364 (-2.13) |
| TREND | 293 | 31 | -0.188 (-0.97) | 46.7 | -0.018 (-0.11) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu).

- Bayrakli olay (T+10 penceresinde): 110; V163 olaylarindan T+3 penceresinde: 22
- Son bayraklilar: TCELL P3_HACIM_BEKLE 2026-12-01 (hk 2026-12-09, +6), TCELL P3_SKOR_AL 2026-12-01 (hk 2026-12-09, +6), TCELL P2_ADAY 2026-12-01 (hk 2026-12-09, +6), TCELL SEKTOR_ROTASYONU 2026-12-02 (hk 2026-12-09, +5), TCELL P4_HAZIRLIK 2026-12-02 (hk 2026-12-09, +5), TCELL P3_HACIM_BEKLE 2026-12-02 (hk 2026-12-09, +5), TCELL SEKTOR_ROTASYONU 2026-12-03 (hk 2026-12-09, +4), TCELL P4_HAZIRLIK 2026-12-08 (hk 2026-12-09, +1), TCELL SEKTOR_ROTASYONU 2026-12-08 (hk 2026-12-09, +1), TCELL ACIL_CIK 2026-12-09 (hk 2026-12-09, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 46 / 3 | -1.381 (-1.36) | -1.471 (-1.38) |
| IC_STOP | 161 / 1 | -0.014 (-0.06) | -0.045 (-0.21) |
| P2_ADAY | 159 / 1 | -0.418 (-1.13) | -0.42 (-1.13) |
| P3_HACIM_BEKLE | 337 / 4 | -0.656 (-3.62) | -0.648 (-3.57) |
| P3_SKOR_AL | 384 / 1 | -0.634 (-2.19) | -0.63 (-2.17) |
| P4_HAZIRLIK | 724 / 10 | -0.409 (-3.26) | -0.362 (-2.92) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 592 / 13 | -0.279 (-1.8) | -0.257 (-1.62) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-14, 112 islem gunu; gunluk alarm medyani 22.0, GUNLUK_OZET medyani 26.5.
- Ham kayit 6937, eventId tekrari 256, tekil 6681.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 43, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-07 (25/0), 2026-10-05 (45/20), 2026-09-18 (3/4), 2026-09-17 (0/0), 2026-09-16 (0/0), 2026-09-15 (0/0), 2026-09-14 (0/0), 2026-09-11 (0/0), 2026-09-10 (0/0), 2026-09-09 (0/0), 2026-09-08 (0/0), 2026-09-07 (0/0), 2026-09-04 (6/0)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 7}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
