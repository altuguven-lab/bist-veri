# PIT envanteri (salt denetim; hukum degistirmez)

25 deneme klasoru; o tarihteki gercek uyelerle (PIT) calisan: 11; yalniz endeks: 3. Olumlu tarihsel hukmu PIT disi evrenle alinanlar ISARETLI.
Kural 13 yururluk: 2026-12-11 | yururlukten sonra eklenip evren_turu PIT/ENDEKS/ILERI olmayan kayit: h10d, h5

| Klasor | Evren | Deneme | Olumlu hukum | Isaret | Betik |
|---|---|---|---|---|---|
| a4_pit | PIT | 1 | A4_PIT=TARIHSEL_TEYIT |  | a4_pit.py |
| aday_tablosu | BUGUNKU_LISTE+PIT | 0 | - |  | aday_bilgi.py, aday_kart.py, aday_tablosu.py |
| cikis | ENDEKS | 0 | - |  | cikis_ailesi.py |
| fed_dolar | BILINMIYOR | 1 | - |  | fed_dolar_oncu.py |
| h10 | PIT | 3 | H10c=GECTI |  | bist100_tarama.py, h10_yabanci_olay.py |
| h10d | PIT | 0 | - |  | h10d_duyarlilik.py, h10d_eslestirilmis.py, uc_olay_dogrulama.py |
| h11 | PIT | 1 | - |  | h11_yabanci_momentum.py |
| h12 | ENDEKS | 1 | - |  | h12_p4_hacimli.py |
| h2_ileri | ILERI | 0 | - |  | h2_ileri.py, karar_panosu.py |
| h4 | BUGUNKU_LISTE | 1 | - |  | h4_bilanco_surprizi.py, h4_golge.py |
| h4b | BUGUNKU_LISTE | 2 | - |  | h4b_kap_tarihli.py |
| h5 | BUGUNKU_LISTE | 0 | - |  | h5_alarm_filtre.py |
| h6 | BUGUNKU_LISTE+PIT | 1 | - |  | aday_tablosu.py, analist_hedef_arsiv.py, bist100_tarama.py |
| h7 | ENDEKS | 1 | - |  | h7_makro_rejim.py |
| h8 | BUGUNKU_LISTE | 15 | - |  | h8_kesif_bataryasi.py |
| h9 | PIT | 3 | - |  | h9_endeks_olay.py |
| h_testleri | BUGUNKU_LISTE | 3 | H2=ZAYIF (tekrar: H2_ILERI=BEKLIYOR) | **EVET** | h_testleri.py |
| likidite | PIT | 10 | - |  | likidite_pano.py, likidite_sutunlari.py, likidite_test.py |
| portfoy_kiyas | BUGUNKU_LISTE+SABIT_EVREN | 0 | - |  | alarm_etiket.py, karar_panosu.py, p2a_fark.py |
| risk | PIT | 7 | R1=GECTI |  | risk_bataryasi.py |
| risk_r3b | PIT | 1 | - |  | risk_r3b.py |
| risk_r3c | PIT | 1 | - |  | risk_r3c.py |
| s1_yabanci | PIT | 10 | - |  | s1_yabanci.py |
| sagkalim_pit | PIT | 2 | - |  | sagkalim_pit_duyarlilik.py |
| aday_sinyaller (ADAY) * | SABIT_EVREN | None | A4=risk adayi (kuyruk kaybi iyilesmesi; data/aday_sinyaller) (tekrar: TARIHSEL_TEYIT) |  | aday_sinyaller.py |

* elle eklenen aile: aday_sinyaller (ADAY): A1-A4 tarihsel kesif sabit 32 hisseyle; ileri olcum ayni evrenle (ileri donemde yanlilik yok, sonuc buyuk hisselere ozgu); PIT tekrari A4_PIT=TARIHSEL_TEYIT

Not: ileri donem olcumleri (her gun o gunun listesiyle secim) tanim geregi nokta-zamandir; BUGUNKU_LISTE riski yalniz GECMIS veride bugunku listeyle yapilan testler icindir. Siniflama betik metninden otomatik cikarilir; yaklasiktir.

Kural (dis inceleme 10.12): yeni geriye donuk testlerde PIT evren varsayilandir; BUGUNKU_LISTE/SABIT_EVREN ile alinmis olumlu sonuc, PIT ile tekrarlanmadan karar dayanagi yapilmaz. Tekrar YENI deneme sayilir.

Gozlem amaclidir, tavsiye degildir.
