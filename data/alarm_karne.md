# Alarm Karnesi

Uretim: 2026-12-04T23:32 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SEKTOR_ROTASYONU | BILGI | YUKARI | 404 | 0.284 (1.53) | -0.165 | 0.034 (0.18 / 0.22) | -0.337 (-1.4) | 0.164 (0.51) | 0.609 | 47.1 | 0.001 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 465 | 0.027 (0.17) | -0.303 | -0.223 (-1.38 / -1.31) | -0.611 (-2.62) | -0.223 (-1.72) | -0.032 | 45.0 | -0.085 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 321 | -0.241 (-0.72) | -0.308 | -0.491 (-1.47 / -2.07) | -0.545 (-1.42) | -0.269 (-0.41) | 0.747 | 42.3 | -0.368 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 246 | -0.279 (-1.49) | -0.332 | -0.529 (-2.83 / -2.64) | -1.21 (-6.14) | -0.713 (-2.45) | -0.571 | 39.9 | -0.087 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 194 | -0.082 (-0.28) | -0.433 | -0.332 (-1.12 / -1.23) | -0.449 (-1.3) | -0.048 (-0.16) | 0.223 | 51.8 | -0.136 | **KENAR_YOK** |
| IC_STOP | KRITIK | ASAGI | 136 | -0.03 (-0.11) | 0.037 | -0.03 (-0.11 / -0.12) | 0.384 (1.53) | 0.006 (0.02) | 0.533 | 53.3 | 0.274 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 101 | 0.025 (0.04) | -0.421 | -0.225 (-0.4 / -0.43) | -0.236 (-0.36) | 0.078 (0.11) | 0.219 | 48.3 | -1.069 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -0.957 | -1.931 (-1.95 / -2.65) | -1.792 (-1.69) | -1.962 (-1.12) | -1.458 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 37 | -1.678 (-1.35) | -0.456 | -1.678 (-1.35 / -1.33) | -1.414 (-1.15) | -2.636 (-1.15) | -0.168 | 52.8 | 1.557 | **KENAR_YOK** |
| TASIMA | BILGI | YUKARI | 32 | -0.176 (-0.26) | -0.986 | -0.426 (-0.64 / -0.59) | -0.712 (-1.26) | 0.096 (0.15) | 0.728 | 47.4 | 0.634 | **YETERSIZ_ORNEK** |
| P2_DIP_DONUS | BILGI | YUKARI | 24 | 2.084 (1.35) | -0.335 | 1.834 (1.19 / 1.09) | 1.448 (0.96) | 1.507 (1.06) | 2.531 | 47.8 | 1.779 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.657 | -2.307 (-0.95 / -0.95) | -2.405 (-0.94) | 0.303 (None) | -1.517 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.367 | 20 / -0.326 | 24 / -2.546 | 10 / -0.801 | 32.4 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 107 / -0.03 | 59 / -0.15 | 48 / 0.117 | 90.4 |
| P2_ADAY | 28 / -0.946 | 59 / 0.118 | 37 / -0.707 | 50 / 0.132 | 82.2 |
| P2_DIP_DONUS | 12 / 4.276 | 11 / -0.829 | 12 / 1.471 | 11 / 2.23 | 58.3 |
| P3_HACIM_BEKLE | 0 / None | 188 / -0.529 | 68 / -0.683 | 120 / -0.442 | 98.0 |
| P3_RADAR | 44 / -0.653 | 124 / -0.218 | 76 / 0.288 | 92 / -0.845 | 77.3 |
| P3_SKOR_AL | 222 / -0.862 | 78 / 0.565 | 86 / 0.086 | 81 / 0.314 | 40.2 |
| P4_HAZIRLIK | 0 / None | 407 / -0.223 | 216 / -0.085 | 191 / -0.38 | 76.3 |
| POZ_AZALT | 32 / -2.842 | 7 / 2.236 | 8 / -2.822 | 24 / -0.429 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 365 / 0.035 | 117 / -0.258 | 250 / 0.171 | 59.7 |
| STOP_KIRILDI | 3 / -2.307 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 19 / -0.426 | 14 / 0.225 | 5 / -2.249 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir. Bu hafta (2026-W49) resmi bakis kaydedildi.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 56 | 10 | -0.537 | -2.78 | -0.225 | 0.571 | **DEVAM** |
| H14c_cikis_yonT3 | 123 | 16 | 0.084 | 0.23 | 0.35 | 0.874 | **DEVAM** |
| H14b_hacim_tetigi | 126 | 6 | -0.066 | 0.52 | - | - | **DEVAM (6/10 gun)** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 36 | 26 | -0.456 | -0.124 | -0.331 | 0.811 | OLCULEBILIR |
| ACIL_CIK | T3 | 36 | 26 | -1.678 | -0.271 | -1.407 | 0.988 | OLCULEBILIR |
| IC_STOP | T1 | 126 | 17 | 0.037 | 0.146 | -0.109 | 0.759 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 107 | 15 | -0.03 | 0.35 | -0.38 | 0.938 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 100 | 40 | -0.171 | 0.098 | -0.269 | 0.907 | OLCULEBILIR |
| P2_ADAY | T3 | 87 | 38 | 0.025 | 0.613 | -0.588 | 0.936 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 24 | 16 | -0.085 | 0.157 | -0.242 | 0.715 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 23 | 15 | 2.084 | 0.424 | 1.66 | 0.015 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 232 | 17 | -0.082 | -0.099 | 0.017 | 0.428 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 188 | 15 | -0.279 | -0.216 | -0.063 | 0.62 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 189 | 50 | -0.183 | 0.088 | -0.271 | 0.964 | OLCULEBILIR |
| P3_RADAR | T3 | 168 | 48 | -0.082 | 0.309 | -0.392 | 0.936 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 320 | 44 | -0.058 | 0.021 | -0.079 | 0.749 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 300 | 42 | -0.241 | 0.049 | -0.29 | 0.907 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 450 | 37 | -0.053 | 0.008 | -0.061 | 0.726 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 407 | 35 | 0.027 | 0.098 | -0.071 | 0.657 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.109 | -1.066 | 0.999 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.264 | -2.195 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 382 | 35 | 0.085 | 0.035 | 0.05 | 0.294 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 367 | 34 | 0.284 | 0.084 | 0.2 | 0.115 | OLCULEBILIR |
| TASIMA | T1 | 30 | 9 | -0.736 | -0.121 | -0.615 | 0.976 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 19 | 7 | -0.176 | -0.363 | 0.187 | 0.381 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 12 | 6 | -0.35 | 0.05 | -0.4 | 0.739 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 12 | 6 | 0.24 | 0.145 | 0.095 | 0.46 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 126 | 17 | 0.037 | 0.143 | -0.106 | 0.744 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 107 | 15 | -0.03 | 0.346 | -0.376 | 0.942 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 36 | 10 | -0.175 | -0.157 | -0.019 | 0.534 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 23 | 8 | -0.397 | -0.215 | -0.181 | 0.627 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 9 | 5 | -0.11 | -0.001 | -0.109 | 0.585 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 8 | 4 | -0.336 | -0.136 | -0.2 | 0.59 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 232 | 17 | -0.082 | -0.098 | 0.016 | 0.452 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 188 | 15 | -0.279 | -0.219 | -0.059 | 0.616 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 85 | 17 | 0.033 | -0.035 | 0.067 | 0.369 | HUKUM YOK (<20 gun) |
| P3_RADAR | T3 | 64 | 15 | -0.103 | -0.231 | 0.128 | 0.354 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T1 | 49 | 9 | 0.17 | -0.01 | 0.18 | 0.229 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 29 | 7 | -0.088 | -0.21 | 0.122 | 0.402 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 318 | 18 | -0.129 | -0.095 | -0.033 | 0.632 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T3 | 275 | 16 | -0.255 | -0.198 | -0.058 | 0.63 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.262 | 0.439 | 0.294 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.691 | 1.545 | 0.1 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 279 | 16 | 0.026 | -0.051 | 0.077 | 0.222 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T3 | 264 | 15 | 0.061 | -0.149 | 0.21 | 0.114 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 30 | 9 | -0.736 | -0.136 | -0.599 | 0.98 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 19 | 7 | -0.176 | -0.369 | 0.193 | 0.361 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 37 / 30 | -1.678 (-1.35) | -0.71 (-0.96) | -0.71 (-0.96) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 136 / 136 | -0.03 (-0.11) | -0.03 (-0.11) | -0.03 (-0.11) | AYNI |
| P2_ADAY | 101 / 90 | -0.225 (-0.4) | -0.286 (-0.45) | -0.036 (-0.06) | AYNI |
| P2_DIP_DONUS | 24 / 21 | 1.834 (1.19) | 2.454 (1.44) | 2.704 (1.59) | AYNI |
| P3_HACIM_BEKLE | 246 / 246 | -0.529 (-2.83) | -0.529 (-2.83) | -0.279 (-1.49) | AYNI |
| P3_RADAR | 194 / 184 | -0.332 (-1.12) | -0.318 (-1.03) | -0.068 (-0.22) | AYNI |
| P3_SKOR_AL | 321 / 268 | -0.491 (-1.47) | -0.328 (-0.86) | -0.078 (-0.2) | AYNI |
| P4_HAZIRLIK | 465 / 454 | -0.223 (-1.38) | -0.215 (-1.29) | 0.035 (0.21) | AYNI |
| POZ_AZALT | 39 / 7 | -1.931 (-1.95) | 2.236 (5.5) | 2.236 (5.5) | **DEGISTI** |
| SEKTOR_ROTASYONU | 404 / 393 | 0.034 (0.18) | 0.074 (0.39) | 0.324 (1.71) | AYNI |
| STOP_KIRILDI | 3 / 0 | -2.307 (-0.95) | None (None) | None (None) | - |
| TASIMA | 32 / 32 | -0.426 (-0.64) | -0.426 (-0.64) | -0.176 (-0.26) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 89 | 26 | -0.598 (-1.35) | 44.2 | -0.052 (-0.07) |
| ANA (10:15-12:30) | 524 | 32 | -0.509 (-2.28) | 44.9 | -0.415 (-1.72) |
| KAPANIS (>=15:45) | 301 | 32 | -0.304 (-1.05) | 45.7 | -0.235 (-0.63) |
| OGLE (12:30-15:45) | 437 | 32 | -0.053 (-0.18) | 44.1 | -0.024 (-0.06) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 341 | 32 | -0.932 (-5.68) | 31.7 | -0.962 (-2.8) |
| OBV | 100 | 30 | -0.107 (-0.32) | 50.7 | -0.032 (-0.08) |
| RS | 38 | 24 | 0.569 (0.81) | 61.5 | -0.37 (-0.35) |
| SECTOR | 15 | 11 | -0.779 (-1.17) | 58.3 | -1.447 (-1.16) |
| TREND | 248 | 30 | -0.145 (-0.6) | 46.2 | -0.136 (-0.66) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-12-04, 106 islem gunu; gunluk alarm medyani 12.0, GUNLUK_OZET medyani 23.0.
- Ham kayit 5151, eventId tekrari 256, tekil 4895.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 55, son 30 gunde 1. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-21 (0/0), 2026-10-20 (0/0), 2026-10-19 (0/0), 2026-10-16 (0/0), 2026-10-15 (0/0), 2026-10-14 (0/0), 2026-10-13 (0/0), 2026-10-12 (0/0), 2026-10-09 (0/0), 2026-10-08 (0/0), 2026-10-07 (0/0), 2026-10-06 (0/0), 2026-10-05 (0/1)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 5}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
