# Alarm tetikleme zamanlamasi teshisi

3808 / 3917 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-31).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 3438 | 15.5 | 1.0 | 0.835 | 0.644 | 0.59 | %44.3 | -0.128 (-2.38) |
| TUM_ASAGI | 370 | 14.85 | 1.0 | -0.498 | -0.392 | 0.534 | %63.2 | 0.053 (0.14) |
| P3_SKOR_AL | 415 | 14.8 | 1.0 | 1.786 | 1.418 | 0.677 | %28.2 | -0.04 (-2.02) |
| ACIL_CIK | 43 | 12.7 | 1.0 | 4.196 | 2.952 | 0.295 | %23.3 | -0.264 (-0.24) |
| P3_RADAR | 402 | 15.3 | 1.0 | 1.557 | 1.228 | 0.664 | %40.3 | -0.09 (-2.35) |
| P2_ADAY | 214 | 15.6 | 1.0 | 1.325 | 1.063 | 0.646 | %43.5 | 0.095 (-0.96) |
| P2_DIP_DONUS | 34 | 20.7 | 1.0 | -0.653 | -0.858 | 0.404 | %82.4 | -0.287 (-0.48) |
| SEKTOR_ROTASYONU | 743 | 15.7 | 1.0 | -0.32 | -0.352 | 0.463 | %62.0 | -0.274 (-0.08) |
| P4_HAZIRLIK | 973 | 15.9 | 1.0 | 0.708 | 0.562 | 0.59 | %39.2 | -0.096 (-1.74) |
| P3_HACIM_BEKLE | 556 | 15.0 | 1.0 | 0.964 | 0.766 | 0.601 | %43.3 | -0.177 (-2.63) |
| IC_STOP | 320 | 14.85 | 1.0 | -1.143 | -0.862 | 0.569 | %69.1 | 0.102 (2.96) |
| TASIMA | 93 | 13.8 | 1.0 | 2.617 | 2.248 | 0.742 | %39.8 | 0.02 (-0.47) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.397 (-1.71) | -0.389 (-1.54) | -0.365 (-1.37) | -0.402 (-2.28) |
| TUM_ASAGI | 0.057 (-1.15) | 0.102 (-1.07) | -0.018 (-1.25) | -0.088 (-1.42) |
| P3_SKOR_AL | -0.468 (-1.98) | -0.395 (-1.65) | -0.341 (-1.85) | -0.416 (-1.91) |
| ACIL_CIK | -1.517 (-1.48) | -1.279 (-1.27) | -1.749 (-1.68) | -2.019 (-2.03) |
| P3_RADAR | -0.434 (-0.75) | -0.407 (-0.66) | -0.437 (-0.71) | -0.488 (-1.15) |
| P2_ADAY | 0.055 (-0.27) | 0.049 (-0.43) | -0.132 (-0.64) | -0.091 (-0.65) |
| P2_DIP_DONUS | 0.501 (-0.14) | 0.541 (-0.11) | 0.574 (-0.18) | 0.196 (-0.64) |
| SEKTOR_ROTASYONU | -0.404 (-1.27) | -0.435 (-1.81) | -0.315 (-1.18) | -0.382 (-1.48) |
| P4_HAZIRLIK | -0.41 (-1.81) | -0.399 (-1.65) | -0.43 (-2.28) | -0.453 (-2.99) |
| P3_HACIM_BEKLE | -0.573 (-3.62) | -0.566 (-3.46) | -0.5 (-3.07) | -0.511 (-3.43) |
| IC_STOP | 0.272 (0.85) | 0.27 (0.84) | 0.207 (0.58) | 0.169 (0.66) |
| TASIMA | -0.029 (0.41) | -0.031 (0.4) | -0.027 (0.23) | 0.137 (0.69) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
