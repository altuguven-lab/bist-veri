# Alarm Karnesi

Uretim: 2026-12-02T16:52 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SEKTOR_ROTASYONU | BILGI | YUKARI | 382 | 0.259 (1.33) | -0.146 | 0.009 (0.04 / 0.05) | -0.37 (-1.47) | 0.157 (0.46) | 0.724 | 46.1 | 0.004 | **ADAY** |
| IC_STOP | KRITIK | ASAGI | 126 | 0.093 (0.34) | 0.019 | 0.093 (0.34 / 0.35) | 0.411 (1.51) | 0.074 (0.27) | 0.62 | 55.1 | 0.263 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 450 | -0.005 (-0.03) | -0.326 | -0.255 (-1.55 / -1.46) | -0.616 (-2.53) | -0.197 (-1.52) | 0.006 | 44.2 | -0.122 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 320 | -0.248 (-0.73) | -0.307 | -0.497 (-1.47 / -2.08) | -0.529 (-1.37) | -0.269 (-0.41) | 0.747 | 42.2 | -0.383 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 232 | -0.363 (-1.98) | -0.354 | -0.613 (-3.34 / -2.93) | -1.232 (-5.72) | -0.682 (-2.36) | -0.595 | 37.8 | -0.161 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 189 | -0.149 (-0.49) | -0.458 | -0.399 (-1.31 / -1.44) | -0.469 (-1.3) | 0.02 (0.07) | 0.214 | 50.9 | -0.179 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 100 | 0.058 (0.1) | -0.422 | -0.192 (-0.33 / -0.36) | -0.173 (-0.25) | 0.078 (0.11) | 0.219 | 48.2 | -1.104 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -0.957 | -1.931 (-1.95 / -2.65) | -1.792 (-1.69) | -1.962 (-1.12) | -1.458 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 36 | -1.579 (-1.21) | -0.456 | -1.579 (-1.21 / -1.18) | -1.296 (-1.0) | -2.745 (-1.16) | -0.168 | 55.9 | 1.454 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 30 | -0.176 (-0.26) | -0.854 | -0.426 (-0.64 / -0.59) | -0.712 (-1.26) | 0.096 (0.15) | 0.728 | 47.4 | 0.634 | **YETERSIZ_ORNEK** |
| P2_DIP_DONUS | BILGI | YUKARI | 24 | 2.084 (1.35) | -0.308 | 1.834 (1.19 / 1.09) | 1.448 (0.96) | 1.507 (1.06) | 2.531 | 47.8 | 1.779 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.657 | -2.307 (-0.95 / -0.95) | -2.405 (-0.94) | 0.303 (None) | -1.517 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.367 | 18 / 0.01 | 22 / -2.473 | 10 / -0.801 | 30.6 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 98 / 0.093 | 52 / 0.054 | 46 / 0.138 | 89.7 |
| P2_ADAY | 28 / -0.946 | 55 / 0.191 | 34 / -0.732 | 49 / 0.182 | 82.0 |
| P2_DIP_DONUS | 12 / 4.276 | 11 / -0.829 | 12 / 1.471 | 11 / 2.23 | 58.3 |
| P3_HACIM_BEKLE | 0 / None | 172 / -0.613 | 62 / -0.83 | 110 / -0.491 | 97.8 |
| P3_RADAR | 44 / -0.653 | 117 / -0.303 | 71 / 0.177 | 90 / -0.853 | 76.7 |
| P3_SKOR_AL | 222 / -0.862 | 74 / 0.595 | 82 / 0.089 | 81 / 0.314 | 40.0 |
| P4_HAZIRLIK | 0 / None | 389 / -0.255 | 206 / -0.143 | 183 / -0.382 | 75.8 |
| POZ_AZALT | 32 / -2.842 | 7 / 2.236 | 8 / -2.822 | 24 / -0.429 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 345 / 0.009 | 103 / -0.366 | 244 / 0.167 | 59.4 |
| STOP_KIRILDI | 3 / -2.307 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 19 / -0.426 | 14 / 0.225 | 5 / -2.249 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 48 | 9 | -0.554 | -2.44 | -0.317 | 0.483 | **DEVAM (9/10 gun)** |
| H14c_cikis_yonT3 | 112 | 15 | 0.263 | 0.77 | 0.431 | 0.755 | **DEVAM** |
| H14b_hacim_tetigi | 106 | 5 | -0.012 | 0.506 | - | - | **DEVAM (5/10 gun)** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 36 | 26 | -0.456 | -0.124 | -0.331 | 0.811 | OLCULEBILIR |
| ACIL_CIK | T3 | 34 | 25 | -1.579 | -0.268 | -1.311 | 0.982 | OLCULEBILIR |
| IC_STOP | T1 | 119 | 16 | 0.019 | 0.161 | -0.142 | 0.807 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 98 | 14 | 0.093 | 0.418 | -0.324 | 0.903 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 97 | 39 | -0.172 | 0.09 | -0.262 | 0.894 | OLCULEBILIR |
| P2_ADAY | T3 | 83 | 37 | 0.058 | 0.634 | -0.576 | 0.928 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 23 | 15 | -0.058 | 0.141 | -0.198 | 0.674 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 23 | 15 | 2.084 | 0.428 | 1.656 | 0.015 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 213 | 16 | -0.104 | -0.111 | 0.008 | 0.473 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 172 | 14 | -0.363 | -0.273 | -0.09 | 0.67 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 180 | 49 | -0.208 | 0.086 | -0.294 | 0.972 | OLCULEBILIR |
| P3_RADAR | T3 | 161 | 47 | -0.149 | 0.318 | -0.467 | 0.95 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 313 | 43 | -0.057 | 0.016 | -0.073 | 0.731 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 296 | 41 | -0.248 | 0.039 | -0.287 | 0.911 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 430 | 36 | -0.076 | -0.007 | -0.069 | 0.771 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 389 | 34 | -0.005 | 0.089 | -0.094 | 0.715 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.105 | -1.062 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.25 | -2.181 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 367 | 34 | 0.104 | 0.022 | 0.083 | 0.202 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 347 | 33 | 0.259 | 0.063 | 0.195 | 0.128 | OLCULEBILIR |
| TASIMA | T1 | 28 | 8 | -0.604 | -0.16 | -0.444 | 0.923 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 19 | 7 | -0.176 | -0.363 | 0.187 | 0.362 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 12 | 6 | -0.35 | 0.05 | -0.4 | 0.739 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 10 | 5 | 0.959 | 0.244 | 0.715 | 0.244 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 119 | 16 | 0.019 | 0.164 | -0.146 | 0.813 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 98 | 14 | 0.093 | 0.422 | -0.329 | 0.891 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 33 | 9 | -0.18 | -0.171 | -0.01 | 0.521 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 19 | 7 | -0.344 | -0.353 | 0.009 | 0.495 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 8 | 4 | -0.035 | -0.015 | -0.02 | 0.505 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 8 | 4 | -0.336 | -0.122 | -0.214 | 0.595 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 213 | 16 | -0.104 | -0.119 | 0.016 | 0.444 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 172 | 14 | -0.363 | -0.27 | -0.093 | 0.668 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 76 | 16 | -0.002 | -0.056 | 0.054 | 0.402 | HUKUM YOK (<20 gun) |
| P3_RADAR | T3 | 57 | 14 | -0.293 | -0.304 | 0.011 | 0.485 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T1 | 42 | 8 | 0.218 | -0.063 | 0.281 | 0.161 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 25 | 6 | -0.145 | -0.339 | 0.194 | 0.348 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 298 | 17 | -0.167 | -0.114 | -0.054 | 0.691 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T3 | 257 | 15 | -0.324 | -0.241 | -0.083 | 0.683 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.253 | 0.448 | 0.285 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.826 | 1.41 | 0.12 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 264 | 15 | 0.05 | -0.062 | 0.111 | 0.157 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T3 | 244 | 14 | 0.006 | -0.195 | 0.202 | 0.126 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 28 | 8 | -0.604 | -0.151 | -0.454 | 0.929 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 19 | 7 | -0.176 | -0.383 | 0.207 | 0.363 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 36 / 29 | -1.579 (-1.21) | -0.514 (-0.68) | -0.514 (-0.68) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 126 / 126 | 0.093 (0.34) | 0.093 (0.34) | 0.093 (0.34) | AYNI |
| P2_ADAY | 100 / 89 | -0.192 (-0.33) | -0.252 (-0.38) | -0.002 (-0.0) | AYNI |
| P2_DIP_DONUS | 24 / 21 | 1.834 (1.19) | 2.454 (1.44) | 2.704 (1.59) | AYNI |
| P3_HACIM_BEKLE | 232 / 232 | -0.613 (-3.34) | -0.613 (-3.34) | -0.363 (-1.98) | AYNI |
| P3_RADAR | 189 / 179 | -0.399 (-1.31) | -0.389 (-1.23) | -0.139 (-0.44) | AYNI |
| P3_SKOR_AL | 320 / 267 | -0.497 (-1.47) | -0.334 (-0.86) | -0.084 (-0.22) | AYNI |
| P4_HAZIRLIK | 450 / 439 | -0.255 (-1.55) | -0.248 (-1.46) | 0.002 (0.01) | AYNI |
| POZ_AZALT | 39 / 7 | -1.931 (-1.95) | 2.236 (5.5) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 382 / 371 | 0.009 (0.04) | 0.05 (0.25) | 0.3 (1.51) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.307 (-0.95) | None (None) | None (None) | - |
| TASIMA | 30 / 30 | -0.426 (-0.64) | -0.426 (-0.64) | -0.176 (-0.26) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 86 | 25 | -0.74 (-1.59) | 40.8 | -0.052 (-0.07) |
| ANA (10:15-12:30) | 500 | 32 | -0.565 (-2.46) | 44.0 | -0.399 (-1.65) |
| KAPANIS (>=15:45) | 297 | 32 | -0.346 (-1.18) | 45.4 | -0.215 (-0.57) |
| OGLE (12:30-15:45) | 432 | 32 | -0.03 (-0.1) | 43.7 | 0.046 (0.11) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 331 | 32 | -0.996 (-6.06) | 30.2 | -0.982 (-2.29) |
| OBV | 93 | 30 | -0.297 (-0.92) | 46.2 | -0.114 (-0.3) |
| RS | 33 | 22 | 0.692 (0.87) | 60.9 | 0.378 (0.21) |
| SECTOR | 15 | 11 | -0.95 (-1.16) | 50.0 | -1.447 (-1.16) |
| TREND | 234 | 30 | -0.241 (-1.07) | 45.1 | -0.104 (-0.56) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-02, 104 islem gunu; gunluk alarm medyani 11.5, GUNLUK_OZET medyani 19.0.
- Ham kayit 4888, eventId tekrari 256, tekil 4632.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 55, son 30 gunde 1. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-21 (0/0), 2026-10-20 (0/0), 2026-10-19 (0/0), 2026-10-16 (0/0), 2026-10-15 (0/0), 2026-10-14 (0/0), 2026-10-13 (0/0), 2026-10-12 (0/0), 2026-10-09 (0/0), 2026-10-08 (0/0), 2026-10-07 (0/0), 2026-10-06 (0/0), 2026-10-05 (0/1)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 5}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
