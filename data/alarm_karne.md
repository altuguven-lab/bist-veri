# Alarm Karnesi

Uretim: 2026-12-10T06:26 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P4_HAZIRLIK | BILGI | YUKARI | 506 | -0.037 (-0.26) | -0.321 | -0.287 (-2.0 / -1.87) | -0.654 (-3.09) | -0.36 (-2.48) | -0.16 | 43.7 | -0.059 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 465 | 0.133 (0.68) | -0.221 | -0.117 (-0.6 / -0.77) | -0.525 (-2.07) | 0.116 (0.38) | 0.244 | 45.0 | 0.008 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 322 | -0.265 (-0.85) | -0.308 | -0.515 (-1.65 / -2.3) | -0.593 (-1.64) | -0.309 (-0.51) | 0.747 | 42.1 | -0.341 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 274 | -0.406 (-2.28) | -0.389 | -0.656 (-3.69 / -3.93) | -1.194 (-4.78) | -0.747 (-3.64) | -0.839 | 37.8 | -0.09 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 199 | -0.194 (-0.72) | -0.465 | -0.444 (-1.65 / -1.84) | -0.565 (-1.76) | -0.092 (-0.36) | 0.209 | 49.5 | -0.133 | **KENAR_YOK** |
| IC_STOP | KRITIK | ASAGI | 141 | 0.088 (0.35) | -0.043 | -0.037 (-0.15 / -0.17) | 0.434 (1.59) | -0.156 (-0.65) | 0.35 | 53.7 | 0.139 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 103 | 0.006 (0.01) | -0.427 | -0.244 (-0.5 / -0.54) | -0.23 (-0.4) | -0.24 (-0.37) | 0.112 | 47.5 | -0.876 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 37 | -1.589 (-1.32) | -0.518 | -1.714 (-1.42 / -1.39) | -1.435 (-1.2) | -2.077 (-1.02) | -0.293 | 51.4 | 1.497 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 34 | 0.038 (0.09) | -0.881 | -0.212 (-0.47 / -0.45) | -0.585 (-1.56) | -0.127 (-0.29) | 0.976 | 53.1 | 0.323 | **KENAR_YOK** |
| P2_DIP_DONUS | BILGI | YUKARI | 24 | 1.739 (1.13) | -0.335 | 1.489 (0.97 / 0.9) | 1.109 (0.74) | 1.507 (1.06) | 2.531 | 45.8 | 1.633 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 141 | 1.607 (3.33) | 0.088 (0.35) | -0.139 (-0.62) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| ACIL_CIK | 37 | -1.945 (-1.62) | -1.589 (-1.32) | -1.497 (-1.29) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 21 / -0.358 | 25 / -2.504 | 10 / -0.926 | 32.4 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 136 / -0.037 | 78 / -0.111 | 58 / 0.063 | 89.4 |
| P2_ADAY | 28 / -0.946 | 73 / 0.025 | 46 / -0.722 | 55 / 0.155 | 82.5 |
| P2_DIP_DONUS | 12 / 4.276 | 12 / -1.297 | 13 / 0.862 | 11 / 2.23 | 58.3 |
| P3_HACIM_BEKLE | 0 / None | 246 / -0.656 | 91 / -0.901 | 155 / -0.512 | 97.8 |
| P3_RADAR | 44 / -0.653 | 150 / -0.382 | 92 / 0.095 | 102 / -0.93 | 77.9 |
| P3_SKOR_AL | 222 / -0.862 | 99 / 0.261 | 107 / -0.102 | 81 / 0.314 | 40.4 |
| P4_HAZIRLIK | 0 / None | 465 / -0.287 | 248 / -0.136 | 217 / -0.46 | 77.5 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 402 / -0.117 | 133 / -0.53 | 271 / 0.085 | 58.1 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 32 / -0.212 | 23 / -0.03 | 9 / -0.676 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 92 | 13 | -0.651 | -2.69 | -0.286 | 0.676 | **DEVAM** |
| H14c_cikis_yonT3 | 153 | 19 | 0.178 | 0.58 | 0.399 | 0.855 | **DEVAM** |
| H14b_hacim_tetigi | 205 | 9 | -0.011 | 0.588 | - | - | **DEVAM (9/10 gun)** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 37 | 27 | -0.393 | -0.105 | -0.288 | 0.799 | OLCULEBILIR |
| ACIL_CIK | T3 | 37 | 27 | -1.589 | -0.264 | -1.324 | 0.98 | OLCULEBILIR |
| IC_STOP | T1 | 140 | 20 | 0.082 | 0.16 | -0.078 | 0.701 | OLCULEBILIR |
| IC_STOP | T3 | 136 | 18 | 0.088 | 0.4 | -0.312 | 0.921 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 103 | 42 | -0.177 | 0.083 | -0.26 | 0.909 | OLCULEBILIR |
| P2_ADAY | T3 | 101 | 41 | 0.006 | 0.46 | -0.454 | 0.917 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 24 | 16 | -0.085 | 0.15 | -0.235 | 0.712 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 24 | 16 | 1.739 | 0.436 | 1.303 | 0.042 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 266 | 20 | -0.139 | -0.126 | -0.013 | 0.548 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 246 | 18 | -0.406 | -0.292 | -0.114 | 0.763 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 198 | 53 | -0.215 | 0.07 | -0.285 | 0.983 | OLCULEBILIR |
| P3_RADAR | T3 | 194 | 51 | -0.194 | 0.207 | -0.401 | 0.951 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 322 | 46 | -0.058 | 0.018 | -0.076 | 0.744 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 321 | 45 | -0.265 | 0.023 | -0.288 | 0.918 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 490 | 40 | -0.071 | -0.025 | -0.046 | 0.715 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 465 | 38 | -0.037 | 0.021 | -0.058 | 0.669 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.095 | -1.051 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.243 | -2.174 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 439 | 38 | 0.029 | -0.017 | 0.046 | 0.301 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 404 | 36 | 0.133 | 0.005 | 0.128 | 0.198 | OLCULEBILIR |
| TASIMA | T1 | 34 | 12 | -0.631 | -0.156 | -0.475 | 0.963 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 32 | 10 | 0.038 | -0.407 | 0.446 | 0.155 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 13 | 7 | -0.181 | 0.081 | -0.261 | 0.672 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 13 | 7 | 0.347 | 0.183 | 0.163 | 0.439 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 140 | 20 | 0.082 | 0.161 | -0.079 | 0.7 | OLCULEBILIR |
| IC_STOP | T3 | 136 | 18 | 0.088 | 0.399 | -0.311 | 0.932 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 39 | 12 | -0.191 | -0.156 | -0.035 | 0.534 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 37 | 11 | -0.291 | -0.266 | -0.025 | 0.525 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.001 | -0.112 | 0.585 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.167 | -0.82 | 0.837 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 266 | 20 | -0.139 | -0.124 | -0.015 | 0.533 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 246 | 18 | -0.406 | -0.286 | -0.12 | 0.756 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 94 | 20 | -0.056 | -0.058 | 0.003 | 0.482 | OLCULEBILIR |
| P3_RADAR | T3 | 90 | 18 | -0.337 | -0.289 | -0.048 | 0.565 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T1 | 51 | 11 | 0.16 | -0.046 | 0.206 | 0.197 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 50 | 10 | -0.311 | -0.278 | -0.033 | 0.543 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 358 | 21 | -0.146 | -0.128 | -0.018 | 0.561 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 333 | 19 | -0.296 | -0.263 | -0.033 | 0.592 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.226 | 0.475 | 0.291 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.762 | 1.474 | 0.113 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 336 | 19 | -0.038 | -0.096 | 0.059 | 0.259 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T3 | 301 | 17 | -0.115 | -0.222 | 0.108 | 0.253 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 34 | 12 | -0.631 | -0.146 | -0.485 | 0.961 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 32 | 10 | 0.038 | -0.401 | 0.439 | 0.167 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 37 / 30 | -1.714 (-1.42) | -0.758 (-1.06) | -0.633 (-0.88) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 141 / 141 | -0.037 (-0.15) | -0.037 (-0.15) | 0.088 (0.35) | AYNI |
| P2_ADAY | 103 / 92 | -0.244 (-0.5) | -0.299 (-0.56) | -0.049 (-0.09) | AYNI |
| P2_DIP_DONUS | 24 / 21 | 1.489 (0.97) | 2.03 (1.2) | 2.28 (1.35) | AYNI |
| P3_HACIM_BEKLE | 274 / 274 | -0.656 (-3.69) | -0.656 (-3.69) | -0.406 (-2.28) | AYNI |
| P3_RADAR | 199 / 189 | -0.444 (-1.65) | -0.438 (-1.57) | -0.188 (-0.68) | AYNI |
| P3_SKOR_AL | 322 / 269 | -0.515 (-1.65) | -0.371 (-1.04) | -0.121 (-0.34) | AYNI |
| P4_HAZIRLIK | 506 / 495 | -0.287 (-2.0) | -0.282 (-1.91) | -0.032 (-0.22) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 465 / 454 | -0.117 (-0.6) | -0.085 (-0.42) | 0.165 (0.82) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 34 / 34 | -0.212 (-0.47) | -0.212 (-0.47) | 0.038 (0.09) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 94 | 26 | -0.66 (-1.68) | 42.7 | -0.198 (-0.3) |
| ANA (10:15-12:30) | 544 | 32 | -0.546 (-2.7) | 43.9 | -0.389 (-2.13) |
| KAPANIS (>=15:45) | 327 | 32 | -0.391 (-1.46) | 44.2 | -0.257 (-0.75) |
| OGLE (12:30-15:45) | 463 | 32 | -0.166 (-0.62) | 42.3 | -0.338 (-0.81) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 398 | 32 | -0.954 (-5.93) | 32.0 | -1.072 (-4.6) |
| OBV | 109 | 30 | -0.585 (-1.65) | 41.0 | -0.718 (-1.29) |
| RS | 45 | 26 | 0.109 (0.17) | 50.0 | -0.302 (-0.27) |
| SECTOR | 15 | 11 | -0.826 (-1.27) | 53.3 | -1.771 (-2.71) |
| TREND | 252 | 30 | -0.199 (-1.06) | 46.4 | 0.043 (0.16) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-09, 109 islem gunu; gunluk alarm medyani 12, GUNLUK_OZET medyani 23.
- Ham kayit 5517, eventId tekrari 256, tekil 5261.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 55, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-21 (0/0), 2026-10-20 (0/0), 2026-10-19 (0/0), 2026-10-16 (0/0), 2026-10-15 (0/0), 2026-10-14 (0/0), 2026-10-13 (0/0), 2026-10-12 (0/0), 2026-10-09 (0/0), 2026-10-08 (0/0), 2026-10-07 (0/0), 2026-10-06 (0/0), 2026-10-05 (0/1)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 5}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
