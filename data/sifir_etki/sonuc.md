# Sifir-etki simulasyonu (grup-ardisik karar dogrulamasi; tavsiye degildir)

Uretim 2026-12-17T07:35 UTC. Gercek etki SIFIRKEN olcum zincirinin planli resmi bakislar boyunca 'GECTI' deme orani.

| Test | Varyant | Sim | Hedef alfa | Yanlis gecis | MC %95 | Erken / son | Beyhude orani | Karar |
|---|---|---|---|---|---|---|---|---|
| H2_ILERI | on kayit: gun kumelenmis t | 4000 | 0.0084 | 0.0073 | [0.0046, 0.0099] | 28 / 1 | 0.988 | UYUMLU |
| H2_ILERI | alternatif: haftalik kumelenmis t | 4000 | 0.0084 | 0.0152 | [0.0115, 0.019] | 55 / 6 | 0.98 | KALIBRASYON_GEREKLI |
| H2_ILERI | alternatif: gun ortalamasi NW(4) | 4000 | 0.0084 | 0.0187 | [0.0145, 0.023] | 65 / 10 | 0.971 | KALIBRASYON_GEREKLI |
| ADAY_TABLOSU | k=3 sabit | 2000 | 0.025 | 0.025 | [0.0182, 0.0318] | 47 / 3 | 0.973 | UYUMLU |
| ADAY_TABLOSU | k 0-3 esit | 2000 | 0.025 | 0.0175 | [0.0118, 0.0232] | 34 / 1 | 0.978 | UYUMLU |

Karar: UYUMLU = MC alt siniri hedefin altinda; KALIBRASYON_GEREKLI = oran > 1,5 x hedef ve alt sinir hedefin ustunde; arada SINIRDA. ADAY'da plasebo kosulu simule edilmedigi icin oran UST SINIRDIR (gercek kural daha az yanlis gecis verir).
Esik degisikligi yalniz Altug onayi ve ON_KAYIT_ARDISIK'a tarihli ek ile yapilir; bu rapor otomatik degisiklik yapmaz.
P2: gercek duzen icin veri yok (5/120 gun); 40. gun bakisindan once P2 gunluk farkiyla tekrar edilecek.

Notlar: H2 dogrulamasi: ayni motor olaylar bagimsiz normal cekildiginde yanlis gecis hedefin altinda kalir (motor dogru); fark gercek veri duzeninden (gunler arasi baglilik) gelir. Alternatif istatistikler yalniz bilgi; secim Altug onayi ister; ADAY verisi: 100 hisse, 2873 gun (2015-09-01 - 2026-12-17); fiyatsiz 0; bugunku BIST 100 listesi gecmise uygulandi (hayatta kalma yanliligi; sifir-etki merkezleme bunu notr kilar)

## Aday tablosu - tam zincir (plasebo kapisi dahil) sifir etki ve guc

Veri: 240 hisse (fiyatsiz 13), 2234 gun, 2018-01-01 - 2026-12-17. Esik carpani 1.701; esikler [7.626, 6.375, 5.613, 5.13, 4.739, 4.368, 4.127, 3.924, 3.727, 3.576]. Surec ortalamalari (merkezleme): secim -0.1408, havuz -0.2231 puan.

| Gercek etki (puan / 10 gun / aday) | Yol | GECTI orani | MC %95 | Erken | Beyhude |
|---|---|---|---|---|---|
| 0.0 | 1000 | 0.017 | [0.009, 0.025] | 17 | 0.981 |
| 0.5 | 1000 | 0.019 | [0.0105, 0.0275] | 17 | 0.979 |
| 1.0 | 1000 | 0.043 | [0.0304, 0.0556] | 38 | 0.953 |
| 1.5 | 1000 | 0.08 | [0.0632, 0.0968] | 72 | 0.913 |
| 2.0 | 1000 | 0.127 | [0.1064, 0.1476] | 121 | 0.862 |

### Takvim zamanli olcum (Ek 3 adayi): GECTI orani; N = aktif gun, satir = gercek etki (puan / 10 gun / aday)

| Etki | N60_beyhude | N60_beyhudesiz | N120_beyhude | N120_beyhudesiz | N180_beyhude | N180_beyhudesiz | N250_beyhude | N250_beyhudesiz |
|---|---|---|---|---|---|---|---|---|
| 0.0 | 0.031 | 0.031 | 0.014 | 0.015 | 0.01 | 0.01 | 0.006 | 0.006 |
| 0.5 | 0.07 | 0.07 | 0.056 | 0.056 | 0.055 | 0.055 | 0.064 | 0.066 |
| 1.0 | 0.114 | 0.114 | 0.138 | 0.139 | 0.169 | 0.169 | 0.212 | 0.216 |
| 1.5 | 0.206 | 0.206 | 0.27 | 0.27 | 0.361 | 0.364 | 0.427 | 0.431 |
| 2.0 | 0.3 | 0.3 | 0.472 | 0.475 | 0.611 | 0.612 | 0.71 | 0.712 |

Merkezleme (pozisyon-gun basina): secim -0.01672, havuz -0.02287. NW gecikme 5. Ilk satir yanlis gecis (hedef <= 0,025), digerleri guc.

Sifir etkide karar: **UYUMLU** (hedef %2,5). Ilk satir yanlis gecis, digerleri guctur.
Gecmise uygulanamayan: T (temel), A (canli alarm), risk/celiski vetosu, SPK listesi, yayin saati (zamaninda varsayildi).

Gozlem amaclidir, tavsiye degildir.
