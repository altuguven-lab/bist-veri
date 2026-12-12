# Alarm Karnesi

Uretim: 2026-12-12T07:42 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P4_HAZIRLIK | BILGI | YUKARI | 556 | -0.045 (-0.32) | -0.324 | -0.295 (-2.08 / -1.96) | -0.645 (-3.19) | -0.421 (-2.56) | -0.178 | 43.7 | -0.006 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 490 | 0.046 (0.24) | -0.289 | -0.204 (-1.08 / -1.42) | -0.605 (-2.55) | -0.106 (-0.29) | 0.106 | 44.2 | 0.016 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 341 | -0.269 (-0.86) | -0.327 | -0.519 (-1.66 / -2.33) | -0.599 (-1.66) | -0.354 (-0.59) | 0.747 | 41.9 | -0.339 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 310 | -0.379 (-2.24) | -0.39 | -0.629 (-3.71 / -3.71) | -1.132 (-4.87) | -0.941 (-3.52) | -0.968 | 38.7 | -0.025 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 212 | -0.152 (-0.57) | -0.49 | -0.402 (-1.52 / -1.69) | -0.52 (-1.65) | -0.257 (-0.81) | 0.16 | 50.0 | -0.057 | **KENAR_YOK** |
| IC_STOP | KRITIK | ASAGI | 152 | 0.107 (0.44) | -0.103 | -0.018 (-0.07 / -0.08) | 0.466 (1.75) | -0.033 (-0.17) | 0.284 | 53.6 | 0.114 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 114 | 0.004 (0.01) | -0.424 | -0.246 (-0.52 / -0.55) | -0.263 (-0.46) | -0.35 (-0.52) | 0.112 | 47.6 | -0.867 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 38 | -1.589 (-1.32) | -0.595 | -1.714 (-1.42 / -1.39) | -1.435 (-1.2) | -1.939 (-0.98) | -0.09 | 51.4 | 1.497 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 38 | -0.087 (-0.18) | -0.899 | -0.337 (-0.68 / -0.66) | -0.693 (-1.65) | -0.016 (-0.05) | 0.976 | 52.9 | 0.206 | **KENAR_YOK** |
| P2_DIP_DONUS | BILGI | YUKARI | 24 | 1.739 (1.13) | -0.335 | 1.489 (0.97 / 0.9) | 1.109 (0.74) | 1.069 (0.74) | 2.531 | 45.8 | 1.633 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 152 | 1.56 (3.31) | 0.107 (0.44) | -0.114 (-0.52) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| ACIL_CIK | 38 | -1.945 (-1.62) | -1.589 (-1.32) | -1.497 (-1.29) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 21 / -0.358 | 25 / -2.504 | 10 / -0.926 | 31.6 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 140 / -0.018 | 79 / -0.155 | 61 / 0.161 | 88.8 |
| P2_ADAY | 28 / -0.946 | 75 / 0.016 | 47 / -0.743 | 56 / 0.172 | 84.2 |
| P2_DIP_DONUS | 12 / 4.276 | 12 / -1.297 | 13 / 0.862 | 11 / 2.23 | 58.3 |
| P3_HACIM_BEKLE | 0 / None | 266 / -0.629 | 98 / -0.861 | 168 / -0.494 | 98.1 |
| P3_RADAR | 44 / -0.653 | 154 / -0.33 | 96 / 0.16 | 102 / -0.93 | 79.2 |
| P3_SKOR_AL | 222 / -0.862 | 100 / 0.241 | 108 / -0.116 | 81 / 0.314 | 43.7 |
| P4_HAZIRLIK | 0 / None | 490 / -0.295 | 264 / -0.165 | 226 / -0.447 | 78.1 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 437 / -0.205 | 142 / -0.497 | 297 / -0.064 | 60.0 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 34 / -0.337 | 25 / -0.215 | 9 / -0.676 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir. Bu hafta (2026-W50) resmi bakis kaydedildi.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 95 | 15 | -0.655 | -2.8 | -0.299 | 0.666 | **DEVAM** |
| H14c_cikis_yonT3 | 157 | 21 | 0.193 | 0.65 | 0.406 | 0.846 | **DEVAM** |
| H14b_hacim_tetigi | 219 | 10 | -0.01 | 0.604 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 38 | 28 | -0.47 | -0.113 | -0.356 | 0.842 | OLCULEBILIR |
| ACIL_CIK | T3 | 37 | 27 | -1.589 | -0.23 | -1.359 | 0.985 | OLCULEBILIR |
| IC_STOP | T1 | 147 | 22 | 0.022 | 0.133 | -0.111 | 0.771 | OLCULEBILIR |
| IC_STOP | T3 | 140 | 20 | 0.107 | 0.41 | -0.303 | 0.916 | OLCULEBILIR |
| P2_ADAY | T1 | 107 | 43 | -0.174 | 0.118 | -0.292 | 0.939 | OLCULEBILIR |
| P2_ADAY | T3 | 103 | 42 | 0.004 | 0.454 | -0.45 | 0.919 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 24 | 16 | -0.085 | 0.163 | -0.248 | 0.722 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 24 | 16 | 1.739 | 0.397 | 1.342 | 0.027 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 288 | 22 | -0.14 | -0.105 | -0.035 | 0.625 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 266 | 20 | -0.379 | -0.351 | -0.028 | 0.567 | OLCULEBILIR |
| P3_RADAR | T1 | 204 | 55 | -0.24 | 0.079 | -0.32 | 0.988 | OLCULEBILIR |
| P3_RADAR | T3 | 198 | 53 | -0.152 | 0.17 | -0.322 | 0.911 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 328 | 47 | -0.077 | 0.03 | -0.107 | 0.831 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 322 | 46 | -0.269 | 0.015 | -0.284 | 0.911 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 530 | 42 | -0.074 | -0.024 | -0.051 | 0.734 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 490 | 40 | -0.045 | -0.045 | -0.0 | 0.498 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.111 | -1.067 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.242 | -2.173 | 0.999 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 474 | 40 | -0.039 | -0.044 | 0.005 | 0.474 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 439 | 38 | 0.046 | -0.078 | 0.124 | 0.195 | OLCULEBILIR |
| TASIMA | T1 | 37 | 13 | -0.649 | -0.094 | -0.555 | 0.977 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 34 | 12 | -0.087 | -0.426 | 0.339 | 0.21 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 14 | 8 | -0.403 | 0.049 | -0.452 | 0.78 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 13 | 7 | 0.347 | 0.195 | 0.152 | 0.436 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 147 | 22 | 0.022 | 0.131 | -0.109 | 0.766 | OLCULEBILIR |
| IC_STOP | T3 | 140 | 20 | 0.107 | 0.404 | -0.296 | 0.91 | OLCULEBILIR |
| P2_ADAY | T1 | 43 | 13 | -0.183 | -0.076 | -0.106 | 0.639 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 39 | 12 | -0.278 | -0.287 | 0.008 | 0.496 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.002 | -0.113 | 0.583 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.189 | -0.798 | 0.831 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 288 | 22 | -0.14 | -0.11 | -0.03 | 0.605 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 266 | 20 | -0.379 | -0.356 | -0.023 | 0.558 | OLCULEBILIR |
| P3_RADAR | T1 | 100 | 22 | -0.117 | -0.03 | -0.086 | 0.677 | OLCULEBILIR |
| P3_RADAR | T3 | 94 | 20 | -0.242 | -0.34 | 0.098 | 0.361 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 57 | 12 | 0.028 | 0.03 | -0.002 | 0.497 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 51 | 11 | -0.333 | -0.297 | -0.037 | 0.542 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 398 | 23 | -0.142 | -0.111 | -0.032 | 0.646 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 358 | 21 | -0.289 | -0.327 | 0.038 | 0.391 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.241 | 0.46 | 0.284 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.756 | 1.479 | 0.117 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 371 | 21 | -0.118 | -0.125 | 0.006 | 0.478 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 336 | 19 | -0.203 | -0.31 | 0.108 | 0.249 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 37 | 13 | -0.649 | -0.091 | -0.558 | 0.984 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 34 | 12 | -0.087 | -0.448 | 0.361 | 0.2 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 38 / 31 | -1.714 (-1.42) | -0.758 (-1.06) | -0.633 (-0.88) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 152 / 152 | -0.018 (-0.07) | -0.018 (-0.07) | 0.107 (0.44) | AYNI |
| P2_ADAY | 114 / 103 | -0.246 (-0.52) | -0.299 (-0.57) | -0.049 (-0.09) | AYNI |
| P2_DIP_DONUS | 24 / 21 | 1.489 (0.97) | 2.03 (1.2) | 2.28 (1.35) | AYNI |
| P3_HACIM_BEKLE | 310 / 310 | -0.629 (-3.71) | -0.629 (-3.71) | -0.379 (-2.24) | AYNI |
| P3_RADAR | 212 / 202 | -0.402 (-1.52) | -0.394 (-1.44) | -0.144 (-0.52) | AYNI |
| P3_SKOR_AL | 341 / 288 | -0.519 (-1.66) | -0.376 (-1.06) | -0.126 (-0.35) | AYNI |
| P4_HAZIRLIK | 556 / 545 | -0.295 (-2.08) | -0.29 (-2.0) | -0.04 (-0.28) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 490 / 479 | -0.204 (-1.08) | -0.177 (-0.91) | 0.073 (0.38) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 38 / 38 | -0.337 (-0.68) | -0.337 (-0.68) | -0.087 (-0.18) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 96 | 26 | -0.672 (-1.73) | 42.2 | -0.149 (-0.25) |
| ANA (10:15-12:30) | 593 | 32 | -0.571 (-2.84) | 43.8 | -0.486 (-2.5) |
| KAPANIS (>=15:45) | 376 | 32 | -0.354 (-1.4) | 44.3 | -0.421 (-1.25) |
| OGLE (12:30-15:45) | 492 | 32 | -0.148 (-0.57) | 43.0 | -0.471 (-1.0) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 496 | 32 | -0.926 (-5.9) | 32.9 | -1.302 (-3.55) |
| OBV | 118 | 31 | -0.567 (-1.64) | 41.7 | -0.899 (-1.4) |
| RS | 48 | 27 | 0.333 (0.53) | 53.5 | -0.811 (-0.6) |
| SECTOR | 15 | 11 | -0.826 (-1.27) | 53.3 | -1.364 (-2.13) |
| TREND | 271 | 30 | -0.172 (-0.9) | 46.8 | -0.052 (-0.32) |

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
