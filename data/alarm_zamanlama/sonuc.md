# Alarm tetikleme zamanlamasi teshisi

3221 / 3330 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-23).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2940 | 16.7 | 1.0 | 0.807 | 0.637 | 0.599 | %44.7 | -0.206 (-2.58) |
| TUM_ASAGI | 281 | 16.4 | 1.0 | -0.285 | -0.217 | 0.539 | %59.8 | 0.199 (0.17) |
| P3_SKOR_AL | 359 | 17.05 | 1.0 | 1.812 | 1.455 | 0.696 | %29.5 | -0.161 (-2.21) |
| ACIL_CIK | 42 | 12.55 | 1.0 | 4.2 | 3.012 | 0.28 | %23.8 | -0.417 (-0.51) |
| P3_RADAR | 345 | 16.6 | 1.0 | 1.552 | 1.251 | 0.679 | %40.6 | -0.164 (-2.48) |
| P2_ADAY | 181 | 16.8 | 1.0 | 1.356 | 1.106 | 0.654 | %45.9 | 0.087 (-0.93) |
| P2_DIP_DONUS | 30 | 20.8 | 1.0 | -0.62 | -0.851 | 0.415 | %83.3 | -0.352 (-0.77) |
| SEKTOR_ROTASYONU | 662 | 16.7 | 1.0 | -0.356 | -0.376 | 0.461 | %61.8 | -0.276 (0.03) |
| P4_HAZIRLIK | 852 | 16.8 | 1.0 | 0.7 | 0.572 | 0.606 | %39.1 | -0.184 (-2.1) |
| P3_HACIM_BEKLE | 442 | 16.3 | 1.0 | 0.961 | 0.786 | 0.619 | %43.2 | -0.316 (-3.35) |
| IC_STOP | 232 | 16.5 | 1.0 | -1.111 | -0.825 | 0.59 | %66.8 | 0.323 (4.23) |
| TASIMA | 65 | 15.8 | 1.0 | 2.584 | 2.256 | 0.761 | %38.5 | -0.22 (-0.71) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.425 (-1.61) | -0.428 (-1.47) | -0.401 (-1.32) | -0.429 (-2.16) |
| TUM_ASAGI | 0.064 (-1.12) | 0.125 (-1.04) | 0.006 (-1.21) | -0.062 (-1.37) |
| P3_SKOR_AL | -0.489 (-1.97) | -0.429 (-1.66) | -0.362 (-1.97) | -0.446 (-2.02) |
| ACIL_CIK | -1.427 (-1.43) | -1.212 (-1.25) | -1.65 (-1.56) | -1.729 (-1.68) |
| P3_RADAR | -0.445 (-0.92) | -0.419 (-0.83) | -0.489 (-0.95) | -0.525 (-1.3) |
| P2_ADAY | -0.017 (-0.55) | -0.029 (-0.74) | -0.205 (-0.94) | -0.164 (-0.96) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.379 (-1.16) | -0.416 (-1.72) | -0.283 (-1.12) | -0.342 (-1.39) |
| P4_HAZIRLIK | -0.432 (-1.58) | -0.437 (-1.49) | -0.456 (-2.05) | -0.474 (-2.67) |
| P3_HACIM_BEKLE | -0.685 (-3.89) | -0.698 (-3.95) | -0.623 (-3.47) | -0.611 (-3.5) |
| IC_STOP | 0.325 (1.17) | 0.332 (1.2) | 0.281 (0.95) | 0.215 (0.87) |
| TASIMA | -0.392 (-0.23) | -0.402 (-0.24) | -0.465 (-0.47) | -0.151 (0.23) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
