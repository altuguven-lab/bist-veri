# Alarm tetikleme zamanlamasi teshisi

2714 / 2823 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-14).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2506 | 17.0 | 1.0 | 0.785 | 0.647 | 0.604 | %45.7 | -0.216 (-2.47) |
| TUM_ASAGI | 208 | 17.15 | 1.0 | -0.016 | -0.097 | 0.537 | %59.1 | 0.23 (0.12) |
| P3_SKOR_AL | 324 | 16.0 | 1.0 | 1.827 | 1.475 | 0.689 | %29.3 | -0.151 (-1.88) |
| ACIL_CIK | 40 | 11.6 | 1.0 | 4.252 | 3.153 | 0.285 | %22.5 | -0.355 (-0.37) |
| P3_RADAR | 301 | 17.5 | 1.0 | 1.542 | 1.276 | 0.681 | %42.2 | -0.146 (-2.16) |
| P2_ADAY | 158 | 17.4 | 1.0 | 1.393 | 1.16 | 0.659 | %46.8 | 0.06 (-0.99) |
| P2_DIP_DONUS | 29 | 21.2 | 1.0 | -0.662 | -0.877 | 0.422 | %82.8 | -0.355 (-0.72) |
| SEKTOR_ROTASYONU | 592 | 16.9 | 1.0 | -0.385 | -0.38 | 0.465 | %61.8 | -0.271 (0.01) |
| P4_HAZIRLIK | 723 | 17.2 | 1.0 | 0.683 | 0.586 | 0.618 | %40.1 | -0.209 (-2.05) |
| P3_HACIM_BEKLE | 336 | 16.85 | 1.0 | 0.995 | 0.857 | 0.641 | %45.8 | -0.382 (-3.39) |
| IC_STOP | 161 | 17.4 | 1.0 | -1.082 | -0.933 | 0.605 | %68.9 | 0.396 (4.23) |
| TASIMA | 39 | 17.6 | 1.0 | 2.67 | 2.704 | 0.753 | %33.3 | -0.082 (-0.1) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.371 (-1.22) | -0.37 (-1.05) | -0.359 (-0.99) | -0.377 (-1.79) |
| TUM_ASAGI | -0.062 (-1.19) | 0.01 (-1.12) | -0.154 (-1.29) | -0.246 (-1.46) |
| P3_SKOR_AL | -0.379 (-1.44) | -0.314 (-1.33) | -0.29 (-1.5) | -0.374 (-1.57) |
| ACIL_CIK | -1.32 (-1.3) | -1.212 (-1.25) | -1.547 (-1.42) | -1.649 (-1.56) |
| P3_RADAR | -0.306 (-0.41) | -0.272 (-0.31) | -0.369 (-0.47) | -0.398 (-0.81) |
| P2_ADAY | -0.103 (-0.52) | -0.141 (-0.73) | -0.29 (-0.86) | -0.221 (-0.88) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.368 (-0.92) | -0.403 (-1.47) | -0.279 (-0.94) | -0.334 (-1.16) |
| P4_HAZIRLIK | -0.366 (-1.21) | -0.365 (-1.1) | -0.405 (-1.71) | -0.409 (-2.26) |
| P3_HACIM_BEKLE | -0.705 (-3.05) | -0.713 (-3.1) | -0.647 (-2.85) | -0.601 (-2.76) |
| IC_STOP | 0.195 (0.62) | 0.242 (0.72) | 0.111 (0.36) | 0.02 (0.23) |
| TASIMA | -0.347 (-0.45) | -0.364 (-0.47) | -0.341 (-0.39) | 0.049 (0.19) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
