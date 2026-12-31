# V163.3 geçiş planı (TASLAK — 08.12.2026, paket91)

**Durum:** TASLAK. Altuğ'un ONAYLANDI commit'iyle yürürlüğe girer.
**Dayanak:** `ARASTIRMA_CERCEVESI.md` kural 7, son cümle: "Hata düzeltmeleri ve veri bakımı serbesttir." V163.3 yalnız hata düzeltmesidir. Yeni alarm türü ve yeni sinyal içermez. Bu yüzden kural 7 ve P2 ön kaydı **değiştirilmez**.

Bu belge ölçüm ve işletim planıdır. Yatırım tavsiyesi değildir.

## Neden P2 hüküm tarihi 31.12'ye çekilmiyor

P2 ön kaydı (`ON_KAYIT_PORTFOY_KIYAS.md`, Aşama B) hükmü en az 120 işlem gününe bağlar ve ileri veri akmaya başlamıştır. 31.12'ye kadar yaklaşık 20 işlem günü vardır. Hüküm tarihini veri akarken kısaltmak ön kaydı bozar (kural 5). 20 günlük bir hüküm, gerçek bir farkı ayırt edemez. Kısa vadeli çözüm hükmü öne çekmek değildir. Bilinen hataları düzeltip canlıya almaktır; kural 7 buna zaten izin verir.

31.12'de P2 için yapılacak şey **ara bakıştır**. Ön kayıt buna izin verir; ara bakış hüküm vermez.

## Değişiklikler (V163.2 → V163.3)

| Kod | Hata | Düzeltme |
|---|---|---|
| G1 | HTF EMA'lar 15 dk grafik barında hesaplanıyordu; `close[1]` + `lookahead_off` canlı ile geçmiş arasında fark üretiyordu | EMA kendi zaman diliminde, son tamamlanmış HTF barı: `[x[1]]` + `lookahead_on` |
| G2 | XBANK 60 dk gelişen barı okuyordu (repaint) | `[close[1], close[4]]` + `lookahead_on` |
| G3 | ACIL_CIK ve POZ_AZALT yalnız yükselen kenarda gidiyordu. Bekleme süresi (canAlert) içinde oluşan kritik olay hiç gitmiyordu | Risk mandalı: koşul sürdükçe bekleme biter bitmez bir kez gider. POZ_AZALT'ta mandal, debounce'tan geçip gerçekten gönderilince temizlenir |
| G5 | Webhook'ta karar barı ile 1 bar gecikmeli alanlar karışıktı | Ek alanlar: `bar_kapanis_utc`, `stop0`, `rejim0`, `pozsebep0`. Eski alanlar aynen kalır. **`stop0` anlamı olaya göre değişir:** IC_STOP barında son simüle dolum fiyatı, diğer olaylarda stop seviyesi. Çıkış araştırması `stop0`'ı fiyat olarak kullanmaz |
| G6 | Kayıp ölçülemiyordu: ham risk koşulu ile bildirim ayrı görülmüyordu | Telemetri: `risk_tel` (seans başından beri ACIL/POZ ham başlangıç / gönderilen / gönderilmeden sönen, gerçek pozisyonda kayıp) ve `acil_ilk_utc` / `poz_ilk_utc` |
| G6b | (paket93) Kayıp sayımı pozisyonu olayın söndüğü barda okuyordu; seans sonunda bekleyen olay görünmüyordu; başlangıç zamanı barın açılışıydı | Gerçek pozisyon olay başında saklanır; `risk_tel` dört sayı (ham / gönderilen / sönen / bekleyen) ve `gercek_bekleyen`; `acil_ilk_utc` / `poz_ilk_utc` başlangıç barının kapanışı (`time_close`) |
| G7 | Gerçek (MANUAL) pozisyonda ACIL_CIK, başka bir alarmın açtığı ortak bekleme süresine takılabiliyordu | Gerçek pozisyonda ACIL_CIK ilk teyitli kapanışta gider. Araştırma pozisyonlarında (INTERNAL, RESEARCH) G3 mandalı geçerli; bekleme içinde sönen koşul orada bildirilmez ve telemetride "sönen" olarak sayılır |
| (G4) | STOP_TEMAS | **Çıkarıldı.** Yeni sinyal olurdu (kural 7). P2 hükmünden sonra aday |

## Takvim

1. **Gölge kurulum (Altuğ, ~09–10.12):** V163.3 TradingView'a ayrı gösterge olarak eklenir. Canlıyla aynı semboller ve 15 dk grafik kullanılır. Alarmlar aynı köprü adresine gider. `schemaVersion "v163.3-golge"` olduğu için köprü bunları `data/golge/` altına yazar. Bu kayıtlar Telegram'a gitmez; karneye, H14'e ve P2'ye girmez.
2. **Gölge dönemi (~10.12 → 30.12):** `golge_kiyas.py` her gün `data/golge/kiyas.md` üretir.
3. **31.12 karar (Altuğ):** Aşağıdaki teknik kabul ölçütlerinin hepsi sağlanırsa V163.3, 2027'nin ilk işlem gününde canlıya geçer. Canlıya geçerken `schemaVersion "v163.3"` yapılır (`-golge` eki silinir). Biri sağlanmazsa V163.2 sürer, gölge devam eder ve hata giderilip yeniden denenir.

## Teknik kabul ölçütleri (veriye bakmadan sabit; 08.12 paket92 revizyonu, gölge verisi gelmeden önce)

**Kapsam (08.12 paket93 revizyonu, gölge verisi gelmeden önce):** Beklenen evren kurulumda sabitlenen `config/golge_kurulum.yml` listesidir (32 sembol). Sembol başına **ilk tam seans**, o sembolün ilk gölge kaydının gününden sonraki işlem günüdür; kurulum günü hiçbir sayıma girmez. İlk tam seanstan **BIST takvimine göre son tamamlanmış seansa** kadar (veri gelmese de; arşiv gecikmesi payı: seans günü 17:00 UTC'den önce o gün tamamlanmış sayılmaz) her işlem günü dört sınıftan birine düşer: ikisi var / canlı eksik / gölge eksik / ikisi eksik. Kıyas yalnız "ikisi var" seanslarında yapılır.

| # | Ölçüt | Eşik |
|---|---|---|
| T1 | Kapsama | Listedeki her sembolde ≥ 8 "ikisi var" tam seans; **açıklanmamış** "gölge eksik" = 0 (11.12.2026 değişikliği); kurulmamış sembol = 0; **açıklanmamış "ikisi eksik" = 0**. "İkisi eksik" gün tam seans sayılmaz ve **birikimli kayıtta kalır**. Yeni tam seanslar 8 seans hedefine katkı verir ama eski açığı kapatmaz. Açığı **yalnız** `config/golge_kurulum.yml` `istisnalar` listesine gerekçesiyle yazılmış istisna kapatır. Gerekçe yazılamıyorsa geçiş yapılmaz. "Canlı eksik" raporlanır (canlı/TradingView sorunu) |
| T2 | Derleme ve çalışma | Derleme hatası yok; `request.security` ≤ 40; çalışma zamanı hatası yok; TradingView senaryo denetimi (aşağıda) tamam |
| T3 | Ek alan bütünlüğü | Ortak seanslardaki gölge kayıtlarında `bar_kapanis_utc`, `stop0`, `rejim0`, `pozsebep0`, `risk_tel` eksik = 0; telemetrisiz GUNLUK_OZET = 0 |
| T4a | Gerçek pozisyonda risk kaybı | `gercek_kayip` toplamı = 0 **ve** `gercek_bekleyen` toplamı = 0. Gerçek pozisyon bilgisi olayın başladığı barda saklanır, söndüğü barda değil. "Bekleyen" seans sonunda hâlâ bildirilmemiş olaydır |
| T4b | Teslim farkı | Her (sembol, seans) için Pine'ın gönderdiği ACIL_CIK / POZ_AZALT sayısı (telemetri) = arşive ulaşan **farklı eventId** sayısı. Eksik ve fazla teslim ayrı raporlanır; ikisi de 0 olmalı. Aynı GUNLUK_OZET tekrar gelirse telemetri (sembol, seans) başına bir kez (en geç kabul edilen) sayılır |
| T5a | Köprü kabul gecikmesi | Bar kapanışı → köprü kabul (`zaman_utc`) medyan ≤ 120 sn; ölçülen kayıt sayısı raporlanır |
| T5b | Kalıcı yazım | Köprü kabul → GitHub'daki gölge dosyasına ilk giriş (commit) medyan ≤ 600 sn **ve** eşleşen / beklenen eventId ≥ 0,95 |
| T6 | Ortak barlarda aynı sinyal seti | **Bilgi.** Oran < 0,50 ise Kurul farkın kaynağını açıklamadan geçiş yapılmaz |

Ham alarm setindeki "yalnız canlıda / yalnız gölgede" farkı kayıp ölçüsü değildir. HTF düzeltmesi koşulun oluştuğu barı, mandal da bildirim barını kaydırabilir. Bu fark yalnız bilgi olarak raporlanır. Araştırma pozisyonlarında bekleme içinde sönen risk (telemetride "sönen") bilinen tasarım davranışıdır ve raporlanır.

## TradingView senaryo denetimi (T2; Altuğ, gölge kurulumundan sonra bir kez)

Aynı 15 dk grafik ve ayarlarla, Pine Editor'da "Veri penceresi" ve tablo üzerinden:
1. **HTF sınırı:** 60 dk barın kapandığı 15 dk barda (ör. 11:00 barı) `htfEma21` değişir, ara barlarda değişmez. Geçmişte ve canlıda aynı değer görünür; sayfa yenilenince geçmiş değer değişmez.
2. **Bekleme içinde sönen risk:** ACIL_CIK veya POZ_AZALT koşulunun bekleme süresinde oluşup söndüğü bir örnekte alarm gitmez ve GUNLUK_OZET'te `risk_tel` "sönen" sayısı 1 artar.
3. **Aynı barda iki alarm:** Aynı barda iki sinyal oluştuğunda tek webhook gider (`signals` alanında ikisi), köprüde iki ayrı kayıt oluşur.
4. **Köprü teslimi:** İlk gölge alarmından sonra `data/golge/tv_alerts_golge.json` GitHub'da görünür.

Getiri bu ölçütlerde **yoktur**. Gölge dönemindeki getiri farkı hiçbir kararda kullanılmaz; 15 günlük getiri gürültüdür.

## Geçişten sonra ölçüm

- **Sürüm etiketi:** Her kayıt `schemaVersion` taşır. Karne, H14, P2 ve çıkış ailesi raporları sürüm ayrımlı tabloyu ek olarak verir. Hükümler ön kayıtlarında yazdığı gibi havuzlanmış veriyle verilir.
- **Karne rejim alanı:** `rejim0` olan kayıtlarda karne karar barı rejimini kullanır, olmayanlarda eski `rejim` alanını.
- **Geri dönüş:** Canlıda T3 ya da T4 bozulursa V163.2'ye dönülür. Dönüş tarihi ve gerekçe bu dosyaya eklenir.

## Değişiklik (11.12.2026) — açıklanmış gölge eksiği
PGSUS gölge alarmı 10.12'de durdu, 11.12 15:55 TSI'de yeniden kuruldu. Altuğ'un kararı (seçenek a): sayım sıfırlanmaz; 10.12 ve 11.12 `config/golge_kurulum.yml` `istisnalar` listesine gerekçesiyle yazıldı. T1'deki "gölge eksik = 0" ölçütü "açıklanmamış gölge eksik = 0" olarak okunur; istisna yalnız gerekçesi yazılı (sembol, gün) çiftini açıklar. İstisna günü **tam seans sayılmaz**, 8 seans hedefine katkı vermez; ham "gölge eksik" sayısı raporda görünmeye devam eder.

## Not (14.12.2026, paket132) — T4b ve alarmın yeniden kurulduğu seanslar
11.12'de TRMET ve TRALT için Pine telemetrisi birer POZ_AZALT "gönderildi" dedi, arşivde karşılıkları yok. Veri iki alarmın da o gün `manuel_poz` 0 → 1 ile **yeniden kurulduğunu** gösteriyor (11.12 öğleden sonra; TRALT'ta seans içi sayaç 12:30'daki kayıtta "sönen 1" iken 15:11'de 0'a döndü, yani yeni örnek). V163.3'te `_tPozGon += 1` (ve `_tAcilGon`) satırı `barstate.isrealtime` koşulu taşımıyor: yeni kurulan alarm o günün geçmiş barlarını yeniden hesaplarken, `manuel_poz=1` ile oluşan geçmiş POZ_AZALT koşulu sayacı artırır ama geçmiş barda `alert()` hiçbir şey göndermez. Bu yüzden fark büyük olasılıkla teslim kaybı değil, sayaç yapaylığıdır.
- `golge_kiyas.py` yeniden kurulum seanslarını veriden tespit eder (manuel_poz değişimi ya da seans içi sayaç azalması) ve bu seanslardaki farkı T4b sayımına katmaz; raporda ayrıca listeler.
- **Kesin kapanış için kanıt:** TradingView alarm günlüğünde TRMET ve TRALT'ın 11.12 POZ_AZALT tetiklemesi **yoksa** açıklama doğrulanmış olur. Varsa (gönderim kaydı varsa) kayıp gerçektir; Worker kabul ve GitHub yazım adımları ayrıca eşleştirilir.
- **Pine önerisi (V163.3 sonraki sürüm, geçişten önce):** telemetri sayaçları yalnız `barstate.isrealtime` iken artsın. Sinyal mantığı değişmez.
- Kabul için ek koşul (dış inceleme 14.12): gölgede gerçekten tetiklenmiş en az bir ACIL_CIK örneğinin uçtan uca (Pine → Worker → GitHub) eşleşmesi görülmeden T4 "geçti" sayılmaz.
- **14.12.2026 — doğrulandı:** Altuğ TradingView Alarmlar > Günlük'te TRMET ve TRALT için 11.12'de POZ_AZALT tetiklemesi olmadığını teyit etti. Fark teslim kaybı değil, yeniden kurulumdaki telemetri sayacı yapaylığıdır; T4b açısından kapandı. Pine telemetri önerisi (yalnız `barstate.isrealtime`) sonraki V163.3 sürümüne kadar açık kalır.

## Değişiklik (16.12.2026, paket145) — G6c telemetri düzeltmesi (14.12 önerisinin uygulanması)
- `V163.3_BIST_IRE_FOCUS_ADAY_GOLGE.txt` güncellendi: telemetri sayaçları (ham, gönderilen, sönen, gerçek kayıp) yalnız `barstate.isrealtime` iken artar. Yeni webhook alanı `tel_bas_utc`: sayımın başladığı ilk gerçek zamanlı barın açılış zamanı (alarm seans içinde kurulduysa o an).
- Sinyal mantığı, mandallar, alarm koşulları ve `request.security` sayısı (18) değişmedi. Kural 7 açısından hata düzeltmesidir; H16 ön kaydı açısından "yalnız iletim/hata düzeltmesi" sınıfındadır, seriyi bölmez.
- **Uygulama zamanı:** Gölge alarmları şimdi yeniden kurulmaz. TradingView'da mevcut alarmlar kuruldukları sürümle çalışmaya devam eder; 32 alarmı şimdi yeniden kurmak her sembolde bir "yeniden kurulum" seansı üretir ve gölge sayımını bozar. Düzeltme, 31.12 kararı olumluysa canlıya geçişte (2027'nin ilk işlem günü) zaten yeniden kurulacak canlı alarmlarla birlikte devreye girer. Geçişte yapılacak tek ek adım değişmedi: `schemaVersion "v163.3-golge"` → `"v163.3"` ve gösterge adından "GOLGE" ekinin kaldırılması.
- Gölge döneminde (→ 30.12) eski sayaç davranışı sürer; yeniden kurulum seanslarındaki fark `golge_kiyas.py` tarafından zaten T4b dışında tutulur (14.12 notu).

## Not (16.12.2026, paket152) — T4a: tek gerçek pozisyon kaybının olay açıklaması (dış inceleme P0)

- `golge_kiyas.py` artık kaybı olay bazında raporlar (`kiyas.md` "Gerçek pozisyon kaybı / bekleyen — olay bazında"). Toplu T4a sayacı ve ölçüt **değişmedi**.
- 16.12 itibarıyla tek olay: **TRALT, 15.12**, POZ_AZALT. İlk teyitli bar 08:15 UTC; aynı barda ACIL_CIK de başladı ve **gönderildi**. POZ_AZALT 08:15'te bekleyen göründü, 13:30 UTC kaydında gönderilmeden sönmüş (kayıp) göründü; arada bu sembolden kayıt yok. Pozisyon kaynağı MANUAL; TRALT test amaçlı manuel pozisyon sembolüdür. Seans devri yok, seans içi yeniden kurulum yok.
- **Gönderilmeme nedeni kayıtta yok.** Pine telemetrisi nedeni yazmıyor; bekleme süresi (`canAlert`), azaltma aralığı (`reduceAlertGapBars`) ya da `_positionManaged` ayrımı veriden yapılamaz. T4a ölçütü bu olayla sağlanmıyor; 31.12'ye kadar başka açıklama gelmezse kural gereği V163.2 sürer.
- **Öneri (geçişte, Altuğ onayıyla; şimdi Pine'a dokunulmaz):** G6d — `risk_tel`'e son sönmenin neden kodu eklenir (`poz_neden:C|D|P|-`: C = bekleme süresi, D = azaltma aralığı, P = pozisyon yönetimi kapalı). Bu, sonraki kayıpları veriden açıklar. Kriterler veya istisna listesi bu olaya göre geriye dönük değiştirilmez.

## Karar (31.12.2026, paket217) — V163.2 canlıda sürer
Bu not, dosya `main`'e yüklenince yürürlüğe girer.

**Veri düzeltmesi:** Köprü gölge dosyasında yalnız son 400 kaydı tutuyordu; `golge_kiyas.py` bu yüzden son 1–2 seansı görüyordu (30.12'de "sembol başına en az 0 seans"). 08–31.12 arasındaki bütün gölge kayıtları git geçmişinden geri getirildi: 2.647 kayıt, köprünün aylık sayacıyla (2.647) birebir. Bundan sonra kayıtlar her çalışmada `data/golge/arsiv/` altına eklenir. Ölçütler değişmedi.

| Ölçüt | Tam veriyle sonuç (30.12) | |
|---|---|---|
| T1 kapsama | Her sembolde en az 12 tam seans; ama AKBNK'da 3 açıklanmamış gölge eksiği ve 25.12'de 32 sembolün ikisinde birden eksik seans | **Sağlanmadı** |
| T3 ek alanlar | Eksik 0 | Sağlandı |
| T4a gerçek pozisyonda kayıp | 2 olay: TRALT 15.12, ASTOR 21.12 (ikisi de test amaçlı pozisyon, POZ_AZALT) | **Sağlanmadı** |
| T4b teslim | Eksik 0, fazla 0 | Sağlandı |
| T5a / T5b gecikme | 14,6 sn / 96,8 sn; eşleşme 1.901 / 1.901 | Sağlandı |
| T6 (bilgi) | 0,876 | — |

T2 (TradingView senaryo denetimi) burada değerlendirilmedi. "Biri sağlanmazsa V163.2 sürer" kuralı gereği V163.3 canlıya geçmez. 25.12 eksiği TradingView veri aboneliğinin bitmesiyle uyumludur; istisna yazılsa bile T4a sonucu değiştirmez. Düzeltmeler V163.4 gölge sürümüne taşınır (`V163_4_PLAN.md`).
