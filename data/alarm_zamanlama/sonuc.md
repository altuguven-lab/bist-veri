# Alarm tetikleme zamanlamasi teshisi

2041 / 2150 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-08).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 1862 | 17.4 | 1.0 | 0.802 | 0.624 | 0.607 | %47.2 | -0.315 (-2.47) |
| TUM_ASAGI | 179 | 17.0 | 1.0 | -0.153 | -0.095 | 0.543 | %59.8 | 0.399 (3.23) |
| P3_SKOR_AL | 262 | 16.7 | 1.0 | 1.864 | 1.51 | 0.678 | %29.0 | -0.145 (-2.05) |
| ACIL_CIK | 31 | 10.2 | 1.0 | 3.946 | 3.209 | 0.299 | %19.4 | 0.126 (1.14) |
| P3_RADAR | 197 | 17.6 | 1.0 | 1.582 | 1.258 | 0.655 | %37.1 | -0.112 (-1.34) |
| P2_ADAY | 102 | 18.8 | 1.0 | 1.455 | 1.224 | 0.665 | %49.0 | -0.037 (-1.75) |
| P2_DIP_DONUS | 22 | 21.6 | 1.0 | -0.613 | -0.897 | 0.429 | %86.4 | -0.431 (-0.46) |
| SEKTOR_ROTASYONU | 465 | 16.9 | 1.0 | -0.37 | -0.452 | 0.474 | %65.6 | -0.392 (-0.2) |
| P4_HAZIRLIK | 505 | 17.4 | 1.0 | 0.718 | 0.58 | 0.629 | %42.0 | -0.347 (-1.92) |
| P3_HACIM_BEKLE | 273 | 17.4 | 1.0 | 1.012 | 0.843 | 0.658 | %47.6 | -0.518 (-4.53) |
| IC_STOP | 141 | 17.3 | 1.0 | -1.067 | -0.854 | 0.603 | %69.5 | 0.49 (5.84) |
| TASIMA | 33 | 18.0 | 1.0 | 2.665 | 2.783 | 0.779 | %39.4 | -0.345 (-2.06) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.256 (-0.24) | -0.251 (0.1) | -0.227 (0.13) | -0.289 (-0.85) |
| TUM_ASAGI | -0.022 (-1.1) | 0.057 (-1.03) | -0.203 (-1.61) | -0.273 (-1.64) |
| P3_SKOR_AL | -0.221 (-0.82) | -0.158 (-0.72) | -0.095 (-0.53) | -0.22 (-0.82) |
| ACIL_CIK | -1.281 (-1.14) | -1.157 (-1.1) | -2.029 (-1.63) | -2.018 (-1.64) |
| P3_RADAR | -0.253 (-0.94) | -0.226 (-0.92) | -0.327 (-1.08) | -0.426 (-1.61) |
| P2_ADAY | 0.065 (-0.38) | 0.026 (-0.59) | -0.06 (-0.46) | -0.031 (-0.59) |
| P2_DIP_DONUS | 1.345 (0.32) | 1.358 (0.33) | 1.628 (0.44) | 1.203 (0.17) |
| SEKTOR_ROTASYONU | -0.192 (0.44) | -0.215 (0.05) | -0.117 (0.22) | -0.215 (-0.1) |
| P4_HAZIRLIK | -0.258 (-0.56) | -0.255 (0.11) | -0.281 (-0.83) | -0.322 (-1.51) |
| P3_HACIM_BEKLE | -0.701 (-3.74) | -0.703 (-3.71) | -0.645 (-3.31) | -0.634 (-3.22) |
| IC_STOP | 0.176 (0.06) | 0.225 (0.16) | 0.088 (0.03) | -0.002 (-0.09) |
| TASIMA | -0.19 (0.11) | -0.208 (0.06) | -0.112 (0.51) | 0.147 (1.02) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
