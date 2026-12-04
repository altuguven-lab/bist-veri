# Arastirma defteri (deneme gunlugu)

Gecmis veride degerlendirilen toplam deneme: **129** (alt sinir). Senaryolar: alt 129, merkez 175 (eski kesiflerdeki parametre izgaralari sayildi), ust 350 (merkez x 2). Hukmu bekleyen ileri donem olcumu: 17.

| Aile | On kayit | Deneme | Bekleyen | Son hukum | Not |
|---|---|---|---|---|---|
| ASAMALI | ON_KAYIT_ASAMALI.md | 10 | 0 |  | P3_E30, P3_E100, oran sabit/oynaklik/prim, F1-F3, P6_lik25, gecikme91; asama 3 yeni deneme degil (ayni kurallar) |
| GERIYE_P3 | ON_KAYIT_GERIYE_P3.md | 3 | 0 |  | P3 E32, P3 E100, oran kurali XU030 (sabit liste; hayatta kalma yanlisi) |
| H10 | ON_KAYIT_H10.md | 3 | 0 | {"H10a": "KENAR_YOK", "H10b": "KENAR_YOK", "H10c": "GECTI"} |  |
| H10D | ON_KAYIT_H10D.md | 0 | 2 |  | H10d ve H10e ileri donem |
| H11 | ON_KAYIT_H11.md | 1 | 0 | ZAYIF |  |
| H12 | ON_KAYIT_H12.md | 0 | 1 |  |  |
| H14 | ON_KAYIT_H14.md | 0 | 1 |  |  |
| H16 | ON_KAYIT_H16.md | 0 | 1 |  |  |
| H17 | ON_KAYIT_H17.md | 0 | 1 |  |  |
| H1_H3 | ON_KAYIT_H1_H3.md | 3 | 0 | {"H1": "ELENDI", "H2": "ZAYIF", "H3": "ELENDI"} |  |
| H4 | ON_KAYIT_H4.md | 1 | 0 | ZAYIF |  |
| H4B | ON_KAYIT_H4B.md | 2 | 0 | ELENDI | H4 ile ayni sinyal, ikinci deneme (iki calisma) |
| H4_GOLGE | ON_KAYIT_H4_GOLGE.md | 0 | 1 |  | H4 ileri donem golge |
| H5 | ON_KAYIT_H5.md | 0 | 1 | ARA_RAPOR | ileri donem; ara raporlar hukum degil |
| H6 | ON_KAYIT_H6.md | 6 | 0 | ZAYIF | 5 tek faktor (momentum, dusuk oynaklik, deger, kalite, bilanco surprizi) + bilesik |
| H6_CAPRAZ | ON_KAYIT_H6_CAPRAZ.md | 0 | 0 |  | yeni test degil; H6/F5'in bagimsiz kutuphaneyle tekrari |
| H6_GOLGE | ON_KAYIT_H6_GOLGE.md | 0 | 1 |  | H6 ileri donem golge |
| H7 | ON_KAYIT_H7.md | 4 | 0 | ELENDI | kur, faiz, VIX, trend sinyalleri + bilesik bayrak |
| H8 | ON_KAYIT_H8.md | 15 | 0 | {"X1_temettu_verimi": "KENAR_YOK", "X2_1ay_donus": "KENAR_YOK", "X3_52h_zirve": "KENAR_YOK |  |
| H9 | ON_KAYIT_H9.md | 3 | 0 | {"H9a": "KENAR_YOK", "H9b": "KENAR_YOK", "H9c": "KENAR_YOK"} |  |
| ONCEKI_KESIF |  | 42 | 0 |  | on kayitsiz eski kesif backtest'leri; dosya basina 1 sayildi (alt sinir, izgaralar dahil degil) |
| P3_TASARIM | ON_KAYIT_PORTFOY_KIYAS.md | 3 | 0 |  | P3 skoru momentumlu ve momentumsuz (2); hisse orani sabitleri (0,60 / 0,08) veri gorulerek secildi (1) |
| PORTFOY_KIYAS | ON_KAYIT_PORTFOY_KIYAS.md | 0 | 4 |  | P1, P2, P2b, P3 ileri donem |
| R3B | ON_KAYIT_R3B.md | 8 | 0 | GECTI | R3'un 8 varyanti fazla getiriyle yeniden olculdu |
| R3C | ON_KAYIT_R3C.md | 1 | 0 | STOP_PAHALI |  |
| RISK | ON_KAYIT_RISK.md | 14 | 0 | {"R1": "GECTI", "R2": "KENAR_YOK", "R3": "KENAR_YOK", "R4_F1": "KENAR_YOK", "R4_F2": "KENA | R1, R2, R3 (8 stop varyanti), R4 (4 filtre) |
| SAGLAMLIK | ON_KAYIT_SAGLAMLIK.md | 8 | 0 |  | P6 nokta-zaman, lik50, lik25, temettu, N5, N15, ceyreklik; P5 nokta-zaman |
| TEST_PORTFOYLERI | ON_KAYIT_TEST_PORTFOYLERI.md | 2 | 4 |  | geriye P5, P6; ileri P5-P8 |
| UYGULANABILIRLIK | ON_KAYIT_UYGULANABILIRLIK.md | 0 | 0 |  | yeni secim kurali degil; mevcut P6/P3 secimlerinin islenebilirligi ve kapasitesi |
