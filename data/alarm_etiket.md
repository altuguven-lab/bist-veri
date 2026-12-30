# Alarm etiketleri (karne hukmune gore)

Karne 2026-12-30T22:29:25.977995+00:00 · SPK suzgeci 2026-12-30 · portfoy kiyasi (P2) {'P2a': 'BEKLIYOR', 'P2b': 'BEKLIYOR', 'P3': 'BEKLIYOR', 'P3_E100': 'BEKLIYOR', 'P5': 'BEKLIYOR', 'P6': 'BEKLIYOR', 'P7': 'BEKLIYOR'}.
Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.

| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |
|---|---|---|---|---|---|---|
| IC_STOP | **IZLE** | ADAY | 274 | 0.081 | 0.39 | -14 / -0.002 |
| P2_DIP_DONUS | **IZLE** | ADAY | 35 | 0.559 | 0.48 | -0 / 0.559 |
| ACIL_CIK | **BILGI** | KENAR_YOK | 49 | -1.576 | -1.6 | -2 / -1.683 |
| EKLEME_ADAYI | **BILGI** | YETERSIZ_ORNEK | 6 | 0.958 | 1.11 | -0 / 0.958 |
| P2_ADAY | **BILGI** | KENAR_YOK | 199 | -0.296 | -0.98 | -4 / -0.354 |
| P3_HACIM_BEKLE | **BILGI** | KENAR_YOK | 519 | -0.512 | -3.72 | -10 / -0.479 |
| P3_RADAR | **BILGI** | KENAR_YOK | 379 | -0.486 | -2.44 | -8 / -0.396 |
| P3_SKOR_AL | **BILGI** | KENAR_YOK | 448 | -0.629 | -2.52 | -7 / -0.663 |
| P4_HAZIRLIK | **BILGI** | KENAR_YOK | 933 | -0.425 | -3.8 | -14 / -0.397 |
| POZ_AZALT | **BILGI** | KENAR_YOK | 39 | -2.056 | -2.08 | -0 / -2.056 |
| SEKTOR_ROTASYONU | **BILGI** | KENAR_YOK | 743 | -0.296 | -2.23 | -45 / -0.223 |
| STOP_KIRILDI | **BILGI** | YETERSIZ_ORNEK | 3 | -2.432 | -1.0 | -0 / -2.432 |
| TASIMA | **BILGI** | KENAR_YOK | 76 | -0.074 | -0.21 | -3 / -0.035 |

## SPK suzgecinde olan semboller (alarm verirlerse BILGI): 48

ALKLC, ANELE, ASTOR, BAYRK, BIGEN, BTCIM, CWENE, DESPC, DSTKF, EDATA, EGEGY, EPLAS, ESEN, EUKYO, GESAN, GLRMK, GOZDE, GRTHO, GSDDE, GUNDG, HEKTS, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SASA, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD

Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir.
