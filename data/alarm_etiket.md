# Alarm etiketleri (karne hukmune gore)

Karne 2026-12-23T16:42:27.176582+00:00 · SPK suzgeci 2026-12-23 · portfoy kiyasi (P2) {'P2a': 'BEKLIYOR', 'P2b': 'BEKLIYOR', 'P3': 'BEKLIYOR', 'P3_E100': 'BEKLIYOR', 'P5': 'BEKLIYOR', 'P6': 'BEKLIYOR', 'P7': 'BEKLIYOR'}.
Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.

| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |
|---|---|---|---|---|---|---|
| IC_STOP | **IZLE** | ADAY | 232 | 0.156 | 0.76 | -13 / 0.06 |
| P2_DIP_DONUS | **IZLE** | ADAY | 32 | 0.716 | 0.56 | -0 / 0.716 |
| ACIL_CIK | **BILGI** | KENAR_YOK | 48 | -1.477 | -1.48 | -2 / -1.584 |
| EKLEME_ADAYI | **BILGI** | YETERSIZ_ORNEK | 4 | 1.15 | 1.06 | -0 / 1.149 |
| P2_ADAY | **BILGI** | KENAR_YOK | 182 | -0.315 | -0.96 | -4 / -0.38 |
| P3_HACIM_BEKLE | **BILGI** | TERS | 443 | -0.63 | -4.29 | -9 / -0.589 |
| P3_RADAR | **BILGI** | KENAR_YOK | 347 | -0.559 | -2.71 | -6 / -0.464 |
| P3_SKOR_AL | **BILGI** | KENAR_YOK | 419 | -0.657 | -2.55 | -7 / -0.693 |
| P4_HAZIRLIK | **BILGI** | KENAR_YOK | 853 | -0.46 | -3.79 | -11 / -0.432 |
| POZ_AZALT | **BILGI** | KENAR_YOK | 39 | -2.056 | -2.08 | -0 / -2.056 |
| SEKTOR_ROTASYONU | **BILGI** | KENAR_YOK | 662 | -0.283 | -2.01 | -42 / -0.208 |
| STOP_KIRILDI | **BILGI** | YETERSIZ_ORNEK | 3 | -2.432 | -1.0 | -0 / -2.432 |
| TASIMA | **BILGI** | KENAR_YOK | 66 | -0.522 | -1.33 | -3 / -0.495 |

## SPK suzgecinde olan semboller (alarm verirlerse BILGI): 48

ALKLC, ANELE, ASTOR, BAYRK, BIGEN, BTCIM, CWENE, DESPC, DSTKF, EDATA, EGEGY, EPLAS, ESEN, EUKYO, GESAN, GLRMK, GOZDE, GRTHO, GSDDE, GUNDG, HEKTS, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SASA, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD

Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir.
