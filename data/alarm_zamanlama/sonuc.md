# Alarm tetikleme zamanlamasi teshisi

1989 / 2098 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-07).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 1811 | 17.5 | 1.0 | 0.82 | 0.653 | 0.607 | %47.2 | -0.319 (-2.44) |
| TUM_ASAGI | 178 | 17.15 | 1.0 | -0.148 | -0.094 | 0.542 | %60.1 | 0.395 (3.09) |
| P3_SKOR_AL | 262 | 16.7 | 1.0 | 1.864 | 1.51 | 0.678 | %29.0 | -0.145 (-2.05) |
| ACIL_CIK | 31 | 10.2 | 1.0 | 3.946 | 3.209 | 0.299 | %19.4 | 0.126 (1.14) |
| P3_RADAR | 196 | 17.55 | 1.0 | 1.583 | 1.256 | 0.655 | %37.2 | -0.112 (-1.33) |
| P2_ADAY | 102 | 18.8 | 1.0 | 1.455 | 1.224 | 0.665 | %49.0 | -0.037 (-1.75) |
| P2_DIP_DONUS | 22 | 21.6 | 1.0 | -0.613 | -0.897 | 0.429 | %86.4 | -0.431 (-0.46) |
| SEKTOR_ROTASYONU | 439 | 16.9 | 1.0 | -0.374 | -0.443 | 0.471 | %66.5 | -0.406 (-0.19) |
| P4_HAZIRLIK | 489 | 17.45 | 1.0 | 0.726 | 0.608 | 0.628 | %41.9 | -0.356 (-1.91) |
| P3_HACIM_BEKLE | 265 | 17.5 | 1.0 | 1.014 | 0.875 | 0.657 | %47.5 | -0.521 (-4.4) |
| IC_STOP | 140 | 17.5 | 1.0 | -1.067 | -0.859 | 0.602 | %70.0 | 0.487 (5.49) |
| TASIMA | 33 | 18.0 | 1.0 | 2.665 | 2.785 | 0.779 | %39.4 | -0.345 (-2.06) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.22 (-0.12) | -0.214 (0.24) | -0.179 (0.29) | -0.244 (-0.71) |
| TUM_ASAGI | -0.117 (-1.14) | -0.037 (-1.07) | -0.322 (-1.65) | -0.373 (-1.68) |
| P3_SKOR_AL | -0.212 (-0.63) | -0.148 (-0.54) | -0.086 (-0.33) | -0.211 (-0.63) |
| ACIL_CIK | -1.391 (-1.2) | -1.274 (-1.16) | -2.151 (-1.69) | -2.14 (-1.69) |
| P3_RADAR | -0.196 (-0.79) | -0.165 (-0.76) | -0.273 (-0.93) | -0.372 (-1.46) |
| P2_ADAY | 0.077 (-0.33) | 0.038 (-0.54) | -0.043 (-0.37) | -0.01 (-0.49) |
| P2_DIP_DONUS | 1.345 (0.32) | 1.358 (0.33) | 1.628 (0.44) | 1.203 (0.17) |
| SEKTOR_ROTASYONU | -0.129 (0.58) | -0.151 (0.19) | -0.039 (0.39) | -0.142 (0.07) |
| P4_HAZIRLIK | -0.245 (-0.49) | -0.243 (0.19) | -0.252 (-0.7) | -0.296 (-1.36) |
| P3_HACIM_BEKLE | -0.642 (-3.4) | -0.643 (-3.37) | -0.553 (-3.0) | -0.536 (-2.92) |
| IC_STOP | 0.084 (-0.23) | 0.135 (-0.12) | -0.029 (-0.27) | -0.095 (-0.33) |
| TASIMA | -0.235 (0.01) | -0.254 (-0.04) | -0.189 (0.28) | -0.066 (0.5) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
