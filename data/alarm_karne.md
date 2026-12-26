# Alarm Karnesi

Uretim: 2026-12-26T14:26 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 253 | 0.253 (1.15) | -0.156 | 0.128 (0.58 / 0.61) | 0.462 (2.24) | 0.388 (1.22) | 0.719 | 53.9 | 0.357 | **ADAY** |
| P2_DIP_DONUS | BILGI | YUKARI | 35 | 0.852 (0.71) | -0.435 | 0.602 (0.5 / 0.49) | 0.249 (0.22) | 0.772 (0.68) | 2.457 | 36.4 | 0.584 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 900 | -0.188 (-1.61) | -0.34 | -0.438 (-3.75 / -3.78) | -0.626 (-4.23) | -0.572 (-4.49) | -0.769 | 42.0 | -0.08 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 721 | -0.012 (-0.08) | -0.267 | -0.262 (-1.89 / -2.17) | -0.567 (-3.08) | -0.37 (-1.4) | -0.566 | 43.8 | 0.046 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 427 | -0.365 (-1.43) | -0.339 | -0.615 (-2.41 / -3.29) | -0.72 (-2.43) | -0.57 (-1.17) | 0.282 | 40.0 | -0.325 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 364 | -0.19 (-0.92) | -0.409 | -0.44 (-2.12 / -2.41) | -0.595 (-2.57) | -0.4 (-1.31) | -0.043 | 45.5 | -0.058 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 188 | -0.06 (-0.19) | -0.357 | -0.31 (-1.01 / -1.05) | -0.216 (-0.62) | -0.377 (-0.97) | -0.527 | 45.1 | -0.538 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 70 | -0.106 (-0.33) | -0.424 | -0.356 (-1.1 / -1.02) | -0.605 (-1.85) | -0.539 (-1.45) | -0.499 | 47.7 | 0.767 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 49 | -1.261 (-1.28) | -0.764 | -1.386 (-1.41 / -1.37) | -1.396 (-1.36) | -1.503 (-0.9) | 0.456 | 47.9 | 1.01 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 491 | -0.272 (-1.81) | -0.388 | -0.522 (-3.48 / -3.61) | -0.839 (-4.66) | -0.869 (-4.61) | -1.41 | 37.8 | 0.098 | **TERS** |
| EKLEME_ADAYI | BILGI | YUKARI | 5 | 1.208 (1.4) | 0.85 | 0.958 (1.11 / 1.11) | 0.253 (0.25) | 1.96 (0.93) | 5.107 | 60.0 | 0.552 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 253 | 0.946 (2.39) | 0.253 (1.15) | -0.357 (-2.07) |
| ACIL_CIK | 49 | -1.345 (-1.35) | -1.261 (-1.28) | -1.01 (-1.04) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 32 / -0.332 | 32 / -2.11 | 14 / -0.532 | 34.7 |
| EKLEME_ADAYI | 0 / None | 5 / 0.958 | 4 / 0.878 | 1 / None | 80.0 |
| IC_STOP | 0 / None | 232 / 0.128 | 124 / 0.211 | 108 / 0.032 | 89.7 |
| P2_ADAY | 28 / -0.946 | 154 / -0.194 | 86 / -0.499 | 96 / -0.141 | 85.1 |
| P2_DIP_DONUS | 12 / 4.276 | 21 / -1.498 | 16 / 0.468 | 17 / 0.727 | 54.3 |
| P3_HACIM_BEKLE | 0 / None | 437 / -0.522 | 166 / -0.711 | 271 / -0.406 | 98.0 |
| P3_RADAR | 44 / -0.653 | 299 / -0.409 | 167 / -0.313 | 176 / -0.561 | 80.5 |
| P3_SKOR_AL | 222 / -0.862 | 195 / -0.335 | 186 / -0.449 | 98 / 0.069 | 53.6 |
| P4_HAZIRLIK | 0 / None | 838 / -0.438 | 451 / -0.503 | 387 / -0.362 | 76.8 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 656 / -0.262 | 229 / -0.498 | 429 / -0.135 | 60.9 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 65 / -0.356 | 53 / -0.36 | 12 / -0.34 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir. Bu hafta (2026-W52) resmi bakis kaydedildi.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 204 | 25 | -0.625 | -2.69 | -0.397 | 0.466 | **DEVAM** |
| H14c_cikis_yonT3 | 252 | 32 | 0.267 | 1.19 | 0.454 | 0.84 | **DEVAM** |
| H14b_hacim_tetigi | 437 | 19 | -0.151 | 0.756 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 49 | 38 | -0.639 | -0.116 | -0.523 | 0.955 | OLCULEBILIR |
| ACIL_CIK | T3 | 48 | 37 | -1.261 | -0.248 | -1.012 | 0.971 | OLCULEBILIR |
| EKLEME_ADAYI | T1 | 5 | 5 | 1.1 | -0.085 | 1.185 | 0.084 | HUKUM YOK (<20 gun) |
| EKLEME_ADAYI | T3 | 5 | 5 | 1.208 | -0.156 | 1.365 | 0.125 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 249 | 33 | -0.031 | 0.173 | -0.204 | 0.972 | OLCULEBILIR |
| IC_STOP | T3 | 232 | 31 | 0.253 | 0.457 | -0.204 | 0.846 | OLCULEBILIR |
| P2_ADAY | T1 | 186 | 64 | -0.107 | 0.025 | -0.133 | 0.818 | OLCULEBILIR |
| P2_ADAY | T3 | 182 | 63 | -0.06 | 0.135 | -0.195 | 0.772 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 34 | 24 | -0.185 | 0.11 | -0.295 | 0.802 | OLCULEBILIR |
| P2_DIP_DONUS | T3 | 33 | 23 | 0.852 | 0.352 | 0.5 | 0.197 | OLCULEBILIR |
| P3_HACIM_BEKLE | T1 | 477 | 33 | -0.138 | -0.126 | -0.012 | 0.556 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 437 | 31 | -0.272 | -0.399 | 0.128 | 0.182 | OLCULEBILIR |
| P3_RADAR | T1 | 362 | 82 | -0.159 | 0.014 | -0.173 | 0.959 | OLCULEBILIR |
| P3_RADAR | T3 | 343 | 80 | -0.19 | 0.035 | -0.226 | 0.887 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 427 | 66 | -0.089 | -0.003 | -0.086 | 0.823 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 417 | 64 | -0.365 | -0.071 | -0.294 | 0.946 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 891 | 68 | -0.09 | -0.049 | -0.041 | 0.745 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 838 | 66 | -0.188 | -0.146 | -0.042 | 0.641 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.104 | -1.061 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.25 | -2.181 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 700 | 63 | -0.017 | -0.045 | 0.028 | 0.355 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 658 | 61 | -0.012 | -0.123 | 0.112 | 0.179 | OLCULEBILIR |
| TASIMA | T1 | 70 | 23 | -0.174 | -0.2 | 0.027 | 0.439 | OLCULEBILIR |
| TASIMA | T3 | 65 | 21 | -0.106 | -0.49 | 0.383 | 0.159 | OLCULEBILIR |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 17 | 11 | -0.455 | 0.054 | -0.509 | 0.844 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 16 | 10 | -0.125 | 0.261 | -0.386 | 0.683 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 249 | 33 | -0.031 | 0.171 | -0.202 | 0.965 | OLCULEBILIR |
| IC_STOP | T3 | 232 | 31 | 0.253 | 0.458 | -0.206 | 0.844 | OLCULEBILIR |
| P2_ADAY | T1 | 85 | 22 | -0.094 | -0.153 | 0.059 | 0.398 | OLCULEBILIR |
| P2_ADAY | T3 | 81 | 21 | -0.115 | -0.412 | 0.297 | 0.2 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 12 | 7 | -0.085 | 0.001 | -0.086 | 0.562 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 11 | 6 | -0.974 | -0.134 | -0.84 | 0.856 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 477 | 33 | -0.138 | -0.128 | -0.01 | 0.546 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 437 | 31 | -0.272 | -0.405 | 0.133 | 0.175 | OLCULEBILIR |
| P3_RADAR | T1 | 178 | 33 | -0.116 | -0.109 | -0.007 | 0.519 | OLCULEBILIR |
| P3_RADAR | T3 | 159 | 31 | -0.267 | -0.416 | 0.15 | 0.261 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 126 | 22 | -0.047 | -0.07 | 0.023 | 0.451 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 116 | 20 | -0.472 | -0.397 | -0.075 | 0.601 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 632 | 34 | -0.129 | -0.133 | 0.003 | 0.488 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 579 | 32 | -0.29 | -0.384 | 0.094 | 0.231 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.266 | 0.436 | 0.304 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.76 | 1.476 | 0.116 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 518 | 30 | -0.07 | -0.121 | 0.051 | 0.253 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 476 | 28 | -0.163 | -0.333 | 0.17 | 0.116 | OLCULEBILIR |
| TASIMA | T1 | 70 | 23 | -0.174 | -0.198 | 0.024 | 0.459 | OLCULEBILIR |
| TASIMA | T3 | 65 | 21 | -0.106 | -0.496 | 0.39 | 0.149 | OLCULEBILIR |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 49 / 40 | -1.386 (-1.41) | -0.435 (-0.64) | -0.31 (-0.46) | AYNI |
| EKLEME_ADAYI | 5 / 4 | 0.958 (1.11) | 0.878 (0.79) | 1.128 (1.02) | AYNI |
| IC_STOP | 253 / 253 | 0.128 (0.58) | 0.128 (0.58) | 0.253 (1.15) | AYNI |
| P2_ADAY | 188 / 170 | -0.31 (-1.01) | -0.315 (-0.94) | -0.065 (-0.19) | AYNI |
| P2_DIP_DONUS | 35 / 30 | 0.602 (0.5) | 1.191 (0.89) | 1.441 (1.08) | AYNI |
| P3_HACIM_BEKLE | 491 / 491 | -0.522 (-3.48) | -0.522 (-3.48) | -0.272 (-1.81) | AYNI |
| P3_RADAR | 364 / 335 | -0.44 (-2.12) | -0.409 (-1.83) | -0.159 (-0.71) | AYNI |
| P3_SKOR_AL | 427 / 365 | -0.615 (-2.41) | -0.527 (-1.84) | -0.277 (-0.96) | AYNI |
| P4_HAZIRLIK | 900 / 877 | -0.438 (-3.75) | -0.455 (-3.83) | -0.205 (-1.72) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 721 / 699 | -0.262 (-1.89) | -0.237 (-1.66) | 0.013 (0.09) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 70 / 70 | -0.356 (-1.1) | -0.356 (-1.1) | -0.106 (-0.33) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 162 | 30 | -0.168 (-0.5) | 43.5 | 0.148 (0.31) |
| ANA (10:15-12:30) | 915 | 32 | -0.592 (-3.6) | 42.7 | -0.644 (-4.12) |
| KAPANIS (>=15:45) | 555 | 32 | -0.53 (-3.03) | 40.3 | -0.581 (-2.56) |
| OGLE (12:30-15:45) | 773 | 32 | -0.32 (-1.72) | 40.6 | -0.602 (-1.91) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 781 | 32 | -0.774 (-4.21) | 34.1 | -1.027 (-4.08) |
| OBV | 167 | 32 | -0.229 (-0.7) | 43.9 | -0.513 (-0.96) |
| RS | 70 | 28 | 0.199 (0.33) | 52.5 | -0.794 (-1.02) |
| SECTOR | 24 | 15 | -0.429 (-0.77) | 50.0 | -0.667 (-0.67) |
| TREND | 473 | 31 | -0.377 (-1.78) | 41.4 | -0.695 (-1.37) |

## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)

Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: data/arsiv/kap (17.12'ye kadar) + data/kap_liste/arsiv (istege bagli KAP listesi) + data/hak_yahoo.json (17.12 sonrasi, ikincil) - Borsa Istanbul 'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu.

- Bayrakli olay (T+10 penceresinde): 136; V163 olaylarindan T+3 penceresinde: 32
- Son bayraklilar: BIMAS P4_HAZIRLIK 2026-12-11 (hk 2026-12-16, +3), BIMAS SEKTOR_ROTASYONU 2026-12-11 (hk 2026-12-16, +3), BIMAS P3_SKOR_AL 2026-12-14 (hk 2026-12-16, +2), BIMAS P3_RADAR 2026-12-14 (hk 2026-12-16, +2), BIMAS P2_ADAY 2026-12-14 (hk 2026-12-16, +2), BIMAS P4_HAZIRLIK 2026-12-14 (hk 2026-12-16, +2), BIMAS IC_STOP 2026-12-15 (hk 2026-12-16, +1), BIMAS TASIMA 2026-12-15 (hk 2026-12-16, +1), BIMAS IC_STOP 2026-12-16 (hk 2026-12-16, +0), BIMAS SEKTOR_ROTASYONU 2026-12-16 (hk 2026-12-16, +0)

| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |
|---|---|---|---|
| ACIL_CIK | 49 / 3 | -1.386 (-1.41) | -1.473 (-1.43) |
| IC_STOP | 253 / 3 | 0.128 (0.58) | 0.101 (0.46) |
| P2_ADAY | 188 / 2 | -0.31 (-1.01) | -0.317 (-1.02) |
| P3_HACIM_BEKLE | 491 / 4 | -0.522 (-3.48) | -0.515 (-3.44) |
| P3_RADAR | 364 / 1 | -0.44 (-2.12) | -0.444 (-2.13) |
| P3_SKOR_AL | 427 / 2 | -0.615 (-2.41) | -0.615 (-2.39) |
| P4_HAZIRLIK | 900 / 12 | -0.438 (-3.75) | -0.406 (-3.48) |
| POZ_AZALT | 39 / 1 | -2.056 (-2.08) | -2.156 (-2.14) |
| SEKTOR_ROTASYONU | 721 / 15 | -0.262 (-1.89) | -0.247 (-1.73) |
| TASIMA | 70 / 1 | -0.356 (-1.1) | -0.321 (-0.97) |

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
