# Alarm Karnesi

Uretim: 2026-12-11T08:14 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P4_HAZIRLIK | BILGI | YUKARI | 535 | -0.062 (-0.46) | -0.335 | -0.312 (-2.29 / -2.11) | -0.651 (-3.3) | -0.426 (-2.57) | -0.244 | 42.9 | -0.015 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 484 | 0.043 (0.23) | -0.281 | -0.207 (-1.12 / -1.45) | -0.571 (-2.51) | -0.072 (-0.21) | 0.142 | 43.5 | 0.007 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 328 | -0.269 (-0.86) | -0.308 | -0.519 (-1.66 / -2.33) | -0.599 (-1.66) | -0.34 (-0.57) | 0.721 | 41.9 | -0.339 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 289 | -0.373 (-2.19) | -0.377 | -0.623 (-3.66 / -3.75) | -1.122 (-4.82) | -0.862 (-3.95) | -0.901 | 38.2 | -0.018 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 204 | -0.125 (-0.47) | -0.464 | -0.375 (-1.4 / -1.55) | -0.493 (-1.55) | -0.179 (-0.65) | 0.145 | 50.0 | -0.015 | **KENAR_YOK** |
| IC_STOP | KRITIK | ASAGI | 148 | 0.096 (0.39) | -0.061 | -0.029 (-0.12 / -0.13) | 0.445 (1.66) | -0.192 (-0.79) | 0.249 | 53.6 | 0.153 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 108 | 0.006 (0.01) | -0.427 | -0.244 (-0.5 / -0.54) | -0.23 (-0.4) | -0.335 (-0.5) | -0.194 | 47.5 | -0.876 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -1.082 | -2.056 (-2.08 / -2.82) | -1.917 (-1.81) | -2.087 (-1.19) | -1.583 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 38 | -1.589 (-1.32) | -0.518 | -1.714 (-1.42 / -1.39) | -1.435 (-1.2) | -2.077 (-1.02) | 0.342 | 51.4 | 1.497 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 38 | -0.196 (-0.39) | -0.881 | -0.446 (-0.9 / -0.87) | -0.793 (-1.87) | -0.342 (-0.69) | 1.317 | 51.5 | 0.079 | **KENAR_YOK** |
| P2_DIP_DONUS | BILGI | YUKARI | 24 | 1.739 (1.13) | -0.335 | 1.489 (0.97 / 0.9) | 1.109 (0.74) | 1.069 (0.74) | 2.531 | 45.8 | 1.633 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.782 | -2.432 (-1.0 / -1.0) | -2.53 (-0.98) | 0.178 (None) | -1.642 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 148 | 1.595 (3.36) | 0.096 (0.39) | -0.153 (-0.7) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| ACIL_CIK | 38 | -1.945 (-1.62) | -1.589 (-1.32) | -1.497 (-1.29) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.492 | 21 / -0.358 | 25 / -2.504 | 10 / -0.926 | 31.6 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 138 / -0.029 | 79 / -0.112 | 59 / 0.084 | 88.5 |
| P2_ADAY | 28 / -0.946 | 73 / 0.025 | 46 / -0.722 | 55 / 0.155 | 82.4 |
| P2_DIP_DONUS | 12 / 4.276 | 12 / -1.297 | 13 / 0.862 | 11 / 2.23 | 58.3 |
| P3_HACIM_BEKLE | 0 / None | 267 / -0.623 | 101 / -0.825 | 166 / -0.5 | 97.9 |
| P3_RADAR | 44 / -0.653 | 154 / -0.295 | 95 / 0.127 | 103 / -0.838 | 78.4 |
| P3_SKOR_AL | 222 / -0.862 | 100 / 0.241 | 108 / -0.116 | 81 / 0.314 | 41.5 |
| P4_HAZIRLIK | 0 / None | 501 / -0.312 | 274 / -0.161 | 227 / -0.494 | 77.2 |
| POZ_AZALT | 32 / -2.967 | 7 / 2.111 | 8 / -2.947 | 24 / -0.554 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 449 / -0.207 | 147 / -0.573 | 304 / -0.03 | 57.9 |
| STOP_KIRILDI | 3 / -2.432 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 33 / -0.446 | 24 / -0.359 | 9 / -0.676 | 97.4 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir. Bu hafta (2026-W50) resmi bakis kaydedildi.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 93 | 14 | -0.662 | -2.76 | -0.299 | 0.681 | **DEVAM** |
| H14c_cikis_yonT3 | 155 | 21 | 0.184 | 0.61 | 0.416 | 0.871 | **DEVAM** |
| H14b_hacim_tetigi | 219 | 10 | -0.01 | 0.604 | - | - | **DEVAM** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 37 | 27 | -0.393 | -0.105 | -0.288 | 0.799 | OLCULEBILIR |
| ACIL_CIK | T3 | 37 | 27 | -1.589 | -0.264 | -1.324 | 0.98 | OLCULEBILIR |
| IC_STOP | T1 | 141 | 21 | 0.064 | 0.167 | -0.103 | 0.761 | OLCULEBILIR |
| IC_STOP | T3 | 138 | 20 | 0.096 | 0.399 | -0.303 | 0.921 | OLCULEBILIR |
| P2_ADAY | T1 | 103 | 42 | -0.177 | 0.089 | -0.266 | 0.912 | OLCULEBILIR |
| P2_ADAY | T3 | 101 | 41 | 0.006 | 0.477 | -0.472 | 0.918 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 24 | 16 | -0.085 | 0.15 | -0.235 | 0.714 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 24 | 16 | 1.739 | 0.433 | 1.306 | 0.04 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 274 | 21 | -0.127 | -0.146 | 0.019 | 0.427 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 267 | 20 | -0.373 | -0.348 | -0.026 | 0.569 | OLCULEBILIR |
| P3_RADAR | T1 | 199 | 54 | -0.214 | 0.067 | -0.281 | 0.975 | OLCULEBILIR |
| P3_RADAR | T3 | 198 | 53 | -0.125 | 0.176 | -0.301 | 0.897 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 322 | 46 | -0.058 | 0.016 | -0.074 | 0.751 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 322 | 46 | -0.269 | 0.019 | -0.288 | 0.921 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 506 | 41 | -0.085 | -0.046 | -0.039 | 0.664 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 501 | 40 | -0.062 | -0.055 | -0.007 | 0.523 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.089 | -1.046 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.257 | -2.188 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 465 | 39 | -0.031 | -0.06 | 0.03 | 0.356 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 451 | 38 | 0.043 | -0.083 | 0.126 | 0.194 | OLCULEBILIR |
| TASIMA | T1 | 34 | 12 | -0.631 | -0.151 | -0.48 | 0.958 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 33 | 11 | -0.196 | -0.413 | 0.217 | 0.322 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 13 | 7 | -0.181 | 0.081 | -0.261 | 0.672 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 13 | 7 | 0.347 | 0.183 | 0.163 | 0.439 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 141 | 21 | 0.064 | 0.165 | -0.101 | 0.745 | OLCULEBILIR |
| IC_STOP | T3 | 138 | 20 | 0.096 | 0.405 | -0.309 | 0.916 | OLCULEBILIR |
| P2_ADAY | T1 | 39 | 12 | -0.191 | -0.153 | -0.037 | 0.545 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 37 | 11 | -0.291 | -0.288 | -0.003 | 0.492 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.003 | -0.113 | 0.594 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 9 | 5 | -0.987 | -0.192 | -0.795 | 0.825 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 274 | 21 | -0.127 | -0.145 | 0.018 | 0.44 | OLCULEBILIR |
| P3_HACIM_BEKLE | T3 | 267 | 20 | -0.373 | -0.351 | -0.022 | 0.541 | OLCULEBILIR |
| P3_RADAR | T1 | 95 | 21 | -0.056 | -0.061 | 0.005 | 0.486 | OLCULEBILIR |
| P3_RADAR | T3 | 94 | 20 | -0.185 | -0.356 | 0.171 | 0.265 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 51 | 11 | 0.16 | -0.041 | 0.201 | 0.213 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 51 | 11 | -0.333 | -0.309 | -0.024 | 0.51 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 374 | 22 | -0.161 | -0.155 | -0.007 | 0.523 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 369 | 21 | -0.304 | -0.328 | 0.024 | 0.431 | OLCULEBILIR |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.26 | 0.441 | 0.304 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.766 | 1.47 | 0.105 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 362 | 20 | -0.109 | -0.145 | 0.036 | 0.34 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 348 | 19 | -0.198 | -0.31 | 0.112 | 0.221 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 34 | 12 | -0.631 | -0.143 | -0.488 | 0.96 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 33 | 11 | -0.196 | -0.411 | 0.216 | 0.313 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 38 / 31 | -1.714 (-1.42) | -0.758 (-1.06) | -0.633 (-0.88) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 148 / 148 | -0.029 (-0.12) | -0.029 (-0.12) | 0.096 (0.39) | AYNI |
| P2_ADAY | 108 / 97 | -0.244 (-0.5) | -0.299 (-0.56) | -0.049 (-0.09) | AYNI |
| P2_DIP_DONUS | 24 / 21 | 1.489 (0.97) | 2.03 (1.2) | 2.28 (1.35) | AYNI |
| P3_HACIM_BEKLE | 289 / 289 | -0.623 (-3.66) | -0.623 (-3.66) | -0.373 (-2.19) | AYNI |
| P3_RADAR | 204 / 194 | -0.375 (-1.4) | -0.365 (-1.32) | -0.115 (-0.42) | AYNI |
| P3_SKOR_AL | 328 / 275 | -0.519 (-1.66) | -0.376 (-1.06) | -0.126 (-0.35) | AYNI |
| P4_HAZIRLIK | 535 / 524 | -0.312 (-2.29) | -0.308 (-2.21) | -0.058 (-0.41) | AYNI |
| POZ_AZALT | 39 / 7 | -2.056 (-2.08) | 2.111 (5.2) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 484 / 473 | -0.207 (-1.12) | -0.181 (-0.96) | 0.069 (0.37) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.432 (-1.0) | None (None) | None (None) | - |
| TASIMA | 38 / 38 | -0.446 (-0.9) | -0.446 (-0.9) | -0.196 (-0.39) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 94 | 26 | -0.575 (-1.5) | 43.0 | -0.159 (-0.26) |
| ANA (10:15-12:30) | 586 | 32 | -0.557 (-2.79) | 43.8 | -0.415 (-2.34) |
| KAPANIS (>=15:45) | 339 | 32 | -0.408 (-1.63) | 43.7 | -0.451 (-1.35) |
| OGLE (12:30-15:45) | 469 | 32 | -0.146 (-0.56) | 42.1 | -0.444 (-0.99) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 444 | 32 | -0.961 (-6.61) | 31.7 | -1.286 (-3.87) |
| OBV | 114 | 30 | -0.433 (-1.16) | 42.1 | -0.806 (-1.35) |
| RS | 47 | 26 | 0.309 (0.5) | 54.5 | 0.258 (0.46) |
| SECTOR | 15 | 11 | -0.826 (-1.27) | 53.3 | -1.364 (-2.13) |
| TREND | 259 | 30 | -0.164 (-0.85) | 46.4 | -0.03 (-0.16) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-11, 111 islem gunu; gunluk alarm medyani 13, GUNLUK_OZET medyani 24.
- Ham kayit 5723, eventId tekrari 248, tekil 5475.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 55, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-21 (0/0), 2026-10-20 (0/0), 2026-10-19 (0/0), 2026-10-16 (0/0), 2026-10-15 (0/0), 2026-10-14 (0/0), 2026-10-13 (0/0), 2026-10-12 (0/0), 2026-10-09 (0/0), 2026-10-08 (0/0), 2026-10-07 (0/0), 2026-10-06 (0/0), 2026-10-05 (0/1)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 5}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
