# Portfoy kiyasi: XU030 + risk kurali <-> alarm sistemi

Uretim 2026-12-26T14:26 UTC | on kayit `353a13ceec5129a5` | kayit tarihi 2026-12-03

Salt olcum, tavsiye degildir, emir uretmez. Kurallar ON_KAYIT_PORTFOY_KIYAS.md'de.

Alarm arsivi (Asama A donemi): 2373 olay (520 giris, 223 cikis); aylik {'2026-07': 35, '2026-08': 311, '2026-09': 160, '2026-10': 465, '2026-11': 1144, '2026-12': 258}; dosya 3492 satir, sha256 `1361d84bc62efd9e`. Asama A islemleri: islemler_asamaA.csv. Surumler arasi islem farki: p2a_fark.md (elle calisan 'P2a surum farki' is akisi).

## Asama A (gecmis, betimleyici)

| Portfoy | Seans | Islem | Toplam % | Maks dusus % | Yillik % | Vol % | CVaR5 % | Getiri/vol | Isabet % |
|---|---|---|---|---|---|---|---|---|---|
| P0 | 104 | - | -17.12 | -22.52 | -36.56 | 26.72 | -3.517 | -1.57 | - |
| P1 | 104 | - | -15.65 | -21.11 | -33.79 | 25.26 | -3.294 | -1.51 | - |
| P2a | 104 | 60 | 2.18 | -3.06 | 5.36 | 8.76 | -1.043 | 0.64 | 35.0 |
| P2b | 104 | 19 | 10.22 | -3.65 | 26.59 | 3.49 | -0.663 | 6.77 | 31.6 |

- Plasebo P2a: gercek %2.18 | plasebo medyan %4.87 (%5-%95: -0.115 / 10.873) | p=0.796 (n=1000)
- Plasebo P2b: gercek %10.219 | plasebo medyan %10.424 (%5-%95: 8.27 / 12.579) | p=0.567 (n=1000)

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
| P0 | 14 | - | 2.56 | -2.22 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P1 | 14 | - | 2.56 | -2.22 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P2a | 14 | 16 | 1.84 | -0.57 | (n<60) | (n<60) | (n<60) | (n<60) | 50.0 |
| P2b | 14 | 11 | 0.88 | -0.98 | (n<60) | (n<60) | (n<60) | (n<60) | 54.5 |
| P3 | 14 | - | 1.31 | -0.93 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P3_E100 | 14 | - | 2.13 | -0.17 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P5 | 14 | - | 1.72 | -0.73 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P6 | 14 | - | 2.4 | -0.75 | (n<60) | (n<60) | (n<60) | (n<60) | - |
| P7 | 14 | - | 0.6 | -1.06 | (n<60) | (n<60) | (n<60) | (n<60) | - |

- Plasebo P2a: gercek %1.837 | plasebo medyan %1.112 (%5-%95: -0.819 / 2.935) | p=0.241 (n=1000)
- Plasebo P2b: gercek %0.879 | plasebo medyan %1.397 (%5-%95: -0.275 / 3.021) | p=0.683 (n=1000)
- Plasebo P3: gercek %1.309 | plasebo medyan %0.82 (%5-%95: -0.458 / 2.065) | p=0.253 (n=1000)
- Plasebo P3_E100: gercek %2.129 | plasebo medyan %0.98 (%5-%95: 0.267 / 1.732) | p=0.005 (n=1000)
- Plasebo P5: gercek %1.716 | plasebo medyan %0.197 (%5-%95: -1.05 / 1.533) | p=0.034 (n=1000)
- Plasebo P6: gercek %2.403 | plasebo medyan %0.197 (%5-%95: -1.05 / 1.533) | p=0.003 (n=1000)
- Plasebo P7: gercek %0.598 | plasebo medyan %0.197 (%5-%95: -1.05 / 1.533) | p=0.326 (n=1000)

### Karar tablosu (bilgi; hukmu degistirmez)

| Portfoy | Olgun seans | Islem | Ort. hisse payi % | P2 toplam % | Nakit % | P1e maliyetsiz % | P1e maliyetli % | P2 - P1e maliyetli (puan) | P2 maliyet etkisi (puan) | 2x maliyetle P2 - P1e (puan) |
|---|---|---|---|---|---|---|---|---|---|---|
| P2a | 14/120 | 16 | 29.7 | 1.837 | 1.99 | 2.724 | 2.608 | -0.771 | 0.35 | -1.005 |
| P2b | 14/120 | 11 | 24.7 | 0.879 | 1.99 | 2.27 | 2.16 | -1.281 | 0.24 | -1.411 |

P1e: her gun P2'nin bir onceki gun kapanis hisse payi kadar XU030, kalani nakit (TCMB politika faizi). Tek hesap motoru (p2_ayristirma.esit_maruziyet): hisse ve nakit bakiyeleri ayri tasinir; maliyet, GERCEKLESEN agirliktan hedefe olan fark uzerinden. Maliyetli = tek yon %0,125; 2x = %0,25. Nakit katkisi (sonuc.json) toplamsal yaklasiktir. Toplamlar ayni tarih araligi icindir; kucuk orneklemde yilliklandirilmaz.

### 2x2 secim ve zamanlama (Asama B, ileri; ON_KAYIT_2X2)

Seans 14, sabit pay w = 0.226, P2a ortalama dinamik pay 0.2975. C'de P2a bos oldugu icin XU030'da beklenen gun: 1; C dengeleme: 11.

| | Sabit pay | Dinamik pay |
|---|---|---|
| Pasif XU030 | A %2.12 | B (P1e) %2.608 |
| Sistemin hisseleri | C %2.182 | D (P2a) %1.837 |

| Karsit | Gunluk farklarin toplami (puan) | NW t | Bilesik getiri farki (puan) |
|---|---|---|---|
| B-A zamanlama | 0.484 | None | 0.488 |
| C-A secim (sabit pay) | 0.061 | None | 0.062 |
| D-B secim (dinamik pay) | -0.759 | None | -0.771 |
| D-B-C+A etkilesim | -0.82 | None | -0.833 |
| (bilgi) C-A' (A, C ile ayni gunlerde dengelenir) | 0.045 | None | 0.046 |
| (bilgi) C-A maliyetsiz | 0.339 | None | - |

Maliyetsiz: C %2.466, A %2.12. C-A ile maliyetsiz C-A arasindaki fark, C'nin sepet degisimlerindeki dengeleme maliyetidir.

A' kontrol kolu: %2.136 (11 dengeleme; A ayda bir). A - A' bilesik -0.016 puan = yalniz dengeleme sikligi ve maruziyet kaymasinin etkisi. C-A' farki bu etkiden arindirilmis secim farkidir (bilgi; hukum C-A ile).

Olcekler: 'gunluk farklarin toplami' karsitlarin NW t testinin olcegidir; 'bilesik getiri farki' iki kolun donem sonu toplam getirilerinin farkidir. Ikisi bilesiklesme nedeniyle ayrisabilir. D (P2a) acilista, diger kollar kapanistan kapanisa hesaplanir.
w kaynagi: ON_KAYIT_2X2 (onay 17.12.2026), P2a'nin Asama A ortalama hisse payi; alarm arsivi kurtarilmadan onceki surumle (12.12.2026 alarm karnesi, Ekim 97 olay) hesaplandi. Bu tablonun doneminde P2a ortalama payi 0.2975; on kayit geregi w degismez.

Ana karsitlar C-A (secim) ve B-A (zamanlama); hukum yalniz Asama B'de, 120. seansta (ON_KAYIT_2X2). Gozlem amaclidir.

### POZ_AZALT golge: koru / yari / cik (Asama B, ileri; ON_KAYIT_POZ_AZALT)

Seans 14. Yalniz P2a'nin tuttugu pozisyonlardaki POZ_AZALT olaylari; diger her sey ayni.

| Kural | Toplam % | En buyuk dusus % | En kotu 5 islem ort. % | Islem | POZ_AZALT olayi |
|---|---|---|---|---|---|
| cik | 1.837 | -0.571 | -2.916 | 16 | 0 |
| yari | 1.837 | -0.571 | -2.916 | 16 | 0 |
| koru | 1.837 | -0.571 | -2.916 | 16 | 0 |

Olay duzeyinde 'koru - cik' (POZ_AZALT sonrasi tutmanin brut getirisi): ortalama None%, pozitif oran None (0 olay). Cik kuralinda 10 seans icinde yeniden giris: 0 (yeni giris fiyati / cikis fiyati ort. None%). T4a (TRALT 15.12): donemde yok ya da P2a pozisyonu degil.

**Hukum (ileri, ilk 40 olay): BEKLIYOR** {"olay": 0, "gereken": 40}

Hukum yalniz ileri donemde, ilk 40 olayla bir kez (ON_KAYIT_POZ_AZALT); Pine degisikligi ayrica karar ister. Gozlem amaclidir, tavsiye degildir.

## Hukum (Asama B)

- P2a: **BEKLIYOR** {"gun": 14, "gerekli": 120, "bilgi": {"n_gun": 14, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 181.44, "mde_yillik_sharpe_yaklasik": 10.55, "blok_bootstrap_ga95_yillik_puan": [-100.72, 38.32], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 14, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P2a", "resmi_bakislar": 0, "yeni_kayit": []}}
- P2b: **BEKLIYOR** {"gun": 14, "gerekli": 120, "bilgi": {"n_gun": 14, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 186.65, "mde_yillik_sharpe_yaklasik": 10.55, "blok_bootstrap_ga95_yillik_puan": [-121.73, 7.46], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 14, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P2b", "resmi_bakislar": 0, "yeni_kayit": []}}
- P3: **BEKLIYOR** {"gun": 14, "gerekli": 120, "bilgi": {"n_gun": 14, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 147.14, "mde_yillik_sharpe_yaklasik": 10.55, "blok_bootstrap_ga95_yillik_puan": [-83.22, 34.49], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 14, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P3", "resmi_bakislar": 0, "yeni_kayit": []}}
- P3_E100: **BEKLIYOR** {"gun": 14, "gerekli": 120, "bilgi": {"n_gun": 14, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 183.65, "mde_yillik_sharpe_yaklasik": 10.55, "blok_bootstrap_ga95_yillik_puan": [-84.74, 47.5], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 14, "N": 120, "birim": "islem gunu", "onayli": true, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "kol": "P3_E100", "resmi_bakislar": 0, "yeni_kayit": []}}
- P5: **BEKLIYOR** {"gun": 14, "gerekli": 120, "bilgi": {"n_gun": 14, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 161.34, "mde_yillik_sharpe_yaklasik": 10.55, "blok_bootstrap_ga95_yillik_puan": [-100.51, 67.86], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 14, "N": 120, "birim": "islem gunu", "onayli": false, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "not": "grup-ardisik kapsami disi (yalniz P2a, P2b, P3, P3_E100); bilgi"}}
- P6: **BEKLIYOR** {"gun": 14, "gerekli": 120, "bilgi": {"n_gun": 14, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 162.18, "mde_yillik_sharpe_yaklasik": 10.55, "blok_bootstrap_ga95_yillik_puan": [-67.54, 55.4], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 14, "N": 120, "birim": "islem gunu", "onayli": false, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "not": "grup-ardisik kapsami disi (yalniz P2a, P2b, P3, P3_E100); bilgi"}}
- P7: **BEKLIYOR** {"gun": 14, "gerekli": 120, "bilgi": {"n_gun": 14, "aile_esik_z": 2.5, "t": null, "aile_esigini_gecer": false, "mde_yillik_puan": 165.01, "mde_yillik_sharpe_yaklasik": 10.55, "blok_bootstrap_ga95_yillik_puan": [-132.14, 56.99], "olcum_durumu": "OLCULEMEDI", "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}, "ardisik": {"test": "P2", "n": 14, "N": 120, "birim": "islem gunu", "onayli": false, "z": null, "sonraki_bakis_n": 40, "sonraki_esik": 4.026, "durum": "VERI_YOK", "not": "grup-ardisik kapsami disi (yalniz P2a, P2b, P3, P3_E100); bilgi"}}

### Bilgi (hukmu degistirmez; 09.12 paket99)

- P2a: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 181.44 puan (~Sharpe 10.55) | blok bootstrap GA95 [-100.72, 38.32] puan
- P2b: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 186.65 puan (~Sharpe 10.55) | blok bootstrap GA95 [-121.73, 7.46] puan
- P3: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 147.14 puan (~Sharpe 10.55) | blok bootstrap GA95 [-83.22, 34.49] puan
- P3_E100: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 183.65 puan (~Sharpe 10.55) | blok bootstrap GA95 [-84.74, 47.5] puan
- P5: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 161.34 puan (~Sharpe 10.55) | blok bootstrap GA95 [-100.51, 67.86] puan
- P6: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 162.18 puan (~Sharpe 10.55) | blok bootstrap GA95 [-67.54, 55.4] puan
- P7: olcum OLCULEMEDI | t None (aile esigi z 2.5: gecmez) | MDE yillik 165.01 puan (~Sharpe 10.55) | blok bootstrap GA95 [-132.14, 56.99] puan
- P2a kapasite/sinir yuzunden yapilamayan giris: 55 {'maks_pozisyon': 55}
- P2b kapasite/sinir yuzunden yapilamayan giris: 55 {'maks_pozisyon': 55}
