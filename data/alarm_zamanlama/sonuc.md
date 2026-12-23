# Alarm tetikleme zamanlamasi teshisi

3136 / 3245 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-21).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2864 | 16.8 | 1.0 | 0.807 | 0.641 | 0.601 | %44.7 | -0.204 (-2.55) |
| TUM_ASAGI | 272 | 16.45 | 1.0 | -0.256 | -0.193 | 0.541 | %59.9 | 0.203 (0.17) |
| P3_SKOR_AL | 357 | 17.2 | 1.0 | 1.812 | 1.456 | 0.695 | %29.4 | -0.157 (-2.12) |
| ACIL_CIK | 41 | 12.4 | 1.0 | 4.124 | 3.083 | 0.28 | %24.4 | -0.345 (-0.37) |
| P3_RADAR | 338 | 17.1 | 1.0 | 1.548 | 1.25 | 0.677 | %41.1 | -0.151 (-2.39) |
| P2_ADAY | 181 | 16.8 | 1.0 | 1.356 | 1.106 | 0.654 | %45.9 | 0.087 (-0.93) |
| P2_DIP_DONUS | 29 | 21.2 | 1.0 | -0.662 | -0.877 | 0.422 | %82.8 | -0.355 (-0.72) |
| SEKTOR_ROTASYONU | 639 | 16.65 | 1.0 | -0.385 | -0.387 | 0.464 | %61.8 | -0.288 (0.02) |
| P4_HAZIRLIK | 827 | 16.9 | 1.0 | 0.701 | 0.574 | 0.606 | %39.1 | -0.18 (-2.06) |
| P3_HACIM_BEKLE | 426 | 16.3 | 1.0 | 0.983 | 0.794 | 0.62 | %43.4 | -0.312 (-3.24) |
| IC_STOP | 224 | 16.5 | 1.0 | -1.072 | -0.816 | 0.592 | %67.0 | 0.318 (4.07) |
| TASIMA | 63 | 15.8 | 1.0 | 2.523 | 2.256 | 0.762 | %39.7 | -0.225 (-0.7) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.395 (-1.49) | -0.396 (-1.35) | -0.366 (-1.19) | -0.394 (-2.03) |
| TUM_ASAGI | 0.015 (-1.14) | 0.07 (-1.07) | -0.054 (-1.23) | -0.13 (-1.4) |
| P3_SKOR_AL | -0.466 (-1.9) | -0.403 (-1.6) | -0.336 (-1.89) | -0.421 (-1.95) |
| ACIL_CIK | -1.32 (-1.3) | -1.212 (-1.25) | -1.547 (-1.42) | -1.649 (-1.56) |
| P3_RADAR | -0.375 (-0.79) | -0.346 (-0.69) | -0.422 (-0.81) | -0.46 (-1.17) |
| P2_ADAY | -0.019 (-0.56) | -0.032 (-0.74) | -0.197 (-0.92) | -0.152 (-0.94) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.374 (-1.03) | -0.41 (-1.59) | -0.279 (-1.0) | -0.338 (-1.27) |
| P4_HAZIRLIK | -0.389 (-1.45) | -0.393 (-1.35) | -0.407 (-1.89) | -0.425 (-2.51) |
| P3_HACIM_BEKLE | -0.689 (-3.75) | -0.699 (-3.81) | -0.607 (-3.3) | -0.592 (-3.32) |
| IC_STOP | 0.247 (0.92) | 0.276 (0.99) | 0.19 (0.68) | 0.119 (0.58) |
| TASIMA | -0.144 (0.08) | -0.154 (0.07) | -0.254 (-0.21) | 0.076 (0.46) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
