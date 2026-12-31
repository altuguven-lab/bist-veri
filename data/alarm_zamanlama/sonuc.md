# Alarm tetikleme zamanlamasi teshisi

3692 / 3801 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-30).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 3347 | 15.75 | 1.0 | 0.828 | 0.64 | 0.592 | %44.7 | -0.153 (-2.49) |
| TUM_ASAGI | 345 | 15.8 | 1.0 | -0.466 | -0.367 | 0.539 | %62.3 | 0.15 (0.2) |
| P3_SKOR_AL | 397 | 15.45 | 1.0 | 1.816 | 1.446 | 0.685 | %28.5 | -0.081 (-2.14) |
| ACIL_CIK | 43 | 12.7 | 1.0 | 4.196 | 2.952 | 0.295 | %23.3 | -0.264 (-0.24) |
| P3_RADAR | 389 | 15.3 | 1.0 | 1.574 | 1.25 | 0.669 | %40.4 | -0.11 (-2.42) |
| P2_ADAY | 204 | 16.2 | 1.0 | 1.35 | 1.085 | 0.651 | %44.6 | 0.098 (-0.96) |
| P2_DIP_DONUS | 33 | 20.75 | 1.0 | -0.641 | -0.842 | 0.411 | %81.8 | -0.34 (-0.72) |
| SEKTOR_ROTASYONU | 743 | 15.7 | 1.0 | -0.32 | -0.352 | 0.463 | %62.0 | -0.274 (-0.08) |
| P4_HAZIRLIK | 955 | 16.1 | 1.0 | 0.71 | 0.564 | 0.593 | %39.4 | -0.122 (-1.92) |
| P3_HACIM_BEKLE | 538 | 15.3 | 1.0 | 0.969 | 0.771 | 0.606 | %44.1 | -0.218 (-2.97) |
| IC_STOP | 295 | 15.8 | 1.0 | -1.161 | -0.873 | 0.578 | %68.5 | 0.22 (3.64) |
| TASIMA | 82 | 14.6 | 1.0 | 2.621 | 2.26 | 0.745 | %39.0 | -0.055 (-0.57) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.392 (-1.65) | -0.386 (-1.48) | -0.363 (-1.32) | -0.397 (-2.21) |
| TUM_ASAGI | 0.054 (-1.15) | 0.1 (-1.07) | -0.021 (-1.26) | -0.088 (-1.42) |
| P3_SKOR_AL | -0.474 (-2.1) | -0.4 (-1.76) | -0.349 (-2.08) | -0.424 (-2.13) |
| ACIL_CIK | -1.517 (-1.48) | -1.279 (-1.27) | -1.749 (-1.68) | -2.019 (-2.03) |
| P3_RADAR | -0.434 (-0.75) | -0.407 (-0.66) | -0.437 (-0.71) | -0.488 (-1.15) |
| P2_ADAY | 0.044 (-0.36) | 0.037 (-0.52) | -0.147 (-0.76) | -0.105 (-0.77) |
| P2_DIP_DONUS | 0.501 (-0.14) | 0.541 (-0.11) | 0.574 (-0.18) | 0.196 (-0.64) |
| SEKTOR_ROTASYONU | -0.386 (-1.19) | -0.418 (-1.73) | -0.298 (-1.1) | -0.36 (-1.38) |
| P4_HAZIRLIK | -0.406 (-1.73) | -0.398 (-1.6) | -0.428 (-2.21) | -0.448 (-2.88) |
| P3_HACIM_BEKLE | -0.572 (-3.5) | -0.57 (-3.47) | -0.502 (-3.01) | -0.509 (-3.3) |
| IC_STOP | 0.274 (0.82) | 0.273 (0.81) | 0.21 (0.56) | 0.177 (0.68) |
| TASIMA | -0.029 (0.41) | -0.031 (0.4) | -0.027 (0.23) | 0.137 (0.69) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
