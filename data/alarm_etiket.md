# Alarm etiketleri (karne hukmune gore)

Karne 2026-12-22T21:41:47.246515+00:00 · SPK suzgeci 2026-12-22 · portfoy kiyasi (P2) {'P2a': 'BEKLIYOR', 'P2b': 'BEKLIYOR', 'P3': 'BEKLIYOR', 'P3_E100': 'BEKLIYOR', 'P5': 'BEKLIYOR', 'P6': 'BEKLIYOR', 'P7': 'BEKLIYOR'}.
Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.

| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |
|---|---|---|---|---|---|---|
| IC_STOP | **IZLE** | ADAY | 224 | 0.065 | 0.33 | -12 / -0.008 |
| P2_DIP_DONUS | **IZLE** | ADAY | 31 | 0.716 | 0.56 | -0 / 0.716 |
| ACIL_CIK | **BILGI** | KENAR_YOK | 47 | -1.381 | -1.36 | -2 / -1.486 |
| EKLEME_ADAYI | **BILGI** | YETERSIZ_ORNEK | 4 | 1.15 | 1.06 | -0 / 1.149 |
| P2_ADAY | **BILGI** | KENAR_YOK | 182 | -0.31 | -0.91 | -4 / -0.377 |
| P3_HACIM_BEKLE | **BILGI** | TERS | 427 | -0.615 | -3.96 | -8 / -0.587 |
| P3_RADAR | **BILGI** | KENAR_YOK | 340 | -0.495 | -2.45 | -5 / -0.416 |
| P3_SKOR_AL | **BILGI** | KENAR_YOK | 417 | -0.644 | -2.43 | -7 / -0.682 |
| P4_HAZIRLIK | **BILGI** | KENAR_YOK | 828 | -0.411 | -3.52 | -10 / -0.39 |
| POZ_AZALT | **BILGI** | KENAR_YOK | 39 | -2.056 | -2.08 | -0 / -2.056 |
| SEKTOR_ROTASYONU | **BILGI** | KENAR_YOK | 639 | -0.279 | -1.97 | -42 / -0.203 |
| STOP_KIRILDI | **BILGI** | YETERSIZ_ORNEK | 3 | -2.432 | -1.0 | -0 / -2.432 |
| TASIMA | **BILGI** | KENAR_YOK | 64 | -0.32 | -0.87 | -3 / -0.276 |

## SPK suzgecinde olan semboller (alarm verirlerse BILGI): 48

ALKLC, ANELE, ASTOR, BAYRK, BIGEN, BTCIM, CWENE, DESPC, DSTKF, EDATA, EGEGY, EPLAS, ESEN, EUKYO, GESAN, GLRMK, GOZDE, GRTHO, GSDDE, GUNDG, HEKTS, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SASA, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD

Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir.
