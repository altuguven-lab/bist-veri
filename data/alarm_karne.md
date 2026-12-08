# Alarm Karnesi

Uretim: 2026-12-08T05:26 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SEKTOR_ROTASYONU | BILGI | YUKARI | 425 | 0.284 (1.53) | -0.194 | 0.034 (0.18 / 0.22) | -0.337 (-1.4) | 0.158 (0.49) | 0.6 | 47.1 | 0.001 | **ADAY** |
| IC_STOP | KRITIK | ASAGI | 137 | 0.006 (0.02) | 0.051 | 0.006 (0.02 / 0.02) | 0.429 (1.87) | 0.01 (0.03) | 0.641 | 53.8 | 0.218 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 485 | 0.005 (0.03) | -0.318 | -0.245 (-1.6 / -1.51) | -0.597 (-2.7) | -0.29 (-1.88) | -0.042 | 44.7 | -0.091 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 322 | -0.23 (-0.72) | -0.309 | -0.48 (-1.5 / -2.11) | -0.538 (-1.47) | -0.259 (-0.4) | 0.747 | 42.8 | -0.34 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 259 | -0.259 (-1.56) | -0.368 | -0.509 (-3.07 / -2.79) | -1.04 (-4.47) | -0.721 (-2.69) | -0.541 | 40.4 | -0.055 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 197 | -0.089 (-0.32) | -0.456 | -0.339 (-1.22 / -1.33) | -0.42 (-1.3) | -0.036 (-0.13) | 0.198 | 51.7 | -0.134 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 101 | 0.04 (0.08) | -0.416 | -0.21 (-0.42 / -0.45) | -0.156 (-0.26) | 0.011 (0.02) | 0.112 | 48.5 | -0.9 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -0.957 | -1.931 (-1.95 / -2.65) | -1.792 (-1.69) | -1.962 (-1.12) | -1.458 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 37 | -1.678 (-1.35) | -0.393 | -1.678 (-1.35 / -1.33) | -1.414 (-1.15) | -1.98 (-0.92) | -0.168 | 52.8 | 1.557 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 33 | 0.038 (0.08) | -0.893 | -0.212 (-0.42 / -0.4) | -0.522 (-1.22) | 0.191 (0.29) | 0.728 | 53.6 | 0.491 | **YETERSIZ_ORNEK** |
| P2_DIP_DONUS | BILGI | YUKARI | 24 | 2.084 (1.35) | -0.335 | 1.834 (1.19 / 1.09) | 1.448 (0.96) | 1.507 (1.06) | 2.531 | 47.8 | 1.779 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.657 | -2.307 (-0.95 / -0.95) | -2.405 (-0.94) | 0.303 (None) | -1.517 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)

| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |
|---|---|---|---|---|
| IC_STOP | 137 | 1.349 (2.59) | 0.006 (0.02) | -0.218 (-0.92) |
| POZ_AZALT | 39 | -2.258 (-2.3) | -1.931 (-1.95) | -2.393 (-2.41) |
| ACIL_CIK | 37 | -2.101 (-1.71) | -1.678 (-1.35) | -1.557 (-1.3) |
| STOP_KIRILDI | 3 | -3.844 (-1.27) | -2.307 (-0.95) | -4.503 (-2.14) |

Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine).

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.367 | 20 / -0.326 | 24 / -2.546 | 10 / -0.801 | 32.4 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 119 / 0.006 | 66 / -0.051 | 53 / 0.076 | 90.5 |
| P2_ADAY | 28 / -0.946 | 69 / 0.089 | 42 / -0.687 | 55 / 0.155 | 82.2 |
| P2_DIP_DONUS | 12 / 4.276 | 11 / -0.829 | 12 / 1.471 | 11 / 2.23 | 58.3 |
| P3_HACIM_BEKLE | 0 / None | 213 / -0.509 | 80 / -0.816 | 133 / -0.324 | 98.1 |
| P3_RADAR | 44 / -0.653 | 136 / -0.237 | 82 / 0.32 | 98 / -0.89 | 77.7 |
| P3_SKOR_AL | 222 / -0.862 | 91 / 0.449 | 99 / 0.042 | 81 / 0.314 | 40.4 |
| P4_HAZIRLIK | 0 / None | 430 / -0.245 | 231 / -0.143 | 199 / -0.364 | 76.9 |
| POZ_AZALT | 32 / -2.842 | 7 / 2.236 | 8 / -2.822 | 24 / -0.429 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 365 / 0.035 | 117 / -0.258 | 250 / 0.171 | 59.8 |
| STOP_KIRILDI | 3 / -2.307 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 28 / -0.212 | 20 / -0.03 | 8 / -0.666 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 79 | 11 | -0.431 | -2.72 | -0.231 | 0.428 | **DEVAM** |
| H14c_cikis_yonT3 | 135 | 17 | 0.105 | 0.32 | 0.353 | 0.865 | **DEVAM** |
| H14b_hacim_tetigi | 164 | 7 | -0.005 | 0.481 | - | - | **DEVAM (7/10 gun)** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 37 | 27 | -0.393 | -0.105 | -0.288 | 0.799 | OLCULEBILIR |
| ACIL_CIK | T3 | 36 | 26 | -1.678 | -0.274 | -1.404 | 0.985 | OLCULEBILIR |
| IC_STOP | T1 | 136 | 18 | 0.051 | 0.165 | -0.114 | 0.781 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 119 | 16 | 0.006 | 0.341 | -0.336 | 0.922 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 101 | 41 | -0.166 | 0.102 | -0.268 | 0.912 | OLCULEBILIR |
| P2_ADAY | T3 | 97 | 39 | 0.04 | 0.517 | -0.476 | 0.915 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 24 | 16 | -0.085 | 0.146 | -0.231 | 0.71 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 23 | 15 | 2.084 | 0.437 | 1.647 | 0.015 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 246 | 18 | -0.118 | -0.107 | -0.011 | 0.542 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 213 | 16 | -0.259 | -0.216 | -0.043 | 0.586 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 194 | 51 | -0.206 | 0.082 | -0.288 | 0.98 | OLCULEBILIR |
| P3_RADAR | T3 | 180 | 49 | -0.089 | 0.267 | -0.356 | 0.913 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 321 | 45 | -0.059 | 0.018 | -0.077 | 0.744 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 313 | 43 | -0.23 | 0.04 | -0.271 | 0.894 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 465 | 38 | -0.068 | -0.005 | -0.063 | 0.768 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 430 | 36 | 0.005 | 0.072 | -0.068 | 0.672 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.1 | -1.057 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.244 | -2.175 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 404 | 36 | 0.056 | 0.014 | 0.041 | 0.341 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 367 | 34 | 0.284 | 0.08 | 0.204 | 0.111 | OLCULEBILIR |
| TASIMA | T1 | 32 | 10 | -0.643 | -0.14 | -0.504 | 0.963 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 28 | 8 | 0.038 | -0.348 | 0.386 | 0.186 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 13 | 7 | -0.181 | 0.081 | -0.261 | 0.672 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 12 | 6 | 0.24 | 0.15 | 0.09 | 0.459 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 136 | 18 | 0.051 | 0.158 | -0.107 | 0.761 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 119 | 16 | 0.006 | 0.335 | -0.329 | 0.918 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 37 | 11 | -0.164 | -0.148 | -0.016 | 0.535 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 33 | 9 | -0.225 | -0.207 | -0.018 | 0.519 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | 0.002 | -0.113 | 0.584 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 8 | 4 | -0.336 | -0.145 | -0.191 | 0.59 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 246 | 18 | -0.118 | -0.103 | -0.015 | 0.558 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 213 | 16 | -0.259 | -0.222 | -0.037 | 0.589 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 90 | 18 | -0.029 | -0.047 | 0.017 | 0.46 | HUKUM YOK (<20 gun) |
| P3_RADAR | T3 | 76 | 16 | -0.115 | -0.231 | 0.116 | 0.36 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T1 | 50 | 10 | 0.164 | -0.03 | 0.194 | 0.215 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 42 | 8 | -0.059 | -0.236 | 0.177 | 0.327 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 333 | 19 | -0.147 | -0.106 | -0.041 | 0.657 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T3 | 298 | 17 | -0.266 | -0.204 | -0.062 | 0.65 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.263 | 0.438 | 0.3 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.74 | 1.496 | 0.11 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 301 | 17 | -0.009 | -0.067 | 0.058 | 0.279 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T3 | 264 | 15 | 0.061 | -0.15 | 0.211 | 0.116 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 32 | 10 | -0.643 | -0.14 | -0.504 | 0.963 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 28 | 8 | 0.038 | -0.334 | 0.373 | 0.2 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 37 / 30 | -1.678 (-1.35) | -0.71 (-0.96) | -0.71 (-0.96) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 137 / 137 | 0.006 (0.02) | 0.006 (0.02) | 0.006 (0.02) | AYNI |
| P2_ADAY | 101 / 90 | -0.21 (-0.42) | -0.262 (-0.47) | -0.012 (-0.02) | AYNI |
| P2_DIP_DONUS | 24 / 21 | 1.834 (1.19) | 2.454 (1.44) | 2.704 (1.59) | AYNI |
| P3_HACIM_BEKLE | 259 / 259 | -0.509 (-3.07) | -0.509 (-3.07) | -0.259 (-1.56) | AYNI |
| P3_RADAR | 197 / 187 | -0.339 (-1.22) | -0.326 (-1.13) | -0.076 (-0.26) | AYNI |
| P3_SKOR_AL | 322 / 269 | -0.48 (-1.5) | -0.324 (-0.89) | -0.074 (-0.2) | AYNI |
| P4_HAZIRLIK | 485 / 474 | -0.245 (-1.6) | -0.238 (-1.51) | 0.012 (0.07) | AYNI |
| POZ_AZALT | 39 / 7 | -1.931 (-1.95) | 2.236 (5.5) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 425 / 414 | 0.034 (0.18) | 0.074 (0.39) | 0.324 (1.71) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.307 (-0.95) | None (None) | None (None) | - |
| TASIMA | 33 / 33 | -0.212 (-0.42) | -0.212 (-0.42) | 0.038 (0.08) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 89 | 26 | -0.679 (-1.59) | 42.7 | -0.052 (-0.07) |
| ANA (10:15-12:30) | 533 | 32 | -0.47 (-2.3) | 45.5 | -0.381 (-1.8) |
| KAPANIS (>=15:45) | 319 | 32 | -0.301 (-1.07) | 45.8 | -0.279 (-0.78) |
| OGLE (12:30-15:45) | 447 | 32 | -0.091 (-0.33) | 43.9 | -0.129 (-0.31) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 373 | 32 | -0.856 (-5.3) | 33.9 | -0.964 (-3.45) |
| OBV | 101 | 30 | -0.338 (-0.93) | 44.8 | -0.202 (-0.94) |
| RS | 42 | 24 | 0.59 (1.01) | 58.1 | 0.269 (0.26) |
| SECTOR | 15 | 11 | -1.077 (-1.62) | 50.0 | -1.527 (-1.6) |
| TREND | 248 | 30 | -0.107 (-0.49) | 48.3 | -0.148 (-0.7) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-07, 107 islem gunu; gunluk alarm medyani 12, GUNLUK_OZET medyani 23.
- Ham kayit 5251, eventId tekrari 256, tekil 4995.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 55, son 30 gunde 0. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-21 (0/0), 2026-10-20 (0/0), 2026-10-19 (0/0), 2026-10-16 (0/0), 2026-10-15 (0/0), 2026-10-14 (0/0), 2026-10-13 (0/0), 2026-10-12 (0/0), 2026-10-09 (0/0), 2026-10-08 (0/0), 2026-10-07 (0/0), 2026-10-06 (0/0), 2026-10-05 (0/1)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 5}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
