# Alarm tetikleme zamanlamasi teshisi

2281 / 2390 olay (seans ici ve 15 dk bar arsivi olan gunler: 2026-08-11 -> 2026-12-11).
Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.

## Zamanlama

| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |
|---|---|---|---|---|---|---|---|---|
| TUM_YUKARI | 2084 | 17.0 | 1.0 | 0.769 | 0.67 | 0.603 | %45.1 | -0.237 (-2.27) |
| TUM_ASAGI | 197 | 17.3 | 1.0 | -0.224 | -0.225 | 0.554 | %60.4 | 0.347 (3.12) |
| P3_SKOR_AL | 282 | 16.2 | 1.0 | 1.848 | 1.552 | 0.688 | %29.8 | -0.155 (-2.07) |
| ACIL_CIK | 32 | 11.3 | 1.0 | 3.959 | 3.109 | 0.321 | %18.8 | 0.194 (1.4) |
| P3_RADAR | 215 | 17.5 | 1.0 | 1.584 | 1.317 | 0.664 | %36.7 | -0.091 (-1.29) |
| P2_ADAY | 116 | 16.8 | 1.0 | 1.424 | 1.289 | 0.676 | %49.1 | -0.022 (-1.61) |
| P2_DIP_DONUS | 22 | 21.6 | 1.0 | -0.613 | -0.897 | 0.429 | %86.4 | -0.431 (-0.46) |
| SEKTOR_ROTASYONU | 513 | 16.9 | 1.0 | -0.376 | -0.382 | 0.467 | %61.6 | -0.276 (0.16) |
| P4_HAZIRLIK | 576 | 17.1 | 1.0 | 0.64 | 0.602 | 0.618 | %39.9 | -0.262 (-1.75) |
| P3_HACIM_BEKLE | 318 | 16.9 | 1.0 | 0.964 | 0.885 | 0.645 | %44.3 | -0.38 (-3.27) |
| IC_STOP | 158 | 17.55 | 1.0 | -1.086 | -0.935 | 0.607 | %69.6 | 0.404 (4.32) |
| TASIMA | 39 | 17.6 | 1.0 | 2.67 | 2.702 | 0.753 | %33.3 | -0.082 (-0.1) |

## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)

| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |
|---|---|---|---|---|
| TUM_YUKARI | -0.269 (-0.34) | -0.265 (-0.0) | -0.238 (0.06) | -0.281 (-0.89) |
| TUM_ASAGI | 0.002 (-1.02) | 0.079 (-0.96) | -0.182 (-1.56) | -0.279 (-1.62) |
| P3_SKOR_AL | -0.228 (-0.96) | -0.164 (-0.86) | -0.101 (-0.66) | -0.224 (-0.93) |
| ACIL_CIK | -1.281 (-1.14) | -1.157 (-1.1) | -2.029 (-1.63) | -2.018 (-1.64) |
| P3_RADAR | -0.173 (-0.13) | -0.143 (-0.05) | -0.251 (-0.28) | -0.348 (-0.76) |
| P2_ADAY | 0.047 (-0.42) | 0.008 (-0.63) | -0.065 (-0.47) | -0.034 (-0.6) |
| P2_DIP_DONUS | 1.345 (0.32) | 1.358 (0.33) | 1.628 (0.44) | 1.203 (0.17) |
| SEKTOR_ROTASYONU | -0.311 (0.08) | -0.332 (-0.31) | -0.215 (-0.07) | -0.297 (-0.41) |
| P4_HAZIRLIK | -0.248 (-0.41) | -0.246 (0.27) | -0.274 (-0.67) | -0.29 (-1.23) |
| P3_HACIM_BEKLE | -0.607 (-2.78) | -0.613 (-2.82) | -0.567 (-2.54) | -0.532 (-2.45) |
| IC_STOP | 0.199 (0.6) | 0.247 (0.7) | 0.104 (0.31) | -0.019 (0.05) |
| TASIMA | -0.288 (-0.34) | -0.306 (-0.36) | -0.247 (-0.25) | 0.153 (0.29) |

Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin
sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.

Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus.
Gozlem amaclidir, tavsiye degildir.
