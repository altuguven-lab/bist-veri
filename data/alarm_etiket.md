# Alarm etiketleri (karne hukmune gore)

Karne 2026-12-16T16:42:02.302442+00:00 · SPK suzgeci 2026-12-16 · portfoy kiyasi (P2) {'P2a': 'BEKLIYOR', 'P2b': 'BEKLIYOR', 'P3': 'BEKLIYOR', 'P3_E100': 'BEKLIYOR', 'P5': 'BEKLIYOR', 'P6': 'BEKLIYOR', 'P7': 'BEKLIYOR'}.
Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.

| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |
|---|---|---|---|---|---|---|
| IC_STOP | **IZLE** | ADAY | 179 | 0.042 | 0.19 | -11 / -0.015 |
| P2_DIP_DONUS | **IZLE** | ADAY | 31 | 0.716 | 0.56 | -0 / 0.716 |
| ACIL_CIK | **BILGI** | KENAR_YOK | 46 | -1.381 | -1.36 | -2 / -1.486 |
| EKLEME_ADAYI | **BILGI** | YETERSIZ_ORNEK | 4 | 1.801 | 1.47 | -0 / 1.801 |
| P2_ADAY | **BILGI** | KENAR_YOK | 164 | -0.323 | -0.89 | -4 / -0.395 |
| P3_HACIM_BEKLE | **BILGI** | TERS | 366 | -0.673 | -3.97 | -8 / -0.643 |
| P3_RADAR | **BILGI** | KENAR_YOK | 309 | -0.46 | -2.2 | -5 / -0.378 |
| P3_SKOR_AL | **BILGI** | KENAR_YOK | 391 | -0.642 | -2.3 | -7 / -0.682 |
| P4_HAZIRLIK | **BILGI** | KENAR_YOK | 761 | -0.447 | -3.74 | -9 / -0.431 |
| POZ_AZALT | **BILGI** | KENAR_YOK | 39 | -2.056 | -2.08 | -0 / -2.056 |
| SEKTOR_ROTASYONU | **BILGI** | KENAR_YOK | 635 | -0.279 | -1.85 | -40 / -0.214 |
| STOP_KIRILDI | **BILGI** | YETERSIZ_ORNEK | 3 | -2.432 | -1.0 | -0 / -2.432 |
| TASIMA | **BILGI** | KENAR_YOK | 46 | -0.378 | -0.89 | -3 / -0.332 |

## SPK suzgecinde olan semboller (alarm verirlerse BILGI): 48

ALKLC, ANELE, ASTOR, BAYRK, BIGEN, BTCIM, CWENE, DESPC, DSTKF, EDATA, EGEGY, EPLAS, ESEN, EUKYO, GESAN, GLRMK, GOZDE, GRTHO, GSDDE, GUNDG, HEKTS, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SASA, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD

Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir.
