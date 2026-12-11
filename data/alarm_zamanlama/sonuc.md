# Alarm tetikleme zamanlamasi teshisi

2132 / 2241 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-11).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 1945 | 17.4 | 1.0 | 0.797 | 0.651 | 0.607 | %46.5 | -0.279 (-2.35) |
| TUM_ASAGI | 187 | 17.3 | 1.0 | -0.173 | -0.157 | 0.55 | %59.9 | 0.374 (3.22) |
| P3_SKOR_AL | 268 | 16.7 | 1.0 | 1.865 | 1.53 | 0.679 | %28.7 | -0.133 (-1.99) |
| ACIL_CIK | 32 | 11.3 | 1.0 | 3.959 | 3.109 | 0.321 | %18.8 | 0.194 (1.4) |
| P3_RADAR | 202 | 17.8 | 1.0 | 1.599 | 1.292 | 0.659 | %36.1 | -0.11 (-1.34) |
| P2_ADAY | 107 | 17.6 | 1.0 | 1.418 | 1.227 | 0.665 | %48.6 | 0.002 (-1.49) |
| P2_DIP_DONUS | 22 | 21.6 | 1.0 | -0.613 | -0.897 | 0.429 | %86.4 | -0.431 (-0.46) |
| SEKTOR_ROTASYONU | 484 | 16.9 | 1.0 | -0.38 | -0.429 | 0.475 | %64.3 | -0.345 (-0.0) |
| P4_HAZIRLIK | 534 | 17.2 | 1.0 | 0.704 | 0.605 | 0.627 | %42.1 | -0.306 (-1.83) |
| P3_HACIM_BEKLE | 288 | 17.3 | 1.0 | 1.021 | 0.89 | 0.654 | %46.2 | -0.467 (-3.51) |
| IC_STOP | 148 | 17.55 | 1.0 | -1.08 | -0.897 | 0.605 | %69.6 | 0.442 (4.84) |
| TASIMA | 37 | 17.6 | 1.0 | 2.663 | 2.793 | 0.784 | %37.8 | -0.256 (-1.72) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.282 (-0.37) | -0.278 (-0.04) | -0.253 (0.01) | -0.294 (-0.92) |
| TUM_ASAGI | -0.007 (-1.03) | 0.071 (-0.96) | -0.193 (-1.56) | -0.296 (-1.63) |
| P3_SKOR_AL | -0.228 (-0.96) | -0.164 (-0.86) | -0.101 (-0.66) | -0.224 (-0.93) |
| ACIL_CIK | -1.281 (-1.14) | -1.157 (-1.1) | -2.029 (-1.63) | -2.018 (-1.64) |
| P3_RADAR | -0.184 (-0.24) | -0.154 (-0.17) | -0.26 (-0.35) | -0.356 (-0.81) |
| P2_ADAY | 0.065 (-0.38) | 0.026 (-0.59) | -0.06 (-0.46) | -0.031 (-0.59) |
| P2_DIP_DONUS | 1.345 (0.32) | 1.358 (0.33) | 1.628 (0.44) | 1.203 (0.17) |
| SEKTOR_ROTASYONU | -0.295 (0.18) | -0.317 (-0.21) | -0.207 (0.01) | -0.284 (-0.3) |
| P4_HAZIRLIK | -0.279 (-0.67) | -0.275 (-0.01) | -0.306 (-0.96) | -0.319 (-1.56) |
| P3_HACIM_BEKLE | -0.656 (-3.41) | -0.664 (-3.43) | -0.613 (-3.06) | -0.575 (-2.92) |
| IC_STOP | 0.192 (0.54) | 0.241 (0.64) | 0.096 (0.28) | -0.035 (-0.04) |
| TASIMA | -0.404 (-0.78) | -0.422 (-0.81) | -0.356 (-0.62) | 0.06 (0.02) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
