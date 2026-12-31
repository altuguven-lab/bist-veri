# Alarm tetikleme zamanlamasi teshisi

3692 / 3878 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-30).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 3347 | 15.75 | 1.0 | 0.828 | 0.64 | 0.592 | %44.7 | -0.153 (-2.49) |
| TUM_ASAGI | 345 | 15.8 | 1.0 | -0.466 | -0.367 | 0.539 | %62.3 | 0.15 (0.2) |
| P3_SKOR_AL | 397 | 15.45 | 1.0 | 1.816 | 1.445 | 0.685 | %28.5 | -0.081 (-2.14) |
| ACIL_CIK | 43 | 12.7 | 1.0 | 4.196 | 2.952 | 0.295 | %23.3 | -0.264 (-0.24) |
| P3_RADAR | 389 | 15.3 | 1.0 | 1.574 | 1.25 | 0.669 | %40.4 | -0.11 (-2.42) |
| P2_ADAY | 204 | 16.2 | 1.0 | 1.35 | 1.085 | 0.651 | %44.6 | 0.098 (-0.96) |
| P2_DIP_DONUS | 33 | 20.75 | 1.0 | -0.641 | -0.842 | 0.411 | %81.8 | -0.34 (-0.72) |
| SEKTOR_ROTASYONU | 743 | 15.7 | 1.0 | -0.32 | -0.352 | 0.463 | %62.0 | -0.274 (-0.08) |
| P4_HAZIRLIK | 955 | 16.1 | 1.0 | 0.71 | 0.564 | 0.593 | %39.4 | -0.122 (-1.92) |
| P3_HACIM_BEKLE | 538 | 15.3 | 1.0 | 0.969 | 0.77 | 0.606 | %44.1 | -0.218 (-2.97) |
| IC_STOP | 295 | 15.8 | 1.0 | -1.161 | -0.873 | 0.578 | %68.5 | 0.22 (3.64) |
| TASIMA | 82 | 14.6 | 1.0 | 2.621 | 2.259 | 0.745 | %39.0 | -0.055 (-0.57) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.395 (-1.7) | -0.388 (-1.53) | -0.364 (-1.36) | -0.401 (-2.28) |
| TUM_ASAGI | 0.051 (-1.15) | 0.096 (-1.08) | -0.024 (-1.26) | -0.094 (-1.43) |
| P3_SKOR_AL | -0.468 (-1.96) | -0.394 (-1.63) | -0.34 (-1.83) | -0.415 (-1.89) |
| ACIL_CIK | -1.517 (-1.48) | -1.279 (-1.27) | -1.749 (-1.68) | -2.019 (-2.03) |
| P3_RADAR | -0.434 (-0.75) | -0.407 (-0.66) | -0.437 (-0.71) | -0.488 (-1.15) |
| P2_ADAY | 0.056 (-0.26) | 0.05 (-0.42) | -0.131 (-0.63) | -0.09 (-0.64) |
| P2_DIP_DONUS | 0.501 (-0.14) | 0.541 (-0.11) | 0.574 (-0.18) | 0.196 (-0.64) |
| SEKTOR_ROTASYONU | -0.407 (-1.28) | -0.439 (-1.82) | -0.319 (-1.19) | -0.385 (-1.49) |
| P4_HAZIRLIK | -0.404 (-1.75) | -0.394 (-1.59) | -0.424 (-2.21) | -0.447 (-2.92) |
| P3_HACIM_BEKLE | -0.57 (-3.57) | -0.564 (-3.4) | -0.497 (-3.01) | -0.509 (-3.38) |
| IC_STOP | 0.265 (0.81) | 0.263 (0.8) | 0.2 (0.54) | 0.162 (0.62) |
| TASIMA | -0.029 (0.41) | -0.031 (0.4) | -0.027 (0.23) | 0.137 (0.69) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
