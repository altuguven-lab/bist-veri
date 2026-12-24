# Alarm tetikleme zamanlamasi teshisi

3276 / 3385 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-23).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2986 | 16.6 | 1.0 | 0.789 | 0.623 | 0.6 | %45.0 | -0.216 (-2.68) |
| TUM_ASAGI | 290 | 16.5 | 1.0 | -0.267 | -0.215 | 0.544 | %59.7 | 0.235 (0.23) |
| P3_SKOR_AL | 359 | 17.05 | 1.0 | 1.812 | 1.455 | 0.696 | %29.5 | -0.161 (-2.21) |
| ACIL_CIK | 43 | 12.7 | 1.0 | 4.196 | 2.952 | 0.295 | %23.3 | -0.264 (-0.24) |
| P3_RADAR | 348 | 16.55 | 1.0 | 1.542 | 1.244 | 0.678 | %40.5 | -0.164 (-2.5) |
| P2_ADAY | 181 | 16.8 | 1.0 | 1.356 | 1.106 | 0.654 | %45.9 | 0.087 (-0.93) |
| P2_DIP_DONUS | 32 | 20.8 | 1.0 | -0.63 | -0.836 | 0.418 | %84.4 | -0.383 (-0.9) |
| SEKTOR_ROTASYONU | 681 | 16.6 | 1.0 | -0.368 | -0.386 | 0.464 | %61.8 | -0.294 (-0.07) |
| P4_HAZIRLIK | 862 | 16.8 | 1.0 | 0.688 | 0.564 | 0.606 | %39.6 | -0.193 (-2.21) |
| P3_HACIM_BEKLE | 452 | 16.3 | 1.0 | 0.943 | 0.772 | 0.621 | %43.8 | -0.327 (-3.54) |
| IC_STOP | 240 | 16.5 | 1.0 | -1.08 | -0.806 | 0.591 | %66.7 | 0.338 (4.45) |
| TASIMA | 66 | 15.45 | 1.0 | 2.572 | 2.248 | 0.764 | %37.9 | -0.236 (-0.94) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.42 (-1.62) | -0.418 (-1.48) | -0.397 (-1.34) | -0.423 (-2.17) |
| TUM_ASAGI | 0.157 (-1.08) | 0.226 (-1.0) | 0.097 (-1.17) | 0.005 (-1.35) |
| P3_SKOR_AL | -0.516 (-2.1) | -0.439 (-1.75) | -0.385 (-2.08) | -0.462 (-2.13) |
| ACIL_CIK | -1.456 (-1.45) | -1.212 (-1.25) | -1.679 (-1.58) | -1.758 (-1.71) |
| P3_RADAR | -0.432 (-0.92) | -0.408 (-0.83) | -0.477 (-0.95) | -0.508 (-1.3) |
| P2_ADAY | 0.006 (-0.54) | -0.004 (-0.72) | -0.178 (-0.92) | -0.133 (-0.94) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.38 (-1.04) | -0.416 (-1.59) | -0.283 (-0.95) | -0.342 (-1.19) |
| P4_HAZIRLIK | -0.424 (-1.59) | -0.427 (-1.5) | -0.453 (-2.08) | -0.469 (-2.7) |
| P3_HACIM_BEKLE | -0.67 (-3.93) | -0.676 (-3.96) | -0.607 (-3.48) | -0.597 (-3.52) |
| IC_STOP | 0.422 (1.39) | 0.438 (1.45) | 0.375 (1.16) | 0.279 (1.03) |
| TASIMA | -0.283 (-0.13) | -0.29 (-0.14) | -0.399 (-0.43) | -0.109 (0.26) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
