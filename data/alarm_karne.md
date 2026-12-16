# Alarm Karnesi

Uretim: 2026-12-16T16:42 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 179 | 0.167 (0.76) | -0.08 | 0.042 (0.19 / 0.2) | 0.444 (1.86) | 0.013 (0.07) | 0.355 | 53.2 | 0.276 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 31 | 0.966 (0.76) | -0.452 | 0.716 (0.56 / 0.55) | 0.395 (0.32) | 0.772 (0.68) | 2.457 | 38.7 | 0.828 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 761 | -0.197 (-1.65) | -0.326 | -0.447 (-3.74 / -3.53) | -0.647 (-3.99) | -0.489 (-3.21) | -0.664 | 42.0 | -0.132 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 635 | -0.029 (-0.19) | -0.29 | -0.279 (-1.85 / -2.23) | -0.547 (-2.83) | -0.301 (-1.01) | -0.169 | 43.8 | 0.055 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 391 | -0.392 (-1.4) | -0.335 | -0.642 (-2.3 / -3.16) | -0.715 (-2.23) | -0.447 (-0.83) | 0.468 | 40.1 | -0.368 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 309 | -0.21 (-1.01) | -0.43 | -0.46 (-2.2 / -2.4) | -0.592 (-2.47) | -0.173 (-0.61) | 0.197 | 46.5 | -0.128 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 164 | -0.073 (-0.2) | -0.353 | -0.323 (-0.89 / -0.96) | -0.264 (-0.65) | -0.478 (-0.98) | -0.341 | 45.5 | -0.627 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 46 | -1.256 (-1.24) | -0.76 | -1.381 (-1.36 / -1.32) | -1.523 (-1.47) | -1.441 (-0.84) | 0.534 | 47.8 | 1.031 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 46 | -0.128 (-0.3) | -0.822 | -0.378 (-0.89 / -0.8) | -0.472 (-1.22) | -0.351 (-0.99) | -0.075 | 55.0 | 0.443 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 366 | -0.423 (-2.5) | -0.4 | -0.673 (-3.97 / -4.12) | -1.04 (-4.94) | -0.964 (-4.11) | -1.271 | 37.0 | -0.005 | **TERS** |
| EKLEME_ADAYI | BILGI | YUKARI | 4 | 2.051 (1.68) | 1.121 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 179 | 1.429 (3.34) | 0.167 (0.76) | -0.276 (-1.29) |
| ACIL_CIK | 46 | -1.307 (-1.28) | -1.256 (-1.24) | -1.031 (-1.03) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 30 / -0.254 | 30 / -2.151 | 14 / -0.532 | 34.8 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 75.0 |
| IC_STOP | 0 / None | 158 / 0.042 | 89 / -0.11 | 69 / 0.239 | 89.4 |
| P2_ADAY | 28 / -0.946 | 126 / -0.184 | 66 / -0.563 | 88 / -0.142 | 83.5 |
| P2_DIP_DONUS | 12 / 4.276 | 19 / -1.533 | 15 / 0.536 | 16 / 0.884 | 51.6 |
| P3_HACIM_BEKLE | 0 / None | 319 / -0.673 | 121 / -0.972 | 198 / -0.49 | 98.4 |
| P3_RADAR | 44 / -0.653 | 253 / -0.427 | 137 / -0.222 | 160 / -0.664 | 77.0 |
| P3_SKOR_AL | 222 / -0.862 | 150 / -0.317 | 141 / -0.466 | 98 / 0.069 | 49.4 |
| P4_HAZIRLIK | 0 / None | 704 / -0.447 | 371 / -0.448 | 333 / -0.447 | 74.0 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 590 / -0.28 | 196 / -0.6 | 396 / -0.121 | 59.4 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 40 / -0.378 | 31 / -0.292 | 9 / -0.676 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 129 | 18 | -0.781 | -2.28 | -0.317 | 0.825 | **DEVAM** |
| H14c_cikis_yonT3 | 176 | 25 | 0.215 | 0.8 | 0.407 | 0.832 | **DEVAM** |
| H14b_hacim_tetigi | 284 | 13 | -0.231 | 0.78 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 46 | 35 | -0.635 | -0.131 | -0.504 | 0.949 | OLCULEBILIR |
| ACIL_CIK | T3 | 46 | 35 | -1.256 | -0.272 | -0.984 | 0.966 | OLCULEBILIR |
| IC_STOP | T1 | 173 | 26 | 0.045 | 0.142 | -0.097 | 0.774 | OLCULEBILIR |
| IC_STOP | T3 | 158 | 24 | 0.167 | 0.394 | -0.226 | 0.859 | OLCULEBILIR |
| P2_ADAY | T1 | 163 | 59 | -0.103 | 0.069 | -0.172 | 0.872 | OLCULEBILIR |
| P2_ADAY | T3 | 154 | 57 | -0.073 | 0.276 | -0.349 | 0.908 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 31 | 22 | -0.202 | 0.119 | -0.321 | 0.812 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 31 | 22 | 0.966 | 0.371 | 0.595 | 0.149 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 354 | 26 | -0.15 | -0.105 | -0.045 | 0.681 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 319 | 24 | -0.423 | -0.356 | -0.067 | 0.662 | OLCULEBILIR |
| P3_RADAR | T1 | 308 | 75 | -0.18 | 0.059 | -0.239 | 0.983 | OLCULEBILIR |
| P3_RADAR | T3 | 297 | 73 | -0.21 | 0.122 | -0.332 | 0.959 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 389 | 60 | -0.085 | 0.024 | -0.109 | 0.85 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 372 | 58 | -0.392 | -0.013 | -0.379 | 0.98 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 746 | 61 | -0.076 | -0.027 | -0.049 | 0.767 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 704 | 59 | -0.197 | -0.074 | -0.123 | 0.854 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.097 | -1.053 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.242 | -2.173 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 611 | 57 | -0.04 | -0.056 | 0.016 | 0.406 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 592 | 56 | -0.029 | -0.095 | 0.066 | 0.3 | OLCULEBILIR |
| TASIMA | T1 | 45 | 16 | -0.572 | -0.11 | -0.462 | 0.976 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 40 | 15 | -0.128 | -0.401 | 0.273 | 0.249 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 14 | 8 | -0.403 | 0.049 | -0.452 | 0.78 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 14 | 8 | 0.053 | 0.216 | -0.163 | 0.584 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 173 | 26 | 0.045 | 0.141 | -0.096 | 0.774 | OLCULEBILIR |
| IC_STOP | T3 | 158 | 24 | 0.167 | 0.405 | -0.238 | 0.874 | OLCULEBILIR |
| P2_ADAY | T1 | 62 | 17 | -0.078 | -0.1 | 0.022 | 0.464 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 53 | 15 | -0.181 | -0.324 | 0.143 | 0.343 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.036 | -0.146 | 0.616 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.166 | -0.822 | 0.839 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 354 | 26 | -0.15 | -0.108 | -0.042 | 0.671 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 319 | 24 | -0.423 | -0.352 | -0.07 | 0.67 | OLCULEBILIR |
| P3_RADAR | T1 | 124 | 26 | -0.15 | -0.047 | -0.103 | 0.731 | OLCULEBILIR |
| P3_RADAR | T3 | 113 | 24 | -0.35 | -0.357 | 0.006 | 0.491 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 88 | 16 | -0.01 | 0.022 | -0.032 | 0.572 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 71 | 14 | -0.68 | -0.342 | -0.338 | 0.844 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 487 | 27 | -0.12 | -0.12 | -0.0 | 0.499 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 445 | 25 | -0.336 | -0.344 | 0.008 | 0.487 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.272 | 0.43 | 0.308 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.732 | 1.504 | 0.114 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 429 | 24 | -0.114 | -0.156 | 0.042 | 0.312 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 410 | 23 | -0.213 | -0.329 | 0.116 | 0.202 | OLCULEBILIR |
| TASIMA | T1 | 45 | 16 | -0.572 | -0.118 | -0.454 | 0.967 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 40 | 15 | -0.128 | -0.416 | 0.287 | 0.252 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 46 / 37 | -1.381 (-1.36) | -0.378 (-0.56) | -0.253 (-0.37) | AYNI |
| EKLEME_ADAYI | 4 / 3 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 179 / 179 | 0.042 (0.19) | 0.042 (0.19) | 0.167 (0.76) | AYNI |
| P2_ADAY | 164 / 146 | -0.323 (-0.89) | -0.331 (-0.83) | -0.081 (-0.2) | AYNI |
| P2_DIP_DONUS | 31 / 26 | 0.716 (0.56) | 1.372 (0.97) | 1.622 (1.15) | AYNI |
| P3_HACIM_BEKLE | 366 / 366 | -0.673 (-3.97) | -0.673 (-3.97) | -0.423 (-2.5) | AYNI |
| P3_RADAR | 309 / 280 | -0.46 (-2.2) | -0.425 (-1.87) | -0.175 (-0.77) | AYNI |
| P3_SKOR_AL | 391 / 329 | -0.642 (-2.3) | -0.546 (-1.71) | -0.296 (-0.93) | AYNI |
| P4_HAZIRLIK | 761 / 738 | -0.447 (-3.74) | -0.468 (-3.84) | -0.218 (-1.79) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 635 / 613 | -0.279 (-1.85) | -0.253 (-1.62) | -0.003 (-0.02) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 46 / 46 | -0.378 (-0.89) | -0.378 (-0.89) | -0.128 (-0.3) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 128 | 29 | -0.28 (-0.72) | 46.0 | 0.102 (0.19) |
| ANA (10:15-12:30) | 754 | 32 | -0.649 (-3.52) | 42.3 | -0.585 (-3.25) |
| KAPANIS (>=15:45) | 504 | 32 | -0.555 (-2.95) | 40.2 | -0.511 (-2.03) |
| OGLE (12:30-15:45) | 636 | 32 | -0.314 (-1.51) | 41.4 | -0.46 (-1.23) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 620 | 32 | -0.934 (-4.42) | 31.0 | -1.269 (-4.59) |
| OBV | 136 | 32 | -0.298 (-0.82) | 43.7 | -0.849 (-1.4) |
| RS | 54 | 28 | 0.263 (0.46) | 54.2 | -0.394 (-0.56) |
| SECTOR | 15 | 11 | -0.826 (-1.27) | 53.3 | -1.364 (-2.13) |
| TREND | 307 | 31 | -0.368 (-1.52) | 44.4 | -0.1 (-0.6) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu).

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 46 / 3 | -1.381 (-1.36) | -1.471 (-1.38) |
| IC_STOP | 179 / 3 | 0.042 (0.19) | 0.014 (0.07) |
| P2_ADAY | 164 / 2 | -0.323 (-0.89) | -0.324 (-0.89) |
| P3_HACIM_BEKLE | 366 / 4 | -0.673 (-3.97) | -0.666 (-3.93) |
| P3_RADAR | 309 / 1 | -0.46 (-2.2) | -0.46 (-2.2) |
| P3_SKOR_AL | 391 / 2 | -0.642 (-2.3) | -0.638 (-2.28) |
| P4_HAZIRLIK | 761 / 12 | -0.447 (-3.74) | -0.408 (-3.41) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 635 / 15 | -0.279 (-1.85) | -0.263 (-1.69) |
| TASIMA | 46 / 1 | -0.378 (-0.89) | -0.378 (-0.89) |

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
