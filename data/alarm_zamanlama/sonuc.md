# Alarm tetikleme zamanlamasi teshisi

3191 / 3300 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-22).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2910 | 16.8 | 1.0 | 0.79 | 0.626 | 0.601 | %45.0 | -0.214 (-2.64) |
| TUM_ASAGI | 281 | 16.5 | 1.0 | -0.239 | -0.193 | 0.545 | %59.8 | 0.241 (0.23) |
| P3_SKOR_AL | 357 | 17.2 | 1.0 | 1.812 | 1.456 | 0.695 | %29.4 | -0.157 (-2.12) |
| ACIL_CIK | 42 | 12.55 | 1.0 | 4.122 | 3.017 | 0.295 | %23.8 | -0.19 (-0.1) |
| P3_RADAR | 341 | 17.0 | 1.0 | 1.537 | 1.243 | 0.677 | %41.1 | -0.151 (-2.41) |
| P2_ADAY | 181 | 16.8 | 1.0 | 1.356 | 1.106 | 0.654 | %45.9 | 0.087 (-0.93) |
| P2_DIP_DONUS | 31 | 21.2 | 1.0 | -0.67 | -0.86 | 0.425 | %83.9 | -0.387 (-0.85) |
| SEKTOR_ROTASYONU | 658 | 16.5 | 1.0 | -0.396 | -0.398 | 0.467 | %61.9 | -0.307 (-0.07) |
| P4_HAZIRLIK | 837 | 16.95 | 1.0 | 0.688 | 0.565 | 0.607 | %39.5 | -0.188 (-2.16) |
| P3_HACIM_BEKLE | 436 | 16.4 | 1.0 | 0.963 | 0.779 | 0.622 | %44.0 | -0.324 (-3.43) |
| IC_STOP | 232 | 16.5 | 1.0 | -1.042 | -0.796 | 0.594 | %66.8 | 0.333 (4.29) |
| TASIMA | 64 | 15.45 | 1.0 | 2.511 | 2.248 | 0.765 | %39.1 | -0.242 (-0.92) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.427 (-1.61) | -0.428 (-1.47) | -0.403 (-1.32) | -0.431 (-2.16) |
| TUM_ASAGI | 0.059 (-1.12) | 0.13 (-1.04) | 0.0 (-1.21) | -0.068 (-1.37) |
| P3_SKOR_AL | -0.486 (-1.97) | -0.426 (-1.66) | -0.36 (-1.96) | -0.443 (-2.02) |
| ACIL_CIK | -1.456 (-1.45) | -1.212 (-1.25) | -1.679 (-1.58) | -1.758 (-1.71) |
| P3_RADAR | -0.438 (-0.91) | -0.412 (-0.82) | -0.482 (-0.93) | -0.518 (-1.28) |
| P2_ADAY | -0.015 (-0.55) | -0.027 (-0.73) | -0.203 (-0.94) | -0.162 (-0.96) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.383 (-1.22) | -0.42 (-1.78) | -0.287 (-1.18) | -0.346 (-1.46) |
| P4_HAZIRLIK | -0.432 (-1.58) | -0.435 (-1.48) | -0.457 (-2.05) | -0.474 (-2.67) |
| P3_HACIM_BEKLE | -0.699 (-3.94) | -0.707 (-3.98) | -0.637 (-3.51) | -0.625 (-3.54) |
| IC_STOP | 0.324 (1.16) | 0.339 (1.22) | 0.28 (0.95) | 0.213 (0.87) |
| TASIMA | -0.401 (-0.24) | -0.411 (-0.25) | -0.475 (-0.48) | -0.16 (0.22) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
