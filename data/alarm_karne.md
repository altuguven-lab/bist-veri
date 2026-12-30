# Alarm Karnesi

Uretim: 2026-12-30T22:29 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 274 | 0.206 (0.98) | -0.131 | 0.081 (0.39 / 0.39) | 0.405 (2.06) | 0.315 (1.07) | 0.823 | 54.2 | 0.366 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 35 | 0.809 (0.69) | -0.408 | 0.559 (0.48 / 0.47) | 0.21 (0.19) | 0.567 (0.51) | 2.457 | 35.3 | 0.435 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 933 | -0.175 (-1.56) | -0.352 | -0.425 (-3.8 / -3.79) | -0.613 (-4.38) | -0.566 (-4.59) | -0.765 | 41.6 | -0.066 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 743 | -0.046 (-0.35) | -0.287 | -0.296 (-2.23 / -2.53) | -0.577 (-3.34) | -0.381 (-1.49) | -0.586 | 42.9 | 0.015 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 519 | -0.262 (-1.9) | -0.398 | -0.512 (-3.72 / -3.69) | -0.823 (-4.98) | -0.781 (-3.9) | -1.294 | 37.5 | 0.122 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 448 | -0.379 (-1.52) | -0.337 | -0.629 (-2.52 / -3.43) | -0.738 (-2.55) | -0.515 (-1.07) | 0.266 | 39.8 | -0.318 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 379 | -0.236 (-1.19) | -0.415 | -0.486 (-2.44 / -2.77) | -0.662 (-2.95) | -0.327 (-1.08) | -0.078 | 44.5 | -0.104 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 199 | -0.046 (-0.15) | -0.341 | -0.296 (-0.98 / -1.02) | -0.204 (-0.6) | -0.413 (-1.08) | -0.543 | 44.6 | -0.507 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 76 | 0.176 (0.49) | -0.424 | -0.074 (-0.21 / -0.2) | -0.313 (-0.84) | -0.404 (-1.15) | -0.968 | 50.0 | 1.006 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 49 | -1.451 (-1.47) | -0.764 | -1.576 (-1.6 / -1.56) | -1.663 (-1.6) | -1.537 (-0.94) | 0.456 | 46.9 | 1.221 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| EKLEME_ADAYI | BILGI | YUKARI | 6 | 1.208 (1.4) | 0.85 | 0.958 (1.11 / 1.11) | 0.253 (0.25) | 1.17 (0.61) | 3.468 | 60.0 | 0.552 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 274 | 0.7 (1.69) | 0.206 (0.98) | -0.366 (-2.27) |
| ACIL_CIK | 49 | -1.551 (-1.55) | -1.451 (-1.47) | -1.221 (-1.26) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 33 / -0.647 | 33 / -2.371 | 14 / -0.532 | 34.7 |
| EKLEME_ADAYI | 0 / None | 5 / 0.958 | 4 / 0.878 | 1 / None | 83.3 |
| IC_STOP | 0 / None | 249 / 0.081 | 133 / 0.137 | 116 / 0.017 | 89.4 |
| P2_ADAY | 28 / -0.946 | 158 / -0.18 | 88 / -0.511 | 98 / -0.102 | 85.9 |
| P2_DIP_DONUS | 12 / 4.276 | 22 / -1.468 | 17 / 0.391 | 17 / 0.727 | 54.3 |
| P3_HACIM_BEKLE | 0 / None | 477 / -0.512 | 184 / -0.609 | 293 / -0.45 | 98.1 |
| P3_RADAR | 44 / -0.653 | 318 / -0.463 | 179 / -0.377 | 183 / -0.593 | 81.3 |
| P3_SKOR_AL | 222 / -0.862 | 205 / -0.378 | 196 / -0.487 | 98 / 0.069 | 55.8 |
| P4_HAZIRLIK | 0 / None | 891 / -0.425 | 485 / -0.449 | 406 / -0.395 | 77.3 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 698 / -0.297 | 250 / -0.448 | 450 / -0.212 | 60.4 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 70 / -0.074 | 58 / -0.019 | 12 / -0.34 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 219 | 27 | -0.635 | -2.9 | -0.399 | 0.468 | **DEVAM** |
| H14c_cikis_yonT3 | 270 | 34 | 0.183 | 0.81 | 0.445 | 0.923 | **DEVAM** |
| H14b_hacim_tetigi | 487 | 21 | -0.211 | 0.818 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 49 | 38 | -0.639 | -0.116 | -0.523 | 0.955 | OLCULEBILIR |
| ACIL_CIK | T3 | 49 | 38 | -1.451 | -0.22 | -1.23 | 0.987 | OLCULEBILIR |
| EKLEME_ADAYI | T1 | 5 | 5 | 1.1 | -0.078 | 1.177 | 0.084 | HUKUM YOK (<20 gun) |
| EKLEME_ADAYI | T3 | 5 | 5 | 1.208 | -0.154 | 1.362 | 0.128 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 260 | 35 | -0.006 | 0.181 | -0.187 | 0.952 | OLCULEBILIR |
| IC_STOP | T3 | 249 | 33 | 0.206 | 0.451 | -0.245 | 0.887 | OLCULEBILIR |
| P2_ADAY | T1 | 189 | 66 | -0.091 | 0.016 | -0.107 | 0.785 | OLCULEBILIR |
| P2_ADAY | T3 | 186 | 64 | -0.046 | 0.122 | -0.168 | 0.753 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 35 | 25 | -0.158 | 0.103 | -0.261 | 0.781 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 34 | 24 | 0.809 | 0.35 | 0.459 | 0.202 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 496 | 35 | -0.148 | -0.129 | -0.019 | 0.601 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 477 | 33 | -0.262 | -0.394 | 0.133 | 0.17 | OLCULEBILIR |
| P3_RADAR | T1 | 364 | 83 | -0.165 | 0.006 | -0.171 | 0.958 | OLCULEBILIR |
| P3_RADAR | T3 | 362 | 82 | -0.236 | 0.02 | -0.256 | 0.922 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 428 | 67 | -0.087 | -0.006 | -0.081 | 0.793 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 427 | 66 | -0.379 | -0.083 | -0.296 | 0.952 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 908 | 70 | -0.102 | -0.052 | -0.051 | 0.796 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 891 | 68 | -0.175 | -0.145 | -0.029 | 0.604 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.091 | -1.048 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.24 | -2.171 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 743 | 65 | -0.037 | -0.055 | 0.018 | 0.389 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 700 | 63 | -0.046 | -0.125 | 0.079 | 0.242 | OLCULEBILIR |
| TASIMA | T1 | 70 | 23 | -0.174 | -0.202 | 0.028 | 0.451 | OLCULEBILIR |
| TASIMA | T3 | 70 | 23 | 0.176 | -0.48 | 0.656 | 0.043 | OLCULEBILIR |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 17 | 11 | -0.455 | 0.054 | -0.509 | 0.844 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 17 | 11 | -0.74 | 0.268 | -1.009 | 0.921 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 260 | 35 | -0.006 | 0.182 | -0.189 | 0.954 | OLCULEBILIR |
| IC_STOP | T3 | 249 | 33 | 0.206 | 0.44 | -0.234 | 0.877 | OLCULEBILIR |
| P2_ADAY | T1 | 88 | 24 | -0.059 | -0.152 | 0.094 | 0.311 | OLCULEBILIR |
| P2_ADAY | T3 | 85 | 22 | -0.081 | -0.41 | 0.329 | 0.165 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 13 | 8 | -0.019 | -0.009 | -0.01 | 0.491 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 12 | 7 | -0.943 | -0.115 | -0.828 | 0.849 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 496 | 35 | -0.148 | -0.13 | -0.018 | 0.596 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 477 | 33 | -0.262 | -0.392 | 0.131 | 0.168 | OLCULEBILIR |
| P3_RADAR | T1 | 180 | 34 | -0.129 | -0.105 | -0.024 | 0.562 | OLCULEBILIR |
| P3_RADAR | T3 | 178 | 33 | -0.352 | -0.408 | 0.056 | 0.407 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 127 | 23 | -0.039 | -0.078 | 0.039 | 0.405 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 126 | 22 | -0.511 | -0.414 | -0.097 | 0.636 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 649 | 36 | -0.146 | -0.132 | -0.014 | 0.574 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 632 | 34 | -0.263 | -0.374 | 0.111 | 0.19 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.254 | 0.448 | 0.283 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.737 | 1.499 | 0.101 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 561 | 32 | -0.092 | -0.13 | 0.038 | 0.305 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 518 | 30 | -0.197 | -0.323 | 0.125 | 0.172 | OLCULEBILIR |
| TASIMA | T1 | 70 | 23 | -0.174 | -0.199 | 0.026 | 0.453 | OLCULEBILIR |
| TASIMA | T3 | 70 | 23 | 0.176 | -0.465 | 0.64 | 0.044 | OLCULEBILIR |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 49 / 38 | -1.576 (-1.6) | -0.382 (-0.57) | -0.257 (-0.38) | AYNI |
| EKLEME_ADAYI | 6 / 5 | 0.958 (1.11) | 0.878 (0.79) | 1.128 (1.02) | AYNI |
| IC_STOP | 274 / 270 | 0.081 (0.39) | 0.081 (0.39) | 0.206 (0.98) | AYNI |
| P2_ADAY | 199 / 173 | -0.296 (-0.98) | -0.298 (-0.88) | -0.048 (-0.14) | AYNI |
| P2_DIP_DONUS | 35 / 25 | 0.559 (0.48) | 0.285 (0.23) | 0.535 (0.42) | AYNI |
| P3_HACIM_BEKLE | 519 / 505 | -0.512 (-3.72) | -0.512 (-3.72) | -0.262 (-1.9) | AYNI |
| P3_RADAR | 379 / 345 | -0.486 (-2.44) | -0.483 (-2.25) | -0.233 (-1.09) | AYNI |
| P3_SKOR_AL | 448 / 382 | -0.629 (-2.52) | -0.522 (-1.86) | -0.272 (-0.97) | AYNI |
| P4_HAZIRLIK | 933 / 898 | -0.425 (-3.8) | -0.448 (-3.93) | -0.198 (-1.74) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 743 / 700 | -0.296 (-2.23) | -0.275 (-2.02) | -0.025 (-0.18) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 76 / 76 | -0.074 (-0.21) | -0.074 (-0.21) | 0.176 (0.49) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 165 | 31 | -0.1 (-0.32) | 44.0 | 0.243 (0.54) |
| ANA (10:15-12:30) | 966 | 32 | -0.577 (-3.74) | 42.8 | -0.619 (-4.03) |
| KAPANIS (>=15:45) | 577 | 32 | -0.588 (-3.41) | 39.1 | -0.571 (-2.54) |
| OGLE (12:30-15:45) | 805 | 32 | -0.316 (-1.79) | 39.8 | -0.563 (-1.84) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 839 | 32 | -0.774 (-4.47) | 33.3 | -0.94 (-3.59) |
| OBV | 175 | 32 | -0.235 (-0.76) | 43.6 | -0.583 (-1.13) |
| RS | 73 | 29 | 0.417 (0.58) | 50.7 | -0.335 (-0.4) |
| SECTOR | 24 | 15 | -0.511 (-1.0) | 45.5 | -0.796 (-0.97) |
| TREND | 512 | 32 | -0.397 (-2.07) | 41.7 | -0.664 (-1.55) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (17.12'ye kadar) + data/kap_liste/arsiv (istege bagli KAP listesi) + data/hak_yahoo.json (17.12 sonrasi, ikincil) - Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu.

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 49 / 3 | -1.576 (-1.6) | -1.673 (-1.62) |
| IC_STOP | 274 / 3 | 0.081 (0.39) | 0.056 (0.27) |
| P2_ADAY | 199 / 2 | -0.296 (-0.98) | -0.302 (-0.99) |
| P3_HACIM_BEKLE | 519 / 4 | -0.512 (-3.72) | -0.506 (-3.68) |
| P3_RADAR | 379 / 1 | -0.486 (-2.44) | -0.49 (-2.45) |
| P3_SKOR_AL | 448 / 2 | -0.629 (-2.52) | -0.629 (-2.5) |
| P4_HAZIRLIK | 933 / 12 | -0.425 (-3.8) | -0.395 (-3.54) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 743 / 15 | -0.296 (-2.23) | -0.283 (-2.08) |
| TASIMA | 76 / 1 | -0.074 (-0.21) | -0.037 (-0.1) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-30, 124 islem gunu; gunluk alarm medyani 25.5, GUNLUK_OZET medyani 27.0.
- Ham kayit 8940, eventId tekrari 256, tekil 8684.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 46, son 30 gunde 1. En yeni 15 (alarm/ozet): 2026-12-25 (78/0), 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-07 (25/0), 2026-10-05 (45/20), 2026-09-21 (12/25), 2026-09-18 (3/4), 2026-09-17 (0/0), 2026-09-16 (0/0), 2026-09-15 (0/0), 2026-09-14 (0/0), 2026-09-11 (0/0), 2026-09-10 (0/0), 2026-09-09 (0/0), 2026-09-08 (0/0)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 7}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
