# Alarm Karnesi

Uretim: 2026-12-09T16:42 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P4_HAZIRLIK | BILGI | YUKARI | 530 | -0.069 (-0.49) | -0.335 | -0.319 (-2.28 / -2.12) | -0.666 (-3.29) | -0.426 (-2.46) | -0.116 | 43.3 | -0.039 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 474 | 0.071 (0.36) | -0.281 | -0.179 (-0.92 / -1.22) | -0.558 (-2.3) | -0.004 (-0.01) | 0.142 | 44.5 | 0.003 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 328 | -0.269 (-0.86) | -0.308 | -0.519 (-1.66 / -2.33) | -0.599 (-1.66) | -0.35 (-0.58) | 0.747 | 41.9 | -0.339 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 288 | -0.419 (-2.48) | -0.377 | -0.669 (-3.95 / -4.01) | -1.17 (-4.94) | -0.875 (-3.67) | -0.856 | 38.2 | -0.07 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 204 | -0.17 (-0.64) | -0.464 | -0.42 (-1.58 / -1.76) | -0.538 (-1.7) | -0.186 (-0.66) | 0.175 | 49.7 | -0.08 | **KENAR_YOK** |
| IC_STOP | KRITIK | ASAGI | 147 | 0.098 (0.39) | -0.061 | -0.027 (-0.11 / -0.12) | 0.443 (1.64) | -0.168 (-0.72) | 0.384 | 54.0 | 0.14 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 107 | 0.006 (0.01) | -0.427 | -0.244 (-0.5 / -0.54) | -0.23 (-0.4) | -0.335 (-0.5) | 0.112 | 47.5 | -0.876 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 38 | -1.589 (-1.32) | -0.518 | -1.714 (-1.42 / -1.39) | -1.435 (-1.2) | -2.077 (-1.02) | -0.293 | 51.4 | 1.497 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 37 | -0.196 (-0.39) | -0.881 | -0.446 (-0.9 / -0.87) | -0.793 (-1.87) | -0.113 (-0.28) | 0.976 | 51.5 | 0.079 | **KENAR_YOK** |
| P2_DIP_DONUS | BILGI | YUKARI | 24 | 1.739 (1.13) | -0.335 | 1.489 (0.97 / 0.9) | 1.109 (0.74) | 1.069 (0.74) | 2.531 | 45.8 | 1.633 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 147 | 1.613 (3.37) | 0.098 (0.39) | -0.14 (-0.63) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| ACIL_CIK | 38 | -1.945 (-1.62) | -1.589 (-1.32) | -1.497 (-1.29) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 21 / -0.358 | 25 / -2.504 | 10 / -0.926 | 31.6 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 137 / -0.027 | 78 / -0.111 | 59 / 0.084 | 89.1 |
| P2_ADAY | 28 / -0.946 | 73 / 0.025 | 46 / -0.722 | 55 / 0.155 | 83.2 |
| P2_DIP_DONUS | 12 / 4.276 | 12 / -1.297 | 13 / 0.862 | 11 / 2.23 | 58.3 |
| P3_HACIM_BEKLE | 0 / None | 259 / -0.669 | 97 / -0.852 | 162 / -0.559 | 97.9 |
| P3_RADAR | 44 / -0.653 | 153 / -0.353 | 95 / 0.127 | 102 / -0.93 | 78.4 |
| P3_SKOR_AL | 222 / -0.862 | 100 / 0.241 | 108 / -0.116 | 81 / 0.314 | 41.5 |
| P4_HAZIRLIK | 0 / None | 485 / -0.319 | 262 / -0.157 | 223 / -0.51 | 77.4 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 423 / -0.18 | 138 / -0.525 | 287 / -0.013 | 58.6 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 33 / -0.446 | 24 / -0.359 | 9 / -0.676 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 93 | 14 | -0.662 | -2.76 | -0.299 | 0.681 | **DEVAM** |
| H14c_cikis_yonT3 | 154 | 20 | 0.186 | 0.61 | 0.407 | 0.865 | **DEVAM** |
| H14b_hacim_tetigi | 219 | 10 | -0.01 | 0.604 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 37 | 27 | -0.393 | -0.105 | -0.288 | 0.799 | OLCULEBILIR |
| ACIL_CIK | T3 | 37 | 27 | -1.589 | -0.264 | -1.324 | 0.98 | OLCULEBILIR |
| IC_STOP | T1 | 141 | 21 | 0.064 | 0.167 | -0.103 | 0.761 | OLCULEBILIR |
| IC_STOP | T3 | 137 | 19 | 0.098 | 0.408 | -0.31 | 0.922 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 103 | 42 | -0.177 | 0.097 | -0.274 | 0.911 | OLCULEBILIR |
| P2_ADAY | T3 | 101 | 41 | 0.006 | 0.479 | -0.474 | 0.923 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 24 | 16 | -0.085 | 0.134 | -0.219 | 0.707 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 24 | 16 | 1.739 | 0.412 | 1.327 | 0.032 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 274 | 21 | -0.127 | -0.15 | 0.023 | 0.409 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 259 | 19 | -0.419 | -0.35 | -0.069 | 0.651 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 199 | 54 | -0.214 | 0.067 | -0.282 | 0.972 | OLCULEBILIR |
| P3_RADAR | T3 | 197 | 52 | -0.17 | 0.186 | -0.356 | 0.926 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 322 | 46 | -0.058 | 0.019 | -0.078 | 0.737 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 322 | 46 | -0.269 | 0.016 | -0.285 | 0.913 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 506 | 41 | -0.085 | -0.051 | -0.034 | 0.654 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 485 | 39 | -0.069 | -0.044 | -0.025 | 0.558 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.101 | -1.057 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.243 | -2.173 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 465 | 39 | -0.031 | -0.06 | 0.029 | 0.363 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 425 | 37 | 0.071 | -0.066 | 0.137 | 0.181 | OLCULEBILIR |
| TASIMA | T1 | 34 | 12 | -0.631 | -0.161 | -0.47 | 0.96 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 33 | 11 | -0.196 | -0.408 | 0.212 | 0.308 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 13 | 7 | -0.181 | 0.081 | -0.261 | 0.672 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 13 | 7 | 0.347 | 0.183 | 0.163 | 0.439 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 141 | 21 | 0.064 | 0.165 | -0.101 | 0.745 | OLCULEBILIR |
| IC_STOP | T3 | 137 | 19 | 0.098 | 0.403 | -0.305 | 0.918 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 39 | 12 | -0.191 | -0.153 | -0.038 | 0.557 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 37 | 11 | -0.291 | -0.278 | -0.013 | 0.518 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.012 | -0.122 | 0.585 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.154 | -0.833 | 0.838 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 274 | 21 | -0.127 | -0.145 | 0.018 | 0.44 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 259 | 19 | -0.419 | -0.348 | -0.072 | 0.658 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 95 | 21 | -0.056 | -0.063 | 0.006 | 0.483 | OLCULEBILIR |
| P3_RADAR | T3 | 93 | 19 | -0.282 | -0.35 | 0.068 | 0.407 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T1 | 51 | 11 | 0.16 | -0.04 | 0.2 | 0.218 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 51 | 11 | -0.333 | -0.303 | -0.031 | 0.537 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 374 | 22 | -0.161 | -0.158 | -0.003 | 0.506 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 353 | 20 | -0.325 | -0.328 | 0.002 | 0.49 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.253 | 0.448 | 0.3 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.76 | 1.475 | 0.11 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 362 | 20 | -0.109 | -0.146 | 0.037 | 0.339 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 322 | 18 | -0.181 | -0.305 | 0.124 | 0.21 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 34 | 12 | -0.631 | -0.16 | -0.471 | 0.96 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 33 | 11 | -0.196 | -0.426 | 0.23 | 0.307 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 38 / 31 | -1.714 (-1.42) | -0.758 (-1.06) | -0.633 (-0.88) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 147 / 147 | -0.027 (-0.11) | -0.027 (-0.11) | 0.098 (0.39) | AYNI |
| P2_ADAY | 107 / 96 | -0.244 (-0.5) | -0.299 (-0.56) | -0.049 (-0.09) | AYNI |
| P2_DIP_DONUS | 24 / 21 | 1.489 (0.97) | 2.03 (1.2) | 2.28 (1.35) | AYNI |
| P3_HACIM_BEKLE | 288 / 288 | -0.669 (-3.95) | -0.669 (-3.95) | -0.419 (-2.48) | AYNI |
| P3_RADAR | 204 / 194 | -0.42 (-1.58) | -0.413 (-1.5) | -0.163 (-0.59) | AYNI |
| P3_SKOR_AL | 328 / 275 | -0.519 (-1.66) | -0.376 (-1.06) | -0.126 (-0.35) | AYNI |
| P4_HAZIRLIK | 530 / 519 | -0.319 (-2.28) | -0.315 (-2.19) | -0.065 (-0.45) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 474 / 463 | -0.179 (-0.92) | -0.15 (-0.76) | 0.1 (0.5) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 37 / 37 | -0.446 (-0.9) | -0.446 (-0.9) | -0.196 (-0.39) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 94 | 26 | -0.66 (-1.68) | 42.7 | -0.159 (-0.26) |
| ANA (10:15-12:30) | 579 | 32 | -0.575 (-2.84) | 43.7 | -0.424 (-2.33) |
| KAPANIS (>=15:45) | 339 | 32 | -0.395 (-1.56) | 44.2 | -0.446 (-1.26) |
| OGLE (12:30-15:45) | 469 | 32 | -0.17 (-0.65) | 42.3 | -0.443 (-0.97) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 442 | 32 | -0.983 (-6.57) | 32.2 | -1.312 (-3.39) |
| OBV | 113 | 30 | -0.6 (-1.71) | 40.6 | -0.792 (-1.34) |
| RS | 47 | 26 | 0.382 (0.59) | 54.8 | -0.361 (-0.33) |
| SECTOR | 15 | 11 | -0.826 (-1.27) | 53.3 | -1.364 (-2.13) |
| TREND | 255 | 30 | -0.199 (-1.06) | 46.4 | -0.03 (-0.16) |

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
