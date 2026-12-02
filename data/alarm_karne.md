# Alarm Karnesi

Uretim: 2026-12-02T14:08 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SEKTOR_ROTASYONU | BILGI | YUKARI | 381 | 0.254 (1.3) | -0.146 | 0.004 (0.02 / 0.02) | -0.375 (-1.5) | 0.148 (0.43) | 0.715 | 46.1 | 0.004 | **ADAY** |
| IC_STOP | KRITIK | ASAGI | 124 | 0.104 (0.37) | 0.029 | 0.104 (0.37 / 0.39) | 0.422 (1.53) | 0.074 (0.27) | 0.614 | 55.1 | 0.259 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 448 | -0.012 (-0.07) | -0.336 | -0.262 (-1.58 / -1.49) | -0.623 (-2.57) | -0.193 (-1.5) | 0.005 | 44.2 | -0.124 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 320 | -0.246 (-0.73) | -0.304 | -0.496 (-1.47 / -2.08) | -0.528 (-1.36) | -0.269 (-0.41) | 0.747 | 42.2 | -0.383 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 230 | -0.371 (-2.01) | -0.375 | -0.621 (-3.37 / -2.96) | -1.24 (-5.87) | -0.677 (-2.39) | -0.609 | 37.8 | -0.166 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 189 | -0.151 (-0.5) | -0.465 | -0.401 (-1.32 / -1.45) | -0.471 (-1.3) | 0.026 (0.09) | 0.217 | 50.9 | -0.18 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 100 | 0.05 (0.09) | -0.427 | -0.2 (-0.34 / -0.37) | -0.181 (-0.26) | 0.078 (0.11) | 0.219 | 48.2 | -1.101 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -0.957 | -1.931 (-1.95 / -2.65) | -1.792 (-1.69) | -1.962 (-1.12) | -1.458 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 36 | -1.559 (-1.19) | -0.456 | -1.559 (-1.19 / -1.16) | -1.276 (-0.99) | -2.745 (-1.16) | -0.168 | 55.9 | 1.464 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 30 | -0.225 (-0.34) | -0.827 | -0.475 (-0.71 / -0.63) | -0.761 (-1.35) | 0.096 (0.15) | 0.728 | 47.4 | 0.59 | **YETERSIZ_ORNEK** |
| P2_DIP_DONUS | BILGI | YUKARI | 23 | 2.084 (1.35) | -0.308 | 1.834 (1.19 / 1.09) | 1.448 (0.96) | 1.507 (1.06) | 2.573 | 47.8 | 1.779 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.657 | -2.307 (-0.95 / -0.95) | -2.405 (-0.94) | 0.303 (None) | -1.517 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.367 | 18 / 0.048 | 22 / -2.442 | 10 / -0.801 | 30.6 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 98 / 0.104 | 52 / 0.072 | 46 / 0.14 | 89.5 |
| P2_ADAY | 28 / -0.946 | 55 / 0.18 | 34 / -0.75 | 49 / 0.182 | 82.0 |
| P2_DIP_DONUS | 12 / 4.276 | 11 / -0.829 | 12 / 1.471 | 11 / 2.23 | 56.5 |
| P3_HACIM_BEKLE | 0 / None | 172 / -0.621 | 62 / -0.876 | 110 / -0.478 | 97.8 |
| P3_RADAR | 44 / -0.653 | 117 / -0.306 | 71 / 0.173 | 90 / -0.853 | 76.2 |
| P3_SKOR_AL | 222 / -0.862 | 74 / 0.599 | 82 / 0.093 | 81 / 0.314 | 40.0 |
| P4_HAZIRLIK | 0 / None | 389 / -0.262 | 206 / -0.162 | 183 / -0.375 | 75.9 |
| POZ_AZALT | 32 / -2.842 | 7 / 2.236 | 8 / -2.822 | 24 / -0.429 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 345 / 0.004 | 103 / -0.366 | 244 / 0.16 | 59.1 |
| STOP_KIRILDI | 3 / -2.307 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 19 / -0.475 | 14 / 0.257 | 5 / -2.525 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 48 | 9 | -0.56 | -2.49 | -0.351 | 0.452 | **DEVAM (9/10 gun)** |
| H14c_cikis_yonT3 | 112 | 15 | 0.278 | 0.81 | 0.441 | 0.755 | **DEVAM** |
| H14b_hacim_tetigi | 106 | 5 | 0.02 | 0.478 | - | - | **DEVAM (5/10 gun)** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 36 | 26 | -0.456 | -0.124 | -0.331 | 0.811 | OLCULEBILIR |
| ACIL_CIK | T3 | 34 | 25 | -1.559 | -0.256 | -1.303 | 0.983 | OLCULEBILIR |
| IC_STOP | T1 | 119 | 16 | 0.029 | 0.172 | -0.143 | 0.805 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 98 | 14 | 0.104 | 0.425 | -0.321 | 0.902 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 97 | 39 | -0.177 | 0.08 | -0.256 | 0.888 | OLCULEBILIR |
| P2_ADAY | T3 | 83 | 37 | 0.05 | 0.624 | -0.574 | 0.929 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 23 | 15 | -0.058 | 0.141 | -0.198 | 0.674 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 23 | 15 | 2.084 | 0.428 | 1.656 | 0.015 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 213 | 16 | -0.125 | -0.123 | -0.002 | 0.499 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 172 | 14 | -0.371 | -0.285 | -0.087 | 0.666 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 180 | 49 | -0.215 | 0.079 | -0.294 | 0.973 | OLCULEBILIR |
| P3_RADAR | T3 | 161 | 47 | -0.151 | 0.315 | -0.465 | 0.949 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 313 | 43 | -0.054 | 0.012 | -0.066 | 0.71 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 296 | 41 | -0.246 | 0.037 | -0.283 | 0.91 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 430 | 36 | -0.086 | -0.012 | -0.074 | 0.79 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 389 | 34 | -0.012 | 0.082 | -0.094 | 0.71 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.105 | -1.062 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.25 | -2.181 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 367 | 34 | 0.104 | 0.022 | 0.083 | 0.202 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 347 | 33 | 0.254 | 0.062 | 0.191 | 0.13 | OLCULEBILIR |
| TASIMA | T1 | 28 | 8 | -0.577 | -0.194 | -0.383 | 0.886 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 19 | 7 | -0.225 | -0.374 | 0.149 | 0.398 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 12 | 6 | -0.35 | 0.05 | -0.4 | 0.739 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 10 | 5 | 1.027 | 0.282 | 0.746 | 0.239 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 119 | 16 | 0.029 | 0.175 | -0.146 | 0.814 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 98 | 14 | 0.104 | 0.429 | -0.326 | 0.891 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 33 | 9 | -0.193 | -0.202 | 0.009 | 0.489 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 19 | 7 | -0.377 | -0.398 | 0.021 | 0.481 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 8 | 4 | -0.035 | -0.015 | -0.02 | 0.505 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 8 | 4 | -0.336 | -0.122 | -0.214 | 0.595 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 213 | 16 | -0.125 | -0.131 | 0.006 | 0.472 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 172 | 14 | -0.371 | -0.281 | -0.09 | 0.668 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 76 | 16 | -0.018 | -0.072 | 0.054 | 0.401 | HUKUM YOK (<20 gun) |
| P3_RADAR | T3 | 57 | 14 | -0.299 | -0.313 | 0.015 | 0.478 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T1 | 42 | 8 | 0.237 | -0.097 | 0.334 | 0.115 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 25 | 6 | -0.133 | -0.368 | 0.235 | 0.325 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 298 | 17 | -0.183 | -0.121 | -0.061 | 0.712 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T3 | 257 | 15 | -0.334 | -0.252 | -0.082 | 0.68 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.253 | 0.448 | 0.285 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.826 | 1.41 | 0.12 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 264 | 15 | 0.05 | -0.062 | 0.111 | 0.157 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T3 | 244 | 14 | -0.001 | -0.197 | 0.196 | 0.136 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 28 | 8 | -0.577 | -0.186 | -0.39 | 0.885 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 19 | 7 | -0.225 | -0.392 | 0.167 | 0.388 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 36 / 29 | -1.559 (-1.19) | -0.489 (-0.64) | -0.489 (-0.64) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 124 / 124 | 0.104 (0.37) | 0.104 (0.37) | 0.104 (0.37) | AYNI |
| P2_ADAY | 100 / 89 | -0.2 (-0.34) | -0.261 (-0.39) | -0.011 (-0.02) | AYNI |
| P2_DIP_DONUS | 23 / 20 | 1.834 (1.19) | 2.454 (1.44) | 2.704 (1.59) | AYNI |
| P3_HACIM_BEKLE | 230 / 230 | -0.621 (-3.37) | -0.621 (-3.37) | -0.371 (-2.01) | AYNI |
| P3_RADAR | 189 / 179 | -0.401 (-1.32) | -0.391 (-1.23) | -0.141 (-0.44) | AYNI |
| P3_SKOR_AL | 320 / 267 | -0.496 (-1.47) | -0.333 (-0.85) | -0.083 (-0.21) | AYNI |
| P4_HAZIRLIK | 448 / 437 | -0.262 (-1.58) | -0.255 (-1.48) | -0.005 (-0.03) | AYNI |
| POZ_AZALT | 39 / 7 | -1.931 (-1.95) | 2.236 (5.5) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 381 / 370 | 0.004 (0.02) | 0.045 (0.23) | 0.295 (1.48) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.307 (-0.95) | None (None) | None (None) | - |
| TASIMA | 30 / 30 | -0.475 (-0.71) | -0.475 (-0.71) | -0.225 (-0.34) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 86 | 25 | -0.74 (-1.59) | 40.8 | -0.052 (-0.07) |
| ANA (10:15-12:30) | 500 | 32 | -0.567 (-2.47) | 44.0 | -0.392 (-1.65) |
| KAPANIS (>=15:45) | 292 | 32 | -0.344 (-1.18) | 45.4 | -0.213 (-0.56) |
| OGLE (12:30-15:45) | 432 | 32 | -0.042 (-0.14) | 43.7 | 0.047 (0.11) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 328 | 32 | -0.995 (-6.06) | 30.2 | -0.972 (-2.32) |
| OBV | 93 | 30 | -0.317 (-0.98) | 46.2 | -0.123 (-0.33) |
| RS | 33 | 22 | 0.63 (0.81) | 60.9 | 0.489 (0.27) |
| SECTOR | 15 | 11 | -1.087 (-1.18) | 50.0 | -1.447 (-1.16) |
| TREND | 232 | 30 | -0.244 (-1.09) | 45.1 | -0.104 (-0.56) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-02, 104 islem gunu; gunluk alarm medyani 11.5, GUNLUK_OZET medyani 19.0.
- Ham kayit 4805, eventId tekrari 221, tekil 4584.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 55, son 30 gunde 1. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-21 (0/0), 2026-10-20 (0/0), 2026-10-19 (0/0), 2026-10-16 (0/0), 2026-10-15 (0/0), 2026-10-14 (0/0), 2026-10-13 (0/0), 2026-10-12 (0/0), 2026-10-09 (0/0), 2026-10-08 (0/0), 2026-10-07 (0/0), 2026-10-06 (0/0), 2026-10-05 (0/1)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 5}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
