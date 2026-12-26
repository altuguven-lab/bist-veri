# Alarm etiketleri (karne hukmune gore)

Karne 2026-12-26T14:26:43.003893+00:00 · SPK suzgeci 2026-12-26 · portfoy kiyasi (P2) {'P2a': 'BEKLIYOR', 'P2b': 'BEKLIYOR', 'P3': 'BEKLIYOR', 'P3_E100': 'BEKLIYOR', 'P5': 'BEKLIYOR', 'P6': 'BEKLIYOR', 'P7': 'BEKLIYOR'}.
Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.

| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |
|---|---|---|---|---|---|---|
| IC_STOP | **IZLE** | ADAY | 253 | 0.128 | 0.58 | -14 / 0.041 |
| P2_DIP_DONUS | **IZLE** | ADAY | 35 | 0.602 | 0.5 | -0 / 0.602 |
| ACIL_CIK | **BILGI** | KENAR_YOK | 49 | -1.386 | -1.41 | -2 / -1.486 |
| EKLEME_ADAYI | **BILGI** | YETERSIZ_ORNEK | 5 | 0.958 | 1.11 | -0 / 0.958 |
| P2_ADAY | **BILGI** | KENAR_YOK | 188 | -0.31 | -1.01 | -4 / -0.371 |
| P3_HACIM_BEKLE | **BILGI** | TERS | 491 | -0.522 | -3.48 | -9 / -0.485 |
| P3_RADAR | **BILGI** | KENAR_YOK | 364 | -0.44 | -2.12 | -6 / -0.354 |
| P3_SKOR_AL | **BILGI** | KENAR_YOK | 427 | -0.615 | -2.41 | -7 / -0.65 |
| P4_HAZIRLIK | **BILGI** | KENAR_YOK | 900 | -0.438 | -3.75 | -12 / -0.413 |
| POZ_AZALT | **BILGI** | KENAR_YOK | 39 | -2.056 | -2.08 | -0 / -2.056 |
| SEKTOR_ROTASYONU | **BILGI** | KENAR_YOK | 721 | -0.262 | -1.89 | -43 / -0.187 |
| STOP_KIRILDI | **BILGI** | YETERSIZ_ORNEK | 3 | -2.432 | -1.0 | -0 / -2.432 |
| TASIMA | **BILGI** | KENAR_YOK | 70 | -0.356 | -1.1 | -3 / -0.328 |

## SPK suzgecinde olan semboller (alarm verirlerse BILGI): 48

ALKLC, ANELE, ASTOR, BAYRK, BIGEN, BTCIM, CWENE, DESPC, DSTKF, EDATA, EGEGY, EPLAS, ESEN, EUKYO, GESAN, GLRMK, GOZDE, GRTHO, GSDDE, GUNDG, HEKTS, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SASA, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD

Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir.
