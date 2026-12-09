# Ön kayıt: Likidite rejimi ile P1 hisse oranı (L1)

**Durum:** ONAYLANDI — 09.12.2026, paket99. Onay için bu satır `**Durum:** ONAYLANDI` yapılıp `main`'e commit edilir. O commit'in tarihi kayıt tarihidir; ileri dönem ertesi gün başlar. Aynı commit'te `ARASTIRMA_CERCEVESI.md` 09.12b değişikliği (kural 1, dördüncü yuva) onaylanmış olmalı.
**Uygulayan betikler:** `likidite_pano.py` (haftalık ölçüm), `likidite_test.py` (tarihsel keşif ve ileri hüküm). Betik bu dosyanın SHA-256'sını sonuca yazar.
**Aile:** LIKIDITE (`config/arastirma_aileleri.yaml`). Salt ölçümdür, yatırım tavsiyesi değildir. Pine'a dokunmaz, emir üretmez.

## Soru

Yurt içi ve küresel likidite **sıkı** iken P1'in hisse oranını yarıya indirmek, P1'e göre maliyet sonrası daha iyi nakit üstü risk-getiri ve daha küçük düşüş sağlıyor mu?

Bu, `ARASTIRMA_CERCEVESI.md` "Sıradaki aday sorular" 1. maddesinin ("Makro rejim filtresi P1'i iyileştirir mi?") likidite miktarlarıyla kurulmuş hâlidir. Hisse seçimi değil, hisse/nakit oranı sorusudur.

## Ekonomik gerekçe (kural 2)

- **Kaynak fikir:** Druckenmiller: hisse piyasasının genelini kârlar değil merkez bankaları ve likidite hareketi belirler.
- **Küresel kanal:** Andreou, Dimic, Piljak ve Savvides (2021, *European Financial Management*): Fed varlık büyümesinden gelişen piyasa hisse fonu girişlerine büyük ve anlamlı yayılım; varlık büyümesi **sürprizleri** ise girişlerle ters ilişkili. Rey'in küresel finansal döngüsü aynı yönü destekler: dolar ve ABD faizi yükselirken gelişen piyasalara riskli sermaye akışı azalır.
- **Yurt içi kanal:** TL likiditesinin fiyatı (AOFM) ve miktarı (sistem likiditesi, M3) bankaların ve fonların hisse talebini etkiler; yabancı hisse akımı BIST fiyatlarının doğrudan talep tarafıdır.
- **Türkiye bulguları karışık:** AOFM şokunun BIST100 oynaklığına yayılmadığını bulan çalışma (Tüzün ve diğ. 2016) ve faiz artışıyla endeksin düştüğünü bulan ARDL çalışması (2025) var. Bu yüzden kenarın varlığı bilinmiyor; test bunun için.
- **Neden arbitrajla kapanmaz:** Bu, bir fiyat hatası değil, **risk maruziyetinin zamanlanmasıdır**. Likidite sıkıyken hisse riski gerçekten yüksektir ve prim taşır. Kuralın beklenen katkısı getiri artışı değil, aynı getiriye daha küçük düşüşle ulaşmaktır. Veriler haftalık ve gecikmeli yayımlandığı için hızlı sermaye bu bilgiyi tam fiyatlamayabilir; ama bu yalnız bir hipotezdir.

## H7 ile ilişki (kural 6)

H7 (30.10, ELENDİ) kur, faiz düzeyi, VIX ve trendden fiyat temelli bir risk iştahı bayrağıydı; XU100'e aylık giriş/çıkış olarak sınandı.

L1'in farkları:
- **Miktar ölçüleri:** merkez bankası bilançoları, para arzı, sistem likiditesi, yabancı akım ve rezerv.
- **Uygulama yeri:** P1'in oynaklık hedefinin üzerine yarım ağırlık olarak uygulanır.

Ortak nokta: H7'nin faiz bileşeni (S2) ile L1'in AOFM bileşeni aynı seriyi kullanır. H7'de S2 IS döneminde ters işaretliydi (t −2,06). Bu bilgi açıkça kaydedilir: L1'in AOFM bileşeni bu sonuca bakılarak çıkarılmadı ve işareti değiştirilmedi.

## Kural (sabit; parametre araması yok)

### Ölçüm (`likidite_pano.py`)

- **Takvim:** Her Cuma, yalnız o Cuma **yayımlanmış** veriyle hesaplanır.
- **Yayım gecikmesi:** Gözlem tarihine aşağıdaki tablodaki gün sayısı eklenir. Gecikmeler temkinli tutuldu.
- **Revizyon:** Geçmiş değerler bugünkü veri sürümüyle (vintage) okunur. Revizyon etkisi ölçülmez; bu bilinen bir zayıflıktır.

| Kod | Bileşen | Kaynak | Dönüşüm | İşaret | Gecikme |
|---|---|---|---|---|---|
| TR_FONLAMA_MALIYETI | AOFM | EVDS TP.APIFON4 | 13 hafta fark | − | 1 g |
| TR_SISTEM_LIKIDITESI | Gün başı toplam likidite / M3 | EVDS TP.PPIGBTL / TP.HPBITABLO1.18 | düzey | + | 1 / 13 g |
| TR_M3 | M3 | EVDS TP.HPBITABLO1.18 | 13 hafta % | + | 13 g |
| TR_YABANCI_HISSE | Yabancı hisse net alımı | EVDS TP.MKNETHAR.M7 | son 4 haftalık gözlemin toplamı | + | 8 g |
| TR_REZERV | TCMB brüt rezerv | EVDS TP.AB.TOPLAM | 4 hafta fark | + | 8 g |
| KU_FED_NET_LIKIDITE | WALCL − WTREGEN − RRPONTSYD | FRED | 13 hafta fark | + | 2 g |
| KU_DOLAR | DXY | Yahoo DX-Y.NYB | 4 hafta % | − | 1 g |
| KU_ABD10Y | ABD 10 yıllık | Yahoo ^TNX | 4 hafta fark | − | 1 g |

- **Standardizasyon:** Her bileşen, önceki 156 haftaya göre z'ye çevrilir. O haftanın kendisi pencereye girmez. Pencerede en az 104 hafta olmalıdır. z ±3'te kırpılır ve işaret uygulanır.
- **Bileşik skor:** Mevcut z'lerin eşit ağırlıklı ortalamasıdır. En az 5 bileşen gerekir.
- **Rejim:**

| Bileşik z | Rejim |
|---|---|
| ≥ +0,5 | GEVSEK |
| ≤ −0,5 | SIKI |
| arada | NÖTR |

- **Yalnız bilgi (bileşiğe girmez):** TCMB net fonlama (TP.APIFON3), sterilizasyon, serbest mevduat, M2. Net fonlamanın işareti tek başına yorumlanamaz: pozitif değer sistemin TCMB'ye borçlu olduğunu, negatif değer TCMB'nin fazla TL'yi çektiğini gösterir ve yön rezerv hareketine bağlıdır.

### Portföy (`likidite_test.py`)

- **L1:** P1 ile aynıdır (XU030, EWMA oynaklık hedefi, hedef oynaklık `HEDEF_PENCERE` medyanı, |Δw| > 0,10 ise dengeleme, tek yön %0,125 maliyet, kalan nakit politika faizi kazanır). Tek fark: hedef ağırlık × **0,5** (rejim SIKI iken), aksi hâlde × 1,0.
- **Zamanlama:** Cuma rejimi o günün kapanışında hedef ağırlığa girer ve ertesi işlem gününün getirisine uygulanır.

## Ölçütler

Ölçütlerin tanımı:
- **ΔSharpe** = Sharpe(L1, nakit üstü) − Sharpe(P1).
- **ΔDD** = azami düşüş farkı (pozitifse L1'in düşüşü daha küçüktür).
- Ayrıca CVaR %5 (günlük) farkı ve günlük getiri farkının haftalık blok bootstrap %95 güven aralığı (blok 20 gün, yıllık) raporlanır.

Kontroller (kural 4):
- **Plasebo:** Haftalık rejim dizisi dairesel kaydırılır. Kaydırma en az 26 hafta, 1.000 simülasyon, tohum 20261209. Bu, SIKI oranını ve kalıcılığını korur, yalnız zamanlamayı bozar. p = plasebo ΔSharpe'ının gerçek değere eşit ya da büyük olma oranıdır.
- **Eşleştirilmiş kontrol:** Aynı SIKI haftası oranında, yalnız fiyat bilgisi kullanılır. XU030 / 200 günlük ortalama oranının en düşük diliminde ağırlık yarıya iner. Likiditenin fiyatın zaten bildiğinden fazlasını taşıyıp taşımadığını ölçer.

### Hüküm

| Hüküm | Koşul |
|---|---|
| **TARIHSEL_TEYIT** (tarihsel) / **GEÇTİ** (ileri) | ΔSharpe > 0, ΔDD ≥ 0, plasebo p < eşik ve ΔSharpe > kontrolün ΔSharpe'ı |
| **KONTROLU_GECEMEDI** | İlk üç koşul sağlanır, kontrol geçilemez. Kapanır. |
| **KENAR_YOK** | Diğer durumlar. Kapanır (kural 6). |
| **VERI_YETERSIZ** | Plasebo hesaplanamadı ya da ileri dönemde en az 10 SIKI gün oluşmadı. |

Plasebo p eşiği: tarihsel dönemde **0,05**, ileri dönemde **0,10**.

## Dönemler (kural 5)

- **Tarihsel (keşif):** 01.07.2016 – son tamamlanmış ay. **Bir kez** koşulur; sonuç dosyası varsa yeniden koşulmaz. En fazla TARIHSEL_TEYIT verir; işlem kararı için kullanılmaz. Rejim başına 20 günlük XU030 nakit üstü getiri ve 8 tekil bileşenin aynı tablosu **bilgi** olarak raporlanır; hüküm vermez.
- **İleri (hüküm):** Onay commit'inin ertesi günü başlar. Yalnız `data/likidite/rejim_kayit.json`'a o hafta yazılmış rejimler kullanılır; bu dosya yalnız ekleme ile büyür, var olan satır değişmez. Ara raporlar hüküm değildir.
  - **Hüküm koşulu:** ≥ 120 işlem günü **ve** ≥ 10 SIKI gün. SIKI gün oluşmazsa süre en çok 250 işlem gününe uzar; o zaman da yoksa VERI_YETERSIZ.
- **Güç notu:** 120 günde yalnız çok büyük Sharpe farkları ayırt edilebilir (yıllık Sharpe farkı ≈ 2,9; Aşama 2 bulgusu). VERI_YETERSIZ ya da KENAR_YOK "fark yok" değil, "ölçülemedi" olarak da okunabilir; rapor ikisini ayırır.

## Kural 7 uyumu

Bu bir alarm ya da Pine sinyali değildir. 09.12 istisnası (literatüre dayalı aday) kapsamında **gölge** ölçümdür:
- Pano brifingde "Likidite (ölçüm; işlem kararı için kullanılmaz)" başlığıyla görünür.
- Telegram'a gitmez, AKSIYON etiketi almaz, Pine'a girmez.
- Canlı kullanım yalnız ileri GEÇTİ ve P2 hükmüyle birlikte değerlendirilir.

## Deneme sayısı (kural 10)

- Bileşik kural 1 deneme ve 8 tekil bileşen (bilgi) = **9 deneme**. Kontrol ve plasebo deneme sayılmaz.
- Defterin global eşiği bilgi olarak raporlanır.

## Bilinen zayıflıklar

- Bileşenler, 2018 kur krizi ve 2021–2023 dönemini bilen biri tarafından seçildi. Tarihsel sonuç bu yüzden keşiftir.
- Yayım gecikmeleri yaklaşıktır (temkinli). EVDS ve FRED revizyonları geriye dönük veride vardır.
- DXY ve ABD 10Y Yahoo'dan gelir; Yahoo kesintisinde bu iki bileşen eksik kalır ve bileşik skor en az 5 bileşenle sürer.
- XU030 takvimi 2015-09'da başlar; nakit getirisi 2020-10 öncesinde günlük AOFM ile (`geriye_asamali.evds_gunluk_kararlar`), sonrasında karar arşiviyle hesaplanır.
- Eşleştirilmiş kontrolün eşiği tüm örneklemden seçilir (yalnız oran eşleştirmesi için). Kontrol bir kıyas çizgisidir, kendisi hüküm almaz.
