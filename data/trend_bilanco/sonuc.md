# Trend + bilanço, trend bozulana kadar tut (TREND_BILANCO; tarihsel keşif, bir kez)

Üretim 2026-12-30T13:22 UTC · ön kayıt sha e54f3f83404a369c.

**Hüküm: KENAR_YOK**

- Seçim (aynı hisse oranıyla evrene göre): ayda 0.5997 puan, t 1.47; dönemler [0.427, 0.757]
- Nakde göre: ayda 1.43 puan, t 1.31; dönemler [1.568, 1.305]
- Sharpe (nakit üstü): TB 0.486 · XU030 0.231 · P5 0.467
- Plasebo (bilanço bilgisi karıştırılmış, aynı trend kuralı): p 0.1349 (n 1000; gerçek 37.79 kat, medyan 25.06 kat)

## 2016 dönemi (60 ay)

Ortalama hisse oranı %98.7, ortalama tutma 5.3 ay (en uzun 22), trendi yukarı hisse payı %62.9, yıllık devir {'TB': 4.95, 'P5_tam': 5.31, 'TB_tutmadan': 7.82}

| Portföy | Yıllık % | Nakde fark (puan) | Oynaklık % | En büyük düşüş % |
|---|---|---|---|---|
| TB | 33.41 | 17.34 | 25.8 | -38.36 |
| Evren_ayni_oran | 28.71 | 12.64 | 22.09 | -33.56 |
| Nakit | 16.08 | 0.01 | 0.72 | 0.0 |
| XU030 | 9.26 | -6.81 | 22.45 | -32.25 |
| P5_tam | 39.51 | 23.44 | 27.08 | -36.97 |
| TB_tutmadan | 32.19 | 16.12 | 26.05 | -38.63 |
| Trend_evren | 26.18 | 10.11 | 15.73 | -28.82 |
| Evren_esit | 28.33 | 12.26 | 22.41 | -33.56 |

## 2021 dönemi (66 ay)

Ortalama hisse oranı %97.7, ortalama tutma 5.0 ay (en uzun 29), trendi yukarı hisse payı %60.6, yıllık devir {'TB': 5.29, 'P5_tam': 7.27, 'TB_tutmadan': 9.56}

| Portföy | Yıllık % | Nakde fark (puan) | Oynaklık % | En büyük düşüş % |
|---|---|---|---|---|
| TB | 50.2 | 13.5 | 29.83 | -36.97 |
| Evren_ayni_oran | 39.07 | 2.37 | 27.75 | -31.52 |
| Nakit | 36.73 | 0.03 | 1.65 | 0.0 |
| XU030 | 52.66 | 15.96 | 29.95 | -22.63 |
| P5_tam | 43.24 | 6.54 | 31.07 | -45.87 |
| TB_tutmadan | 48.03 | 11.33 | 29.84 | -33.47 |
| Trend_evren | 48.03 | 11.33 | 20.45 | -28.63 |
| Evren_esit | 35.68 | -1.02 | 28.26 | -41.29 |

## Katkı ayrıştırması (bilgi; hükme girmez)

- TB - P5_tam: {'t_ort': {'n': 126, 'ort': -0.0031, 't': -0.01}, 'donem_ort': [-0.461, 0.413]}
- TB - TB_tutmadan: {'t_ort': {'n': 126, 'ort': 0.1088, 't': 0.47}, 'donem_ort': [0.015, 0.195]}
- Trend_evren - Evren_esit: {'t_ort': {'n': 126, 'ort': 0.1323, 't': 0.32}, 'donem_ort': [-0.298, 0.524]}
- TB - XU030: {'t_ort': {'n': 126, 'ort': 0.8666, 't': 1.44}, 'donem_ort': [1.829, -0.009]}

TB: kural · TB_tutmadan: her ay sıfırdan seçim · P5_tam: yalnız bilanço · Trend_evren: trendi yukarı bütün hisseler, kalan nakit · Evren_esit: bütün uygun hisseler.
Bileşenler bu veride daha önce görüldü; TARIHSEL_TEYIT yalnız ayrı ön kayıtlı gölge ölçüme aday yapar. Diğer hükümlerde fikir kapanır (kural 6).

Gözlem amaçlıdır, tavsiye değildir.
