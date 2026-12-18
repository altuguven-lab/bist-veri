# Alarm tetikleme zamanlamasi teshisi

3051 / 3160 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-18).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2795 | 16.9 | 1.0 | 0.786 | 0.642 | 0.603 | %45.0 | -0.205 (-2.53) |
| TUM_ASAGI | 256 | 16.45 | 1.0 | -0.164 | -0.181 | 0.539 | %60.2 | 0.183 (0.15) |
| P3_SKOR_AL | 350 | 17.2 | 1.0 | 1.818 | 1.47 | 0.7 | %30.0 | -0.168 (-2.17) |
| ACIL_CIK | 41 | 12.4 | 1.0 | 4.124 | 3.083 | 0.28 | %24.4 | -0.345 (-0.37) |
| P3_RADAR | 327 | 17.4 | 1.0 | 1.532 | 1.266 | 0.681 | %40.7 | -0.135 (-2.32) |
| P2_ADAY | 177 | 16.9 | 1.0 | 1.359 | 1.122 | 0.656 | %46.9 | 0.079 (-0.99) |
| P2_DIP_DONUS | 29 | 21.2 | 1.0 | -0.662 | -0.877 | 0.422 | %82.8 | -0.355 (-0.72) |
| SEKTOR_ROTASYONU | 639 | 16.65 | 1.0 | -0.385 | -0.387 | 0.464 | %61.8 | -0.288 (0.02) |
| P4_HAZIRLIK | 810 | 17.1 | 1.0 | 0.686 | 0.579 | 0.61 | %39.4 | -0.185 (-2.07) |
| P3_HACIM_BEKLE | 406 | 16.35 | 1.0 | 0.962 | 0.813 | 0.628 | %43.6 | -0.325 (-3.24) |
| IC_STOP | 208 | 16.5 | 1.0 | -1.018 | -0.85 | 0.594 | %67.8 | 0.301 (3.89) |
| TASIMA | 53 | 17.5 | 1.0 | 2.526 | 2.489 | 0.765 | %37.7 | -0.111 (-0.55) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.383 (-1.41) | -0.384 (-1.26) | -0.362 (-1.14) | -0.391 (-1.97) |
| TUM_ASAGI | 0.001 (-1.15) | 0.056 (-1.09) | -0.066 (-1.25) | -0.141 (-1.41) |
| P3_SKOR_AL | -0.465 (-1.86) | -0.401 (-1.55) | -0.338 (-1.88) | -0.423 (-1.93) |
| ACIL_CIK | -1.32 (-1.3) | -1.212 (-1.25) | -1.547 (-1.42) | -1.649 (-1.56) |
| P3_RADAR | -0.367 (-0.65) | -0.337 (-0.55) | -0.414 (-0.68) | -0.453 (-1.04) |
| P2_ADAY | 0.0 (-0.43) | -0.012 (-0.61) | -0.182 (-0.8) | -0.137 (-0.82) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.352 (-0.94) | -0.39 (-1.51) | -0.266 (-0.94) | -0.329 (-1.21) |
| P4_HAZIRLIK | -0.38 (-1.37) | -0.383 (-1.27) | -0.405 (-1.84) | -0.419 (-2.42) |
| P3_HACIM_BEKLE | -0.678 (-3.55) | -0.689 (-3.61) | -0.617 (-3.24) | -0.598 (-3.23) |
| IC_STOP | 0.236 (0.82) | 0.265 (0.89) | 0.183 (0.61) | 0.113 (0.53) |
| TASIMA | -0.163 (0.01) | -0.173 (-0.0) | -0.299 (-0.38) | 0.014 (0.23) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
