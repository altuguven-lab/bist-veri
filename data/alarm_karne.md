# Alarm Karnesi

Uretim: 2026-12-23T16:42 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 232 | 0.281 (1.37) | -0.035 | 0.156 (0.76 / 0.8) | 0.506 (2.35) | 0.092 (0.46) | 0.685 | 53.7 | 0.379 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 32 | 0.966 (0.76) | -0.452 | 0.716 (0.56 / 0.55) | 0.395 (0.32) | 0.772 (0.68) | 2.457 | 38.7 | 0.828 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 853 | -0.21 (-1.73) | -0.333 | -0.46 (-3.79 / -3.8) | -0.668 (-4.4) | -0.524 (-3.97) | -0.651 | 42.4 | -0.109 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 662 | -0.033 (-0.24) | -0.279 | -0.283 (-2.01 / -2.38) | -0.571 (-3.01) | -0.337 (-1.24) | -0.416 | 43.9 | 0.035 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 419 | -0.407 (-1.58) | -0.307 | -0.657 (-2.55 / -3.48) | -0.769 (-2.58) | -0.468 (-0.94) | 0.463 | 39.6 | -0.375 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 347 | -0.309 (-1.5) | -0.433 | -0.559 (-2.71 / -3.05) | -0.713 (-3.02) | -0.256 (-0.95) | 0.191 | 45.0 | -0.166 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 182 | -0.065 (-0.2) | -0.357 | -0.315 (-0.96 / -1.02) | -0.228 (-0.61) | -0.41 (-0.97) | -0.363 | 46.2 | -0.631 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 66 | -0.272 (-0.69) | -0.65 | -0.522 (-1.33 / -1.23) | -0.709 (-1.82) | -0.314 (-0.99) | -0.389 | 52.0 | 0.914 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 48 | -1.352 (-1.35) | -0.848 | -1.477 (-1.48 / -1.44) | -1.615 (-1.59) | -1.441 (-0.84) | 0.574 | 46.8 | 1.094 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 443 | -0.38 (-2.59) | -0.38 | -0.63 (-4.29 / -4.34) | -0.985 (-5.4) | -0.894 (-4.37) | -1.338 | 38.4 | -0.015 | **TERS** |
| EKLEME_ADAYI | BILGI | YUKARI | 4 | 1.4 (1.29) | 1.121 | 1.15 (1.06 / 1.06) | 0.251 (0.19) | 1.96 (0.93) | 5.107 | 50.0 | 0.457 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 232 | 1.118 (2.74) | 0.281 (1.37) | -0.379 (-1.7) |
| ACIL_CIK | 48 | -1.414 (-1.4) | -1.352 (-1.35) | -1.094 (-1.11) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 31 / -0.437 | 31 / -2.272 | 14 / -0.532 | 35.4 |
| EKLEME_ADAYI | 0 / None | 4 / 1.15 | 3 / 1.106 | 1 / None | 75.0 |
| IC_STOP | 0 / None | 190 / 0.156 | 106 / 0.08 | 84 / 0.253 | 88.8 |
| P2_ADAY | 28 / -0.946 | 141 / -0.189 | 76 / -0.531 | 93 / -0.138 | 84.6 |
| P2_DIP_DONUS | 12 / 4.276 | 19 / -1.533 | 15 / 0.536 | 16 / 0.884 | 53.1 |
| P3_HACIM_BEKLE | 0 / None | 388 / -0.63 | 144 / -0.898 | 244 / -0.472 | 98.2 |
| P3_RADAR | 44 / -0.653 | 274 / -0.544 | 153 / -0.427 | 165 / -0.681 | 79.5 |
| P3_SKOR_AL | 222 / -0.862 | 182 / -0.407 | 173 / -0.532 | 98 / 0.069 | 52.7 |
| P4_HAZIRLIK | 0 / None | 790 / -0.46 | 431 / -0.516 | 359 / -0.393 | 75.6 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 636 / -0.284 | 220 / -0.579 | 418 / -0.128 | 60.4 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 50 / -0.522 | 40 / -0.571 | 10 / -0.328 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 176 | 22 | -0.742 | -2.96 | -0.362 | 0.719 | **DEVAM** |
| H14c_cikis_yonT3 | 209 | 29 | 0.283 | 1.22 | 0.45 | 0.802 | **DEVAM** |
| H14b_hacim_tetigi | 385 | 17 | -0.255 | 0.848 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 47 | 36 | -0.723 | -0.105 | -0.618 | 0.977 | OLCULEBILIR |
| ACIL_CIK | T3 | 47 | 36 | -1.352 | -0.264 | -1.089 | 0.976 | OLCULEBILIR |
| IC_STOP | T1 | 224 | 30 | 0.09 | 0.194 | -0.104 | 0.792 | OLCULEBILIR |
| IC_STOP | T3 | 190 | 28 | 0.281 | 0.435 | -0.154 | 0.777 | OLCULEBILIR |
| P2_ADAY | T1 | 182 | 63 | -0.107 | 0.026 | -0.133 | 0.809 | OLCULEBILIR |
| P2_ADAY | T3 | 169 | 61 | -0.065 | 0.215 | -0.28 | 0.859 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 31 | 22 | -0.202 | 0.101 | -0.303 | 0.8 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 31 | 22 | 0.966 | 0.372 | 0.594 | 0.166 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 427 | 30 | -0.13 | -0.145 | 0.016 | 0.445 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 388 | 28 | -0.38 | -0.384 | 0.003 | 0.493 | OLCULEBILIR |
| P3_RADAR | T1 | 340 | 79 | -0.183 | 0.01 | -0.193 | 0.962 | OLCULEBILIR |
| P3_RADAR | T3 | 318 | 77 | -0.309 | 0.091 | -0.399 | 0.984 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 417 | 64 | -0.057 | -0.005 | -0.052 | 0.691 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 404 | 62 | -0.407 | -0.057 | -0.35 | 0.97 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 828 | 65 | -0.083 | -0.055 | -0.028 | 0.647 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 790 | 63 | -0.21 | -0.118 | -0.092 | 0.787 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.099 | -1.056 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.26 | -2.191 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 639 | 60 | -0.029 | -0.046 | 0.017 | 0.406 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 638 | 59 | -0.033 | -0.122 | 0.088 | 0.232 | OLCULEBILIR |
| TASIMA | T1 | 64 | 20 | -0.4 | -0.219 | -0.181 | 0.774 | OLCULEBILIR |
| TASIMA | T3 | 50 | 18 | -0.272 | -0.454 | 0.182 | 0.341 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 15 | 9 | -0.694 | 0.084 | -0.778 | 0.921 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 15 | 9 | -0.336 | 0.308 | -0.644 | 0.794 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 224 | 30 | 0.09 | 0.198 | -0.108 | 0.807 | OLCULEBILIR |
| IC_STOP | T3 | 190 | 28 | 0.281 | 0.432 | -0.15 | 0.775 | OLCULEBILIR |
| P2_ADAY | T1 | 81 | 21 | -0.093 | -0.166 | 0.073 | 0.37 | OLCULEBILIR |
| P2_ADAY | T3 | 68 | 19 | -0.138 | -0.347 | 0.209 | 0.28 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.005 | -0.115 | 0.578 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.157 | -0.83 | 0.843 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 427 | 30 | -0.13 | -0.15 | 0.02 | 0.41 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 388 | 28 | -0.38 | -0.381 | 0.001 | 0.493 | OLCULEBILIR |
| P3_RADAR | T1 | 156 | 30 | -0.163 | -0.134 | -0.028 | 0.575 | OLCULEBILIR |
| P3_RADAR | T3 | 134 | 28 | -0.562 | -0.383 | -0.18 | 0.755 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 116 | 20 | 0.073 | -0.088 | 0.161 | 0.186 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 103 | 18 | -0.648 | -0.376 | -0.272 | 0.811 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 569 | 31 | -0.124 | -0.149 | 0.025 | 0.372 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 531 | 29 | -0.332 | -0.373 | 0.041 | 0.377 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.278 | 0.423 | 0.299 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.772 | 1.463 | 0.113 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 457 | 27 | -0.093 | -0.138 | 0.044 | 0.288 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 456 | 26 | -0.2 | -0.346 | 0.146 | 0.131 | OLCULEBILIR |
| TASIMA | T1 | 64 | 20 | -0.4 | -0.22 | -0.18 | 0.764 | OLCULEBILIR |
| TASIMA | T3 | 50 | 18 | -0.272 | -0.446 | 0.174 | 0.337 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 48 / 39 | -1.477 (-1.48) | -0.523 (-0.77) | -0.398 (-0.59) | AYNI |
| EKLEME_ADAYI | 4 / 3 | 1.15 (1.06) | 1.106 (0.72) | 1.356 (0.89) | AYNI |
| IC_STOP | 232 / 232 | 0.156 (0.76) | 0.156 (0.76) | 0.281 (1.37) | AYNI |
| P2_ADAY | 182 / 164 | -0.315 (-0.96) | -0.321 (-0.89) | -0.071 (-0.2) | AYNI |
| P2_DIP_DONUS | 32 / 27 | 0.716 (0.56) | 1.372 (0.97) | 1.622 (1.15) | AYNI |
| P3_HACIM_BEKLE | 443 / 443 | -0.63 (-4.29) | -0.63 (-4.29) | -0.38 (-2.59) | AYNI |
| P3_RADAR | 347 / 318 | -0.559 (-2.71) | -0.536 (-2.39) | -0.286 (-1.28) | AYNI |
| P3_SKOR_AL | 419 / 357 | -0.657 (-2.55) | -0.572 (-1.97) | -0.322 (-1.11) | AYNI |
| P4_HAZIRLIK | 853 / 830 | -0.46 (-3.79) | -0.479 (-3.86) | -0.229 (-1.85) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 662 / 640 | -0.283 (-2.01) | -0.259 (-1.78) | -0.009 (-0.06) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 66 / 66 | -0.522 (-1.33) | -0.522 (-1.33) | -0.272 (-0.69) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 148 | 29 | -0.408 (-1.18) | 43.1 | 0.117 (0.23) |
| ANA (10:15-12:30) | 857 | 32 | -0.661 (-3.87) | 43.0 | -0.578 (-3.54) |
| KAPANIS (>=15:45) | 539 | 32 | -0.502 (-2.73) | 40.8 | -0.605 (-2.52) |
| OGLE (12:30-15:45) | 732 | 32 | -0.376 (-1.96) | 40.8 | -0.472 (-1.43) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 737 | 32 | -0.836 (-4.73) | 34.0 | -1.114 (-4.74) |
| OBV | 152 | 32 | -0.261 (-0.73) | 46.5 | -0.536 (-0.89) |
| RS | 64 | 28 | -0.029 (-0.05) | 50.0 | -0.284 (-0.44) |
| SECTOR | 20 | 14 | -0.597 (-0.93) | 56.2 | -1.364 (-2.13) |
| TREND | 413 | 31 | -0.521 (-2.23) | 41.7 | -0.329 (-1.21) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (17.12'ye kadar) + data/kap_liste/arsiv (istege bagli KAP listesi) + data/hak_yahoo.json (17.12 sonrasi, ikincil) - Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu.

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 48 / 3 | -1.477 (-1.48) | -1.572 (-1.5) |
| IC_STOP | 232 / 3 | 0.156 (0.76) | 0.125 (0.62) |
| P2_ADAY | 182 / 2 | -0.315 (-0.96) | -0.322 (-0.97) |
| P3_HACIM_BEKLE | 443 / 4 | -0.63 (-4.29) | -0.624 (-4.25) |
| P3_RADAR | 347 / 1 | -0.559 (-2.71) | -0.563 (-2.71) |
| P3_SKOR_AL | 419 / 2 | -0.657 (-2.55) | -0.657 (-2.54) |
| P4_HAZIRLIK | 853 / 12 | -0.46 (-3.79) | -0.427 (-3.51) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 662 / 15 | -0.283 (-2.01) | -0.269 (-1.85) |
| TASIMA | 66 / 1 | -0.522 (-1.33) | -0.479 (-1.18) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-23, 118 islem gunu; gunluk alarm medyani 23.0, GUNLUK_OZET medyani 27.0.
- Ham kayit 8112, eventId tekrari 256, tekil 7856.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 43, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-07 (25/0), 2026-10-05 (45/20), 2026-09-18 (3/4), 2026-09-17 (0/0), 2026-09-16 (0/0), 2026-09-15 (0/0), 2026-09-14 (0/0), 2026-09-11 (0/0), 2026-09-10 (0/0), 2026-09-09 (0/0), 2026-09-08 (0/0), 2026-09-07 (0/0), 2026-09-04 (6/0)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 7}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
