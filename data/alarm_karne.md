# Alarm Karnesi

Uretim: 2026-12-09T02:08 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P4_HAZIRLIK | BILGI | YUKARI | 490 | -0.009 (-0.06) | -0.319 | -0.259 (-1.76 / -1.65) | -0.594 (-2.81) | -0.314 (-2.18) | -0.092 | 44.2 | -0.067 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 439 | 0.211 (1.1) | -0.219 | -0.039 (-0.2 / -0.25) | -0.387 (-1.65) | 0.116 (0.38) | 0.447 | 46.1 | -0.006 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 322 | -0.26 (-0.83) | -0.308 | -0.51 (-1.62 / -2.27) | -0.58 (-1.6) | -0.286 (-0.45) | 0.747 | 42.2 | -0.344 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 266 | -0.315 (-1.94) | -0.367 | -0.565 (-3.49 / -3.26) | -1.057 (-4.92) | -0.714 (-3.08) | -0.683 | 39.2 | -0.041 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 198 | -0.143 (-0.53) | -0.464 | -0.393 (-1.46 / -1.61) | -0.468 (-1.5) | -0.023 (-0.09) | 0.209 | 50.3 | -0.142 | **KENAR_YOK** |
| IC_STOP | KRITIK | ASAGI | 140 | -0.029 (-0.12) | 0.051 | -0.029 (-0.12 / -0.12) | 0.376 (1.69) | -0.111 (-0.34) | 0.563 | 53.2 | 0.216 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 103 | 0.021 (0.04) | -0.416 | -0.229 (-0.47 / -0.5) | -0.197 (-0.34) | -0.167 (-0.24) | 0.112 | 48.0 | -0.876 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -0.957 | -1.931 (-1.95 / -2.65) | -1.792 (-1.69) | -1.962 (-1.12) | -1.458 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 37 | -1.678 (-1.35) | -0.393 | -1.678 (-1.35 / -1.33) | -1.414 (-1.15) | -1.952 (-0.96) | -0.168 | 52.8 | 1.557 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 34 | -0.043 (-0.09) | -0.89 | -0.293 (-0.62 / -0.59) | -0.59 (-1.47) | 0.191 (0.29) | 0.791 | 50.0 | 0.346 | **KENAR_YOK** |
| P2_DIP_DONUS | BILGI | YUKARI | 24 | 1.739 (1.13) | -0.335 | 1.489 (0.97 / 0.9) | 1.109 (0.74) | 1.507 (1.06) | 2.531 | 45.8 | 1.633 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.657 | -2.307 (-0.95 / -0.95) | -2.405 (-0.94) | 0.303 (None) | -1.517 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 140 | 1.448 (2.91) | -0.029 (-0.12) | -0.216 (-0.97) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| ACIL_CIK | 37 | -2.101 (-1.71) | -1.678 (-1.35) | -1.557 (-1.3) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.367 | 20 / -0.326 | 24 / -2.546 | 10 / -0.801 | 32.4 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 126 / -0.029 | 72 / -0.113 | 54 / 0.084 | 89.3 |
| P2_ADAY | 28 / -0.946 | 72 / 0.049 | 45 / -0.698 | 55 / 0.155 | 82.5 |
| P2_DIP_DONUS | 12 / 4.276 | 12 / -1.297 | 13 / 0.862 | 11 / 2.23 | 58.3 |
| P3_HACIM_BEKLE | 0 / None | 232 / -0.565 | 85 / -0.858 | 147 / -0.396 | 97.7 |
| P3_RADAR | 44 / -0.653 | 145 / -0.315 | 90 / 0.168 | 99 / -0.903 | 77.8 |
| P3_SKOR_AL | 222 / -0.862 | 98 / 0.288 | 106 / -0.08 | 81 / 0.314 | 40.4 |
| P4_HAZIRLIK | 0 / None | 450 / -0.259 | 241 / -0.153 | 209 / -0.381 | 77.1 |
| POZ_AZALT | 32 / -2.842 | 7 / 2.236 | 8 / -2.822 | 24 / -0.429 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 380 / -0.038 | 125 / -0.359 | 257 / 0.117 | 58.3 |
| STOP_KIRILDI | 3 / -2.307 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 30 / -0.293 | 21 / -0.129 | 9 / -0.676 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 90 | 12 | -0.62 | -2.55 | -0.257 | 0.673 | **DEVAM** |
| H14c_cikis_yonT3 | 142 | 18 | 0.07 | 0.22 | 0.363 | 0.914 | **DEVAM** |
| H14b_hacim_tetigi | 190 | 8 | -0.121 | 0.582 | - | - | **DEVAM (8/10 gun)** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 37 | 27 | -0.393 | -0.105 | -0.288 | 0.799 | OLCULEBILIR |
| ACIL_CIK | T3 | 36 | 26 | -1.678 | -0.274 | -1.404 | 0.985 | OLCULEBILIR |
| IC_STOP | T1 | 137 | 19 | 0.051 | 0.16 | -0.11 | 0.764 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 126 | 17 | -0.029 | 0.346 | -0.375 | 0.952 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 101 | 41 | -0.166 | 0.096 | -0.262 | 0.903 | OLCULEBILIR |
| P2_ADAY | T3 | 100 | 40 | 0.021 | 0.487 | -0.466 | 0.919 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 24 | 16 | -0.085 | 0.161 | -0.246 | 0.721 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 24 | 16 | 1.739 | 0.412 | 1.327 | 0.045 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 259 | 19 | -0.117 | -0.123 | 0.007 | 0.468 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 232 | 17 | -0.315 | -0.249 | -0.066 | 0.654 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 197 | 52 | -0.214 | 0.066 | -0.28 | 0.977 | OLCULEBILIR |
| P3_RADAR | T3 | 189 | 50 | -0.143 | 0.235 | -0.378 | 0.943 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 322 | 46 | -0.058 | 0.019 | -0.077 | 0.747 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 320 | 44 | -0.26 | 0.023 | -0.282 | 0.911 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 485 | 39 | -0.069 | -0.023 | -0.047 | 0.703 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 450 | 37 | -0.009 | 0.051 | -0.059 | 0.658 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.105 | -1.062 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.241 | -2.171 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 425 | 37 | 0.031 | -0.007 | 0.038 | 0.338 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 382 | 35 | 0.211 | 0.063 | 0.148 | 0.175 | OLCULEBILIR |
| TASIMA | T1 | 33 | 11 | -0.64 | -0.14 | -0.499 | 0.965 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 30 | 9 | -0.043 | -0.351 | 0.308 | 0.249 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 13 | 7 | -0.181 | 0.081 | -0.261 | 0.672 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 12 | 6 | 0.24 | 0.15 | 0.09 | 0.459 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 137 | 19 | 0.051 | 0.159 | -0.108 | 0.765 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 126 | 17 | -0.029 | 0.353 | -0.382 | 0.952 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 37 | 11 | -0.164 | -0.152 | -0.012 | 0.512 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 36 | 10 | -0.257 | -0.248 | -0.009 | 0.515 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.017 | -0.127 | 0.587 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.185 | -0.803 | 0.817 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 259 | 19 | -0.117 | -0.122 | 0.006 | 0.475 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 232 | 17 | -0.315 | -0.249 | -0.066 | 0.648 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 93 | 19 | -0.053 | -0.057 | 0.005 | 0.486 | HUKUM YOK (<20 gun) |
| P3_RADAR | T3 | 85 | 17 | -0.234 | -0.272 | 0.038 | 0.453 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T1 | 51 | 11 | 0.16 | -0.028 | 0.188 | 0.222 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 49 | 9 | -0.274 | -0.275 | 0.001 | 0.503 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 353 | 20 | -0.145 | -0.124 | -0.02 | 0.59 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 318 | 18 | -0.268 | -0.227 | -0.041 | 0.608 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.245 | 0.456 | 0.294 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.727 | 1.509 | 0.114 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 322 | 18 | -0.037 | -0.088 | 0.051 | 0.303 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T3 | 279 | 16 | -0.027 | -0.169 | 0.142 | 0.199 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 33 | 11 | -0.64 | -0.143 | -0.496 | 0.966 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 30 | 9 | -0.043 | -0.337 | 0.293 | 0.25 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 37 / 30 | -1.678 (-1.35) | -0.71 (-0.96) | -0.71 (-0.96) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 140 / 140 | -0.029 (-0.12) | -0.029 (-0.12) | -0.029 (-0.12) | AYNI |
| P2_ADAY | 103 / 92 | -0.229 (-0.47) | -0.282 (-0.53) | -0.032 (-0.06) | AYNI |
| P2_DIP_DONUS | 24 / 21 | 1.489 (0.97) | 2.03 (1.2) | 2.28 (1.35) | AYNI |
| P3_HACIM_BEKLE | 266 / 266 | -0.565 (-3.49) | -0.565 (-3.49) | -0.315 (-1.94) | AYNI |
| P3_RADAR | 198 / 188 | -0.393 (-1.46) | -0.385 (-1.37) | -0.135 (-0.48) | AYNI |
| P3_SKOR_AL | 322 / 269 | -0.51 (-1.62) | -0.363 (-1.02) | -0.113 (-0.32) | AYNI |
| P4_HAZIRLIK | 490 / 479 | -0.259 (-1.76) | -0.252 (-1.67) | -0.002 (-0.02) | AYNI |
| POZ_AZALT | 39 / 7 | -1.931 (-1.95) | 2.236 (5.5) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 439 / 428 | -0.039 (-0.2) | -0.002 (-0.01) | 0.248 (1.27) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.307 (-0.95) | None (None) | None (None) | - |
| TASIMA | 34 / 34 | -0.293 (-0.62) | -0.293 (-0.62) | -0.043 (-0.09) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 90 | 26 | -0.675 (-1.66) | 41.9 | -0.042 (-0.06) |
| ANA (10:15-12:30) | 536 | 32 | -0.48 (-2.42) | 45.2 | -0.372 (-1.84) |
| KAPANIS (>=15:45) | 323 | 32 | -0.388 (-1.43) | 44.4 | -0.25 (-0.71) |
| OGLE (12:30-15:45) | 454 | 32 | -0.136 (-0.5) | 42.8 | -0.253 (-0.61) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 383 | 32 | -0.928 (-5.66) | 32.9 | -1.079 (-3.98) |
| OBV | 103 | 30 | -0.431 (-1.24) | 43.0 | -0.345 (-1.36) |
| RS | 43 | 24 | 0.568 (1.04) | 57.6 | -0.192 (-0.16) |
| SECTOR | 15 | 11 | -0.826 (-1.27) | 53.3 | -1.459 (-1.91) |
| TREND | 250 | 30 | -0.16 (-0.81) | 46.6 | 0.027 (0.1) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-08, 108 islem gunu; gunluk alarm medyani 12.0, GUNLUK_OZET medyani 23.0.
- Ham kayit 5369, eventId tekrari 256, tekil 5113.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 55, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-21 (0/0), 2026-10-20 (0/0), 2026-10-19 (0/0), 2026-10-16 (0/0), 2026-10-15 (0/0), 2026-10-14 (0/0), 2026-10-13 (0/0), 2026-10-12 (0/0), 2026-10-09 (0/0), 2026-10-08 (0/0), 2026-10-07 (0/0), 2026-10-06 (0/0), 2026-10-05 (0/1)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 5}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
