# Alarm Karnesi

Uretim: 2026-12-01T16:41 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SEKTOR_ROTASYONU | BILGI | YUKARI | 367 | 0.267 (1.36) | -0.146 | 0.017 (0.09 / 0.1) | -0.392 (-1.56) | 0.157 (0.43) | 0.922 | 46.4 | 0.004 | **ADAY** |
| IC_STOP | KRITIK | ASAGI | 119 | 0.083 (0.28) | -0.014 | 0.083 (0.28 / 0.31) | 0.372 (1.27) | 0.073 (0.27) | 0.603 | 53.8 | 0.328 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 430 | 0.046 (0.27) | -0.334 | -0.204 (-1.2 / -1.1) | -0.674 (-2.68) | -0.229 (-1.58) | -0.03 | 46.0 | -0.098 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 313 | -0.26 (-0.75) | -0.308 | -0.51 (-1.47 / -2.09) | -0.54 (-1.36) | -0.269 (-0.41) | 0.747 | 42.2 | -0.376 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 213 | -0.348 (-1.7) | -0.379 | -0.598 (-2.92 / -2.65) | -1.36 (-6.75) | -0.681 (-2.31) | -0.679 | 39.6 | -0.084 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 180 | -0.148 (-0.47) | -0.465 | -0.398 (-1.27 / -1.4) | -0.475 (-1.27) | 0.053 (0.19) | 0.233 | 51.9 | -0.208 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 97 | 0.111 (0.17) | -0.419 | -0.139 (-0.21 / -0.23) | -0.222 (-0.29) | 0.078 (0.11) | 0.219 | 50.7 | -1.158 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -0.957 | -1.931 (-1.95 / -2.65) | -1.792 (-1.69) | -1.962 (-1.12) | -1.458 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 36 | -1.975 (-1.38) | -0.456 | -1.975 (-1.38 / -1.32) | -1.309 (-0.89) | -2.745 (-1.16) | -0.168 | 53.3 | 1.661 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 28 | -0.113 (-0.15) | -1.094 | -0.363 (-0.47 / -0.48) | -0.648 (-1.0) | 0.096 (0.15) | 0.728 | 47.1 | 0.825 | **YETERSIZ_ORNEK** |
| P2_DIP_DONUS | BILGI | YUKARI | 23 | 2.084 (1.35) | -0.308 | 1.834 (1.19 / 1.09) | 1.448 (0.96) | 1.507 (1.06) | 2.44 | 47.8 | 1.779 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.657 | -2.307 (-0.95 / -0.95) | -2.405 (-0.94) | 0.303 (None) | -1.517 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.367 | 14 / -0.384 | 18 / -3.332 | 10 / -0.801 | 30.6 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 91 / 0.083 | 48 / -0.003 | 43 / 0.179 | 89.1 |
| P2_ADAY | 28 / -0.946 | 47 / 0.342 | 26 / -0.743 | 49 / 0.182 | 81.4 |
| P2_DIP_DONUS | 12 / 4.276 | 11 / -0.829 | 12 / 1.471 | 11 / 2.23 | 56.5 |
| P3_HACIM_BEKLE | 0 / None | 154 / -0.598 | 50 / -0.976 | 104 / -0.416 | 97.7 |
| P3_RADAR | 44 / -0.653 | 112 / -0.297 | 66 / 0.223 | 90 / -0.853 | 75.6 |
| P3_SKOR_AL | 222 / -0.862 | 67 / 0.656 | 75 / 0.097 | 81 / 0.314 | 38.7 |
| P4_HAZIRLIK | 0 / None | 363 / -0.204 | 186 / -0.103 | 177 / -0.309 | 75.1 |
| POZ_AZALT | 32 / -2.842 | 7 / 2.236 | 8 / -2.822 | 24 / -0.429 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 341 / 0.018 | 103 / -0.366 | 240 / 0.181 | 57.8 |
| STOP_KIRILDI | 3 / -2.307 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 17 / -0.363 | 13 / 0.061 | 4 / -1.742 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 33 | 8 | -0.638 | -2.02 | -0.398 | 0.489 | **DEVAM (8/10 gun)** |
| H14c_cikis_yonT3 | 101 | 14 | 0.221 | 0.59 | 0.469 | 0.828 | **DEVAM** |
| H14b_hacim_tetigi | 81 | 4 | -0.335 | 0.638 | - | - | **DEVAM (4/10 gun)** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 36 | 26 | -0.456 | -0.124 | -0.331 | 0.811 | OLCULEBILIR |
| ACIL_CIK | T3 | 30 | 24 | -1.975 | -0.319 | -1.656 | 0.986 | OLCULEBILIR |
| IC_STOP | T1 | 107 | 15 | -0.014 | 0.175 | -0.189 | 0.848 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 91 | 13 | 0.083 | 0.443 | -0.36 | 0.907 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 87 | 38 | -0.169 | 0.111 | -0.28 | 0.887 | OLCULEBILIR |
| P2_ADAY | T3 | 75 | 36 | 0.111 | 0.701 | -0.59 | 0.911 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 23 | 15 | -0.058 | 0.13 | -0.188 | 0.673 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 23 | 15 | 2.084 | 0.452 | 1.632 | 0.021 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 188 | 15 | -0.129 | -0.124 | -0.005 | 0.518 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 154 | 13 | -0.348 | -0.294 | -0.054 | 0.59 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 168 | 48 | -0.215 | 0.101 | -0.316 | 0.971 | OLCULEBILIR |
| P3_RADAR | T3 | 156 | 46 | -0.148 | 0.331 | -0.478 | 0.954 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 300 | 42 | -0.058 | 0.018 | -0.076 | 0.734 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 289 | 40 | -0.26 | 0.051 | -0.31 | 0.911 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 407 | 35 | -0.084 | 0.007 | -0.091 | 0.826 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 363 | 33 | 0.046 | 0.098 | -0.052 | 0.618 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.116 | -1.072 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.257 | -2.188 | 0.999 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 367 | 34 | 0.104 | 0.022 | 0.082 | 0.203 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 343 | 32 | 0.267 | 0.07 | 0.197 | 0.123 | OLCULEBILIR |
| TASIMA | T1 | 19 | 7 | -0.844 | -0.189 | -0.655 | 0.948 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 17 | 6 | -0.113 | -0.395 | 0.281 | 0.341 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 12 | 6 | -0.35 | 0.05 | -0.4 | 0.739 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 6 | 4 | 0.671 | 0.314 | 0.357 | 0.405 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 107 | 15 | -0.014 | 0.178 | -0.192 | 0.859 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 91 | 13 | 0.083 | 0.437 | -0.354 | 0.909 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 23 | 8 | -0.172 | -0.22 | 0.048 | 0.457 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 11 | 6 | -0.269 | -0.522 | 0.253 | 0.371 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 8 | 4 | -0.035 | -0.022 | -0.013 | 0.508 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 8 | 4 | -0.336 | -0.137 | -0.199 | 0.583 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 188 | 15 | -0.129 | -0.121 | -0.008 | 0.528 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 154 | 13 | -0.348 | -0.283 | -0.065 | 0.623 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 64 | 15 | 0.018 | -0.047 | 0.064 | 0.396 | HUKUM YOK (<20 gun) |
| P3_RADAR | T3 | 52 | 13 | -0.304 | -0.305 | 0.002 | 0.488 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T1 | 29 | 7 | 0.328 | -0.038 | 0.366 | 0.154 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 18 | 5 | -0.301 | -0.4 | 0.098 | 0.438 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 275 | 16 | -0.187 | -0.111 | -0.076 | 0.749 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T3 | 231 | 14 | -0.279 | -0.253 | -0.025 | 0.55 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.235 | 0.466 | 0.296 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.733 | 1.503 | 0.104 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 264 | 15 | 0.05 | -0.06 | 0.109 | 0.163 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T3 | 240 | 13 | 0.014 | -0.186 | 0.2 | 0.145 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 19 | 7 | -0.844 | -0.185 | -0.659 | 0.947 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 17 | 6 | -0.113 | -0.379 | 0.265 | 0.334 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 36 / 30 | -1.975 (-1.38) | -0.549 (-0.65) | -0.549 (-0.65) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 119 / 119 | 0.083 (0.28) | 0.083 (0.28) | 0.083 (0.28) | AYNI |
| P2_ADAY | 97 / 86 | -0.139 (-0.21) | -0.197 (-0.27) | 0.053 (0.07) | AYNI |
| P2_DIP_DONUS | 23 / 22 | 1.834 (1.19) | 2.227 (1.44) | 2.477 (1.6) | AYNI |
| P3_HACIM_BEKLE | 213 / 213 | -0.598 (-2.92) | -0.598 (-2.92) | -0.348 (-1.7) | AYNI |
| P3_RADAR | 180 / 170 | -0.398 (-1.27) | -0.387 (-1.18) | -0.137 (-0.42) | AYNI |
| P3_SKOR_AL | 313 / 303 | -0.51 (-1.47) | -0.505 (-1.41) | -0.255 (-0.71) | AYNI |
| P4_HAZIRLIK | 430 / 419 | -0.204 (-1.2) | -0.194 (-1.1) | 0.056 (0.32) | AYNI |
| POZ_AZALT | 39 / 17 | -1.931 (-1.95) | -0.767 (-0.54) | -0.767 (-0.54) | AYNI |
| SEKTOR_ROTASYONU | 367 / 356 | 0.017 (0.09) | 0.06 (0.3) | 0.31 (1.54) | AYNI |
| STOP_KIRILDI | 3 / 3 | -2.307 (-0.95) | -2.307 (-0.95) | -2.307 (-0.95) | AYNI |
| TASIMA | 28 / 28 | -0.363 (-0.47) | -0.363 (-0.47) | -0.113 (-0.15) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 82 | 25 | -0.74 (-1.59) | 40.8 | -0.052 (-0.07) |
| ANA (10:15-12:30) | 484 | 32 | -0.566 (-2.35) | 44.8 | -0.421 (-1.61) |
| KAPANIS (>=15:45) | 273 | 32 | -0.31 (-1.04) | 46.8 | -0.218 (-0.57) |
| OGLE (12:30-15:45) | 417 | 32 | 0.036 (0.11) | 45.6 | 0.057 (0.13) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 304 | 32 | -1.003 (-4.94) | 33.7 | -1.06 (-2.0) |
| OBV | 87 | 29 | -0.305 (-0.84) | 46.6 | -0.278 (-1.35) |
| RS | 31 | 21 | 0.449 (0.47) | 61.1 | 1.397 (0.47) |
| SECTOR | 14 | 10 | -0.58 (-0.76) | 55.6 | -1.447 (-1.16) |
| TREND | 211 | 29 | -0.224 (-0.96) | 45.3 | -0.104 (-0.56) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-01, 103 islem gunu; gunluk alarm medyani 11, GUNLUK_OZET medyani 15.
- Ham kayit 4732, eventId tekrari 256, tekil 4476.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 49, son 30 gunde 1. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-21 (0/0), 2026-10-20 (0/0), 2026-10-19 (0/0), 2026-10-16 (0/0), 2026-10-15 (0/0), 2026-10-14 (0/0), 2026-10-13 (0/0), 2026-10-12 (0/0), 2026-10-09 (0/0), 2026-10-08 (0/0), 2026-10-07 (0/0), 2026-10-06 (0/0), 2026-10-05 (0/1)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 5}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
