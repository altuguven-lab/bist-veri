# Alarm tetikleme zamanlamasi teshisi

3436 / 3545 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-25).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 3133 | 16.3 | 1.0 | 0.795 | 0.613 | 0.597 | %45.1 | -0.209 (-2.69) |
| TUM_ASAGI | 303 | 16.3 | 1.0 | -0.32 | -0.244 | 0.545 | %60.1 | 0.225 (0.24) |
| P3_SKOR_AL | 367 | 16.7 | 1.0 | 1.806 | 1.44 | 0.694 | %29.4 | -0.16 (-2.23) |
| ACIL_CIK | 43 | 12.7 | 1.0 | 4.196 | 2.952 | 0.295 | %23.3 | -0.264 (-0.24) |
| P3_RADAR | 362 | 16.25 | 1.0 | 1.543 | 1.232 | 0.679 | %40.9 | -0.174 (-2.61) |
| P2_ADAY | 187 | 16.45 | 1.0 | 1.343 | 1.086 | 0.653 | %44.9 | 0.085 (-0.91) |
| P2_DIP_DONUS | 33 | 20.75 | 1.0 | -0.641 | -0.842 | 0.411 | %81.8 | -0.34 (-0.72) |
| SEKTOR_ROTASYONU | 721 | 16.0 | 1.0 | -0.335 | -0.374 | 0.46 | %61.4 | -0.273 (-0.05) |
| P4_HAZIRLIK | 899 | 16.45 | 1.0 | 0.703 | 0.563 | 0.604 | %39.7 | -0.187 (-2.21) |
| P3_HACIM_BEKLE | 490 | 15.9 | 1.0 | 0.941 | 0.747 | 0.617 | %44.3 | -0.312 (-3.59) |
| IC_STOP | 253 | 16.4 | 1.0 | -1.102 | -0.81 | 0.591 | %66.8 | 0.322 (4.44) |
| TASIMA | 69 | 15.8 | 1.0 | 2.638 | 2.279 | 0.766 | %39.1 | -0.232 (-0.96) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.383 (-1.52) | -0.379 (-1.36) | -0.356 (-1.2) | -0.391 (-2.09) |
| TUM_ASAGI | 0.128 (-1.1) | 0.191 (-1.02) | 0.034 (-1.22) | -0.051 (-1.39) |
| P3_SKOR_AL | -0.444 (-1.85) | -0.367 (-1.5) | -0.325 (-1.84) | -0.404 (-1.9) |
| ACIL_CIK | -1.21 (-1.21) | -0.937 (-0.99) | -1.539 (-1.46) | -1.801 (-1.8) |
| P3_RADAR | -0.346 (-0.45) | -0.32 (-0.36) | -0.375 (-0.47) | -0.423 (-0.89) |
| P2_ADAY | -0.015 (-0.57) | -0.026 (-0.76) | -0.209 (-0.99) | -0.17 (-1.02) |
| P2_DIP_DONUS | 0.528 (-0.14) | 0.572 (-0.11) | 0.643 (-0.13) | 0.236 (-0.6) |
| SEKTOR_ROTASYONU | -0.365 (-1.03) | -0.4 (-1.57) | -0.262 (-0.91) | -0.33 (-1.18) |
| P4_HAZIRLIK | -0.407 (-1.6) | -0.409 (-1.5) | -0.434 (-2.07) | -0.453 (-2.72) |
| P3_HACIM_BEKLE | -0.578 (-3.22) | -0.576 (-3.21) | -0.515 (-2.8) | -0.522 (-3.07) |
| IC_STOP | 0.322 (0.9) | 0.333 (0.95) | 0.253 (0.64) | 0.198 (0.66) |
| TASIMA | -0.311 (-0.26) | -0.316 (-0.27) | -0.31 (-0.46) | -0.077 (0.24) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
