# Alarm etiketleri (karne hukmune gore)

Karne 2026-12-15T13:01:33.357907+00:00 · SPK suzgeci 2026-12-15 · portfoy kiyasi (P2) {'P2a': 'BEKLIYOR', 'P2b': 'BEKLIYOR', 'P3': 'BEKLIYOR', 'P3_E100': 'BEKLIYOR', 'P5': 'BEKLIYOR', 'P6': 'BEKLIYOR', 'P7': 'BEKLIYOR'}.
Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.

| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |
|---|---|---|---|---|---|---|
| P2_DIP_DONUS | **IZLE** | ADAY | 31 | 0.716 | 0.56 | -0 / 0.716 |
| ACIL_CIK | **BILGI** | KENAR_YOK | 46 | -1.381 | -1.36 | -2 / -1.486 |
| EKLEME_ADAYI | **BILGI** | YETERSIZ_ORNEK | 4 | 1.801 | 1.47 | -0 / 1.801 |
| IC_STOP | **BILGI** | KENAR_YOK | 171 | 0.003 | 0.01 | -10 / -0.003 |
| P2_ADAY | **BILGI** | KENAR_YOK | 163 | -0.351 | -0.98 | -4 / -0.425 |
| P3_HACIM_BEKLE | **BILGI** | KENAR_YOK | 350 | -0.644 | -3.81 | -8 / -0.612 |
| P3_RADAR | **BILGI** | KENAR_YOK | 307 | -0.436 | -2.07 | -5 / -0.352 |
| P3_SKOR_AL | **BILGI** | KENAR_YOK | 388 | -0.644 | -2.3 | -7 / -0.684 |
| P4_HAZIRLIK | **BILGI** | KENAR_YOK | 743 | -0.424 | -3.5 | -8 / -0.416 |
| POZ_AZALT | **BILGI** | KENAR_YOK | 39 | -2.056 | -2.08 | -0 / -2.056 |
| SEKTOR_ROTASYONU | **BILGI** | KENAR_YOK | 611 | -0.259 | -1.7 | -39 / -0.202 |
| STOP_KIRILDI | **BILGI** | YETERSIZ_ORNEK | 3 | -2.432 | -1.0 | -0 / -2.432 |
| TASIMA | **BILGI** | KENAR_YOK | 45 | -0.396 | -0.89 | -3 / -0.349 |

## SPK suzgecinde olan semboller (alarm verirlerse BILGI): 49

ALKLC, ANELE, ASTOR, BARMA, BAYRK, BIGEN, BTCIM, CWENE, DESPC, DSTKF, EDATA, EGEGY, EPLAS, ESEN, EUKYO, GESAN, GLRMK, GOZDE, GRTHO, GSDDE, GUNDG, HEKTS, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SASA, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD

Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir.
