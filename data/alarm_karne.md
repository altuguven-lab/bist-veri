# Alarm Karnesi

Uretim: 2026-11-30T16:42 UTC | maliyet 0.25% (gidis-donus) | kriz esigi 2026-09-15 | BH q=0.1 | MIN_N=30

Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.

## Tur karnesi (net, XU100'e gore)

| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC_STOP | KRITIK | ASAGI | 107 | 0.133 (0.44) | 0.064 | 0.133 (0.44 / 0.48) | 0.415 (1.38) | 0.101 (0.38) | 0.403 | 54.5 | 0.432 | **ADAY** |
| P4_HAZIRLIK | BILGI | YUKARI | 407 | 0.084 (0.47) | -0.363 | -0.166 (-0.93 / -0.86) | -0.624 (-2.35) | -0.219 (-1.47) | 0.018 | 47.1 | -0.039 | **KENAR_YOK** |
| SEKTOR_ROTASYONU | BILGI | YUKARI | 367 | 0.242 (1.18) | -0.152 | -0.008 (-0.04 / -0.05) | -0.429 (-1.65) | 0.264 (0.69) | 1.19 | 46.6 | 0.012 | **KENAR_YOK** |
| P3_SKOR_AL | BILGI | YUKARI | 300 | -0.26 (-0.75) | -0.312 | -0.51 (-1.47 / -2.09) | -0.54 (-1.36) | -0.269 (-0.41) | 0.747 | 42.2 | -0.376 | **KENAR_YOK** |
| P3_HACIM_BEKLE | BILGI | YUKARI | 188 | -0.307 (-1.35) | -0.434 | -0.557 (-2.46 / -2.37) | -1.353 (-5.97) | -0.648 (-2.29) | -0.556 | 40.9 | 0.052 | **KENAR_YOK** |
| P3_RADAR | BILGI | YUKARI | 168 | -0.13 (-0.4) | -0.51 | -0.38 (-1.18 / -1.32) | -0.432 (-1.13) | 0.053 (0.19) | 0.284 | 51.7 | -0.203 | **KENAR_YOK** |
| P2_ADAY | BILGI | YUKARI | 87 | 0.111 (0.17) | -0.383 | -0.139 (-0.21 / -0.23) | -0.222 (-0.29) | 0.078 (0.11) | 0.319 | 50.7 | -1.158 | **KENAR_YOK** |
| POZ_AZALT | BILGI | ASAGI | 39 | -1.931 (-1.95) | -0.957 | -1.931 (-1.95 / -2.65) | -1.792 (-1.69) | -1.962 (-1.12) | -1.458 | 43.6 | 2.393 | **KENAR_YOK** |
| ACIL_CIK | KRITIK | ASAGI | 36 | -1.93 (-1.31) | -0.262 | -1.93 (-1.31 / -1.24) | -1.192 (-0.79) | -2.745 (-1.16) | -0.168 | 55.2 | 1.597 | **YETERSIZ_ORNEK** |
| P2_DIP_DONUS | BILGI | YUKARI | 23 | 2.084 (1.35) | -0.308 | 1.834 (1.19 / 1.09) | 1.448 (0.96) | 1.507 (1.06) | 2.44 | 47.8 | 1.779 | **YETERSIZ_ORNEK** |
| TASIMA | BILGI | YUKARI | 19 | -0.113 (-0.15) | -1.094 | -0.363 (-0.47 / -0.48) | -0.648 (-1.0) | 0.039 (0.06) | 0.728 | 47.1 | 0.825 | **YETERSIZ_ORNEK** |
| EKLEME_ADAYI | BILGI | YUKARI | 3 | 2.051 (1.68) | 1.128 | 1.801 (1.47 / 1.47) | 1.046 (0.71) | 2.662 (0.96) | 5.107 | 66.7 | 1.455 | **YETERSIZ_ORNEK** |
| STOP_KIRILDI | KRITIK | ASAGI | 3 | -2.307 (-0.95) | -0.657 | -2.307 (-0.95 / -0.95) | -2.405 (-0.94) | 0.303 (None) | -1.517 | 33.3 | 4.503 | **YETERSIZ_ORNEK** |

## Rejim kirilimi (net T+3)

| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |
|---|---|---|---|---|---|
| ACIL_CIK | 16 / -3.367 | 13 / -0.161 | 17 / -3.334 | 10 / -0.801 | 30.6 |
| EKLEME_ADAYI | 0 / None | 3 / 1.801 | 2 / 2.061 | 1 / None | 66.7 |
| IC_STOP | 0 / None | 88 / 0.133 | 47 / 0.09 | 41 / 0.183 | 88.8 |
| P2_ADAY | 28 / -0.946 | 47 / 0.342 | 26 / -0.743 | 49 / 0.182 | 79.3 |
| P2_DIP_DONUS | 12 / 4.276 | 11 / -0.829 | 12 / 1.471 | 11 / 2.23 | 56.5 |
| P3_HACIM_BEKLE | 0 / None | 137 / -0.557 | 44 / -0.846 | 93 / -0.42 | 97.3 |
| P3_RADAR | 44 / -0.653 | 107 / -0.268 | 61 / 0.317 | 90 / -0.853 | 73.8 |
| P3_SKOR_AL | 222 / -0.862 | 67 / 0.656 | 75 / 0.097 | 81 / 0.314 | 36.0 |
| P4_HAZIRLIK | 0 / None | 340 / -0.166 | 167 / -0.003 | 173 / -0.324 | 74.0 |
| POZ_AZALT | 32 / -2.842 | 7 / 2.236 | 8 / -2.822 | 24 / -0.429 | 30.8 |
| SEKTOR_ROTASYONU | 2 / -0.139 | 324 / -0.007 | 100 / -0.41 | 226 / 0.17 | 57.8 |
| STOP_KIRILDI | 3 / -2.307 | 0 / None | 0 / None | 0 / None | 33.3 |
| TASIMA | 0 / None | 17 / -0.363 | 13 / 0.061 | 4 / -1.742 | 100.0 |

## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)

Erken karar: en az 10 farkli gun, kumelenmis |t| > 2.6 ve plasebo p < 0.01 (ya da > 0.99). Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir.

| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |
|---|---|---|---|---|---|---|---|
| H14a_giris_netT3 | 33 | 8 | -0.638 | -2.02 | -0.398 | 0.489 | **DEVAM (8/10 gun)** |
| H14c_cikis_yonT3 | 97 | 13 | 0.307 | 0.81 | 0.478 | 0.75 | **DEVAM** |
| H14b_hacim_tetigi | 81 | 4 | -0.335 | 0.638 | - | - | **DEVAM (4/10 gun)** |

## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)

Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi cikma orani (kucuk = sinyal lehine). ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; 2000 simulasyon, tohum sabit. Betimleyicidir; hukum kurallarina girmez. 20 farkli gunden azsa yorumlanmaz.

### Tum donem

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 34 | 25 | -0.262 | -0.097 | -0.166 | 0.669 | OLCULEBILIR |
| ACIL_CIK | T3 | 29 | 23 | -1.93 | -0.342 | -1.588 | 0.98 | OLCULEBILIR |
| IC_STOP | T1 | 98 | 14 | 0.064 | 0.221 | -0.158 | 0.804 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 88 | 12 | 0.133 | 0.455 | -0.321 | 0.88 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 83 | 37 | -0.133 | 0.105 | -0.238 | 0.842 | OLCULEBILIR |
| P2_ADAY | T3 | 75 | 36 | 0.111 | 0.691 | -0.58 | 0.91 | OLCULEBILIR |
| P2_DIP_DONUS | T1 | 23 | 15 | -0.058 | 0.115 | -0.173 | 0.653 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 23 | 15 | 2.084 | 0.408 | 1.676 | 0.013 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 172 | 14 | -0.184 | -0.165 | -0.019 | 0.543 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 137 | 12 | -0.307 | -0.314 | 0.007 | 0.476 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 161 | 47 | -0.26 | 0.084 | -0.344 | 0.978 | OLCULEBILIR |
| P3_RADAR | T3 | 151 | 45 | -0.13 | 0.342 | -0.472 | 0.943 | OLCULEBILIR |
| P3_SKOR_AL | T1 | 296 | 41 | -0.062 | 0.023 | -0.085 | 0.766 | OLCULEBILIR |
| P3_SKOR_AL | T3 | 289 | 40 | -0.26 | 0.051 | -0.311 | 0.913 | OLCULEBILIR |
| P4_HAZIRLIK | T1 | 389 | 34 | -0.113 | -0.015 | -0.098 | 0.841 | OLCULEBILIR |
| P4_HAZIRLIK | T3 | 340 | 32 | 0.084 | 0.11 | -0.027 | 0.558 | OLCULEBILIR |
| POZ_AZALT | T1 | 39 | 19 | -0.957 | 0.096 | -1.053 | 1.0 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 39 | 19 | -1.931 | 0.234 | -2.165 | 1.0 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 347 | 33 | 0.098 | 0.001 | 0.097 | 0.166 | OLCULEBILIR |
| SEKTOR_ROTASYONU | T3 | 326 | 31 | 0.242 | 0.081 | 0.161 | 0.176 | OLCULEBILIR |
| TASIMA | T1 | 19 | 7 | -0.844 | -0.181 | -0.663 | 0.946 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 17 | 6 | -0.113 | -0.397 | 0.284 | 0.319 | HUKUM YOK (<20 gun) |

### V163 sonrasi (2026-11-09+)

| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |
|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | T1 | 10 | 5 | 0.329 | 0.129 | 0.201 | 0.385 | HUKUM YOK (<20 gun) |
| ACIL_CIK | T3 | 5 | 3 | 1.463 | 0.356 | 1.107 | 0.263 | HUKUM YOK (<20 gun) |
| IC_STOP | T1 | 98 | 14 | 0.064 | 0.225 | -0.161 | 0.812 | HUKUM YOK (<20 gun) |
| IC_STOP | T3 | 88 | 12 | 0.133 | 0.44 | -0.307 | 0.875 | HUKUM YOK (<20 gun) |
| P2_ADAY | T1 | 19 | 7 | -0.013 | -0.347 | 0.334 | 0.221 | HUKUM YOK (<20 gun) |
| P2_ADAY | T3 | 11 | 6 | -0.269 | -0.512 | 0.243 | 0.388 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T1 | 8 | 4 | -0.035 | -0.008 | -0.026 | 0.514 | HUKUM YOK (<20 gun) |
| P2_DIP_DONUS | T3 | 8 | 4 | -0.336 | -0.147 | -0.189 | 0.581 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T1 | 172 | 14 | -0.184 | -0.163 | -0.021 | 0.559 | HUKUM YOK (<20 gun) |
| P3_HACIM_BEKLE | T3 | 137 | 12 | -0.307 | -0.305 | -0.002 | 0.509 | HUKUM YOK (<20 gun) |
| P3_RADAR | T1 | 57 | 14 | -0.08 | -0.104 | 0.024 | 0.456 | HUKUM YOK (<20 gun) |
| P3_RADAR | T3 | 47 | 12 | -0.264 | -0.331 | 0.067 | 0.426 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T1 | 25 | 6 | 0.339 | -0.104 | 0.443 | 0.131 | HUKUM YOK (<20 gun) |
| P3_SKOR_AL | T3 | 18 | 5 | -0.301 | -0.384 | 0.083 | 0.443 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T1 | 257 | 15 | -0.239 | -0.144 | -0.095 | 0.8 | HUKUM YOK (<20 gun) |
| P4_HAZIRLIK | T3 | 208 | 13 | -0.253 | -0.272 | 0.019 | 0.471 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T1 | 7 | 2 | 0.701 | 0.244 | 0.457 | 0.295 | HUKUM YOK (<20 gun) |
| POZ_AZALT | T3 | 7 | 2 | 2.236 | 0.721 | 1.515 | 0.113 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T1 | 244 | 14 | 0.036 | -0.094 | 0.13 | 0.117 | HUKUM YOK (<20 gun) |
| SEKTOR_ROTASYONU | T3 | 223 | 12 | -0.042 | -0.185 | 0.143 | 0.222 | HUKUM YOK (<20 gun) |
| TASIMA | T1 | 19 | 7 | -0.844 | -0.168 | -0.676 | 0.954 | HUKUM YOK (<20 gun) |
| TASIMA | T3 | 17 | 6 | -0.113 | -0.399 | 0.286 | 0.329 | HUKUM YOK (<20 gun) |

## Tam gunler duyarliligi (net T+3)

Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.

| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |
|---|---|---|---|---|---|
| ACIL_CIK | 36 / 30 | -1.93 (-1.31) | -0.43 (-0.49) | -0.43 (-0.49) | AYNI |
| EKLEME_ADAYI | 3 / 2 | 1.801 (1.47) | 2.061 (1.0) | 2.311 (1.12) | AYNI |
| IC_STOP | 107 / 107 | 0.133 (0.44) | 0.133 (0.44) | 0.133 (0.44) | AYNI |
| P2_ADAY | 87 / 76 | -0.139 (-0.21) | -0.197 (-0.27) | 0.053 (0.07) | AYNI |
| P2_DIP_DONUS | 23 / 22 | 1.834 (1.19) | 2.227 (1.44) | 2.477 (1.6) | AYNI |
| P3_HACIM_BEKLE | 188 / 188 | -0.557 (-2.46) | -0.557 (-2.46) | -0.307 (-1.35) | AYNI |
| P3_RADAR | 168 / 158 | -0.38 (-1.18) | -0.368 (-1.09) | -0.118 (-0.35) | AYNI |
| P3_SKOR_AL | 300 / 290 | -0.51 (-1.47) | -0.505 (-1.41) | -0.255 (-0.71) | AYNI |
| P4_HAZIRLIK | 407 / 396 | -0.166 (-0.93) | -0.155 (-0.83) | 0.095 (0.51) | AYNI |
| POZ_AZALT | 39 / 17 | -1.931 (-1.95) | -0.767 (-0.54) | -0.767 (-0.54) | AYNI |
| SEKTOR_ROTASYONU | 367 / 356 | -0.008 (-0.04) | 0.036 (0.17) | 0.286 (1.36) | **DEGISTI** |
| STOP_KIRILDI | 3 / 3 | -2.307 (-0.95) | -2.307 (-0.95) | -2.307 (-0.95) | AYNI |
| TASIMA | 19 / 19 | -0.363 (-0.47) | -0.363 (-0.47) | -0.113 (-0.15) | AYNI |

## Seans kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Alarm alis saatine gore; tum gecmis alarmlar. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| ACILIS (<10:15) | 77 | 24 | -0.74 (-1.59) | 40.8 | -0.099 (-0.12) |
| ANA (10:15-12:30) | 439 | 32 | -0.593 (-2.37) | 44.8 | -0.346 (-1.51) |
| KAPANIS (>=15:45) | 265 | 32 | -0.287 (-0.95) | 47.2 | -0.251 (-0.65) |
| OGLE (12:30-15:45) | 392 | 32 | 0.142 (0.41) | 47.1 | 0.053 (0.12) |

## Faktor kirilimi (giris adayi turleri havuzlu, net T+3 / T+5)

Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir. Betimleyicidir, hukum vermez.

| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |
|---|---|---|---|---|---|
| FLOW | 265 | 32 | -0.95 (-3.98) | 34.8 | -0.96 (-1.86) |
| OBV | 75 | 29 | -0.423 (-1.06) | 48.0 | -0.438 (-3.47) |
| RS | 26 | 18 | 0.447 (0.36) | 57.1 | 0.292 (0.11) |
| SECTOR | 12 | 10 | -0.58 (-0.76) | 55.6 | -1.447 (-1.16) |
| TREND | 186 | 28 | -0.211 (-0.89) | 45.6 | -0.11 (-0.58) |

## Veri butunlugu

- Aralik 2026-07-07 - 2026-11-30, 102 islem gunu; gunluk alarm medyani 10.5, GUNLUK_OZET medyani 15.0.
- Ham kayit 4546, eventId tekrari 256, tekil 4290.
- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam 49, son 30 gunde 1. En yeni 15 (alarm/ozet): 2026-11-06 (29/2), 2026-10-28 (10/0), 2026-10-21 (0/0), 2026-10-20 (0/0), 2026-10-19 (0/0), 2026-10-16 (0/0), 2026-10-15 (0/0), 2026-10-14 (0/0), 2026-10-13 (0/0), 2026-10-12 (0/0), 2026-10-09 (0/0), 2026-10-08 (0/0), 2026-10-07 (0/0), 2026-10-06 (0/0), 2026-10-05 (0/1)
- Tamamen bos alanlar: v112wr
- Tanimsiz sinyal adlari: {'GERCEK_TEST': 1, 'GERCEK_TEST_KANAL_KONTROL': 1, 'GERCEK_TEST_P3_KONTROL': 1, '?': 5}
- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): 0
- Fiyati cekilemeyen: yok; bedelsiz duzeltmesi: yok

## Hukum kurallari (on kayit)

KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= 10 olan her donemde net T+3 > 0. TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < 30. KENAR_YOK zarar kaniti degildir.
