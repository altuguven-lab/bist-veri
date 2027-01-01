# Sifir-etki simulasyonu (grup-ardisik karar dogrulamasi; tavsiye degildir)

Uretim 2027-01-01T17:21 UTC. Gercek etki SIFIRKEN olcum zincirinin planli resmi bakislar boyunca 'GECTI' deme orani.

| Test | Varyant | Sim | Hedef alfa | Yanlis gecis | MC %95 | Erken / son | Beyhude orani | Karar |
|---|---|---|---|---|---|---|---|---|
| H2_ILERI | on kayit: gun kumelenmis t | 4000 | 0.0084 | 0.0077 | [0.005, 0.0105] | 26 / 5 | 0.986 | UYUMLU |
| H2_ILERI | alternatif: haftalik kumelenmis t | 4000 | 0.0084 | 0.0152 | [0.0115, 0.019] | 56 / 5 | 0.98 | KALIBRASYON_GEREKLI |
| H2_ILERI | alternatif: gun ortalamasi NW(4) | 4000 | 0.0084 | 0.0227 | [0.0181, 0.0274] | 73 / 18 | 0.965 | KALIBRASYON_GEREKLI |
| ADAY_TABLOSU | k=3 sabit | 2000 | 0.025 | 0.027 | [0.0199, 0.0341] | 49 / 5 | 0.968 | UYUMLU |
| ADAY_TABLOSU | k 0-3 esit | 2000 | 0.025 | 0.02 | [0.0139, 0.0261] | 40 / 0 | 0.979 | UYUMLU |

Karar: UYUMLU = MC alt siniri hedefin altinda; KALIBRASYON_GEREKLI = oran > 1,5 x hedef ve alt sinir hedefin ustunde; arada SINIRDA. ADAY'da plasebo kosulu simule edilmedigi icin oran UST SINIRDIR (gercek kural daha az yanlis gecis verir).
Esik degisikligi yalniz Altug onayi ve ON_KAYIT_ARDISIK'a tarihli ek ile yapilir; bu rapor otomatik degisiklik yapmaz.
P2: gercek duzen icin veri yok (5/120 gun); 40. gun bakisindan once P2 gunluk farkiyla tekrar edilecek.

Notlar: H2 dogrulamasi: ayni motor olaylar bagimsiz normal cekildiginde yanlis gecis hedefin altinda kalir (motor dogru); fark gercek veri duzeninden (gunler arasi baglilik) gelir. Alternatif istatistikler yalniz bilgi; secim Altug onayi ister; ADAY verisi: 100 hisse, 2884 gun (2015-09-01 - 2026-12-31); fiyatsiz 0; bugunku BIST 100 listesi gecmise uygulandi (hayatta kalma yanliligi; sifir-etki merkezleme bunu notr kilar)

## Aday tablosu - tam zincir (plasebo kapisi dahil) sifir etki ve guc

Veri: 242 hisse (fiyatsiz 13), 2245 gun, 2018-01-01 - 2026-12-31. Esik carpani 1.701; esikler [7.626, 6.375, 5.613, 5.13, 4.739, 4.368, 4.127, 3.924, 3.727, 3.576]. Surec ortalamalari (merkezleme): secim -0.1464, havuz -0.2221 puan.

| Gercek etki (puan / 10 gun / aday) | Yol | GECTI orani | MC %95 | Erken | Beyhude |
|---|---|---|---|---|---|
| 0.0 | 1000 | 0.016 | [0.0082, 0.0238] | 15 | 0.983 |
| 0.5 | 1000 | 0.019 | [0.0105, 0.0275] | 19 | 0.979 |
| 1.0 | 1000 | 0.05 | [0.0365, 0.0635] | 48 | 0.939 |
| 1.5 | 1000 | 0.088 | [0.0704, 0.1056] | 83 | 0.904 |
| 2.0 | 1000 | 0.135 | [0.1138, 0.1562] | 121 | 0.849 |

### Takvim zamanli olcum (Ek 3 adayi): GECTI orani; N = aktif gun, satir = gercek etki (puan / 10 gun / aday)

| Etki | N60_beyhude | N60_beyhudesiz | N120_beyhude | N120_beyhudesiz | N180_beyhude | N180_beyhudesiz | N250_beyhude | N250_beyhudesiz |
|---|---|---|---|---|---|---|---|---|
| 0.0 | 0.024 | 0.024 | 0.021 | 0.021 | 0.015 | 0.015 | 0.008 | 0.008 |
| 0.5 | 0.071 | 0.071 | 0.047 | 0.048 | 0.055 | 0.055 | 0.053 | 0.053 |
| 1.0 | 0.116 | 0.117 | 0.137 | 0.137 | 0.169 | 0.172 | 0.199 | 0.202 |
| 1.5 | 0.201 | 0.201 | 0.281 | 0.281 | 0.352 | 0.354 | 0.46 | 0.461 |
| 2.0 | 0.29 | 0.29 | 0.452 | 0.453 | 0.604 | 0.607 | 0.697 | 0.698 |

Merkezleme (pozisyon-gun basina): secim -0.01771, havuz -0.02313. NW gecikme 5. Ilk satir yanlis gecis (hedef <= 0,025), digerleri guc.

Sifir etkide karar: **UYUMLU** (hedef %2,5). Ilk satir yanlis gecis, digerleri guctur.
Gecmise uygulanamayan: T (temel), A (canli alarm), risk/celiski vetosu, SPK listesi, yayin saati (zamaninda varsayildi).

Gozlem amaclidir, tavsiye degildir.
