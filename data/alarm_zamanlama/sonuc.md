# Alarm tetikleme zamanlamasi teshisi

2865 / 2974 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-16).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2639 | 17.0 | 1.0 | 0.756 | 0.624 | 0.603 | %46.0 | -0.236 (-2.62) |
| TUM_ASAGI | 226 | 16.75 | 1.0 | -0.006 | -0.077 | 0.535 | %58.0 | 0.225 (0.16) |
| P3_SKOR_AL | 331 | 16.7 | 1.0 | 1.81 | 1.464 | 0.69 | %29.6 | -0.161 (-2.1) |
| ACIL_CIK | 40 | 11.6 | 1.0 | 4.252 | 3.153 | 0.285 | %22.5 | -0.355 (-0.37) |
| P3_RADAR | 307 | 17.5 | 1.0 | 1.532 | 1.275 | 0.682 | %41.7 | -0.155 (-2.36) |
| P2_ADAY | 163 | 17.45 | 1.0 | 1.371 | 1.144 | 0.656 | %46.6 | 0.07 (-1.05) |
| P2_DIP_DONUS | 29 | 21.2 | 1.0 | -0.662 | -0.877 | 0.422 | %82.8 | -0.355 (-0.72) |
| SEKTOR_ROTASYONU | 635 | 16.7 | 1.0 | -0.393 | -0.392 | 0.465 | %62.2 | -0.293 (-0.09) |
| P4_HAZIRLIK | 760 | 17.2 | 1.0 | 0.66 | 0.571 | 0.616 | %40.4 | -0.233 (-2.24) |
| P3_HACIM_BEKLE | 365 | 16.5 | 1.0 | 0.957 | 0.828 | 0.641 | %46.0 | -0.413 (-3.68) |
| IC_STOP | 179 | 17.0 | 1.0 | -0.962 | -0.824 | 0.595 | %66.5 | 0.373 (4.11) |
| TASIMA | 45 | 17.6 | 1.0 | 2.53 | 2.533 | 0.759 | %35.6 | -0.13 (-0.56) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.38 (-1.33) | -0.38 (-1.17) | -0.374 (-1.12) | -0.398 (-1.93) |
| TUM_ASAGI | -0.007 (-1.14) | 0.064 (-1.07) | -0.097 (-1.24) | -0.198 (-1.42) |
| P3_SKOR_AL | -0.426 (-1.73) | -0.352 (-1.41) | -0.315 (-1.78) | -0.402 (-1.82) |
| ACIL_CIK | -1.32 (-1.3) | -1.212 (-1.25) | -1.547 (-1.42) | -1.649 (-1.56) |
| P3_RADAR | -0.316 (-0.49) | -0.284 (-0.38) | -0.384 (-0.57) | -0.421 (-0.92) |
| P2_ADAY | -0.044 (-0.49) | -0.059 (-0.67) | -0.203 (-0.82) | -0.157 (-0.84) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.357 (-0.92) | -0.396 (-1.49) | -0.279 (-0.96) | -0.337 (-1.2) |
| P4_HAZIRLIK | -0.399 (-1.37) | -0.404 (-1.27) | -0.443 (-1.91) | -0.454 (-2.5) |
| P3_HACIM_BEKLE | -0.695 (-3.35) | -0.703 (-3.4) | -0.664 (-3.21) | -0.63 (-3.15) |
| IC_STOP | 0.249 (0.98) | 0.295 (1.08) | 0.167 (0.69) | 0.063 (0.47) |
| TASIMA | -0.157 (0.03) | -0.169 (0.02) | -0.303 (-0.36) | 0.078 (0.27) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
