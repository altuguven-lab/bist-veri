# Alarm etiketleri (karne hukmune gore)

Karne 2026-12-24T21:32:44.554962+00:00 · SPK suzgeci 2026-12-24 · portfoy kiyasi (P2) {'P2a': 'BEKLIYOR', 'P2b': 'BEKLIYOR', 'P3': 'BEKLIYOR', 'P3_E100': 'BEKLIYOR', 'P5': 'BEKLIYOR', 'P6': 'BEKLIYOR', 'P7': 'BEKLIYOR'}.
Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.

| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |
|---|---|---|---|---|---|---|
| IC_STOP | **IZLE** | ADAY | 240 | 0.25 | 1.2 | -14 / 0.161 |
| P2_DIP_DONUS | **IZLE** | ADAY | 34 | 0.716 | 0.56 | -0 / 0.716 |
| ACIL_CIK | **BILGI** | KENAR_YOK | 49 | -1.502 | -1.5 | -2 / -1.61 |
| EKLEME_ADAYI | **BILGI** | YETERSIZ_ORNEK | 5 | 1.15 | 1.06 | -0 / 1.149 |
| P2_ADAY | **BILGI** | KENAR_YOK | 182 | -0.282 | -0.9 | -4 / -0.343 |
| P3_HACIM_BEKLE | **BILGI** | TERS | 453 | -0.614 | -4.23 | -9 / -0.577 |
| P3_RADAR | **BILGI** | KENAR_YOK | 350 | -0.545 | -2.76 | -6 / -0.457 |
| P3_SKOR_AL | **BILGI** | KENAR_YOK | 419 | -0.672 | -2.64 | -7 / -0.708 |
| P4_HAZIRLIK | **BILGI** | KENAR_YOK | 863 | -0.456 | -3.85 | -11 / -0.431 |
| POZ_AZALT | **BILGI** | KENAR_YOK | 39 | -2.056 | -2.08 | -0 / -2.056 |
| SEKTOR_ROTASYONU | **BILGI** | KENAR_YOK | 681 | -0.283 | -2.01 | -42 / -0.209 |
| STOP_KIRILDI | **BILGI** | YETERSIZ_ORNEK | 3 | -2.432 | -1.0 | -0 / -2.432 |
| TASIMA | **BILGI** | KENAR_YOK | 67 | -0.453 | -1.21 | -3 / -0.423 |

## SPK suzgecinde olan semboller (alarm verirlerse BILGI): 48

ALKLC, ANELE, ASTOR, BAYRK, BIGEN, BTCIM, CWENE, DESPC, DSTKF, EDATA, EGEGY, EPLAS, ESEN, EUKYO, GESAN, GLRMK, GOZDE, GRTHO, GSDDE, GUNDG, HEKTS, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SASA, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD

Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir.
