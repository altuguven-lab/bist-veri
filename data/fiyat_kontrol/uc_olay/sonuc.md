# H10d uc olaylar: tek tek fiyat dogrulamasi

Saglayici: yfinance · 50 olay = 28 bolum · dusus 16 olay, yukselis 34 olay
Olay siniflari: {'TAVAN_SERISI': 16, 'GERCEK_HAREKET': 17, 'TABAN_SERISI': 15, 'FON_KRIZI_COKUSU': 1, 'VERI_SUPHELI': 1}

| Bolum | Yon | Olay | Sinif | Fon krizi listesi | SPK (pencere) | KAP bildirim / anahtar kategoriler |
|---|---|---|---|---|---|---|
| ANELE 2026-11-05..2026-11-05 | YUKSELIS | 1 | TAVAN_SERISI | evet | 2026/73 suc_duyurusu diger; 2026/73 islem_yasagi+tedbir diger; 2026/73 izin_iptali diger | 4 / {'sermaye_bedelsiz_bolunme': 1} |
| ARMGD 2025-12-03..2025-12-03 | YUKSELIS | 1 | GERCEK_HAREKET | - | - | 1 / - |
| CRDFA 2026-09-17..2026-09-18 | DUSUS | 2 | TABAN_SERISI | - | - | 9 / {'ozel_durum': 2} |
| DGNMO 2026-03-31..2026-03-31 | YUKSELIS | 1 | GERCEK_HAREKET | - | - | 0 / - |
| DSTKF 2026-10-08..2026-10-08 | DUSUS | 1 | FON_KRIZI_COKUSU | evet | 2026/59 suc_duyurusu islem_bazli_manipulasyon; 2026/59 izin_iptali islem_bazli_manipulasyon | 3 / {'ozel_durum': 2} |
| EKIM 2026-09-30..2026-09-30 | YUKSELIS | 1 | GERCEK_HAREKET | - | - | 10 / {'pay_alim_satim': 8, 'ozel_durum': 2} |
| ENDAE 2025-05-02..2025-05-02 | YUKSELIS | 1 | GERCEK_HAREKET | - | - | 12 / {'pay_alim_satim': 7, 'ozel_durum': 1} |
| EUPWR 2023-07-05..2023-07-05 | YUKSELIS | 1 | GERCEK_HAREKET | - | - | 8 / {'ozel_durum': 2, 'is_sozlesme_ihale': 1} |
| GMTAS 2025-09-22..2025-09-29 | YUKSELIS | 4 | GERCEK_HAREKET, TAVAN_SERISI | - | - | 1 / - |
| GMTAS 2026-04-10..2026-04-10 | YUKSELIS | 1 | GERCEK_HAREKET | - | - | 5 / - |
| GRTHO 2025-03-03..2025-03-03 | YUKSELIS | 1 | GERCEK_HAREKET | - | - | 10 / {'ozel_durum': 2} |
| GZNMI 2025-11-26..2025-11-27 | YUKSELIS | 2 | TAVAN_SERISI | - | - | 3 / {'ozel_durum': 1} |
| ICBCT 2026-05-12..2026-05-12 | YUKSELIS | 1 | GERCEK_HAREKET | - | - | 3 / - |
| KERVN 2024-02-22..2024-02-22 | YUKSELIS | 1 | TAVAN_SERISI | - | - | 1 / - |
| KLRHO 2025-05-08..2025-05-08 | YUKSELIS | 1 | TAVAN_SERISI | - | - | 3 / {'sermaye_bedelsiz_bolunme': 1, 'ozel_durum': 2} |
| KSTUR 2024-03-29..2024-04-02 | YUKSELIS | 3 | GERCEK_HAREKET, VERI_SUPHELI | - | - | 8 / {'ozel_durum': 1} |
| KUYAS 2026-09-29..2026-09-30 | DUSUS | 2 | TABAN_SERISI | - | - | 6 / {'ozel_durum': 3} |
| LYDYE 2025-10-16..2025-10-17 | YUKSELIS | 2 | GERCEK_HAREKET | - | - | 4 / {'ozel_durum': 1} |
| MANAS 2026-10-30..2026-10-30 | YUKSELIS | 1 | TAVAN_SERISI | - | 2026/77 suc_duyurusu islem_bazli_manipulasyon; 2026/77 izin_iptali islem_bazli_manipulasyon | 3 / - |
| MRSHL 2023-10-04..2023-10-04 | YUKSELIS | 1 | TAVAN_SERISI | - | - | 3 / - |
| NUHCM 2023-09-12..2023-09-12 | YUKSELIS | 1 | TAVAN_SERISI | - | - | 1 / - |
| OYAYO 2023-07-03..2023-07-04 | YUKSELIS | 2 | TAVAN_SERISI | - | - | 17 / {'ozel_durum': 12} |
| POLTK 2023-07-17..2023-07-17 | YUKSELIS | 1 | GERCEK_HAREKET | - | - | 2 / - |
| POLTK 2023-09-29..2023-10-02 | YUKSELIS | 2 | GERCEK_HAREKET, TAVAN_SERISI | - | - | 1 / - |
| POLTK 2023-11-10..2023-11-10 | YUKSELIS | 1 | GERCEK_HAREKET | - | - | 0 / - |
| RALYH 2026-10-09..2026-10-22 | DUSUS | 10 | TABAN_SERISI | - | - | 12 / {'ozel_durum': 4} |
| SAMAT 2023-11-16..2023-11-20 | YUKSELIS | 3 | TAVAN_SERISI | - | - | 3 / {'ozel_durum': 1} |
| SVGYO 2026-09-17..2026-09-17 | DUSUS | 1 | TABAN_SERISI | - | - | 0 / - |

## Olay ayrintisi (fiyat yolu)

| Olay | Getiri (csv) | Yahoo getiri | Fark | Tavan/taban gunu | Marj disi gun | Bolunme | Resmi capraz | Sinif |
|---|---|---|---|---|---|---|---|---|
| 2026-11-05 ANELE | 107.241 | 107.241 | 0.0 | 9/1 | [] | {} | [] | TAVAN_SERISI |
| 2025-12-03 ARMGD | 54.571 | 54.571 | 0.0 | 2/0 | [] | {} | [] | GERCEK_HAREKET |
| 2026-09-17 CRDFA | -61.037 | -61.037 | 0.0 | 0/10 | [] | {} | [('2026-09-30', 7.29, -0.0)] | TABAN_SERISI |
| 2026-09-18 CRDFA | -52.435 | -52.435 | 0.0 | 1/9 | [] | {} | [('2026-09-30', 7.29, -0.0)] | TABAN_SERISI |
| 2026-03-31 DGNMO | 71.268 | 71.268 | 0.0 | 4/0 | [] | {} | [] | GERCEK_HAREKET |
| 2026-10-08 DSTKF | -61.14 | -61.14 | 0.0 | 0/10 | [] | {} | [] | FON_KRIZI_COKUSU |
| 2026-09-30 EKIM | 54.43 | 54.43 | 0.0 | 3/1 | [] | {} | [('2026-09-30', 11.45, -0.0)] | GERCEK_HAREKET |
| 2025-05-02 ENDAE | 50.501 | 50.501 | 0.0 | 2/0 | [] | {} | [] | GERCEK_HAREKET |
| 2023-07-05 EUPWR | 55.186 | 55.186 | 0.0 | 3/0 | [] | {} | [] | GERCEK_HAREKET |
| 2025-09-22 GMTAS | 53.292 | 53.292 | 0.0 | 2/0 | [] | {} | [] | GERCEK_HAREKET |
| 2025-09-25 GMTAS | 57.857 | 57.857 | 0.0 | 4/1 | [] | {} | [] | GERCEK_HAREKET |
| 2025-09-26 GMTAS | 74.527 | 74.527 | 0.0 | 5/1 | [] | {} | [] | TAVAN_SERISI |
| 2025-09-29 GMTAS | 58.581 | 58.581 | 0.0 | 5/1 | [] | {} | [] | TAVAN_SERISI |
| 2026-04-10 GMTAS | 70.0 | 70.0 | 0.0 | 1/0 | [] | {} | [] | GERCEK_HAREKET |
| 2025-03-03 GRTHO | 50.318 | 50.318 | 0.0 | 0/0 | [] | {} | [] | GERCEK_HAREKET |
| 2025-11-26 GZNMI | 56.821 | 56.821 | 0.0 | 5/1 | [] | {} | [] | TAVAN_SERISI |
| 2025-11-27 GZNMI | 59.365 | 59.365 | 0.0 | 5/1 | [] | {} | [] | TAVAN_SERISI |
| 2026-05-12 ICBCT | 51.515 | 51.515 | 0.0 | 4/0 | [] | {} | [] | GERCEK_HAREKET |
| 2024-02-22 KERVN | 81.944 | 81.944 | 0.0 | 5/1 | [] | {} | [] | TAVAN_SERISI |
| 2025-05-08 KLRHO | 74.027 | 74.027 | 0.0 | 7/0 | [] | {} | [] | TAVAN_SERISI |
| 2024-03-29 KSTUR | 93.069 | 94.059 | 0.99 | 4/0 | [] | {} | [] | GERCEK_HAREKET |
| 2024-04-01 KSTUR | 62.252 | 62.003 | -0.25 | 3/0 | [] | {} | [] | GERCEK_HAREKET |
| 2024-04-02 KSTUR | 57.823 | 46.774 | -11.05 | 3/0 | [] | {} | [] | VERI_SUPHELI |
| 2026-09-29 KUYAS | -59.524 | -59.524 | 0.0 | 0/9 | [] | {} | [('2026-09-30', 26.82, -0.0)] | TABAN_SERISI |
| 2026-09-30 KUYAS | -57.196 | -57.196 | 0.0 | 0/9 | [] | {} | [('2026-09-30', 26.82, -0.0)] | TABAN_SERISI |
| 2025-10-16 LYDYE | 55.813 | 55.813 | 0.0 | 3/0 | [] | {} | [] | GERCEK_HAREKET |
| 2025-10-17 LYDYE | 61.774 | 61.774 | 0.0 | 3/0 | [] | {} | [] | GERCEK_HAREKET |
| 2026-10-30 MANAS | 56.522 | 56.522 | 0.0 | 6/2 | [] | {} | [] | TAVAN_SERISI |
| 2023-10-04 MRSHL | 85.489 | 85.489 | 0.0 | 8/1 | [] | {} | [] | TAVAN_SERISI |
| 2023-09-12 NUHCM | 56.0 | 56.0 | 0.0 | 5/0 | [] | {} | [] | TAVAN_SERISI |
| 2023-07-03 OYAYO | 63.675 | 63.675 | 0.0 | 6/0 | [] | {} | [] | TAVAN_SERISI |
| 2023-07-04 OYAYO | 61.627 | 61.627 | 0.0 | 6/0 | [] | {} | [] | TAVAN_SERISI |
| 2023-07-17 POLTK | 57.875 | 57.875 | 0.0 | 2/0 | [] | {} | [] | GERCEK_HAREKET |
| 2023-09-29 POLTK | 56.956 | 56.956 | 0.0 | 4/0 | [] | {} | [] | GERCEK_HAREKET |
| 2023-10-02 POLTK | 65.368 | 65.368 | 0.0 | 5/0 | [] | {} | [] | TAVAN_SERISI |
| 2023-11-10 POLTK | 54.621 | 54.621 | 0.0 | 3/0 | [] | {} | [] | GERCEK_HAREKET |
| 2026-10-09 RALYH | -56.867 | -56.867 | 0.0 | 0/9 | [] | {} | [] | TABAN_SERISI |
| 2026-10-12 RALYH | -56.868 | -56.868 | 0.0 | 0/9 | [] | {} | [] | TABAN_SERISI |
| 2026-10-13 RALYH | -56.846 | -56.846 | 0.0 | 0/9 | [] | {} | [] | TABAN_SERISI |
| 2026-10-14 RALYH | -56.865 | -56.865 | 0.0 | 0/9 | [] | {} | [] | TABAN_SERISI |
| 2026-10-15 RALYH | -56.845 | -56.845 | 0.0 | 0/9 | [] | {} | [] | TABAN_SERISI |
| 2026-10-16 RALYH | -56.841 | -56.841 | 0.0 | 0/9 | [] | {} | [] | TABAN_SERISI |
| 2026-10-19 RALYH | -56.841 | -56.841 | 0.0 | 0/9 | [] | {} | [] | TABAN_SERISI |
| 2026-10-20 RALYH | -61.157 | -61.157 | 0.0 | 0/9 | [] | {} | [] | TABAN_SERISI |
| 2026-10-21 RALYH | -61.142 | -61.142 | 0.0 | 0/10 | [] | {} | [] | TABAN_SERISI |
| 2026-10-22 RALYH | -61.133 | -61.133 | 0.0 | 0/10 | [] | {} | [] | TABAN_SERISI |
| 2023-11-16 SAMAT | 116.241 | 116.241 | 0.0 | 7/0 | [] | {} | [] | TAVAN_SERISI |
| 2023-11-17 SAMAT | 130.291 | 130.291 | 0.0 | 8/0 | [] | {} | [] | TAVAN_SERISI |
| 2023-11-20 SAMAT | 137.694 | 137.694 | 0.0 | 9/0 | [] | {} | [] | TAVAN_SERISI |
| 2026-09-17 SVGYO | -61.032 | -61.032 | 0.0 | 0/10 | [] | {} | [('2026-09-30', 4.91, -0.0)] | TABAN_SERISI |

KAP konulari yalniz konu basligi ve sayidir; metin kopyalanmaz. Yerel kosuda fiyat yolu yoktur (FIYAT_YOK).
Gozlem amaclidir, tavsiye degildir.
