# ÖN KAYIT: H17 Hacim ve hazırlık alarmları gün içinde kötü anda mı tetikleniyor? (ileriye dönük, plasebolu)

**Kayıt tarihi:** 01.12.2026.
**Uygulayacak kod:** `h17_giris_zamani.py`. İlk resmi bakıştan önce, en geç 30.12.2026'da depoya girer. Bu belge koddan ÖNCE commit edilir.
**Yalnızca ileriye dönüktür.** Veri penceresi **02.12.2026** (dahil) ile başlar. Bu tarihten önceki alarmlar görülmüştür ve teste girmez.
Bu belge salt ölçüm tasarımıdır. Yatırım tavsiyesi değildir. Pine'a dokunulmaz.

## Neden yazıldı

- 01.12 alarm karnesinde (`data/alarm_karne.md`, üretim 01.12 07:17 UTC) iki alarm türünde "alarm fiyatından giriş" sonucu, kapanıştan girişe göre belirgin biçimde kötüydü:

  | Tür | Olay | Net T+3, kapanıştan giriş (t_kume) | Net T+3, alarm fiyatından giriş (t_kume) |
  |---|---|---|---|
  | P3_HACIM_BEKLE | 175 | −0,641 (−2,88) | −1,396 (−6,56) |
  | P4_HAZIRLIK | 393 | −0,221 (−1,24) | −0,662 (−2,54) |

- Fark, alarm fiyatının aynı günün kapanışından yüksek olmasından geliyor (giriş kayması). Bu, alarmların gün içi yükseliş anında tetiklendiğini düşündürüyor.
- Bu gözlem betimleyicidir ve görülmüş veriden doğdu. Karnenin hüküm kuralları alarm fiyatından girişi zaten değerlendirmiyor (28.10 eki: `af_net_T` "yalnız raporlanır").
- Pine'daki eşiği bu veriye bakarak değiştirmek görülmüş veriye uydurma olur. Bu yüzden iddia yeni günlerle sınanır.
- H17, H14'ten bağımsızdır: H14'ün giriş ve çıkış listelerinde P3_HACIM_BEKLE ve P4_HAZIRLIK yoktur.

## Görülmüş olan

- 30.11.2026'ya kadarki tüm alarmlar ve karne tabloları (`data/alarm_karne.md`, `data/alarm_karne_olaylar.csv`).
- Plasebo (rastgele gün içi giriş) bu dönem için **hesaplanmadı**. Tanımlar ve eşikler o dönemin plasebo sonucuna bakılarak seçilmedi.

## Kural

- Bu belge değerlendirme kodu yazılmadan ve ilk resmi bakıştan önce depoya commit edilir.
- Hüküm başarısız çıkarsa aynı iddia farklı ufuk, eşik, tür grubu ya da giriş tanımıyla **yeniden denenmez**.
- Ara tablolar hüküm değildir. Karar yalnız aşağıdaki resmi bakışlarda ve eşiklerle verilir.
- **Seri bölünmesi:** Pine'da bu iki türün tetik tanımı değişirse (yeni `schemaVersion` ile eşik ya da koşul değişikliği), seri o günde bölünür. Sonraki günler ayrı raporlanır ve bu hükme girmez. Yalnız alarm iletimi ya da hata düzeltmesi içeren sürümler seriyi bölmez; hangisinin hangi sınıfa girdiği hüküm notunda yazılır.

## İddialar

**H17a (ana):** P3_HACIM_BEKLE alarmında alarm fiyatından giriş, aynı hisseye aynı gün rastgele bir anda girişten daha kötü sonuç verir. Ölçüt: XU100'e göre net T+3 getiri.

**H17b (ikincil):** Aynı iddia P4_HAZIRLIK için.

**H17c (ikincil):** P3_HACIM_BEKLE'de alarm fiyatından giriş, mutlak olarak da net zarar ettirir (net T+3 ortalaması < 0).

**Yön önceden sabitlenmiştir:** test **tek yönlüdür** ("daha kötü" / "< 0"). Ters yönde bir sonuç (alarm anı rastgeleden iyi) bu ön kayıtla ileri sürülemez; yalnız betimleyici olarak raporlanır.

## Veri ve tanımlar

| Konu | Tanım |
|---|---|
| Olay | `alarm_karne.py`'nin `olaylari_kur()` çıktısı, karnenin tekilleştirme kuralı (aynı sembol, tür ve taban günü için tek olay). `schemaVersion` "v163" ile başlar ve `taban_gun` ≥ **2026-12-02**. |
| Seans içi | Alarm günü = taban günü ve `fiyat_uyusmazligi` yok. Yalnız seans içi olaylar teste girer (seans dışı alarmda alarm fiyatı kapanıştır, test anlamsızdır). |
| Giriş (gerçek) | Karnedeki `af_net_T3` tanımı: alarm fiyatından giriş (`giris_duz` = alarm fiyatı × kapanış/ham kapanış), T+3 kapanışında çıkış, eksi aynı penceredeki XU100 getirisi, eksi %0,25 maliyet. |
| Giriş (plasebo) | Aynı hisse, aynı gün: giriş fiyatı o günün Yahoo ham [düşük, yüksek] aralığında **düzgün dağılımlı** rastgele bir değer (aynı düzeltme çarpanıyla). Çıkış, endeks ve maliyet aynı. |
| Hak kullanımı dışlaması | T0..T+3 penceresinde Yahoo `Dividends` ya da `Stock Splits` kaydı olan olaylar dışlanır (fiyat düzeltmesi sonucu bozar). Sayısı raporlanır. |
| Fiyat kaynağı | Karneyle aynı: yfinance günlük, `auto_adjust=False`, `ma610_tarama.bolunme_duzelt`. |
| Kapsam dışı gün | Günlük özet kapsaması < %80 (32 hissede 26'dan az). Gün dışarıda kalır, sayısı raporlanır. |

## İstatistik

- **Test istatistiği (H17a, H17b):** Gerçek olayların `af_net_T3` ortalaması.
- **Plasebo:** Her olay için plasebo girişiyle aynı hesap; olay kümesinin ortalaması bir simülasyondur. 10.000 simülasyon, tohum **20261201**.
- **p (tek yönlü):** Plasebo ortalamasının gerçek ortalamaya eşit ya da ondan düşük çıkma oranı.
- **Ek koşul (H17a, H17b):** Gerçek eksi plasebo farkının gün kümelemeli t değeri (kume = taban günü) < **−2,0**. Bu koşul, birkaç günün bütün sonucu taşımasını sınırlar.
- **H17c:** `af_net_T3` ortalamasının gün kümelemeli t değeri, tek yönlü.
- **Ek rapor (karar kuralına girmez):** giriş kayması ortalaması (kapanış/alarm fiyatı − 1), seans dilimine göre kırılım (açılış, öğle, kapanışa yakın), T+1 ve T+5 sonuçları, kapanıştan girişle karşılaştırma, dışlanan olay sayıları.

## Takvim: resmi bakışlar

- **Resmi bakış:** Her ayın son işlem günü kapanışından sonraki ilk çalışma. İlki 31.12.2026: yalnız durum raporu, karar verilmez. Sonuç `data/h17/bakis.json` dosyasına eklenir ve sonradan değiştirilmez.
- **İlk karar mümkün bakış:** Geçerli olayların düştüğü farklı gün sayısı ≥ **15**.
- **Son bakış:** **30.04.2027** (H14 ve H16 ile aynı).

## Karar kuralları

| Karar | Koşul (her resmi bakışta, iddia başına) | Sonuç |
|---|---|---|
| ERKEN_GEÇTİ | ≥ 15 farklı gün, plasebo p < **0,002** ve küme t < −2,6 | Olumlu hüküm. Test kapanır. |
| DEVAM | Diğer durumlar | Bir sonraki ay yeniden bakılır. |
| Son hüküm (30.04.2027) | ≥ 30 farklı gün: plasebo p < 0,05 ve küme t < −2,0 ise GEÇTİ, değilse KALDI. < 30 gün: VERİ YETERSİZ. | — |

- Erken eşik, ayda bir bakmanın getirdiği yanlış pozitif riskini karşılamak için tek seferlik testten çok daha sıkı seçildi.
- Erken "durdurma" kuralı yoktur. Sıfır etki de bir sonuçtur ve son bakışta KALDI olarak yazılır.
- Her iddia ayrı karar verir. H17b ve H17c ana iddiayı kurtarmak için kullanılmaz. H17a KALDI iken H17b GEÇTİ çıkarsa sonuç "ikincil, tek başına bağlayıcı değil" diye yazılır.

## Sonuç ne işe yarar (önceden yazılmıştır)

- **H17a GEÇTİ:**
  - Pine'a dokunulmaz; alarm tanımı değişmez.
  - Ölçüm notu: "P3_HACIM_BEKLE alarm anı, gün içi rastgele andan kötü." Bu alarmın alarm anında giriş için kullanılıp kullanılmayacağı ayrı bir kurul kararıdır; bu belge kullanım kuralı koymaz.
  - Karnede bu tür için `af_net_T` sütunu "hüküm notu" ile işaretlenir.
- **H17a KALDI ya da VERİ YETERSİZ:**
  - Alarm anı ile rastgele an arasındaki fark gürültü sayılır.
  - 01.12 karnesindeki −1,40 / −6,56 bulgusu "görülmüş veride, ileriye taşınmadı" notuyla kapatılır.

## Bilinen zayıflıklar

- **Plasebo yaklaşıktır:** Gün içi fiyat dağılımı düzgün değildir (açılış ve kapanışa yakın işlem yoğunluğu). Düzgün dağılım, gün ortası fiyatlarına fazla ağırlık verir. Hüküm notunda bu yazılır.
- **Endeks zamanlaması:** Endeks getirisi kapanıştan ölçülür (alarm anındaki endeks seviyesi yok; karnenin 28.10 notu). Bu yanlılık gerçek ve plasebo için aynıdır; farkı etkilemez, mutlak düzeyi (H17c) etkiler.
- **Az gün:** Bu türler sık tetiklenir ama aynı gün birçok hissede birlikte. Asıl örneklem farklı gün sayısıdır; 30.04.2027'ye kadar yaklaşık 100 işlem günü.
- **Tek rejim riski:** Pencere tek bir piyasa rejiminde geçerse sonuç başka rejimlere taşınamaz. Hüküm notunda pencerenin XU100 getirisi ve oynaklığı yazılır.
- **Yahoo aralığı:** Gün içi düşük/yüksek Yahoo verisidir; hatalı aralık (fiyat_uyusmazligi) olan olaylar zaten dışlanır.
