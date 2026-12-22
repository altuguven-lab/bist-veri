# Alarm etiketleri (karne hukmune gore)

Karne 2026-12-22T16:42:12.261606+00:00 · SPK suzgeci 2026-12-22 · portfoy kiyasi (P2) {'P2a': 'BEKLIYOR', 'P2b': 'BEKLIYOR', 'P3': 'BEKLIYOR', 'P3_E100': 'BEKLIYOR', 'P5': 'BEKLIYOR', 'P6': 'BEKLIYOR', 'P7': 'BEKLIYOR'}.
Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.

| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |
|---|---|---|---|---|---|---|
| IC_STOP | **IZLE** | ADAY | 232 | 0.155 | 0.76 | -13 / 0.065 |
| P2_DIP_DONUS | **IZLE** | ADAY | 33 | 0.716 | 0.56 | -0 / 0.716 |
| ACIL_CIK | **BILGI** | KENAR_YOK | 48 | -1.502 | -1.5 | -2 / -1.61 |
| EKLEME_ADAYI | **BILGI** | YETERSIZ_ORNEK | 5 | 1.15 | 1.06 | -0 / 1.149 |
| P2_ADAY | **BILGI** | KENAR_YOK | 182 | -0.313 | -0.95 | -4 / -0.378 |
| P3_HACIM_BEKLE | **BILGI** | TERS | 437 | -0.644 | -4.32 | -9 / -0.606 |
| P3_RADAR | **BILGI** | KENAR_YOK | 343 | -0.552 | -2.7 | -6 / -0.46 |
| P3_SKOR_AL | **BILGI** | KENAR_YOK | 417 | -0.654 | -2.54 | -7 / -0.691 |
| P4_HAZIRLIK | **BILGI** | KENAR_YOK | 838 | -0.46 | -3.78 | -11 / -0.434 |
| POZ_AZALT | **BILGI** | KENAR_YOK | 39 | -2.056 | -2.08 | -0 / -2.056 |
| SEKTOR_ROTASYONU | **BILGI** | KENAR_YOK | 658 | -0.287 | -2.03 | -42 / -0.213 |
| STOP_KIRILDI | **BILGI** | YETERSIZ_ORNEK | 3 | -2.432 | -1.0 | -0 / -2.432 |
| TASIMA | **BILGI** | KENAR_YOK | 65 | -0.531 | -1.34 | -3 / -0.505 |

## SPK suzgecinde olan semboller (alarm verirlerse BILGI): 48

ALKLC, ANELE, ASTOR, BAYRK, BIGEN, BTCIM, CWENE, DESPC, DSTKF, EDATA, EGEGY, EPLAS, ESEN, EUKYO, GESAN, GLRMK, GOZDE, GRTHO, GSDDE, GUNDG, HEKTS, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SASA, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD

Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir.
