# Alarm tetikleme zamanlamasi teshisi

3383 / 3492 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-24).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 3084 | 16.4 | 1.0 | 0.81 | 0.628 | 0.6 | %44.9 | -0.212 (-2.69) |
| TUM_ASAGI | 299 | 16.4 | 1.0 | -0.324 | -0.248 | 0.545 | %60.9 | 0.226 (0.23) |
| P3_SKOR_AL | 367 | 16.7 | 1.0 | 1.806 | 1.44 | 0.694 | %29.4 | -0.16 (-2.23) |
| ACIL_CIK | 43 | 12.7 | 1.0 | 4.196 | 2.952 | 0.295 | %23.3 | -0.264 (-0.24) |
| P3_RADAR | 360 | 16.3 | 1.0 | 1.551 | 1.239 | 0.68 | %40.8 | -0.172 (-2.54) |
| P2_ADAY | 185 | 16.6 | 1.0 | 1.356 | 1.097 | 0.654 | %45.4 | 0.084 (-0.94) |
| P2_DIP_DONUS | 32 | 20.8 | 1.0 | -0.63 | -0.836 | 0.418 | %84.4 | -0.383 (-0.9) |
| SEKTOR_ROTASYONU | 700 | 16.3 | 1.0 | -0.331 | -0.365 | 0.464 | %60.9 | -0.283 (-0.06) |
| P4_HAZIRLIK | 890 | 16.6 | 1.0 | 0.709 | 0.569 | 0.605 | %39.8 | -0.189 (-2.22) |
| P3_HACIM_BEKLE | 476 | 16.15 | 1.0 | 0.965 | 0.772 | 0.619 | %44.1 | -0.316 (-3.55) |
| IC_STOP | 249 | 16.4 | 1.0 | -1.119 | -0.824 | 0.591 | %67.9 | 0.324 (4.38) |
| TASIMA | 69 | 15.8 | 1.0 | 2.638 | 2.279 | 0.766 | %39.1 | -0.232 (-0.96) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.4 (-1.59) | -0.398 (-1.43) | -0.377 (-1.3) | -0.405 (-2.14) |
| TUM_ASAGI | 0.181 (-1.07) | 0.247 (-0.99) | 0.106 (-1.17) | 0.022 (-1.34) |
| P3_SKOR_AL | -0.444 (-1.85) | -0.367 (-1.5) | -0.325 (-1.84) | -0.404 (-1.9) |
| ACIL_CIK | -1.456 (-1.45) | -1.212 (-1.25) | -1.679 (-1.58) | -1.758 (-1.71) |
| P3_RADAR | -0.428 (-0.94) | -0.404 (-0.85) | -0.455 (-0.94) | -0.488 (-1.29) |
| P2_ADAY | -0.015 (-0.57) | -0.026 (-0.76) | -0.209 (-0.99) | -0.17 (-1.02) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.38 (-1.04) | -0.416 (-1.59) | -0.283 (-0.95) | -0.342 (-1.19) |
| P4_HAZIRLIK | -0.402 (-1.53) | -0.405 (-1.43) | -0.434 (-2.02) | -0.451 (-2.65) |
| P3_HACIM_BEKLE | -0.625 (-3.8) | -0.626 (-3.78) | -0.566 (-3.38) | -0.558 (-3.43) |
| IC_STOP | 0.432 (1.48) | 0.447 (1.55) | 0.366 (1.2) | 0.28 (1.08) |
| TASIMA | -0.301 (-0.17) | -0.305 (-0.18) | -0.308 (-0.42) | -0.071 (0.27) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
