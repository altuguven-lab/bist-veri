# Alarm Karnesi

Uretim: 2026-12-28T16:42 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 260 | 0.21 (0.97) | -0.144 | 0.085 (0.39 / 0.41) | 0.424 (2.09) | 0.417 (1.43) | 0.74 | 54.2 | 0.346 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 35 | 0.809 (0.69) | -0.408 | 0.559 (0.48 / 0.47) | 0.21 (0.19) | 0.772 (0.68) | 2.457 | 35.3 | 0.435 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 908 | -0.168 (-1.46) | -0.346 | -0.418 (-3.63 / -3.66) | -0.611 (-4.23) | -0.55 (-4.31) | -0.758 | 41.8 | -0.069 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 743 | -0.024 (-0.18) | -0.266 | -0.274 (-2.03 / -2.31) | -0.566 (-3.18) | -0.37 (-1.4) | -0.566 | 43.3 | 0.021 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 428 | -0.378 (-1.48) | -0.339 | -0.628 (-2.46 / -3.36) | -0.736 (-2.49) | -0.515 (-1.07) | 0.242 | 39.9 | -0.326 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 364 | -0.212 (-1.04) | -0.415 | -0.462 (-2.26 / -2.56) | -0.63 (-2.74) | -0.403 (-1.37) | -0.021 | 45.1 | -0.08 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 189 | -0.06 (-0.19) | -0.347 | -0.31 (-1.01 / -1.05) | -0.216 (-0.62) | -0.413 (-1.08) | -0.545 | 45.1 | -0.538 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 70 | 0.04 (0.12) | -0.424 | -0.21 (-0.61 / -0.56) | -0.452 (-1.27) | -0.49 (-1.53) | -0.499 | 47.8 | 0.869 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 49 | -1.451 (-1.47) | -0.764 | -1.576 (-1.6 / -1.56) | -1.663 (-1.6) | -1.503 (-0.9) | 0.456 | 46.9 | 1.221 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 496 | -0.262 (-1.81) | -0.392 | -0.512 (-3.54 / -3.58) | -0.833 (-4.8) | -0.816 (-4.34) | -1.368 | 37.5 | 0.101 | **TERS** |
| EKLEME_ADAYI | BILGI | YUKARI | 5 | 1.208 (1.4) | 0.85 | 0.958 (1.11 / 1.11) | 0.253 (0.25) | 1.96 (0.93) | 3.468 | 60.0 | 0.552 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 260 | 0.852 (2.15) | 0.21 (0.97) | -0.346 (-2.08) |
| ACIL_CIK | 49 | -1.551 (-1.55) | -1.451 (-1.47) | -1.221 (-1.26) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 33 / -0.647 | 33 / -2.371 | 14 / -0.532 | 34.7 |
| EKLEME_ADAYI | 0 / None | 5 / 0.958 | 4 / 0.878 | 1 / None | 80.0 |
| IC_STOP | 0 / None | 240 / 0.085 | 129 / 0.213 | 111 / -0.062 | 89.6 |
| P2_ADAY | 28 / -0.946 | 154 / -0.194 | 86 / -0.499 | 96 / -0.141 | 85.2 |
| P2_DIP_DONUS | 12 / 4.276 | 22 / -1.468 | 17 / 0.391 | 17 / 0.727 | 54.3 |
| P3_HACIM_BEKLE | 0 / None | 453 / -0.512 | 173 / -0.62 | 280 / -0.445 | 98.0 |
| P3_RADAR | 44 / -0.653 | 306 / -0.435 | 171 / -0.35 | 179 / -0.57 | 80.5 |
| P3_SKOR_AL | 222 / -0.862 | 197 / -0.364 | 188 / -0.478 | 98 / 0.069 | 53.7 |
| P4_HAZIRLIK | 0 / None | 863 / -0.418 | 467 / -0.443 | 396 / -0.39 | 76.7 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 679 / -0.274 | 238 / -0.441 | 443 / -0.183 | 60.4 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 67 / -0.21 | 55 / -0.181 | 12 / -0.34 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 207 | 26 | -0.651 | -2.81 | -0.393 | 0.523 | **DEVAM** |
| H14c_cikis_yonT3 | 261 | 33 | 0.186 | 0.8 | 0.443 | 0.908 | **DEVAM** |
| H14b_hacim_tetigi | 455 | 20 | -0.212 | 0.811 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 49 | 38 | -0.639 | -0.116 | -0.523 | 0.955 | OLCULEBILIR |
| ACIL_CIK | T3 | 49 | 38 | -1.451 | -0.22 | -1.23 | 0.987 | OLCULEBILIR |
| EKLEME_ADAYI | T1 | 5 | 5 | 1.1 | -0.078 | 1.177 | 0.084 | HUKUM YOK (<20 gun) |
| EKLEME_ADAYI | T3 | 5 | 5 | 1.208 | -0.154 | 1.362 | 0.128 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 253 | 34 | -0.019 | 0.171 | -0.19 | 0.959 | OLCULEBILIR |
| IC_STOP | T3 | 240 | 32 | 0.21 | 0.44 | -0.23 | 0.873 | OLCULEBILIR |
| P2_ADAY | T1 | 188 | 65 | -0.097 | 0.022 | -0.119 | 0.808 | OLCULEBILIR |
| P2_ADAY | T3 | 182 | 63 | -0.06 | 0.134 | -0.194 | 0.774 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 35 | 25 | -0.158 | 0.1 | -0.257 | 0.785 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 34 | 24 | 0.809 | 0.323 | 0.486 | 0.201 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 491 | 34 | -0.142 | -0.122 | -0.02 | 0.59 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 453 | 32 | -0.262 | -0.378 | 0.117 | 0.201 | OLCULEBILIR |
| P3_RADAR | T1 | 364 | 83 | -0.165 | 0.013 | -0.178 | 0.964 | OLCULEBILIR |
| P3_RADAR | T3 | 350 | 81 | -0.212 | 0.027 | -0.239 | 0.904 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 427 | 66 | -0.089 | -0.003 | -0.087 | 0.804 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 419 | 65 | -0.378 | -0.073 | -0.305 | 0.96 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 900 | 69 | -0.096 | -0.051 | -0.044 | 0.759 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 863 | 67 | -0.168 | -0.142 | -0.027 | 0.601 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.097 | -1.054 | 0.998 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.242 | -2.172 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 721 | 64 | -0.016 | -0.043 | 0.027 | 0.358 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 681 | 62 | -0.024 | -0.113 | 0.09 | 0.223 | OLCULEBILIR |
| TASIMA | T1 | 70 | 23 | -0.174 | -0.202 | 0.029 | 0.446 | OLCULEBILIR |
| TASIMA | T3 | 67 | 22 | 0.04 | -0.481 | 0.522 | 0.085 | OLCULEBILIR |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 17 | 11 | -0.455 | 0.054 | -0.509 | 0.844 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 17 | 11 | -0.74 | 0.269 | -1.009 | 0.921 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 253 | 34 | -0.019 | 0.172 | -0.191 | 0.958 | OLCULEBILIR |
| IC_STOP | T3 | 240 | 32 | 0.21 | 0.448 | -0.237 | 0.879 | OLCULEBILIR |
| P2_ADAY | T1 | 87 | 23 | -0.071 | -0.144 | 0.073 | 0.358 | OLCULEBILIR |
| P2_ADAY | T3 | 81 | 21 | -0.115 | -0.408 | 0.293 | 0.199 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 13 | 8 | -0.019 | 0.016 | -0.036 | 0.507 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 12 | 7 | -0.943 | -0.13 | -0.813 | 0.84 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 491 | 34 | -0.142 | -0.124 | -0.017 | 0.572 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 453 | 32 | -0.262 | -0.384 | 0.123 | 0.209 | OLCULEBILIR |
| P3_RADAR | T1 | 180 | 34 | -0.129 | -0.112 | -0.017 | 0.554 | OLCULEBILIR |
| P3_RADAR | T3 | 166 | 32 | -0.31 | -0.402 | 0.092 | 0.359 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 126 | 22 | -0.047 | -0.077 | 0.03 | 0.429 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 118 | 21 | -0.514 | -0.397 | -0.117 | 0.662 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 641 | 35 | -0.137 | -0.131 | -0.007 | 0.546 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 604 | 33 | -0.258 | -0.37 | 0.112 | 0.186 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.251 | 0.451 | 0.297 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.767 | 1.469 | 0.117 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 539 | 31 | -0.066 | -0.117 | 0.05 | 0.244 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 499 | 29 | -0.172 | -0.316 | 0.144 | 0.135 | OLCULEBILIR |
| TASIMA | T1 | 70 | 23 | -0.174 | -0.2 | 0.027 | 0.461 | OLCULEBILIR |
| TASIMA | T3 | 67 | 22 | 0.04 | -0.471 | 0.511 | 0.087 | OLCULEBILIR |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 49 / 38 | -1.576 (-1.6) | -0.382 (-0.57) | -0.257 (-0.38) | AYNI |
| EKLEME_ADAYI | 5 / 4 | 0.958 (1.11) | 0.878 (0.79) | 1.128 (1.02) | AYNI |
| IC_STOP | 260 / 256 | 0.085 (0.39) | 0.085 (0.39) | 0.21 (0.97) | AYNI |
| P2_ADAY | 189 / 163 | -0.31 (-1.01) | -0.315 (-0.91) | -0.065 (-0.19) | AYNI |
| P2_DIP_DONUS | 35 / 25 | 0.559 (0.48) | 0.285 (0.23) | 0.535 (0.42) | AYNI |
| P3_HACIM_BEKLE | 496 / 482 | -0.512 (-3.54) | -0.512 (-3.54) | -0.262 (-1.81) | AYNI |
| P3_RADAR | 364 / 330 | -0.462 (-2.26) | -0.456 (-2.06) | -0.206 (-0.93) | AYNI |
| P3_SKOR_AL | 428 / 362 | -0.628 (-2.46) | -0.518 (-1.8) | -0.268 (-0.93) | AYNI |
| P4_HAZIRLIK | 908 / 873 | -0.418 (-3.63) | -0.442 (-3.76) | -0.192 (-1.63) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 743 / 700 | -0.274 (-2.03) | -0.251 (-1.81) | -0.001 (-0.0) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 70 / 70 | -0.21 (-0.61) | -0.21 (-0.61) | 0.04 (0.12) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 162 | 30 | -0.102 (-0.3) | 43.9 | 0.243 (0.54) |
| ANA (10:15-12:30) | 915 | 32 | -0.585 (-3.63) | 42.9 | -0.613 (-3.93) |
| KAPANIS (>=15:45) | 562 | 32 | -0.549 (-3.19) | 39.9 | -0.586 (-2.6) |
| OGLE (12:30-15:45) | 781 | 32 | -0.318 (-1.76) | 39.9 | -0.589 (-1.91) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 789 | 32 | -0.802 (-4.51) | 33.6 | -0.937 (-3.55) |
| OBV | 169 | 32 | -0.206 (-0.64) | 44.2 | -0.513 (-0.96) |
| RS | 71 | 29 | 0.643 (0.89) | 53.8 | -0.328 (-0.39) |
| SECTOR | 24 | 15 | -0.511 (-1.0) | 45.5 | -0.594 (-0.63) |
| TREND | 477 | 31 | -0.368 (-1.79) | 41.4 | -0.767 (-1.68) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (17.12'ye kadar) + data/kap_liste/arsiv (istege bagli KAP listesi) + data/hak_yahoo.json (17.12 sonrasi, ikincil) - Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu.

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 49 / 3 | -1.576 (-1.6) | -1.673 (-1.62) |
| IC_STOP | 260 / 3 | 0.085 (0.39) | 0.06 (0.28) |
| P2_ADAY | 189 / 2 | -0.31 (-1.01) | -0.317 (-1.02) |
| P3_HACIM_BEKLE | 496 / 4 | -0.512 (-3.54) | -0.506 (-3.49) |
| P3_RADAR | 364 / 1 | -0.462 (-2.26) | -0.466 (-2.27) |
| P3_SKOR_AL | 428 / 2 | -0.628 (-2.46) | -0.628 (-2.45) |
| P4_HAZIRLIK | 908 / 12 | -0.418 (-3.63) | -0.387 (-3.36) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 743 / 15 | -0.274 (-2.03) | -0.26 (-1.88) |
| TASIMA | 70 / 1 | -0.21 (-0.61) | -0.173 (-0.49) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-28, 122 islem gunu; gunluk alarm medyani 24.5, GUNLUK_OZET medyani 27.0.
- Ham kayit 8498, eventId tekrari 256, tekil 8242.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 46, son 30 gunde 1. En yeni 15 (alarm/ozet): 2026-12-25 (78/0), 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-07 (25/0), 2026-10-05 (45/20), 2026-09-21 (12/25), 2026-09-18 (3/4), 2026-09-17 (0/0), 2026-09-16 (0/0), 2026-09-15 (0/0), 2026-09-14 (0/0), 2026-09-11 (0/0), 2026-09-10 (0/0), 2026-09-09 (0/0), 2026-09-08 (0/0)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 7}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
