# Portfoy kiyasi: XU030 + risk kurali <-> alarm sistemi

Uretim 2026-12-19T13:33 UTC | on kayit `353a13ceec5129a5` | kayit tarihi 2026-12-03

Salt olcum, tavsiye degildir, emir uretmez. Kurallar ON_KAYIT_PORTFOY_KIYAS.md'de.

Alarm arsivi (Asama A donemi): 2373 olay (520 giris, 223 cikis); aylik {'2026-07': 35, '2026-08': 311, '2026-09': 160, '2026-10': 465, '2026-11': 1144, '2026-12': 258}; dosya 3160 satir, sha256 `ee097976c37265fa`. Asama A islemleri: islemler_asamaA.csv. Surumler arasi islem farki: p2a_fark.md (elle calisan 'P2a surum farki' is akisi).

## Asama A (gecmis, betimleyici)

| Portfoy | Seans | Islem | Toplam % | Maks dusus % | Yillik % | Vol % | CVaR5 % | Getiri/vol | Isabet % |
|---|---|---|---|---|---|---|---|---|---|
| P0 | 104 | - | -17.12 | -22.52 | -36.56 | 26.72 | -3.517 | -1.57 | - |
| P1 | 104 | - | -15.65 | -21.11 | -33.79 | 25.26 | -3.294 | -1.51 | - |
| P2a | 104 | 60 | 2.18 | -3.06 | 5.36 | 8.76 | -1.043 | 0.64 | 35.0 |
| P2b | 104 | 19 | 10.22 | -3.65 | 26.59 | 3.49 | -0.663 | 6.77 | 31.6 |

- Plasebo P2a: gercek %2.18 | plasebo medyan %4.995 (%5-%95: -0.071 / 9.966) | p=0.823 (n=1000)
- Plasebo P2b: gercek %10.219 | plasebo medyan %10.447 (%5-%95: 8.403 / 12.588) | p=0.574 (n=1000)

### Karar tablosu (bilgi; hukmu degistirmez)

| Portfoy | Olgun seans | Islem | Ort. hisse payi % | P2 toplam % | Nakit % | P1e maliyetsiz % | P1e maliyetli % | P2 - P1e maliyetli (puan) | P2 maliyet etkisi (puan) | 2x maliyetle P2 - P1e (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| P2a | - (gecmis; hukum yok) | 60 | 26.7 | 2.18 | 16.246 | 10.184 | 9.51 | -7.33 | 1.276 | -7.922 |
| P2b | - (gecmis; hukum yok) | 19 | 4.3 | 10.219 | 16.246 | 12.162 | 12.043 | -1.824 | 0.435 | -2.137 |

P1e: her gun P2'nin bir onceki gun kapanis hisse payi kadar XU030, kalani nakit (TCMB politika faizi). Tek hesap motoru (p2_ayristirma.esit_maruziyet): hisse ve nakit bakiyeleri ayri tasinir; maliyet, GERCEKLESEN agirliktan hedefe olan fark uzerinden. Maliyetli = tek yon %0,125; 2x = %0,25. Nakit katkisi (sonuc.json) toplamsal yaklasiktir. Toplamlar ayni tarih araligi icindir; kucuk orneklemde yilliklandirilmaz.

### 2x2 secim ve zamanlama (Asama A, gecmis; kesif - hukum yok)

Seans 104, sabit pay w = 0.226, P2a ortalama dinamik pay 0.2667. C'de P2a bos oldugu icin XU030'da beklenen gun: 18; C dengeleme: 51.

| | Sabit pay | Dinamik pay |
|---|---|---|
| Pasif XU030 | A %8.121 | B (P1e) %9.51 |
| Sistemin hisseleri | C %4.402 | D (P2a) %2.18 |

| Karsit | Gunluk farklarin toplami (puan) | NW t | Bilesik getiri farki (puan) |
|---|---|---|---|
| B-A zamanlama | 1.317 | 0.42 | 1.389 |
| C-A secim (sabit pay) | -3.456 | -1.15 | -3.719 |
| D-B secim (dinamik pay) | -6.891 | -1.48 | -7.33 |
| D-B-C+A etkilesim | -3.435 | -1.22 | -3.611 |
| (bilgi) C-A' (A, C ile ayni gunlerde dengelenir) | -3.399 | -1.11 | -3.659 |
| (bilgi) C-A maliyetsiz | -2.115 | -0.7 | - |

Maliyetsiz: C %5.82, A %8.131. C-A ile maliyetsiz C-A arasindaki fark, C'nin sepet degisimlerindeki dengeleme maliyetidir.

A' kontrol kolu: %8.061 (51 dengeleme; A ayda bir). A - A' bilesik 0.06 puan = yalniz dengeleme sikligi ve maruziyet kaymasinin etkisi. C-A' farki bu etkiden arindirilmis secim farkidir (bilgi; hukum C-A ile).

Olcekler: 'gunluk farklarin toplami' karsitlarin NW t testinin olcegidir; 'bilesik getiri farki' iki kolun donem sonu toplam getirilerinin farkidir. Ikisi bilesiklesme nedeniyle ayrisabilir. D (P2a) acilista, diger kollar kapanistan kapanisa hesaplanir.
w kaynagi: ON_KAYIT_2X2 (onay 17.12.2026), P2a'nin Asama A ortalama hisse payi; alarm arsivi kurtarilmadan onceki surumle (12.12.2026 alarm karnesi, Ekim 97 olay) hesaplandi. Bu tablonun doneminde P2a ortalama payi 0.2667; on kayit geregi w degismez.

Ana karsitlar C-A (secim) ve B-A (zamanlama); hukum yalniz Asama B'de, 120. seansta (ON_KAYIT_2X2). Gozlem amaclidir.

### POZ_AZALT golge: koru / yari / cik (Asama A, gecmis; ON_KAYIT_POZ_AZALT)

Seans 104. Yalniz P2a'nin tuttugu pozisyonlardaki POZ_AZALT olaylari; diger her sey ayni.

| Kural | Toplam % | En buyuk dusus % | En kotu 5 islem ort. % | Islem | POZ_AZALT olayi |
|---|---|---|---|---|---|
| cik | 2.18 | -3.061 | -15.295 | 60 | 4 |
| yari | 2.92 | -3.061 | -14.991 | 61 | 3 |
| koru | 2.998 | -3.061 | -14.991 | 59 | 3 |

Olay duzeyinde 'koru - cik' (POZ_AZALT sonrasi tutmanin brut getirisi): ortalama 1.051%, pozitif oran 0.333 (3 olay). Cik kuralinda 10 seans icinde yeniden giris: 1 (yeni giris fiyati / cikis fiyati ort. 0.0%). T4a (TRALT 15.12): donemde yok ya da P2a pozisyonu degil.

| Gun | Hisse | Cik: cikis | Koru: cikis (neden) | Koru - cik % |
|---|---|---|---|---|
| 2026-07-28 | GARAN | 2026-07-29 @ 127.5 | 2026-08-10 @ 126.6 (zaman_stopu) | -0.706 |
| 2026-11-10 | SAHOL | 2026-11-11 @ 87.2 | 2026-11-11 @ 87.2 (cikis_alarmi) | 0.0 |
| 2026-08-07 | KCHOL | 2026-08-10 @ 199.5 | 2026-08-14 @ 207.2 (zaman_stopu) | 3.86 |

Hukum yalniz ileri donemde, ilk 40 olayla bir kez (ON_KAYIT_POZ_AZALT); Pine degisikligi ayrica karar ister. Gozlem amaclidir, tavsiye degildir.

## Asama B (ileri, baglayici)

| Portfoy | Seans | Islem | Toplam % | Maks dusus % | Yillik % | Vol % | CVaR5 % | Getiri/vol | Isabet % |
|---|---|---|---|---|---|---|---|---|---|
| P0 | 10 | - | 1.45 | -2.22 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P1 | 10 | - | 1.45 | -2.22 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P2a | 10 | 7 | 0.94 | -0.37 | (n<60) | (n<60) | (n<60) | (n<60) | 42.9 |
| P2b | 10 | 4 | 0.12 | -0.98 | (n<60) | (n<60) | (n<60) | (n<60) | 50.0 |
| P3 | 10 | - | 0.92 | -0.93 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P3_E100 | 10 | - | 1.24 | -0.15 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P5 | 10 | - | 1.84 | -0.73 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P6 | 10 | - | 1.33 | -0.75 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P7 | 10 | - | 1.0 | -1.06 | (n<60) | (n<60) | (n<60) | (n<60) | - |

- Plasebo P2a: gercek %0.936 | plasebo medyan %1.236 (%5-%95: -0.086 / 2.659) | p=0.626 (n=1000)
- Plasebo P2b: gercek %0.115 | plasebo medyan %1.529 (%5-%95: 0.28 / 2.823) | p=0.966 (n=1000)
- Plasebo P3: gercek %0.92 | plasebo medyan %0.531 (%5-%95: -0.326 / 1.562) | p=0.254 (n=1000)
- Plasebo P3_E100: gercek %1.235 | plasebo medyan %0.7 (%5-%95: 0.088 / 1.33) | p=0.084 (n=1000)
- Plasebo P5: gercek %1.844 | plasebo medyan %0.178 (%5-%95: -0.928 / 1.262) | p=0.012 (n=1000)
- Plasebo P6: gercek %1.33 | plasebo medyan %0.178 (%5-%95: -0.928 / 1.262) | p=0.041 (n=1000)
- Plasebo P7: gercek %0.996 | plasebo medyan %0.178 (%5-%95: -0.928 / 1.262) | p=0.113 (n=1000)

### Karar tablosu (bilgi; hukmu degistirmez)

| Portfoy | Olgun seans | Islem | Ort. hisse payi % | P2 toplam % | Nakit % | P1e maliyetsiz % | P1e maliyetli % | P2 - P1e maliyetli (puan) | P2 maliyet etkisi (puan) | 2x maliyetle P2 - P1e (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| P2a | 10/120 | 7 | 29.3 | 0.936 | 1.389 | 2.123 | 2.046 | -1.11 | 0.183 | -1.217 |
| P2b | 10/120 | 4 | 24.3 | 0.115 | 1.389 | 1.919 | 1.861 | -1.746 | 0.12 | -1.807 |

P1e: her gun P2'nin bir onceki gun kapanis hisse payi kadar XU030, kalani nakit (TCMB politika faizi). Tek hesap motoru (p2_ayristirma.esit_maruziyet): hisse ve nakit bakiyeleri ayri tasinir; maliyet, GERCEKLESEN agirliktan hedefe olan fark uzerinden. Maliyetli = tek yon %0,125; 2x = %0,25. Nakit katkisi (sonuc.json) toplamsal yaklasiktir. Toplamlar ayni tarih araligi icindir; kucuk orneklemde yilliklandirilmaz.

### 2x2 secim ve zamanlama (Asama B, ileri; ON_KAYIT_2X2)

Seans 10, sabit pay w = 0.226, P2a ortalama dinamik pay 0.2932. C'de P2a bos oldugu icin XU030'da beklenen gun: 1; C dengeleme: 7.

| | Sabit pay | Dinamik pay |
|---|---|---|
| Pasif XU030 | A %1.403 | B (P1e) %2.046 |
| Sistemin hisseleri | C %1.149 | D (P2a) %0.936 |

| Karsit | Gunluk farklarin toplami (puan) | NW t | Bilesik getiri farki (puan) |
|---|---|---|---|
| B-A zamanlama | 0.636 | None | 0.643 |
| C-A secim (sabit pay) | -0.252 | None | -0.254 |
| D-B secim (dinamik pay) | -1.101 | None | -1.11 |
| D-B-C+A etkilesim | -0.848 | None | -0.856 |
| (bilgi) C-A' (A, C ile ayni gunlerde dengelenir) | -0.266 | None | -0.268 |
| (bilgi) C-A maliyetsiz | -0.066 | None | - |

Maliyetsiz: C %1.337, A %1.403. C-A ile maliyetsiz C-A arasindaki fark, C'nin sepet degisimlerindeki dengeleme maliyetidir.

A' kontrol kolu: %1.417 (7 dengeleme; A ayda bir). A - A' bilesik -0.014 puan = yalniz dengeleme sikligi ve maruziyet kaymasinin etkisi. C-A' farki bu etkiden arindirilmis secim farkidir (bilgi; hukum C-A ile).

Olcekler: 'gunluk farklarin toplami' karsitlarin NW t testinin olcegidir; 'bilesik getiri farki' iki kolun donem sonu toplam getirilerinin farkidir. Ikisi bilesiklesme nedeniyle ayrisabilir. D (P2a) acilista, diger kollar kapanistan kapanisa hesaplanir.
w kaynagi: ON_KAYIT_2X2 (onay 17.12.2026), P2a'nin Asama A ortalama hisse payi; alarm arsivi kurtarilmadan onceki surumle (12.12.2026 alarm karnesi, Ekim 97 olay) hesaplandi. Bu tablonun doneminde P2a ortalama payi 0.2932; on kayit geregi w degismez.

Ana karsitlar C-A (secim) ve B-A (zamanlama); hukum yalniz Asama B'de, 120. seansta (ON_KAYIT_2X2). Gozlem amaclidir.

### POZ_AZALT golge: koru / yari / cik (Asama B, ileri; ON_KAYIT_POZ_AZALT)

Seans 10. Yalniz P2a'nin tuttugu pozisyonlardaki POZ_AZALT olaylari; diger her sey ayni.

| Kural | Toplam % | En buyuk dusus % | En kotu 5 islem ort. % | Islem | POZ_AZALT olayi |
|---|---|---|---|---|---|
| cik | 0.936 | -0.374 | -1.157 | 7 | 0 |
| yari | 0.936 | -0.374 | -1.157 | 7 | 0 |
| koru | 0.936 | -0.374 | -1.157 | 7 | 0 |

Olay duzeyinde 'koru - cik' (POZ_AZALT sonrasi tutmanin brut getirisi): ortalama None%, pozitif oran None (0 olay). Cik kuralinda 10 seans icinde yeniden giris: 0 (yeni giris fiyati / cikis fiyati ort. None%). T4a (TRALT 15.12): donemde yok ya da P2a pozisyonu degil.

**Hukum (ileri, ilk 40 olay): BEKLIYOR** {"olay": 0, "gereken": 40}

Hukum yalniz ileri donemde, ilk 40 olayla bir kez (ON_KAYIT_POZ_AZALT); Pine degisikligi ayrica karar ister. Gozlem amaclidir, tavsiye degildir.

## Hukum (Asama B)

- P2a: **BEKLIYOR** {"gun": 10, "gerekli": 120, "bilgi": {"n_gun": 10, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 241.49, "mde_yillik_sharpe_yaklasik": 12.48, "blok_bootstrap_ga95_yillik_puan": [-95.61, 83.31], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 10, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P2a", "resmi_bakislar": 0, "yeni_kayit": []}}
- P2b: **BEKLIYOR** {"gun": 10, "gerekli": 120, "bilgi": {"n_gun": 10, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 247.84, "mde_yillik_sharpe_yaklasik": 12.48, "blok_bootstrap_ga95_yillik_puan": [-122.41, 48.85], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 10, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P2b", "resmi_bakislar": 0, "yeni_kayit": []}}
- P3: **BEKLIYOR** {"gun": 10, "gerekli": 120, "bilgi": {"n_gun": 10, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 189.63, "mde_yillik_sharpe_yaklasik": 12.48, "blok_bootstrap_ga95_yillik_puan": [-66.16, 48.85], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 10, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P3", "resmi_bakislar": 0, "yeni_kayit": []}}
- P3_E100: **BEKLIYOR** {"gun": 10, "gerekli": 120, "bilgi": {"n_gun": 10, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 237.44, "mde_yillik_sharpe_yaklasik": 12.48, "blok_bootstrap_ga95_yillik_puan": [-73.13, 71.31], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 10, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P3_E100", "resmi_bakislar": 0, "yeni_kayit": []}}
- P5: **BEKLIYOR** {"gun": 10, "gerekli": 120, "bilgi": {"n_gun": 10, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 204.46, "mde_yillik_sharpe_yaklasik": 12.48, "blok_bootstrap_ga95_yillik_puan": [-35.8, 82.75], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 10, "N": 120, "birim": "islem gunu", "onayli": false, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "not": "grup-ardisik kapsami disi (yalniz P2a, P2b, P3, P3_E100); bilgi"}}
- P6: **BEKLIYOR** {"gun": 10, "gerekli": 120, "bilgi": {"n_gun": 10, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 210.14, "mde_yillik_sharpe_yaklasik": 12.48, "blok_bootstrap_ga95_yillik_puan": [-52.87, 70.42], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 10, "N": 120, "birim": "islem gunu", "onayli": false, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "not": "grup-ardisik kapsami disi (yalniz P2a, P2b, P3, P3_E100); bilgi"}}
- P7: **BEKLIYOR** {"gun": 10, "gerekli": 120, "bilgi": {"n_gun": 10, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 216.8, "mde_yillik_sharpe_yaklasik": 12.48, "blok_bootstrap_ga95_yillik_puan": [-56.23, 82.89], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 10, "N": 120, "birim": "islem gunu", "onayli": false, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "not": "grup-ardisik kapsami disi (yalniz P2a, P2b, P3, P3_E100); bilgi"}}

### Bilgi (hukmu degistirmez; 09.12 paket99)

- P2a: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 241.49 puan (~Sharpe 12.48) | blok bootstrap GA95 [-95.61, 83.31] puan
- P2b: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 247.84 puan (~Sharpe 12.48) | blok bootstrap GA95 [-122.41, 48.85] puan
- P3: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 189.63 puan (~Sharpe 12.48) | blok bootstrap GA95 [-66.16, 48.85] puan
- P3_E100: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 237.44 puan (~Sharpe 12.48) | blok bootstrap GA95 [-73.13, 71.31] puan
- P5: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 204.46 puan (~Sharpe 12.48) | blok bootstrap GA95 [-35.8, 82.75] puan
- P6: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 210.14 puan (~Sharpe 12.48) | blok bootstrap GA95 [-52.87, 70.42] puan
- P7: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 216.8 puan (~Sharpe 12.48) | blok bootstrap GA95 [-56.23, 82.89] puan
- P2a kapasite/sinir yuzunden yapilamayan giris: 43 {'maks_pozisyon': 43}
- P2b kapasite/sinir yuzunden yapilamayan giris: 42 {'maks_pozisyon': 42}
