# Alarm tetikleme zamanlamasi teshisi

2113 / 2222 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-09).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 1927 | 17.4 | 1.0 | 0.809 | 0.646 | 0.606 | %46.3 | -0.283 (-2.36) |
| TUM_ASAGI | 186 | 17.3 | 1.0 | -0.185 | -0.158 | 0.549 | %60.2 | 0.374 (3.17) |
| P3_SKOR_AL | 268 | 16.7 | 1.0 | 1.865 | 1.53 | 0.679 | %28.7 | -0.133 (-1.99) |
| ACIL_CIK | 32 | 11.3 | 1.0 | 3.959 | 3.109 | 0.321 | %18.8 | 0.194 (1.4) |
| P3_RADAR | 202 | 17.8 | 1.0 | 1.599 | 1.292 | 0.659 | %36.1 | -0.11 (-1.34) |
| P2_ADAY | 106 | 17.7 | 1.0 | 1.435 | 1.226 | 0.666 | %49.1 | -0.003 (-1.58) |
| P2_DIP_DONUS | 22 | 21.6 | 1.0 | -0.613 | -0.897 | 0.429 | %86.4 | -0.431 (-0.46) |
| SEKTOR_ROTASYONU | 474 | 17.1 | 1.0 | -0.363 | -0.439 | 0.472 | %64.3 | -0.351 (-0.0) |
| P4_HAZIRLIK | 529 | 17.3 | 1.0 | 0.712 | 0.591 | 0.624 | %41.6 | -0.309 (-1.83) |
| P3_HACIM_BEKLE | 287 | 17.3 | 1.0 | 1.018 | 0.87 | 0.654 | %46.3 | -0.471 (-4.13) |
| IC_STOP | 147 | 17.7 | 1.0 | -1.101 | -0.903 | 0.604 | %70.1 | 0.443 (4.69) |
| TASIMA | 36 | 17.55 | 1.0 | 2.691 | 2.813 | 0.775 | %36.1 | -0.26 (-1.68) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.285 (-0.35) | -0.281 (-0.02) | -0.258 (0.01) | -0.314 (-0.96) |
| TUM_ASAGI | -0.01 (-1.04) | 0.068 (-0.98) | -0.193 (-1.56) | -0.265 (-1.61) |
| P3_SKOR_AL | -0.228 (-0.96) | -0.164 (-0.86) | -0.101 (-0.66) | -0.224 (-0.93) |
| ACIL_CIK | -1.281 (-1.14) | -1.157 (-1.1) | -2.029 (-1.63) | -2.018 (-1.64) |
| P3_RADAR | -0.229 (-0.85) | -0.201 (-0.82) | -0.305 (-1.0) | -0.401 (-1.52) |
| P2_ADAY | 0.065 (-0.38) | 0.026 (-0.59) | -0.06 (-0.46) | -0.031 (-0.59) |
| P2_DIP_DONUS | 1.345 (0.32) | 1.358 (0.33) | 1.628 (0.44) | 1.203 (0.17) |
| SEKTOR_ROTASYONU | -0.261 (0.27) | -0.284 (-0.12) | -0.179 (0.08) | -0.267 (-0.24) |
| P4_HAZIRLIK | -0.286 (-0.66) | -0.284 (-0.01) | -0.313 (-0.95) | -0.347 (-1.63) |
| P3_HACIM_BEKLE | -0.7 (-3.94) | -0.71 (-3.96) | -0.659 (-3.55) | -0.645 (-3.45) |
| IC_STOP | 0.189 (0.44) | 0.239 (0.54) | 0.098 (0.3) | 0.006 (0.13) |
| TASIMA | -0.404 (-0.78) | -0.422 (-0.81) | -0.356 (-0.62) | -0.106 (-0.24) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
