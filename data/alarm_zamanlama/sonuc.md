# Alarm tetikleme zamanlamasi teshisi

2211 / 2320 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-10).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2020 | 17.2 | 1.0 | 0.804 | 0.658 | 0.603 | %45.3 | -0.255 (-2.32) |
| TUM_ASAGI | 191 | 17.3 | 1.0 | -0.215 | -0.176 | 0.551 | %60.2 | 0.371 (3.2) |
| P3_SKOR_AL | 281 | 16.45 | 1.0 | 1.848 | 1.544 | 0.688 | %29.5 | -0.156 (-2.07) |
| ACIL_CIK | 32 | 11.3 | 1.0 | 3.959 | 3.109 | 0.321 | %18.8 | 0.194 (1.4) |
| P3_RADAR | 210 | 18.0 | 1.0 | 1.584 | 1.29 | 0.66 | %36.2 | -0.099 (-1.32) |
| P2_ADAY | 113 | 17.1 | 1.0 | 1.476 | 1.287 | 0.676 | %48.7 | -0.028 (-1.65) |
| P2_DIP_DONUS | 22 | 21.6 | 1.0 | -0.613 | -0.897 | 0.429 | %86.4 | -0.431 (-0.46) |
| SEKTOR_ROTASYONU | 490 | 16.9 | 1.0 | -0.359 | -0.43 | 0.465 | %63.1 | -0.304 (0.12) |
| P4_HAZIRLIK | 555 | 17.2 | 1.0 | 0.687 | 0.59 | 0.618 | %40.4 | -0.272 (-1.75) |
| P3_HACIM_BEKLE | 309 | 16.9 | 1.0 | 0.996 | 0.88 | 0.647 | %44.0 | -0.419 (-3.91) |
| IC_STOP | 152 | 18.1 | 1.0 | -1.108 | -0.902 | 0.605 | %69.7 | 0.436 (4.78) |
| TASIMA | 37 | 17.6 | 1.0 | 2.748 | 2.741 | 0.761 | %35.1 | -0.175 (-0.48) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.278 (-0.34) | -0.274 (-0.01) | -0.249 (0.04) | -0.298 (-0.92) |
| TUM_ASAGI | 0.001 (-1.02) | 0.079 (-0.96) | -0.181 (-1.55) | -0.276 (-1.6) |
| P3_SKOR_AL | -0.228 (-0.96) | -0.164 (-0.86) | -0.101 (-0.66) | -0.224 (-0.93) |
| ACIL_CIK | -1.281 (-1.14) | -1.157 (-1.1) | -2.029 (-1.63) | -2.018 (-1.64) |
| P3_RADAR | -0.208 (-0.57) | -0.179 (-0.52) | -0.287 (-0.76) | -0.383 (-1.27) |
| P2_ADAY | 0.047 (-0.42) | 0.008 (-0.63) | -0.065 (-0.47) | -0.034 (-0.6) |
| P2_DIP_DONUS | 1.345 (0.32) | 1.358 (0.33) | 1.628 (0.44) | 1.203 (0.17) |
| SEKTOR_ROTASYONU | -0.295 (0.14) | -0.317 (-0.25) | -0.204 (-0.02) | -0.297 (-0.37) |
| P4_HAZIRLIK | -0.262 (-0.43) | -0.26 (0.24) | -0.289 (-0.69) | -0.314 (-1.3) |
| P3_HACIM_BEKLE | -0.657 (-3.31) | -0.665 (-3.35) | -0.619 (-3.07) | -0.587 (-3.05) |
| IC_STOP | 0.199 (0.56) | 0.248 (0.66) | 0.107 (0.39) | -0.014 (0.19) |
| TASIMA | -0.288 (-0.34) | -0.306 (-0.36) | -0.247 (-0.25) | 0.153 (0.29) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
