# Alarm tetikleme zamanlamasi teshisi

2792 / 2901 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-15).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2574 | 16.9 | 1.0 | 0.776 | 0.647 | 0.602 | %45.1 | -0.195 (-2.39) |
| TUM_ASAGI | 218 | 16.85 | 1.0 | 0.008 | -0.071 | 0.529 | %59.6 | 0.178 (0.08) |
| P3_SKOR_AL | 328 | 16.4 | 1.0 | 1.817 | 1.472 | 0.689 | %29.3 | -0.149 (-1.88) |
| ACIL_CIK | 40 | 11.6 | 1.0 | 4.252 | 3.153 | 0.285 | %22.5 | -0.355 (-0.37) |
| P3_RADAR | 305 | 17.5 | 1.0 | 1.535 | 1.278 | 0.683 | %42.0 | -0.15 (-2.22) |
| P2_ADAY | 162 | 17.4 | 1.0 | 1.378 | 1.156 | 0.657 | %46.3 | 0.073 (-0.91) |
| P2_DIP_DONUS | 29 | 21.2 | 1.0 | -0.662 | -0.877 | 0.422 | %82.8 | -0.355 (-0.72) |
| SEKTOR_ROTASYONU | 611 | 16.7 | 1.0 | -0.384 | -0.375 | 0.461 | %60.9 | -0.229 (0.12) |
| P4_HAZIRLIK | 742 | 17.2 | 1.0 | 0.672 | 0.584 | 0.614 | %39.5 | -0.187 (-1.96) |
| P3_HACIM_BEKLE | 349 | 16.4 | 1.0 | 0.991 | 0.866 | 0.639 | %44.4 | -0.353 (-3.19) |
| IC_STOP | 171 | 17.3 | 1.0 | -0.989 | -0.851 | 0.59 | %69.0 | 0.32 (3.45) |
| TASIMA | 44 | 17.8 | 1.0 | 2.575 | 2.596 | 0.761 | %36.4 | -0.071 (-0.1) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.371 (-1.26) | -0.37 (-1.09) | -0.357 (-1.02) | -0.385 (-1.84) |
| TUM_ASAGI | -0.031 (-1.16) | 0.04 (-1.09) | -0.135 (-1.27) | -0.227 (-1.44) |
| P3_SKOR_AL | -0.428 (-1.54) | -0.365 (-1.43) | -0.316 (-1.57) | -0.406 (-1.65) |
| ACIL_CIK | -1.32 (-1.3) | -1.212 (-1.25) | -1.547 (-1.42) | -1.649 (-1.56) |
| P3_RADAR | -0.297 (-0.41) | -0.263 (-0.3) | -0.359 (-0.47) | -0.397 (-0.82) |
| P2_ADAY | -0.069 (-0.5) | -0.102 (-0.7) | -0.228 (-0.81) | -0.191 (-0.86) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.346 (-0.88) | -0.378 (-1.43) | -0.259 (-0.9) | -0.323 (-1.15) |
| P4_HAZIRLIK | -0.374 (-1.26) | -0.374 (-1.15) | -0.419 (-1.79) | -0.433 (-2.38) |
| P3_HACIM_BEKLE | -0.698 (-3.19) | -0.706 (-3.23) | -0.635 (-2.95) | -0.602 (-2.89) |
| IC_STOP | 0.227 (0.83) | 0.273 (0.93) | 0.128 (0.48) | 0.035 (0.32) |
| TASIMA | -0.259 (-0.13) | -0.272 (-0.14) | -0.318 (-0.33) | 0.068 (0.26) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
