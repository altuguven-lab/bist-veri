# Alarm Karnesi

Uretim: 2026-12-23T21:35 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 224 | 0.19 (0.96) | -0.016 | 0.065 (0.33 / 0.33) | 0.437 (2.01) | 0.059 (0.27) | 0.606 | 53.1 | 0.254 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 31 | 0.966 (0.76) | -0.452 | 0.716 (0.56 / 0.55) | 0.395 (0.32) | 0.772 (0.68) | 2.457 | 38.7 | 0.828 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 828 | -0.161 (-1.38) | -0.341 | -0.411 (-3.52 / -3.42) | -0.643 (-4.13) | -0.504 (-3.63) | -0.612 | 42.6 | -0.1 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 639 | -0.029 (-0.2) | -0.279 | -0.279 (-1.97 / -2.33) | -0.569 (-2.99) | -0.307 (-1.1) | -0.366 | 43.9 | 0.038 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 417 | -0.394 (-1.49) | -0.34 | -0.644 (-2.43 / -3.32) | -0.75 (-2.44) | -0.485 (-0.96) | 0.463 | 39.9 | -0.362 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 340 | -0.245 (-1.21) | -0.45 | -0.495 (-2.45 / -2.67) | -0.652 (-2.78) | -0.249 (-0.91) | 0.145 | 45.6 | -0.151 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 182 | -0.06 (-0.18) | -0.347 | -0.31 (-0.91 / -0.98) | -0.23 (-0.6) | -0.42 (-0.97) | -0.363 | 45.7 | -0.605 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 64 | -0.07 (-0.19) | -0.822 | -0.32 (-0.87 / -0.75) | -0.464 (-1.38) | -0.183 (-0.5) | -0.389 | 54.3 | 0.532 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 47 | -1.256 (-1.24) | -0.848 | -1.381 (-1.36 / -1.32) | -1.523 (-1.47) | -1.441 (-0.84) | 0.574 | 47.8 | 1.031 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 427 | -0.365 (-2.35) | -0.401 | -0.615 (-3.96 / -4.18) | -1.019 (-5.32) | -0.92 (-4.5) | -1.272 | 38.3 | -0.024 | **TERS** |
| EKLEME_ADAYI | BILGI | YUKARI | 4 | 1.4 (1.29) | 1.121 | 1.15 (1.06 / 1.06) | 0.251 (0.19) | 1.96 (0.93) | 5.107 | 50.0 | 0.457 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 224 | 1.111 (2.56) | 0.19 (0.96) | -0.254 (-1.29) |
| ACIL_CIK | 47 | -1.307 (-1.28) | -1.256 (-1.24) | -1.031 (-1.03) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 30 / -0.254 | 30 / -2.151 | 14 / -0.532 | 34.0 |
| EKLEME_ADAYI | 0 / None | 4 / 1.15 | 3 / 1.106 | 1 / None | 75.0 |
| IC_STOP | 0 / None | 179 / 0.065 | 100 / -0.12 | 79 / 0.299 | 88.4 |
| P2_ADAY | 28 / -0.946 | 136 / -0.179 | 73 / -0.517 | 91 / -0.144 | 84.6 |
| P2_DIP_DONUS | 12 / 4.276 | 19 / -1.533 | 15 / 0.536 | 16 / 0.884 | 51.6 |
| P3_HACIM_BEKLE | 0 / None | 366 / -0.615 | 136 / -0.951 | 230 / -0.416 | 98.1 |
| P3_RADAR | 44 / -0.653 | 265 / -0.468 | 148 / -0.296 | 161 / -0.677 | 79.1 |
| P3_SKOR_AL | 222 / -0.862 | 169 / -0.359 | 160 / -0.493 | 98 / 0.069 | 52.5 |
| P4_HAZIRLIK | 0 / None | 761 / -0.411 | 411 / -0.429 | 350 / -0.39 | 75.4 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 633 / -0.279 | 217 / -0.569 | 418 / -0.128 | 59.6 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 46 / -0.32 | 36 / -0.318 | 10 / -0.328 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 158 | 21 | -0.728 | -2.62 | -0.251 | 0.858 | **DEVAM** |
| H14c_cikis_yonT3 | 197 | 28 | 0.231 | 0.96 | 0.395 | 0.818 | **DEVAM** |
| H14b_hacim_tetigi | 350 | 16 | -0.26 | 0.864 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 47 | 36 | -0.723 | -0.105 | -0.618 | 0.977 | OLCULEBILIR |
| ACIL_CIK | T3 | 46 | 35 | -1.256 | -0.287 | -0.968 | 0.958 | OLCULEBILIR |
| IC_STOP | T1 | 208 | 29 | 0.109 | 0.158 | -0.049 | 0.643 | OLCULEBILIR |
| IC_STOP | T3 | 179 | 27 | 0.19 | 0.373 | -0.183 | 0.824 | OLCULEBILIR |
| P2_ADAY | T1 | 178 | 62 | -0.097 | 0.034 | -0.131 | 0.816 | OLCULEBILIR |
| P2_ADAY | T3 | 164 | 60 | -0.06 | 0.25 | -0.31 | 0.893 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 31 | 22 | -0.202 | 0.131 | -0.333 | 0.814 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 31 | 22 | 0.966 | 0.362 | 0.604 | 0.161 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 407 | 29 | -0.151 | -0.121 | -0.03 | 0.627 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 366 | 27 | -0.365 | -0.325 | -0.04 | 0.61 | OLCULEBILIR |
| P3_RADAR | T1 | 329 | 78 | -0.2 | 0.03 | -0.23 | 0.986 | OLCULEBILIR |
| P3_RADAR | T3 | 309 | 76 | -0.245 | 0.127 | -0.371 | 0.981 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 410 | 63 | -0.09 | 0.007 | -0.097 | 0.825 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 391 | 61 | -0.394 | -0.009 | -0.386 | 0.984 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 811 | 64 | -0.091 | -0.042 | -0.049 | 0.769 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 761 | 62 | -0.161 | -0.075 | -0.086 | 0.768 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.106 | -1.062 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.239 | -2.17 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 639 | 60 | -0.029 | -0.046 | 0.017 | 0.404 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 635 | 58 | -0.029 | -0.119 | 0.091 | 0.236 | OLCULEBILIR |
| TASIMA | T1 | 54 | 19 | -0.572 | -0.144 | -0.428 | 0.971 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 46 | 17 | -0.07 | -0.401 | 0.33 | 0.204 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 15 | 9 | -0.694 | 0.084 | -0.778 | 0.921 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 14 | 8 | 0.053 | 0.2 | -0.146 | 0.585 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 208 | 29 | 0.109 | 0.163 | -0.054 | 0.667 | OLCULEBILIR |
| IC_STOP | T3 | 179 | 27 | 0.19 | 0.391 | -0.201 | 0.846 | OLCULEBILIR |
| P2_ADAY | T1 | 77 | 20 | -0.069 | -0.141 | 0.072 | 0.371 | OLCULEBILIR |
| P2_ADAY | T3 | 63 | 18 | -0.131 | -0.272 | 0.141 | 0.332 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.009 | -0.119 | 0.58 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.157 | -0.83 | 0.839 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 407 | 29 | -0.151 | -0.122 | -0.029 | 0.63 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 366 | 27 | -0.365 | -0.315 | -0.049 | 0.632 | OLCULEBILIR |
| P3_RADAR | T1 | 145 | 29 | -0.2 | -0.09 | -0.11 | 0.763 | OLCULEBILIR |
| P3_RADAR | T3 | 125 | 27 | -0.422 | -0.312 | -0.109 | 0.675 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 109 | 19 | -0.043 | -0.041 | -0.002 | 0.503 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 90 | 17 | -0.63 | -0.236 | -0.394 | 0.902 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 552 | 30 | -0.136 | -0.134 | -0.003 | 0.519 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 502 | 28 | -0.265 | -0.317 | 0.052 | 0.331 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.275 | 0.427 | 0.297 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.724 | 1.512 | 0.117 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 457 | 27 | -0.093 | -0.138 | 0.045 | 0.286 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 453 | 25 | -0.194 | -0.339 | 0.145 | 0.136 | OLCULEBILIR |
| TASIMA | T1 | 54 | 19 | -0.572 | -0.138 | -0.435 | 0.963 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 46 | 17 | -0.07 | -0.4 | 0.329 | 0.195 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 47 / 38 | -1.381 (-1.36) | -0.378 (-0.56) | -0.253 (-0.37) | AYNI |
| EKLEME_ADAYI | 4 / 3 | 1.15 (1.06) | 1.106 (0.72) | 1.356 (0.89) | AYNI |
| IC_STOP | 224 / 224 | 0.065 (0.33) | 0.065 (0.33) | 0.19 (0.96) | AYNI |
| P2_ADAY | 182 / 164 | -0.31 (-0.91) | -0.316 (-0.85) | -0.066 (-0.18) | AYNI |
| P2_DIP_DONUS | 31 / 26 | 0.716 (0.56) | 1.372 (0.97) | 1.622 (1.15) | AYNI |
| P3_HACIM_BEKLE | 427 / 427 | -0.615 (-3.96) | -0.615 (-3.96) | -0.365 (-2.35) | AYNI |
| P3_RADAR | 340 / 311 | -0.495 (-2.45) | -0.465 (-2.12) | -0.215 (-0.98) | AYNI |
| P3_SKOR_AL | 417 / 355 | -0.644 (-2.43) | -0.554 (-1.84) | -0.304 (-1.01) | AYNI |
| P4_HAZIRLIK | 828 / 805 | -0.411 (-3.52) | -0.429 (-3.6) | -0.179 (-1.5) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 639 / 617 | -0.279 (-1.97) | -0.254 (-1.74) | -0.004 (-0.03) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 64 / 64 | -0.32 (-0.87) | -0.32 (-0.87) | -0.07 (-0.19) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 147 | 29 | -0.34 (-0.99) | 43.8 | 0.137 (0.26) |
| ANA (10:15-12:30) | 839 | 32 | -0.614 (-3.59) | 43.0 | -0.59 (-3.54) |
| KAPANIS (>=15:45) | 528 | 32 | -0.522 (-2.82) | 40.7 | -0.578 (-2.35) |
| OGLE (12:30-15:45) | 711 | 32 | -0.317 (-1.63) | 41.4 | -0.476 (-1.39) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 705 | 32 | -0.827 (-4.34) | 33.5 | -1.163 (-4.95) |
| OBV | 151 | 32 | -0.109 (-0.32) | 47.1 | -0.537 (-0.85) |
| RS | 60 | 28 | -0.029 (-0.05) | 50.0 | -0.284 (-0.44) |
| SECTOR | 18 | 12 | -0.826 (-1.27) | 53.3 | -1.364 (-2.13) |
| TREND | 401 | 31 | -0.412 (-1.87) | 42.7 | -0.303 (-1.16) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (17.12'ye kadar) + data/kap_liste/arsiv (istege bagli KAP listesi) + data/hak_yahoo.json (17.12 sonrasi, ikincil) - Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu.

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 47 / 3 | -1.381 (-1.36) | -1.471 (-1.38) |
| IC_STOP | 224 / 3 | 0.065 (0.33) | 0.03 (0.16) |
| P2_ADAY | 182 / 2 | -0.31 (-0.91) | -0.318 (-0.93) |
| P3_HACIM_BEKLE | 427 / 4 | -0.615 (-3.96) | -0.608 (-3.92) |
| P3_RADAR | 340 / 1 | -0.495 (-2.45) | -0.499 (-2.45) |
| P3_SKOR_AL | 417 / 2 | -0.644 (-2.43) | -0.644 (-2.41) |
| P4_HAZIRLIK | 828 / 12 | -0.411 (-3.52) | -0.376 (-3.23) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 639 / 15 | -0.279 (-1.97) | -0.264 (-1.81) |
| TASIMA | 64 / 1 | -0.32 (-0.87) | -0.269 (-0.7) |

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
