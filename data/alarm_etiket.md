# Alarm etiketleri (karne hukmune gore)

Karne 2026-12-16T07:47:48.135880+00:00 · SPK suzgeci 2026-12-16 · portfoy kiyasi (P2) {'P2a': 'BEKLIYOR', 'P2b': 'BEKLIYOR', 'P3': 'BEKLIYOR', 'P3_E100': 'BEKLIYOR', 'P5': 'BEKLIYOR', 'P6': 'BEKLIYOR', 'P7': 'BEKLIYOR'}.
Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.

| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |
|---|---|---|---|---|---|---|
| IC_STOP | **IZLE** | ADAY | 174 | 0.013 | 0.06 | -10 / -0.004 |
| P2_DIP_DONUS | **IZLE** | ADAY | 31 | 0.716 | 0.56 | -0 / 0.716 |
| ACIL_CIK | **BILGI** | KENAR_YOK | 46 | -1.381 | -1.36 | -2 / -1.486 |
| EKLEME_ADAYI | **BILGI** | YETERSIZ_ORNEK | 4 | 1.801 | 1.47 | -0 / 1.801 |
| P2_ADAY | **BILGI** | KENAR_YOK | 163 | -0.316 | -0.86 | -4 / -0.389 |
| P3_HACIM_BEKLE | **BILGI** | KENAR_YOK | 354 | -0.637 | -3.76 | -8 / -0.605 |
| P3_RADAR | **BILGI** | KENAR_YOK | 308 | -0.435 | -2.06 | -5 / -0.351 |
| P3_SKOR_AL | **BILGI** | KENAR_YOK | 390 | -0.628 | -2.24 | -7 / -0.667 |
| P4_HAZIRLIK | **BILGI** | KENAR_YOK | 747 | -0.422 | -3.48 | -8 / -0.414 |
| POZ_AZALT | **BILGI** | KENAR_YOK | 39 | -2.056 | -2.08 | -0 / -2.056 |
| SEKTOR_ROTASYONU | **BILGI** | KENAR_YOK | 611 | -0.254 | -1.66 | -39 / -0.196 |
| STOP_KIRILDI | **BILGI** | YETERSIZ_ORNEK | 3 | -2.432 | -1.0 | -0 / -2.432 |
| TASIMA | **BILGI** | KENAR_YOK | 45 | -0.358 | -0.8 | -3 / -0.308 |

## SPK suzgecinde olan semboller (alarm verirlerse BILGI): 48

ALKLC, ANELE, ASTOR, BAYRK, BIGEN, BTCIM, CWENE, DESPC, DSTKF, EDATA, EGEGY, EPLAS, ESEN, EUKYO, GESAN, GLRMK, GOZDE, GRTHO, GSDDE, GUNDG, HEKTS, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SASA, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD

Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir.
