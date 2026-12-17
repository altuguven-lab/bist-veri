# Alarm tetikleme zamanlamasi teshisi

2962 / 3071 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-17).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2724 | 16.9 | 1.0 | 0.785 | 0.644 | 0.603 | %45.3 | -0.222 (-2.59) |
| TUM_ASAGI | 238 | 16.5 | 1.0 | -0.111 | -0.156 | 0.538 | %59.7 | 0.214 (0.16) |
| P3_SKOR_AL | 344 | 16.9 | 1.0 | 1.827 | 1.478 | 0.695 | %29.9 | -0.167 (-2.14) |
| ACIL_CIK | 41 | 12.4 | 1.0 | 4.124 | 3.083 | 0.28 | %24.4 | -0.345 (-0.37) |
| P3_RADAR | 316 | 17.5 | 1.0 | 1.542 | 1.278 | 0.681 | %41.1 | -0.152 (-2.37) |
| P2_ADAY | 168 | 17.4 | 1.0 | 1.381 | 1.146 | 0.656 | %45.8 | 0.077 (-1.01) |
| P2_DIP_DONUS | 29 | 21.2 | 1.0 | -0.662 | -0.877 | 0.422 | %82.8 | -0.355 (-0.72) |
| SEKTOR_ROTASYONU | 638 | 16.7 | 1.0 | -0.387 | -0.388 | 0.464 | %61.9 | -0.29 (-0.05) |
| P4_HAZIRLIK | 789 | 17.1 | 1.0 | 0.689 | 0.586 | 0.613 | %39.7 | -0.209 (-2.17) |
| P3_HACIM_BEKLE | 387 | 16.5 | 1.0 | 0.989 | 0.841 | 0.634 | %44.7 | -0.363 (-3.45) |
| IC_STOP | 190 | 16.7 | 1.0 | -1.033 | -0.881 | 0.597 | %67.9 | 0.351 (4.06) |
| TASIMA | 49 | 17.5 | 1.0 | 2.561 | 2.547 | 0.766 | %36.7 | -0.179 (-0.7) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.378 (-1.36) | -0.38 (-1.21) | -0.364 (-1.11) | -0.387 (-1.92) |
| TUM_ASAGI | -0.023 (-1.16) | 0.046 (-1.09) | -0.11 (-1.26) | -0.204 (-1.43) |
| P3_SKOR_AL | -0.463 (-1.82) | -0.399 (-1.52) | -0.334 (-1.84) | -0.417 (-1.87) |
| ACIL_CIK | -1.32 (-1.3) | -1.212 (-1.25) | -1.547 (-1.42) | -1.649 (-1.56) |
| P3_RADAR | -0.353 (-0.59) | -0.323 (-0.49) | -0.409 (-0.65) | -0.445 (-0.99) |
| P2_ADAY | -0.023 (-0.47) | -0.037 (-0.65) | -0.192 (-0.81) | -0.149 (-0.84) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.357 (-0.92) | -0.396 (-1.49) | -0.279 (-0.96) | -0.337 (-1.2) |
| P4_HAZIRLIK | -0.372 (-1.31) | -0.376 (-1.22) | -0.406 (-1.8) | -0.414 (-2.36) |
| P3_HACIM_BEKLE | -0.661 (-3.34) | -0.673 (-3.41) | -0.612 (-3.09) | -0.582 (-3.05) |
| IC_STOP | 0.223 (0.75) | 0.267 (0.84) | 0.145 (0.5) | 0.051 (0.36) |
| TASIMA | -0.157 (0.03) | -0.169 (0.02) | -0.303 (-0.36) | 0.08 (0.27) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
