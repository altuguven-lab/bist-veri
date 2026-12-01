# Alarm Karnesi

Uretim: 2026-12-01T07:17 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 98 | 0.069 (0.23) | 0.085 | 0.069 (0.23 / 0.25) | 0.351 (1.18) | 0.053 (0.18) | 0.915 | 53.3 | 0.391 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 393 | 0.029 (0.17) | -0.342 | -0.221 (-1.24 / -1.17) | -0.662 (-2.54) | -0.168 (-1.21) | -0.024 | 46.0 | -0.065 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 347 | 0.233 (1.13) | -0.158 | -0.017 (-0.08 / -0.1) | -0.379 (-1.43) | 0.203 (0.53) | 1.192 | 46.1 | 0.013 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 299 | -0.26 (-0.75) | -0.34 | -0.51 (-1.47 / -2.09) | -0.54 (-1.36) | -0.269 (-0.41) | 0.788 | 42.2 | -0.376 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 175 | -0.391 (-1.76) | -0.42 | -0.641 (-2.88 / -2.84) | -1.396 (-6.56) | -0.539 (-4.16) | -0.673 | 39.7 | -0.02 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 162 | -0.119 (-0.38) | -0.492 | -0.369 (-1.18 / -1.3) | -0.424 (-1.14) | 0.044 (0.15) | 0.254 | 52.9 | -0.192 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 83 | 0.111 (0.17) | -0.419 | -0.139 (-0.21 / -0.23) | -0.222 (-0.29) | 0.078 (0.11) | 0.205 | 50.7 | -1.158 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -0.957 | -1.931 (-1.95 / -2.65) | -1.792 (-1.69) | -1.962 (-1.12) | -1.458 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 34 | -1.963 (-1.37) | -0.431 | -1.963 (-1.37 / -1.31) | -1.296 (-0.88) | -2.745 (-1.16) | -0.168 | 53.3 | 1.626 | **KENAR_YOK** |
| P2_DIP_DONUS | BILGI | YUKARI | 23 | 2.084 (1.35) | -0.308 | 1.834 (1.19 / 1.09) | 1.448 (0.96) | 1.507 (1.06) | 2.44 | 47.8 | 1.779 | **YETERSIZ_ORNEK** |
| TASIMA | BILGI | YUKARI | 20 | -0.113 (-0.15) | -1.036 | -0.363 (-0.47 / -0.48) | -0.648 (-1.0) | 0.045 (0.07) | 0.388 | 47.1 | 0.825 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.657 | -2.307 (-0.95 / -0.95) | -2.405 (-0.94) | 0.303 (None) | -1.517 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.367 | 14 / -0.358 | 18 / -3.311 | 10 / -0.801 | 29.4 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 90 / 0.069 | 48 / 0.004 | 42 / 0.143 | 88.8 |
| P2_ADAY | 28 / -0.946 | 47 / 0.342 | 26 / -0.743 | 49 / 0.182 | 78.3 |
| P2_DIP_DONUS | 12 / 4.276 | 11 / -0.829 | 12 / 1.471 | 11 / 2.23 | 56.5 |
| P3_HACIM_BEKLE | 0 / None | 151 / -0.641 | 49 / -0.992 | 102 / -0.471 | 97.1 |
| P3_RADAR | 44 / -0.653 | 111 / -0.256 | 65 / 0.301 | 90 / -0.853 | 72.8 |
| P3_SKOR_AL | 222 / -0.862 | 67 / 0.656 | 75 / 0.097 | 81 / 0.314 | 35.5 |
| P4_HAZIRLIK | 0 / None | 354 / -0.221 | 178 / -0.143 | 176 / -0.3 | 72.8 |
| POZ_AZALT | 32 / -2.842 | 7 / 2.236 | 8 / -2.822 | 24 / -0.429 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 321 / -0.017 | 99 / -0.432 | 224 / 0.166 | 56.5 |
| STOP_KIRILDI | 3 / -2.307 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 17 / -0.363 | 13 / 0.061 | 4 / -1.742 | 95.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 33 | 8 | -0.638 | -2.02 | -0.398 | 0.489 | **DEVAM (8/10 gun)** |
| H14c_cikis_yonT3 | 100 | 13 | 0.213 | 0.56 | 0.472 | 0.842 | **DEVAM** |
| H14b_hacim_tetigi | 81 | 4 | -0.335 | 0.638 | - | - | **DEVAM (4/10 gun)** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 30 | 24 | -0.431 | -0.172 | -0.259 | 0.743 | OLCULEBILIR |
| ACIL_CIK | T3 | 30 | 24 | -1.963 | -0.307 | -1.656 | 0.987 | OLCULEBILIR |
| IC_STOP | T1 | 91 | 13 | 0.085 | 0.209 | -0.123 | 0.742 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 90 | 12 | 0.069 | 0.443 | -0.375 | 0.919 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 75 | 36 | -0.169 | 0.168 | -0.337 | 0.914 | OLCULEBILIR |
| P2_ADAY | T3 | 75 | 36 | 0.111 | 0.678 | -0.567 | 0.905 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 23 | 15 | -0.058 | 0.129 | -0.186 | 0.674 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 23 | 15 | 2.084 | 0.454 | 1.63 | 0.019 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 154 | 13 | -0.17 | -0.138 | -0.031 | 0.588 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 151 | 12 | -0.391 | -0.31 | -0.08 | 0.652 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 156 | 46 | -0.242 | 0.103 | -0.346 | 0.972 | OLCULEBILIR |
| P3_RADAR | T3 | 155 | 45 | -0.119 | 0.323 | -0.442 | 0.936 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 289 | 40 | -0.09 | 0.032 | -0.122 | 0.841 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 289 | 40 | -0.26 | 0.047 | -0.307 | 0.913 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 363 | 33 | -0.092 | 0.013 | -0.105 | 0.855 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 354 | 32 | 0.029 | 0.095 | -0.065 | 0.645 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.106 | -1.062 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.238 | -2.169 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 343 | 32 | 0.092 | 0.011 | 0.081 | 0.214 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 323 | 31 | 0.233 | 0.074 | 0.159 | 0.18 | OLCULEBILIR |
| TASIMA | T1 | 17 | 6 | -0.786 | -0.165 | -0.621 | 0.928 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 17 | 6 | -0.113 | -0.387 | 0.273 | 0.34 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 6 | 4 | -0.122 | -0.071 | -0.051 | 0.54 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 6 | 4 | 0.733 | 0.364 | 0.368 | 0.413 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 91 | 13 | 0.085 | 0.206 | -0.121 | 0.756 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 90 | 12 | 0.069 | 0.45 | -0.381 | 0.922 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 11 | 6 | -0.178 | -0.294 | 0.116 | 0.406 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 11 | 6 | -0.269 | -0.487 | 0.217 | 0.393 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 8 | 4 | -0.035 | -0.014 | -0.021 | 0.526 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 8 | 4 | -0.336 | -0.138 | -0.198 | 0.589 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 154 | 13 | -0.17 | -0.138 | -0.032 | 0.582 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 151 | 12 | -0.391 | -0.304 | -0.087 | 0.649 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 52 | 13 | -0.01 | -0.068 | 0.058 | 0.424 | HUKUM YOK (<20 gun) |
| P3_RADAR | T3 | 51 | 12 | -0.22 | -0.333 | 0.113 | 0.385 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T1 | 18 | 5 | 0.047 | 0.027 | 0.02 | 0.479 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 18 | 5 | -0.301 | -0.368 | 0.067 | 0.46 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 231 | 14 | -0.22 | -0.123 | -0.098 | 0.798 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T3 | 222 | 13 | -0.319 | -0.273 | -0.046 | 0.599 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.277 | 0.424 | 0.304 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.759 | 1.477 | 0.111 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 240 | 13 | 0.026 | -0.086 | 0.112 | 0.171 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T3 | 220 | 12 | -0.059 | -0.202 | 0.143 | 0.224 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 17 | 6 | -0.786 | -0.183 | -0.603 | 0.921 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 17 | 6 | -0.113 | -0.403 | 0.29 | 0.329 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 34 / 28 | -1.963 (-1.37) | -0.534 (-0.63) | -0.534 (-0.63) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 98 / 98 | 0.069 (0.23) | 0.069 (0.23) | 0.069 (0.23) | AYNI |
| P2_ADAY | 83 / 72 | -0.139 (-0.21) | -0.197 (-0.27) | 0.053 (0.07) | AYNI |
| P2_DIP_DONUS | 23 / 22 | 1.834 (1.19) | 2.227 (1.44) | 2.477 (1.6) | AYNI |
| P3_HACIM_BEKLE | 175 / 175 | -0.641 (-2.88) | -0.641 (-2.88) | -0.391 (-1.76) | AYNI |
| P3_RADAR | 162 / 152 | -0.369 (-1.18) | -0.357 (-1.08) | -0.107 (-0.32) | AYNI |
| P3_SKOR_AL | 299 / 289 | -0.51 (-1.47) | -0.505 (-1.41) | -0.255 (-0.71) | AYNI |
| P4_HAZIRLIK | 393 / 382 | -0.221 (-1.24) | -0.211 (-1.15) | 0.039 (0.21) | AYNI |
| POZ_AZALT | 39 / 17 | -1.931 (-1.95) | -0.767 (-0.54) | -0.767 (-0.54) | AYNI |
| SEKTOR_ROTASYONU | 347 / 336 | -0.017 (-0.08) | 0.027 (0.13) | 0.277 (1.31) | **DEGISTI** |
| STOP_KIRILDI | 3 / 3 | -2.307 (-0.95) | -2.307 (-0.95) | -2.307 (-0.95) | AYNI |
| TASIMA | 20 / 20 | -0.363 (-0.47) | -0.363 (-0.47) | -0.113 (-0.15) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 76 | 24 | -0.74 (-1.59) | 40.8 | 0.055 (0.07) |
| ANA (10:15-12:30) | 424 | 32 | -0.592 (-2.4) | 44.1 | -0.358 (-1.51) |
| KAPANIS (>=15:45) | 260 | 32 | -0.309 (-1.02) | 47.0 | -0.234 (-0.58) |
| OGLE (12:30-15:45) | 375 | 32 | 0.034 (0.1) | 46.9 | 0.092 (0.21) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 243 | 32 | -1.032 (-5.0) | 34.6 | -0.815 (-2.38) |
| OBV | 68 | 28 | -0.421 (-1.18) | 44.6 | -0.472 (-3.29) |
| RS | 24 | 17 | 0.602 (0.52) | 66.7 | 0.159 (0.04) |
| SECTOR | 11 | 9 | -0.58 (-0.76) | 55.6 | -1.447 (-1.16) |
| TREND | 180 | 27 | -0.233 (-1.0) | 45.3 | -0.02 (-0.11) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-01, 103 islem gunu; gunluk alarm medyani 11, GUNLUK_OZET medyani 15.
- Ham kayit 4558, eventId tekrari 256, tekil 4302.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 49, son 30 gunde 1. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-21 (0/0), 2026-10-20 (0/0), 2026-10-19 (0/0), 2026-10-16 (0/0), 2026-10-15 (0/0), 2026-10-14 (0/0), 2026-10-13 (0/0), 2026-10-12 (0/0), 2026-10-09 (0/0), 2026-10-08 (0/0), 2026-10-07 (0/0), 2026-10-06 (0/0), 2026-10-05 (0/1)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 5}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 3
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
