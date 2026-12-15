# Alarm tetikleme zamanlamasi teshisi

2803 / 2912 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-15).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2583 | 17.0 | 1.0 | 0.776 | 0.647 | 0.603 | %45.1 | -0.208 (-2.47) |
| TUM_ASAGI | 220 | 16.85 | 1.0 | -0.01 | -0.091 | 0.532 | %59.1 | 0.194 (0.1) |
| P3_SKOR_AL | 329 | 16.55 | 1.0 | 1.814 | 1.47 | 0.689 | %29.5 | -0.149 (-1.88) |
| ACIL_CIK | 40 | 11.6 | 1.0 | 4.252 | 3.153 | 0.285 | %22.5 | -0.355 (-0.37) |
| P3_RADAR | 306 | 17.55 | 1.0 | 1.536 | 1.281 | 0.682 | %41.5 | -0.15 (-2.21) |
| P2_ADAY | 162 | 17.4 | 1.0 | 1.378 | 1.156 | 0.657 | %46.3 | 0.08 (-0.86) |
| P2_DIP_DONUS | 29 | 21.2 | 1.0 | -0.662 | -0.877 | 0.422 | %82.8 | -0.355 (-0.72) |
| SEKTOR_ROTASYONU | 611 | 16.7 | 1.0 | -0.384 | -0.375 | 0.462 | %60.7 | -0.252 (0.04) |
| P4_HAZIRLIK | 745 | 17.2 | 1.0 | 0.672 | 0.585 | 0.615 | %39.7 | -0.206 (-2.07) |
| P3_HACIM_BEKLE | 353 | 16.4 | 1.0 | 0.987 | 0.863 | 0.64 | %44.8 | -0.37 (-3.41) |
| IC_STOP | 173 | 17.3 | 1.0 | -1.0 | -0.868 | 0.594 | %68.2 | 0.339 (3.85) |
| TASIMA | 44 | 17.8 | 1.0 | 2.575 | 2.596 | 0.759 | %34.1 | -0.077 (-0.11) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.362 (-1.24) | -0.361 (-1.07) | -0.349 (-1.0) | -0.377 (-1.82) |
| TUM_ASAGI | -0.023 (-1.15) | 0.049 (-1.08) | -0.126 (-1.26) | -0.219 (-1.43) |
| P3_SKOR_AL | -0.415 (-1.52) | -0.352 (-1.41) | -0.304 (-1.55) | -0.394 (-1.63) |
| ACIL_CIK | -1.32 (-1.3) | -1.212 (-1.25) | -1.547 (-1.42) | -1.649 (-1.56) |
| P3_RADAR | -0.296 (-0.41) | -0.262 (-0.3) | -0.358 (-0.47) | -0.396 (-0.82) |
| P2_ADAY | -0.026 (-0.46) | -0.056 (-0.66) | -0.185 (-0.77) | -0.148 (-0.81) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.336 (-0.85) | -0.368 (-1.39) | -0.249 (-0.86) | -0.313 (-1.11) |
| P4_HAZIRLIK | -0.372 (-1.26) | -0.372 (-1.14) | -0.418 (-1.78) | -0.431 (-2.37) |
| P3_HACIM_BEKLE | -0.688 (-3.16) | -0.696 (-3.2) | -0.625 (-2.92) | -0.593 (-2.86) |
| IC_STOP | 0.238 (0.88) | 0.285 (0.98) | 0.139 (0.54) | 0.046 (0.38) |
| TASIMA | -0.27 (-0.17) | -0.284 (-0.18) | -0.329 (-0.37) | 0.057 (0.23) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
