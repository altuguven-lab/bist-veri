# Alarm tetikleme zamanlamasi teshisi

2717 / 2915 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-16).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2508 | 17.0 | 1.0 | 0.785 | 0.647 | 0.604 | %45.7 | -0.216 (-2.47) |
| TUM_ASAGI | 209 | 17.0 | 1.0 | -0.014 | -0.094 | 0.535 | %59.3 | 0.227 (0.09) |
| P3_SKOR_AL | 325 | 16.1 | 1.0 | 1.825 | 1.473 | 0.689 | %29.5 | -0.15 (-1.87) |
| ACIL_CIK | 40 | 11.6 | 1.0 | 4.252 | 3.153 | 0.285 | %22.5 | -0.355 (-0.37) |
| P3_RADAR | 301 | 17.5 | 1.0 | 1.542 | 1.277 | 0.681 | %42.2 | -0.146 (-2.16) |
| P2_ADAY | 158 | 17.4 | 1.0 | 1.393 | 1.159 | 0.659 | %46.8 | 0.06 (-0.99) |
| P2_DIP_DONUS | 29 | 21.2 | 1.0 | -0.662 | -0.877 | 0.422 | %82.8 | -0.355 (-0.72) |
| SEKTOR_ROTASYONU | 592 | 16.9 | 1.0 | -0.385 | -0.38 | 0.465 | %61.8 | -0.271 (0.01) |
| P4_HAZIRLIK | 724 | 17.2 | 1.0 | 0.683 | 0.586 | 0.618 | %40.2 | -0.209 (-2.07) |
| P3_HACIM_BEKLE | 336 | 16.85 | 1.0 | 0.995 | 0.857 | 0.641 | %45.8 | -0.382 (-3.39) |
| IC_STOP | 162 | 17.35 | 1.0 | -1.073 | -0.925 | 0.602 | %69.1 | 0.391 (3.76) |
| TASIMA | 39 | 17.6 | 1.0 | 2.67 | 2.704 | 0.753 | %33.3 | -0.082 (-0.1) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.363 (-1.24) | -0.361 (-1.07) | -0.349 (-1.0) | -0.377 (-1.82) |
| TUM_ASAGI | -0.023 (-1.15) | 0.049 (-1.08) | -0.127 (-1.26) | -0.219 (-1.43) |
| P3_SKOR_AL | -0.408 (-1.51) | -0.345 (-1.4) | -0.296 (-1.54) | -0.387 (-1.62) |
| ACIL_CIK | -1.32 (-1.3) | -1.212 (-1.25) | -1.547 (-1.42) | -1.649 (-1.56) |
| P3_RADAR | -0.296 (-0.41) | -0.262 (-0.3) | -0.358 (-0.47) | -0.396 (-0.82) |
| P2_ADAY | -0.034 (-0.46) | -0.064 (-0.67) | -0.193 (-0.78) | -0.156 (-0.82) |
| P2_DIP_DONUS | 0.679 (-0.07) | 0.729 (-0.04) | 0.768 (-0.07) | 0.345 (-0.53) |
| SEKTOR_ROTASYONU | -0.34 (-0.86) | -0.373 (-1.41) | -0.254 (-0.88) | -0.317 (-1.13) |
| P4_HAZIRLIK | -0.372 (-1.26) | -0.371 (-1.14) | -0.417 (-1.78) | -0.431 (-2.37) |
| P3_HACIM_BEKLE | -0.691 (-3.17) | -0.699 (-3.21) | -0.628 (-2.93) | -0.595 (-2.87) |
| IC_STOP | 0.237 (0.88) | 0.284 (0.98) | 0.138 (0.53) | 0.046 (0.38) |
| TASIMA | -0.219 (0.02) | -0.233 (0.01) | -0.279 (-0.18) | 0.107 (0.38) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
