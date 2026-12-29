# Alarm tetikleme zamanlamasi teshisi

3480 / 3589 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-28).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 3170 | 16.2 | 1.0 | 0.789 | 0.612 | 0.597 | %45.4 | -0.211 (-2.74) |
| TUM_ASAGI | 310 | 16.25 | 1.0 | -0.328 | -0.258 | 0.548 | %60.6 | 0.23 (0.26) |
| P3_SKOR_AL | 368 | 16.7 | 1.0 | 1.805 | 1.439 | 0.695 | %29.3 | -0.164 (-2.39) |
| ACIL_CIK | 43 | 12.7 | 1.0 | 4.196 | 2.952 | 0.295 | %23.3 | -0.264 (-0.24) |
| P3_RADAR | 362 | 16.25 | 1.0 | 1.543 | 1.232 | 0.679 | %40.9 | -0.174 (-2.61) |
| P2_ADAY | 188 | 16.5 | 1.0 | 1.34 | 1.083 | 0.654 | %44.7 | 0.08 (-1.02) |
| P2_DIP_DONUS | 33 | 20.75 | 1.0 | -0.641 | -0.842 | 0.411 | %81.8 | -0.34 (-0.72) |
| SEKTOR_ROTASYONU | 743 | 15.7 | 1.0 | -0.32 | -0.352 | 0.463 | %62.0 | -0.274 (-0.08) |
| P4_HAZIRLIK | 907 | 16.4 | 1.0 | 0.701 | 0.565 | 0.605 | %40.0 | -0.19 (-2.27) |
| P3_HACIM_BEKLE | 495 | 15.8 | 1.0 | 0.937 | 0.749 | 0.619 | %44.4 | -0.315 (-3.74) |
| IC_STOP | 260 | 16.3 | 1.0 | -1.09 | -0.811 | 0.593 | %67.3 | 0.325 (4.59) |
| TASIMA | 69 | 15.8 | 1.0 | 2.638 | 2.279 | 0.766 | %39.1 | -0.232 (-0.96) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.38 (-1.54) | -0.377 (-1.38) | -0.354 (-1.23) | -0.394 (-2.13) |
| TUM_ASAGI | 0.051 (-1.16) | 0.109 (-1.08) | -0.031 (-1.27) | -0.103 (-1.44) |
| P3_SKOR_AL | -0.462 (-2.03) | -0.385 (-1.69) | -0.341 (-2.03) | -0.42 (-2.09) |
| ACIL_CIK | -1.517 (-1.48) | -1.279 (-1.27) | -1.749 (-1.68) | -2.019 (-2.03) |
| P3_RADAR | -0.378 (-0.54) | -0.353 (-0.45) | -0.398 (-0.54) | -0.454 (-0.98) |
| P2_ADAY | -0.015 (-0.57) | -0.026 (-0.76) | -0.209 (-0.99) | -0.17 (-1.02) |
| P2_DIP_DONUS | 0.488 (-0.18) | 0.529 (-0.15) | 0.597 (-0.17) | 0.196 (-0.65) |
| SEKTOR_ROTASYONU | -0.365 (-1.06) | -0.399 (-1.61) | -0.274 (-0.97) | -0.346 (-1.26) |
| P4_HAZIRLIK | -0.39 (-1.58) | -0.391 (-1.48) | -0.415 (-2.05) | -0.439 (-2.72) |
| P3_HACIM_BEKLE | -0.571 (-3.29) | -0.569 (-3.27) | -0.506 (-2.85) | -0.518 (-3.15) |
| IC_STOP | 0.283 (0.76) | 0.292 (0.81) | 0.21 (0.48) | 0.173 (0.57) |
| TASIMA | -0.158 (0.17) | -0.163 (0.17) | -0.163 (-0.02) | 0.031 (0.5) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
