# Aday sinyal ailesi (A1-A4) - tarihsel olcum

Uretim 2026-12-09T08:16 UTC · on kayit SHA-256 `f79b934189a52822` · aile esigi z 2.24 (N=4) · defterdeki toplam deneme 130 · global esik z 3.37

Salt olcum, tavsiye degildir. TARIHSEL_TEYIT canli kullanim izni degildir; golge izleme + ileri hukum gerekir (ON_KAYIT_ADAY_SINYALLER.md). Evren bugunun 32 hissesi: hayatta kalma yanliligi A1'i yukari yanli gosterir.

| Donem | Test | Birincil (ort, t, n) | Plasebo / kontrol | Hukum |
|---|---|---|---|---|
| TASARIM | A1 ters donus (10 seans fark, net) | -0.00498, -1.65, 65 | p95 0.00153; orta kantil -0.00683 | **KENAR_YOK** |
| TASARIM | A3 olagandisi hacim (gun kumeli) | -0.00517, -1.4, 171 gun / 234 olay | p95 -0.0035 | **KENAR_YOK** |
| TASARIM | A4 ATR stop (A1 uzerine) | ort fark 0.00027, t 0.12 | CVaR5 -0.06583 vs -0.09326, aralik [0.00771, 0.03913] | **TARIHSEL_TEYIT** |
| TASARIM | A2 buyukluk | - | - | TARIHSEL_OLCUM_YOK |
| TASARIM | Bilgi: A1 strateji / evren / nakit (10 seans ort.) | 0.00125 / 0.00623 / 0.00504 | - | - |
| DIS_ORNEKLEM | A1 ters donus (10 seans fark, net) | -0.00137, -0.61, 198 | p95 9e-05; orta kantil -0.00178 | **KENAR_YOK** |
| DIS_ORNEKLEM | A3 olagandisi hacim (gun kumeli) | -0.00799, -2.4, 472 gun / 666 olay | p95 0.00159 | **TERS** |
| DIS_ORNEKLEM | A4 ATR stop (A1 uzerine) | ort fark -0.00178, t -1.02 | CVaR5 -0.07858 vs -0.11808, aralik [0.01293, 0.07696] | **TARIHSEL_TEYIT** |
| DIS_ORNEKLEM | A2 buyukluk | - | - | TARIHSEL_OLCUM_YOK |
| DIS_ORNEKLEM | Bilgi: A1 strateji / evren / nakit (10 seans ort.) | 0.01639 / 0.01777 / 0.00911 | - | - |

Hukum yalniz DIS_ORNEKLEM satirindan okunur; TASARIM satiri literaturle ortusen donemdir (bilgi).
