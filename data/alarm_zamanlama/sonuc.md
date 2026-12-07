# Alarm tetikleme zamanlamasi teshisi

1956 / 2065 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-04).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 1781 | 17.5 | 1.0 | 0.846 | 0.67 | 0.607 | %46.7 | -0.309 (-2.34) |
| TUM_ASAGI | 175 | 17.3 | 1.0 | -0.158 | -0.105 | 0.541 | %60.6 | 0.383 (2.94) |
| P3_SKOR_AL | 262 | 16.7 | 1.0 | 1.864 | 1.51 | 0.678 | %29.0 | -0.145 (-2.05) |
| ACIL_CIK | 31 | 10.2 | 1.0 | 3.946 | 3.209 | 0.299 | %19.4 | 0.126 (1.14) |
| P3_RADAR | 195 | 17.6 | 1.0 | 1.593 | 1.263 | 0.656 | %36.9 | -0.112 (-1.32) |
| P2_ADAY | 100 | 18.8 | 1.0 | 1.466 | 1.225 | 0.662 | %48.0 | -0.006 (-1.53) |
| P2_DIP_DONUS | 22 | 21.6 | 1.0 | -0.613 | -0.897 | 0.429 | %86.4 | -0.431 (-0.46) |
| SEKTOR_ROTASYONU | 425 | 16.9 | 1.0 | -0.342 | -0.422 | 0.468 | %65.6 | -0.384 (-0.06) |
| P4_HAZIRLIK | 484 | 17.4 | 1.0 | 0.739 | 0.614 | 0.627 | %41.7 | -0.353 (-1.82) |
| P3_HACIM_BEKLE | 258 | 17.55 | 1.0 | 1.047 | 0.899 | 0.657 | %47.3 | -0.52 (-4.21) |
| IC_STOP | 137 | 17.8 | 1.0 | -1.1 | -0.889 | 0.602 | %70.8 | 0.473 (5.16) |
| TASIMA | 32 | 17.75 | 1.0 | 2.743 | 2.86 | 0.779 | %37.5 | -0.337 (-1.83) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.177 (-0.01) | -0.167 (0.37) | -0.125 (0.43) | -0.191 (-0.57) |
| TUM_ASAGI | -0.095 (-1.12) | -0.011 (-1.06) | -0.309 (-1.64) | -0.369 (-1.67) |
| P3_SKOR_AL | -0.16 (-0.48) | -0.094 (-0.39) | -0.038 (-0.18) | -0.166 (-0.49) |
| ACIL_CIK | -1.391 (-1.2) | -1.274 (-1.16) | -2.151 (-1.69) | -2.14 (-1.69) |
| P3_RADAR | -0.146 (-0.71) | -0.112 (-0.67) | -0.212 (-0.83) | -0.308 (-1.35) |
| P2_ADAY | 0.12 (-0.27) | 0.087 (-0.47) | -0.017 (-0.33) | 0.012 (-0.46) |
| P2_DIP_DONUS | 1.727 (0.7) | 1.739 (0.71) | 2.013 (0.82) | 1.574 (0.59) |
| SEKTOR_ROTASYONU | -0.07 (0.76) | -0.091 (0.36) | 0.034 (0.6) | -0.074 (0.29) |
| P4_HAZIRLIK | -0.243 (-0.46) | -0.236 (0.24) | -0.238 (-0.63) | -0.279 (-1.27) |
| P3_HACIM_BEKLE | -0.616 (-3.12) | -0.611 (-3.09) | -0.496 (-2.69) | -0.47 (-2.6) |
| IC_STOP | 0.125 (-0.1) | 0.18 (0.01) | 0.006 (-0.15) | -0.074 (-0.24) |
| TASIMA | -0.178 (0.23) | -0.202 (0.17) | -0.097 (0.67) | 0.046 (0.94) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
