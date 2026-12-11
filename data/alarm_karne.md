# Alarm Karnesi

Uretim: 2026-12-11T16:42 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P4_HAZIRLIK | BILGI | YUKARI | 577 | -0.03 (-0.22) | -0.316 | -0.28 (-2.02 / -1.88) | -0.622 (-3.14) | -0.429 (-2.64) | -0.299 | 43.7 | 0.026 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 513 | 0.035 (0.2) | -0.274 | -0.215 (-1.2 / -1.52) | -0.601 (-2.68) | -0.175 (-0.45) | 0.087 | 44.1 | 0.032 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 342 | -0.269 (-0.86) | -0.319 | -0.519 (-1.66 / -2.33) | -0.599 (-1.66) | -0.333 (-0.56) | 0.69 | 41.9 | -0.339 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 319 | -0.327 (-1.89) | -0.388 | -0.577 (-3.34 / -3.41) | -1.078 (-4.68) | -0.964 (-3.58) | -1.044 | 39.1 | 0.014 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 217 | -0.116 (-0.44) | -0.455 | -0.366 (-1.38 / -1.52) | -0.484 (-1.53) | -0.273 (-0.85) | 0.135 | 50.3 | 0.001 | **KENAR_YOK** |
| IC_STOP | KRITIK | ASAGI | 158 | 0.104 (0.43) | -0.092 | -0.021 (-0.09 / -0.1) | 0.465 (1.77) | -0.082 (-0.43) | 0.262 | 53.2 | 0.128 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 117 | 0.004 (0.01) | -0.364 | -0.246 (-0.52 / -0.55) | -0.263 (-0.46) | -0.35 (-0.52) | -0.279 | 47.6 | -0.867 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 40 | -0.087 (-0.18) | -0.902 | -0.337 (-0.68 / -0.66) | -0.693 (-1.65) | -0.254 (-0.6) | 1.155 | 52.9 | 0.206 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 38 | -1.589 (-1.32) | -0.595 | -1.714 (-1.42 / -1.39) | -1.435 (-1.2) | -1.939 (-0.98) | 0.365 | 51.4 | 1.497 | **KENAR_YOK** |
| P2_DIP_DONUS | BILGI | YUKARI | 24 | 1.739 (1.13) | -0.335 | 1.489 (0.97 / 0.9) | 1.109 (0.74) | 1.069 (0.74) | 2.531 | 45.8 | 1.633 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 158 | 1.539 (3.28) | 0.104 (0.43) | -0.128 (-0.59) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| ACIL_CIK | 38 | -1.945 (-1.62) | -1.589 (-1.32) | -1.497 (-1.29) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 21 / -0.358 | 25 / -2.504 | 10 / -0.926 | 31.6 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 141 / -0.021 | 80 / -0.16 | 61 / 0.161 | 88.6 |
| P2_ADAY | 28 / -0.946 | 75 / 0.016 | 47 / -0.743 | 56 / 0.172 | 84.6 |
| P2_DIP_DONUS | 12 / 4.276 | 12 / -1.297 | 13 / 0.862 | 11 / 2.23 | 58.3 |
| P3_HACIM_BEKLE | 0 / None | 274 / -0.577 | 102 / -0.801 | 172 / -0.444 | 98.1 |
| P3_RADAR | 44 / -0.653 | 155 / -0.284 | 96 / 0.16 | 103 / -0.855 | 79.7 |
| P3_SKOR_AL | 222 / -0.862 | 100 / 0.241 | 108 / -0.116 | 81 / 0.314 | 43.9 |
| P4_HAZIRLIK | 0 / None | 506 / -0.28 | 276 / -0.174 | 230 / -0.408 | 78.7 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 463 / -0.215 | 151 / -0.584 | 314 / -0.037 | 61.0 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 34 / -0.337 | 25 / -0.215 | 9 / -0.676 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir. Bu hafta (2026-W50) resmi bakis kaydedildi.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 95 | 15 | -0.655 | -2.8 | -0.299 | 0.666 | **DEVAM** |
| H14c_cikis_yonT3 | 158 | 22 | 0.189 | 0.64 | 0.413 | 0.862 | **DEVAM** |
| H14b_hacim_tetigi | 219 | 10 | -0.01 | 0.604 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 38 | 28 | -0.47 | -0.113 | -0.356 | 0.842 | OLCULEBILIR |
| ACIL_CIK | T3 | 37 | 27 | -1.589 | -0.23 | -1.359 | 0.985 | OLCULEBILIR |
| IC_STOP | T1 | 152 | 23 | 0.033 | 0.138 | -0.106 | 0.773 | OLCULEBILIR |
| IC_STOP | T3 | 141 | 21 | 0.104 | 0.41 | -0.307 | 0.917 | OLCULEBILIR |
| P2_ADAY | T1 | 114 | 44 | -0.114 | 0.084 | -0.198 | 0.842 | OLCULEBILIR |
| P2_ADAY | T3 | 103 | 42 | 0.004 | 0.464 | -0.46 | 0.922 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 24 | 16 | -0.085 | 0.135 | -0.22 | 0.702 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 24 | 16 | 1.739 | 0.424 | 1.315 | 0.041 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 310 | 23 | -0.138 | -0.112 | -0.027 | 0.599 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 274 | 21 | -0.327 | -0.353 | 0.026 | 0.444 | OLCULEBILIR |
| P3_RADAR | T1 | 212 | 56 | -0.205 | 0.064 | -0.269 | 0.978 | OLCULEBILIR |
| P3_RADAR | T3 | 199 | 54 | -0.116 | 0.17 | -0.286 | 0.885 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 341 | 48 | -0.069 | 0.02 | -0.089 | 0.786 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 322 | 46 | -0.269 | 0.017 | -0.286 | 0.913 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 556 | 43 | -0.066 | -0.028 | -0.038 | 0.667 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 506 | 41 | -0.03 | -0.062 | 0.032 | 0.401 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.097 | -1.054 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.271 | -2.202 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 490 | 41 | -0.024 | -0.049 | 0.026 | 0.378 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 465 | 39 | 0.035 | -0.095 | 0.13 | 0.181 | OLCULEBILIR |
| TASIMA | T1 | 38 | 14 | -0.652 | -0.084 | -0.568 | 0.984 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 34 | 12 | -0.087 | -0.425 | 0.338 | 0.21 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 14 | 8 | -0.403 | 0.049 | -0.452 | 0.78 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 13 | 7 | 0.347 | 0.195 | 0.152 | 0.436 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 152 | 23 | 0.033 | 0.136 | -0.103 | 0.755 | OLCULEBILIR |
| IC_STOP | T3 | 141 | 21 | 0.104 | 0.397 | -0.293 | 0.901 | OLCULEBILIR |
| P2_ADAY | T1 | 50 | 14 | -0.045 | -0.11 | 0.065 | 0.399 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 39 | 12 | -0.278 | -0.276 | -0.003 | 0.497 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.001 | -0.111 | 0.593 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.151 | -0.836 | 0.849 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 310 | 23 | -0.138 | -0.114 | -0.024 | 0.583 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 274 | 21 | -0.327 | -0.353 | 0.026 | 0.435 | OLCULEBILIR |
| P3_RADAR | T1 | 108 | 23 | -0.057 | -0.055 | -0.001 | 0.505 | OLCULEBILIR |
| P3_RADAR | T3 | 95 | 21 | -0.166 | -0.34 | 0.174 | 0.266 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 70 | 13 | 0.049 | -0.007 | 0.056 | 0.406 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 51 | 11 | -0.333 | -0.306 | -0.027 | 0.521 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 424 | 24 | -0.128 | -0.118 | -0.009 | 0.544 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 374 | 22 | -0.258 | -0.334 | 0.076 | 0.297 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.273 | 0.429 | 0.302 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.742 | 1.494 | 0.107 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 387 | 22 | -0.095 | -0.129 | 0.034 | 0.361 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 362 | 20 | -0.198 | -0.317 | 0.119 | 0.214 | OLCULEBILIR |
| TASIMA | T1 | 38 | 14 | -0.652 | -0.097 | -0.555 | 0.983 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 34 | 12 | -0.087 | -0.417 | 0.33 | 0.21 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 38 / 31 | -1.714 (-1.42) | -0.758 (-1.06) | -0.633 (-0.88) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 158 / 158 | -0.021 (-0.09) | -0.021 (-0.09) | 0.104 (0.43) | AYNI |
| P2_ADAY | 117 / 106 | -0.246 (-0.52) | -0.299 (-0.57) | -0.049 (-0.09) | AYNI |
| P2_DIP_DONUS | 24 / 21 | 1.489 (0.97) | 2.03 (1.2) | 2.28 (1.35) | AYNI |
| P3_HACIM_BEKLE | 319 / 319 | -0.577 (-3.34) | -0.577 (-3.34) | -0.327 (-1.89) | AYNI |
| P3_RADAR | 217 / 207 | -0.366 (-1.38) | -0.356 (-1.3) | -0.106 (-0.39) | AYNI |
| P3_SKOR_AL | 342 / 289 | -0.519 (-1.66) | -0.376 (-1.06) | -0.126 (-0.35) | AYNI |
| P4_HAZIRLIK | 577 / 566 | -0.28 (-2.02) | -0.275 (-1.94) | -0.025 (-0.18) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 513 / 502 | -0.215 (-1.2) | -0.189 (-1.03) | 0.061 (0.33) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 40 / 40 | -0.337 (-0.68) | -0.337 (-0.68) | -0.087 (-0.18) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 96 | 26 | -0.512 (-1.28) | 42.6 | -0.149 (-0.25) |
| ANA (10:15-12:30) | 605 | 32 | -0.548 (-2.76) | 44.1 | -0.489 (-2.54) |
| KAPANIS (>=15:45) | 387 | 32 | -0.362 (-1.45) | 44.0 | -0.448 (-1.36) |
| OGLE (12:30-15:45) | 508 | 32 | -0.14 (-0.55) | 43.0 | -0.473 (-1.03) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 526 | 32 | -0.895 (-5.8) | 32.9 | -1.299 (-3.9) |
| OBV | 119 | 31 | -0.384 (-1.02) | 43.1 | -0.949 (-1.4) |
| RS | 48 | 27 | 0.251 (0.42) | 53.3 | -0.294 (-0.36) |
| SECTOR | 15 | 11 | -0.826 (-1.27) | 53.3 | -1.364 (-2.13) |
| TREND | 279 | 30 | -0.143 (-0.74) | 47.2 | -0.052 (-0.32) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-11, 111 islem gunu; gunluk alarm medyani 13, GUNLUK_OZET medyani 24.
- Ham kayit 5864, eventId tekrari 256, tekil 5608.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 55, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-21 (0/0), 2026-10-20 (0/0), 2026-10-19 (0/0), 2026-10-16 (0/0), 2026-10-15 (0/0), 2026-10-14 (0/0), 2026-10-13 (0/0), 2026-10-12 (0/0), 2026-10-09 (0/0), 2026-10-08 (0/0), 2026-10-07 (0/0), 2026-10-06 (0/0), 2026-10-05 (0/1)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 5}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
