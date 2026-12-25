# Alarm etiketleri (karne hukmune gore)

Karne 2026-12-25T21:37:14.739135+00:00 · SPK suzgeci 2026-12-25 · portfoy kiyasi (P2) {'P2a': 'BEKLIYOR', 'P2b': 'BEKLIYOR', 'P3': 'BEKLIYOR', 'P3_E100': 'BEKLIYOR', 'P5': 'BEKLIYOR', 'P6': 'BEKLIYOR', 'P7': 'BEKLIYOR'}.
Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.

| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |
|---|---|---|---|---|---|---|
| IC_STOP | **IZLE** | ADAY | 249 | 0.241 | 1.25 | -14 / 0.159 |
| P2_DIP_DONUS | **IZLE** | ADAY | 34 | 0.716 | 0.56 | -0 / 0.716 |
| ACIL_CIK | **BILGI** | KENAR_YOK | 49 | -1.502 | -1.5 | -2 / -1.61 |
| EKLEME_ADAYI | **BILGI** | YETERSIZ_ORNEK | 5 | 1.15 | 1.06 | -0 / 1.149 |
| P2_ADAY | **BILGI** | KENAR_YOK | 186 | -0.31 | -1.01 | -4 / -0.371 |
| P3_HACIM_BEKLE | **BILGI** | TERS | 477 | -0.572 | -3.96 | -9 / -0.536 |
| P3_RADAR | **BILGI** | KENAR_YOK | 362 | -0.52 | -2.7 | -6 / -0.435 |
| P3_SKOR_AL | **BILGI** | KENAR_YOK | 427 | -0.615 | -2.41 | -7 / -0.65 |
| P4_HAZIRLIK | **BILGI** | KENAR_YOK | 891 | -0.437 | -3.7 | -11 / -0.412 |
| POZ_AZALT | **BILGI** | KENAR_YOK | 39 | -2.056 | -2.08 | -0 / -2.056 |
| SEKTOR_ROTASYONU | **BILGI** | KENAR_YOK | 700 | -0.283 | -2.01 | -42 / -0.209 |
| STOP_KIRILDI | **BILGI** | YETERSIZ_ORNEK | 3 | -2.432 | -1.0 | -0 / -2.432 |
| TASIMA | **BILGI** | KENAR_YOK | 70 | -0.355 | -1.08 | -3 / -0.325 |

## SPK suzgecinde olan semboller (alarm verirlerse BILGI): 48

ALKLC, ANELE, ASTOR, BAYRK, BIGEN, BTCIM, CWENE, DESPC, DSTKF, EDATA, EGEGY, EPLAS, ESEN, EUKYO, GESAN, GLRMK, GOZDE, GRTHO, GSDDE, GUNDG, HEKTS, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SASA, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD

Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir.
