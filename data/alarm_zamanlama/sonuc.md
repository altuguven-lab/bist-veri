# Alarm tetikleme zamanlamasi teshisi

3594 / 3703 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-29).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 3270 | 15.9 | 1.0 | 0.829 | 0.646 | 0.595 | %44.3 | -0.159 (-2.5) |
| TUM_ASAGI | 324 | 16.25 | 1.0 | -0.448 | -0.363 | 0.55 | %62.0 | 0.169 (0.21) |
| P3_SKOR_AL | 388 | 15.8 | 1.0 | 1.834 | 1.466 | 0.691 | %28.1 | -0.091 (-2.19) |
| ACIL_CIK | 43 | 12.7 | 1.0 | 4.196 | 2.952 | 0.295 | %23.3 | -0.264 (-0.24) |
| P3_RADAR | 377 | 15.8 | 1.0 | 1.581 | 1.263 | 0.675 | %39.8 | -0.115 (-2.43) |
| P2_ADAY | 198 | 16.2 | 1.0 | 1.379 | 1.121 | 0.655 | %43.4 | 0.11 (-0.93) |
| P2_DIP_DONUS | 33 | 20.75 | 1.0 | -0.641 | -0.842 | 0.411 | %81.8 | -0.34 (-0.72) |
| SEKTOR_ROTASYONU | 743 | 15.7 | 1.0 | -0.32 | -0.352 | 0.463 | %62.0 | -0.274 (-0.08) |
| P4_HAZIRLIK | 932 | 16.3 | 1.0 | 0.716 | 0.575 | 0.598 | %38.9 | -0.128 (-1.93) |
| P3_HACIM_BEKLE | 518 | 15.65 | 1.0 | 0.984 | 0.788 | 0.614 | %43.1 | -0.233 (-3.03) |
| IC_STOP | 274 | 16.3 | 1.0 | -1.193 | -0.907 | 0.593 | %68.6 | 0.247 (3.72) |
| TASIMA | 75 | 15.8 | 1.0 | 2.728 | 2.371 | 0.754 | %37.3 | -0.057 (-0.57) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.393 (-1.61) | -0.386 (-1.45) | -0.363 (-1.28) | -0.399 (-2.18) |
| TUM_ASAGI | 0.05 (-1.16) | 0.097 (-1.08) | -0.028 (-1.27) | -0.097 (-1.43) |
| P3_SKOR_AL | -0.474 (-2.1) | -0.4 (-1.76) | -0.349 (-2.08) | -0.424 (-2.13) |
| ACIL_CIK | -1.517 (-1.48) | -1.279 (-1.27) | -1.749 (-1.68) | -2.019 (-2.03) |
| P3_RADAR | -0.418 (-0.61) | -0.392 (-0.52) | -0.424 (-0.59) | -0.476 (-1.03) |
| P2_ADAY | -0.005 (-0.56) | -0.015 (-0.74) | -0.196 (-0.97) | -0.156 (-1.0) |
| P2_DIP_DONUS | 0.488 (-0.18) | 0.529 (-0.15) | 0.597 (-0.17) | 0.196 (-0.65) |
| SEKTOR_ROTASYONU | -0.386 (-1.16) | -0.42 (-1.7) | -0.296 (-1.06) | -0.365 (-1.36) |
| P4_HAZIRLIK | -0.4 (-1.65) | -0.392 (-1.51) | -0.421 (-2.11) | -0.442 (-2.77) |
| P3_HACIM_BEKLE | -0.578 (-3.43) | -0.576 (-3.4) | -0.506 (-2.94) | -0.515 (-3.24) |
| IC_STOP | 0.273 (0.76) | 0.272 (0.76) | 0.206 (0.5) | 0.17 (0.59) |
| TASIMA | -0.029 (0.41) | -0.032 (0.4) | -0.027 (0.23) | 0.137 (0.69) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
