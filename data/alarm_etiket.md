# Alarm etiketleri (karne hukmune gore)

Karne 2026-12-31T11:52:31.714780+00:00 · SPK suzgeci 2026-12-31 · portfoy kiyasi (P2) {'P2a': 'BEKLIYOR', 'P2b': 'BEKLIYOR', 'P3': 'BEKLIYOR', 'P3_E100': 'BEKLIYOR', 'P5': 'BEKLIYOR', 'P6': 'BEKLIYOR', 'P7': 'BEKLIYOR'}.
Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.

| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |
|---|---|---|---|---|---|---|
| IC_STOP | **IZLE** | ADAY | 312 | 0.075 | 0.37 | -14 / -0.004 |
| P2_DIP_DONUS | **IZLE** | ADAY | 36 | 0.539 | 0.48 | -0 / 0.539 |
| ACIL_CIK | **BILGI** | KENAR_YOK | 49 | -1.576 | -1.6 | -2 / -1.683 |
| EKLEME_ADAYI | **BILGI** | YETERSIZ_ORNEK | 6 | 0.958 | 1.11 | -0 / 0.958 |
| P2_ADAY | **BILGI** | KENAR_YOK | 213 | -0.229 | -0.76 | -4 / -0.285 |
| P3_HACIM_BEKLE | **BILGI** | KENAR_YOK | 553 | -0.503 | -3.81 | -11 / -0.476 |
| P3_RADAR | **BILGI** | KENAR_YOK | 398 | -0.498 | -2.52 | -8 / -0.409 |
| P3_SKOR_AL | **BILGI** | KENAR_YOK | 469 | -0.621 | -2.49 | -7 / -0.655 |
| P4_HAZIRLIK | **BILGI** | KENAR_YOK | 971 | -0.427 | -3.89 | -15 / -0.402 |
| POZ_AZALT | **BILGI** | KENAR_YOK | 39 | -2.056 | -2.08 | -0 / -2.056 |
| SEKTOR_ROTASYONU | **BILGI** | KENAR_YOK | 743 | -0.319 | -2.52 | -47 / -0.251 |
| STOP_KIRILDI | **BILGI** | YETERSIZ_ORNEK | 3 | -2.432 | -1.0 | -0 / -2.432 |
| TASIMA | **BILGI** | KENAR_YOK | 86 | -0.074 | -0.21 | -3 / -0.035 |

## SPK suzgecinde olan semboller (alarm verirlerse BILGI): 48

ALKLC, ANELE, ASTOR, BAYRK, BIGEN, BTCIM, CWENE, DESPC, DSTKF, EDATA, EGEGY, EPLAS, ESEN, EUKYO, GESAN, GLRMK, GOZDE, GRTHO, GSDDE, GUNDG, HEKTS, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SASA, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD

Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir.
