# Alarm tetikleme zamanlamasi teshisi

3792 / 3917 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-31).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 3424 | 15.5 | 1.0 | 0.83 | 0.642 | 0.59 | %44.2 | -0.13 (-2.38) |
| TUM_ASAGI | 368 | 14.95 | 1.0 | -0.497 | -0.395 | 0.535 | %63.6 | 0.068 (0.15) |
| P3_SKOR_AL | 414 | 14.8 | 1.0 | 1.785 | 1.416 | 0.676 | %28.0 | -0.038 (-2.0) |
| ACIL_CIK | 43 | 12.7 | 1.0 | 4.196 | 2.952 | 0.295 | %23.3 | -0.264 (-0.24) |
| P3_RADAR | 401 | 15.3 | 1.0 | 1.548 | 1.231 | 0.665 | %40.4 | -0.087 (-2.33) |
| P2_ADAY | 213 | 15.55 | 1.0 | 1.32 | 1.059 | 0.645 | %43.2 | 0.099 (-0.94) |
| P2_DIP_DONUS | 34 | 20.7 | 1.0 | -0.653 | -0.858 | 0.404 | %82.4 | -0.287 (-0.48) |
| SEKTOR_ROTASYONU | 740 | 15.7 | 1.0 | -0.331 | -0.362 | 0.463 | %61.9 | -0.275 (-0.08) |
| P4_HAZIRLIK | 970 | 15.9 | 1.0 | 0.707 | 0.562 | 0.59 | %39.3 | -0.101 (-1.75) |
| P3_HACIM_BEKLE | 552 | 15.0 | 1.0 | 0.962 | 0.766 | 0.602 | %43.1 | -0.184 (-2.64) |
| IC_STOP | 318 | 14.95 | 1.0 | -1.146 | -0.868 | 0.57 | %69.5 | 0.119 (3.0) |
| TASIMA | 92 | 14.15 | 1.0 | 2.595 | 2.228 | 0.741 | %39.1 | 0.009 (-0.48) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.4 (-1.73) | -0.392 (-1.56) | -0.368 (-1.39) | -0.405 (-2.31) |
| TUM_ASAGI | 0.057 (-1.15) | 0.102 (-1.07) | -0.018 (-1.25) | -0.088 (-1.42) |
| P3_SKOR_AL | -0.468 (-1.98) | -0.395 (-1.65) | -0.341 (-1.85) | -0.416 (-1.91) |
| ACIL_CIK | -1.517 (-1.48) | -1.279 (-1.27) | -1.749 (-1.68) | -2.019 (-2.03) |
| P3_RADAR | -0.434 (-0.75) | -0.407 (-0.66) | -0.437 (-0.71) | -0.488 (-1.15) |
| P2_ADAY | 0.055 (-0.27) | 0.049 (-0.43) | -0.132 (-0.64) | -0.091 (-0.65) |
| P2_DIP_DONUS | 0.501 (-0.14) | 0.541 (-0.11) | 0.574 (-0.18) | 0.196 (-0.64) |
| SEKTOR_ROTASYONU | -0.417 (-1.32) | -0.449 (-1.86) | -0.327 (-1.22) | -0.394 (-1.53) |
| P4_HAZIRLIK | -0.41 (-1.81) | -0.399 (-1.65) | -0.43 (-2.28) | -0.454 (-2.99) |
| P3_HACIM_BEKLE | -0.573 (-3.62) | -0.566 (-3.46) | -0.5 (-3.07) | -0.513 (-3.44) |
| IC_STOP | 0.272 (0.85) | 0.27 (0.84) | 0.207 (0.58) | 0.169 (0.66) |
| TASIMA | -0.029 (0.41) | -0.031 (0.4) | -0.027 (0.23) | 0.137 (0.69) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
