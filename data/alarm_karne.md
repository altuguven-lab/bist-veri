# Alarm Karnesi

Uretim: 2026-12-25T21:37 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 249 | 0.366 (1.9) | -0.127 | 0.241 (1.25 / 1.23) | 0.559 (2.99) | 0.221 (1.0) | 0.625 | 54.0 | 0.328 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 34 | 0.966 (0.76) | -0.435 | 0.716 (0.56 / 0.55) | 0.395 (0.32) | 0.772 (0.68) | 2.457 | 38.7 | 0.828 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 891 | -0.187 (-1.59) | -0.337 | -0.437 (-3.7 / -3.74) | -0.617 (-4.13) | -0.572 (-4.37) | -0.719 | 42.1 | -0.069 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 700 | -0.033 (-0.24) | -0.259 | -0.283 (-2.01 / -2.38) | -0.569 (-3.01) | -0.375 (-1.42) | -0.53 | 43.8 | 0.031 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 427 | -0.365 (-1.43) | -0.337 | -0.615 (-2.41 / -3.29) | -0.72 (-2.43) | -0.53 (-1.09) | 0.3 | 40.0 | -0.325 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 362 | -0.27 (-1.4) | -0.404 | -0.52 (-2.7 / -2.99) | -0.674 (-3.06) | -0.352 (-1.21) | -0.015 | 45.0 | -0.107 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 186 | -0.06 (-0.19) | -0.352 | -0.31 (-1.01 / -1.05) | -0.216 (-0.62) | -0.434 (-1.07) | -0.524 | 45.1 | -0.538 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 70 | -0.105 (-0.32) | -0.522 | -0.355 (-1.08 / -1.0) | -0.587 (-1.76) | -0.557 (-1.34) | -0.566 | 48.4 | 0.778 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 49 | -1.377 (-1.38) | -0.764 | -1.502 (-1.5 / -1.46) | -1.64 (-1.61) | -1.503 (-0.9) | 0.456 | 46.8 | 1.125 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 477 | -0.322 (-2.23) | -0.383 | -0.572 (-3.96 / -4.1) | -0.877 (-4.84) | -0.908 (-5.0) | -1.423 | 37.9 | 0.083 | **TERS** |
| EKLEME_ADAYI | BILGI | YUKARI | 5 | 1.4 (1.29) | 0.85 | 1.15 (1.06 / 1.06) | 0.251 (0.19) | 1.96 (0.93) | 5.107 | 50.0 | 0.457 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 249 | 1.131 (3.17) | 0.366 (1.9) | -0.328 (-1.86) |
| ACIL_CIK | 49 | -1.435 (-1.42) | -1.377 (-1.38) | -1.125 (-1.14) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 31 / -0.475 | 31 / -2.31 | 14 / -0.532 | 34.7 |
| EKLEME_ADAYI | 0 / None | 4 / 1.15 | 3 / 1.106 | 1 / None | 80.0 |
| IC_STOP | 0 / None | 224 / 0.241 | 121 / 0.242 | 103 / 0.239 | 89.6 |
| P2_ADAY | 28 / -0.946 | 154 / -0.194 | 86 / -0.499 | 96 / -0.141 | 84.9 |
| P2_DIP_DONUS | 12 / 4.276 | 19 / -1.533 | 15 / 0.536 | 16 / 0.884 | 52.9 |
| P3_HACIM_BEKLE | 0 / None | 427 / -0.572 | 163 / -0.729 | 264 / -0.475 | 98.3 |
| P3_RADAR | 44 / -0.653 | 296 / -0.501 | 166 / -0.333 | 174 / -0.7 | 80.4 |
| P3_SKOR_AL | 222 / -0.862 | 195 / -0.335 | 186 / -0.449 | 98 / 0.069 | 53.6 |
| P4_HAZIRLIK | 0 / None | 828 / -0.437 | 445 / -0.511 | 383 / -0.352 | 76.5 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 637 / -0.284 | 220 / -0.59 | 419 / -0.122 | 61.0 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 64 / -0.355 | 52 / -0.358 | 12 / -0.34 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir. Bu hafta (2026-W52) resmi bakis kaydedildi.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 202 | 24 | -0.62 | -2.64 | -0.407 | 0.428 | **DEVAM** |
| H14c_cikis_yonT3 | 243 | 31 | 0.356 | 1.68 | 0.477 | 0.72 | **DEVAM** |
| H14b_hacim_tetigi | 437 | 19 | -0.151 | 0.756 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 49 | 38 | -0.639 | -0.116 | -0.523 | 0.955 | OLCULEBILIR |
| ACIL_CIK | T3 | 47 | 36 | -1.377 | -0.25 | -1.127 | 0.985 | OLCULEBILIR |
| EKLEME_ADAYI | T1 | 5 | 5 | 1.1 | -0.072 | 1.171 | 0.089 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 240 | 32 | -0.002 | 0.183 | -0.184 | 0.954 | OLCULEBILIR |
| IC_STOP | T3 | 224 | 30 | 0.366 | 0.466 | -0.1 | 0.68 | OLCULEBILIR |
| P2_ADAY | T1 | 182 | 63 | -0.102 | 0.028 | -0.129 | 0.813 | OLCULEBILIR |
| P2_ADAY | T3 | 182 | 63 | -0.06 | 0.139 | -0.199 | 0.803 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 34 | 24 | -0.185 | 0.091 | -0.276 | 0.789 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 31 | 22 | 0.966 | 0.371 | 0.595 | 0.165 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 453 | 32 | -0.133 | -0.134 | 0.001 | 0.488 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 427 | 30 | -0.322 | -0.411 | 0.089 | 0.279 | OLCULEBILIR |
| P3_RADAR | T1 | 350 | 81 | -0.154 | 0.015 | -0.169 | 0.955 | OLCULEBILIR |
| P3_RADAR | T3 | 340 | 79 | -0.27 | 0.027 | -0.297 | 0.943 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 419 | 65 | -0.087 | 0.001 | -0.089 | 0.809 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 417 | 64 | -0.365 | -0.068 | -0.297 | 0.959 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 863 | 67 | -0.087 | -0.051 | -0.035 | 0.709 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 828 | 65 | -0.187 | -0.145 | -0.042 | 0.646 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.097 | -1.054 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.244 | -2.175 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 681 | 62 | -0.009 | -0.042 | 0.033 | 0.318 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 639 | 60 | -0.033 | -0.126 | 0.093 | 0.229 | OLCULEBILIR |
| TASIMA | T1 | 67 | 22 | -0.272 | -0.203 | -0.069 | 0.632 | OLCULEBILIR |
| TASIMA | T3 | 64 | 20 | -0.105 | -0.504 | 0.399 | 0.151 | OLCULEBILIR |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 17 | 11 | -0.455 | 0.054 | -0.509 | 0.844 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 15 | 9 | -0.414 | 0.3 | -0.714 | 0.812 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 240 | 32 | -0.002 | 0.181 | -0.182 | 0.942 | OLCULEBILIR |
| IC_STOP | T3 | 224 | 30 | 0.366 | 0.464 | -0.098 | 0.68 | OLCULEBILIR |
| P2_ADAY | T1 | 81 | 21 | -0.08 | -0.164 | 0.084 | 0.355 | OLCULEBILIR |
| P2_ADAY | T3 | 81 | 21 | -0.115 | -0.398 | 0.283 | 0.214 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 12 | 7 | -0.085 | -0.003 | -0.083 | 0.565 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.121 | -0.866 | 0.837 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 453 | 32 | -0.133 | -0.136 | 0.003 | 0.469 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 427 | 30 | -0.322 | -0.405 | 0.082 | 0.285 | OLCULEBILIR |
| P3_RADAR | T1 | 166 | 32 | -0.102 | -0.112 | 0.01 | 0.47 | OLCULEBILIR |
| P3_RADAR | T3 | 156 | 30 | -0.443 | -0.414 | -0.029 | 0.545 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 118 | 21 | -0.037 | -0.078 | 0.041 | 0.415 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 116 | 20 | -0.472 | -0.391 | -0.081 | 0.612 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 604 | 33 | -0.127 | -0.135 | 0.008 | 0.454 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 569 | 31 | -0.291 | -0.393 | 0.102 | 0.215 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.284 | 0.417 | 0.291 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.697 | 1.539 | 0.11 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 499 | 29 | -0.061 | -0.124 | 0.063 | 0.218 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 457 | 27 | -0.2 | -0.349 | 0.149 | 0.13 | OLCULEBILIR |
| TASIMA | T1 | 67 | 22 | -0.272 | -0.203 | -0.069 | 0.628 | OLCULEBILIR |
| TASIMA | T3 | 64 | 20 | -0.105 | -0.505 | 0.4 | 0.145 | OLCULEBILIR |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 49 / 40 | -1.502 (-1.5) | -0.554 (-0.81) | -0.429 (-0.63) | AYNI |
| EKLEME_ADAYI | 5 / 4 | 1.15 (1.06) | 1.106 (0.72) | 1.356 (0.89) | AYNI |
| IC_STOP | 249 / 249 | 0.241 (1.25) | 0.241 (1.25) | 0.366 (1.9) | AYNI |
| P2_ADAY | 186 / 168 | -0.31 (-1.01) | -0.315 (-0.94) | -0.065 (-0.19) | AYNI |
| P2_DIP_DONUS | 34 / 29 | 0.716 (0.56) | 1.372 (0.97) | 1.622 (1.15) | AYNI |
| P3_HACIM_BEKLE | 477 / 477 | -0.572 (-3.96) | -0.572 (-3.96) | -0.322 (-2.23) | AYNI |
| P3_RADAR | 362 / 333 | -0.52 (-2.7) | -0.496 (-2.39) | -0.246 (-1.18) | AYNI |
| P3_SKOR_AL | 427 / 365 | -0.615 (-2.41) | -0.527 (-1.84) | -0.277 (-0.96) | AYNI |
| P4_HAZIRLIK | 891 / 868 | -0.437 (-3.7) | -0.454 (-3.77) | -0.204 (-1.7) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 700 / 678 | -0.283 (-2.01) | -0.259 (-1.78) | -0.009 (-0.06) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 70 / 70 | -0.355 (-1.08) | -0.355 (-1.08) | -0.105 (-0.32) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 159 | 29 | -0.168 (-0.5) | 43.5 | -0.022 (-0.04) |
| ANA (10:15-12:30) | 902 | 32 | -0.601 (-3.64) | 42.7 | -0.646 (-3.98) |
| KAPANIS (>=15:45) | 555 | 32 | -0.529 (-2.99) | 40.5 | -0.585 (-2.51) |
| OGLE (12:30-15:45) | 761 | 32 | -0.374 (-2.08) | 40.6 | -0.551 (-1.76) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 768 | 32 | -0.772 (-4.19) | 34.2 | -1.091 (-4.88) |
| OBV | 163 | 32 | -0.22 (-0.66) | 44.4 | -0.615 (-1.17) |
| RS | 69 | 28 | 0.222 (0.36) | 53.3 | -0.75 (-0.96) |
| SECTOR | 22 | 14 | -0.347 (-0.56) | 55.6 | -1.073 (-1.52) |
| TREND | 465 | 31 | -0.5 (-2.81) | 41.1 | -0.526 (-1.32) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (17.12'ye kadar) + data/kap_liste/arsiv (istege bagli KAP listesi) + data/hak_yahoo.json (17.12 sonrasi, ikincil) - Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu.

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 49 / 3 | -1.502 (-1.5) | -1.599 (-1.52) |
| IC_STOP | 249 / 3 | 0.241 (1.25) | 0.215 (1.13) |
| P2_ADAY | 186 / 2 | -0.31 (-1.01) | -0.317 (-1.02) |
| P3_HACIM_BEKLE | 477 / 4 | -0.572 (-3.96) | -0.566 (-3.92) |
| P3_RADAR | 362 / 1 | -0.52 (-2.7) | -0.524 (-2.71) |
| P3_SKOR_AL | 427 / 2 | -0.615 (-2.41) | -0.615 (-2.39) |
| P4_HAZIRLIK | 891 / 12 | -0.437 (-3.7) | -0.405 (-3.43) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 700 / 15 | -0.283 (-2.01) | -0.269 (-1.85) |
| TASIMA | 70 / 1 | -0.355 (-1.08) | -0.319 (-0.95) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-25, 121 islem gunu; gunluk alarm medyani 24, GUNLUK_OZET medyani 27.
- Ham kayit 8399, eventId tekrari 256, tekil 8143.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 43, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-07 (25/0), 2026-10-05 (45/20), 2026-09-18 (3/4), 2026-09-17 (0/0), 2026-09-16 (0/0), 2026-09-15 (0/0), 2026-09-14 (0/0), 2026-09-11 (0/0), 2026-09-10 (0/0), 2026-09-09 (0/0), 2026-09-08 (0/0), 2026-09-07 (0/0), 2026-09-04 (6/0)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 7}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
