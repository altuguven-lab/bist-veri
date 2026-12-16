# Sifir-etki simulasyonu (grup-ardisik karar dogrulamasi; tavsiye degildir)

Uretim 2026-12-16T13:27 UTC. Gercek etki SIFIRKEN olcum zincirinin planli resmi bakislar boyunca 'GECTI' deme orani.

| Test | Varyant | Sim | Hedef alfa | Yanlis gecis | MC %95 | Erken / son | Beyhude orani | Karar |
|---|---|---|---|---|---|---|---|---|
| H2_ILERI | on kayit: gun kumelenmis t | 4000 | 0.0084 | 0.0083 | [0.0054, 0.0111] | 32 / 1 | 0.987 | UYUMLU |
| H2_ILERI | alternatif: haftalik kumelenmis t | 4000 | 0.0084 | 0.0163 | [0.0123, 0.0202] | 58 / 7 | 0.979 | KALIBRASYON_GEREKLI |
| H2_ILERI | alternatif: gun ortalamasi NW(4) | 4000 | 0.0084 | 0.018 | [0.0139, 0.0221] | 62 / 10 | 0.973 | KALIBRASYON_GEREKLI |
| ADAY_TABLOSU | k=3 sabit | 2000 | 0.025 | 0.1405 | [0.1253, 0.1557] | 266 / 15 | 0.826 | KALIBRASYON_GEREKLI (kalibre carpan 1.701, esikler [7.624, 6.374, 5.612, 5.129, 4.738, 4.367, 4.126, 3.923, 3.726, 3.575]) |
| ADAY_TABLOSU | k 0-3 esit | 2000 | 0.025 | 0.1265 | [0.1119, 0.1411] | 234 / 19 | 0.837 | KALIBRASYON_GEREKLI (kalibre carpan 1.626, esikler [7.288, 6.093, 5.365, 4.903, 4.529, 4.175, 3.944, 3.75, 3.562, 3.417]) |

Karar: UYUMLU = MC alt siniri hedefin altinda; KALIBRASYON_GEREKLI = oran > 1,5 x hedef ve alt sinir hedefin ustunde; arada SINIRDA. ADAY'da plasebo kosulu simule edilmedigi icin oran UST SINIRDIR (gercek kural daha az yanlis gecis verir).
Esik degisikligi yalniz Altug onayi ve ON_KAYIT_ARDISIK'a tarihli ek ile yapilir; bu rapor otomatik degisiklik yapmaz.
P2: gercek duzen icin veri yok (5/120 gun); 40. gun bakisindan once P2 gunluk farkiyla tekrar edilecek.

Notlar: H2 dogrulamasi: ayni motor olaylar bagimsiz normal cekildiginde yanlis gecis hedefin altinda kalir (motor dogru); fark gercek veri duzeninden (gunler arasi baglilik) gelir. Alternatif istatistikler yalniz bilgi; secim Altug onayi ister; ADAY verisi: 100 hisse, 2873 gun (2015-09-01 - 2026-12-16); fiyatsiz 0; bugunku BIST 100 listesi gecmise uygulandi (hayatta kalma yanliligi; sifir-etki merkezleme bunu notr kilar)

Gozlem amaclidir, tavsiye degildir.
