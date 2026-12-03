# ÖN KAYIT: Test portföyleri P5–P8 — bilanço ivmesi, bileşik, kurum görüşü, kurul seçimi (ONAYLANDI)

**Kayıt tarihi:** Bu satırın ONAYLANDI olarak `main`'e commit edildiği commit'in tarihi (Altuğ onayı, 03.12.2026). Taslak 03.12.2026.
**Uygulayan betikler:** `test_portfoyleri.py` (aylık seçim; `faktor_portfoy.py` içinden), `portfoy_kiyas.py` (ölçüm ve hüküm), `geriye_test.py` (P5/P6 geriye dönük keşif).
**Durum:** ONAYLANDI. Onay için bu satır `**Durum:** ONAYLANDI` yapılıp `main`'e commit edilir. Seçim kayıtları ve geriye dönük test yalnız onaylıysa çalışır.

Bu belge salt ölçüm tasarımıdır. Yatırım tavsiyesi değildir. Pine koduna dokunmaz. Hiçbir portföy gerçek emir üretmez.

## Neden yazıldı

- Altuğ (03.12): "Hisse seçimi sektör haberlerine, analizlerine, raporlarına ve zamanlamaya da bakmalı; kurumsal kriterler eklenmeli; hatalı seçimlerle devam etmeyelim; gerekirse birden fazla test portföyü."
- P3 (kalite + değer; `ON_KAYIT_PORTFOY_KIYAS.md`, 03.12 onaylı) seçilirken depodaki **H6 bulgusuna bakılmadı**: H6 (30.10) örneklem dışında (2024-01–2026-06) değer (+0,23/ay, t 0,45), kalite (+0,22, t 0,42), momentum (+0,20, t 0,41) ve düşük oynaklıkta anlamlı fark bulmadı; **yalnız bilanço sürprizi (F5)** anlamlı kaldı (+1,18/ay, t 2,37, çoklu test düzeltmesinden sonra da). H6 bileşiği ZAYIF. H6 gölge izlemede (Kasım) FROTO ve PGSUS bilanço sürprizinin **alt %20**'sinde, TOASO ve TUPRS **üst %20**'sinde.
- Kısa vadeli zamanlama denendi ve tutmadı: alarm karnesi, H4b (olay günü bilanço sürprizi, ELENDİ), H7 (makro risk iştahıyla endeks zamanlaması, ELENDİ). Bu yüzden "zamanlama" burada aylık dengeleme ve hisse oranı kuralıdır (R1 testi geçti); gün içi zamanlama kuralı yoktur.
- P3 değiştirilmez (onaylı ön kayıt). Bu belge P3'ün yanına dört yeni ölçüm ekler.

## Ortak kurallar

| Konu | Kural |
|---|---|
| Evren | `config/bist100_uyeler.txt` (dönemlik BIST 100) |
| Kurumsal uygunluk filtresi | (1) `config/kapsam_disi.txt` ve `config/fon_krizi_baglantili.txt` dışı; (2) son 20 işlem günü ortalama işlem hacmi ≥ 50 milyon TL (günlük arşiv; 5 milyon TL'lik portföyde pozisyon hacmin binde birinin altında kalır); (3) özkaynak > 0; (4) yasal son tarihi geçmiş ve açıklanmamış bilançosu yok (`bilanco_uyari.json`); (5) temel verisi hesaplanabilir. |
| Sektör | `h4_bilanco_surprizi.SEKTOR100` (19 grup). Aynı sektörde en fazla 2 hisse; Banka + Holding en fazla 4. |
| Portföy | 10 hisse, eşit ağırlık. **Hisse oranı P3 ile aynıdır** (o ayın `faktor_portfoy` oranı); kalan nakit politika faizi kazanır. Böylece portföyler arasındaki fark yalnız seçimdir. |
| Dengeleme | Ayda bir; ayın 1–7. günü çalışan "Faktor Portfoyu" iş akışı o ayın kaydını yazar (fiyat tarihi yeni aya geçtiği ilk çalışma); ertesi işlem günü açılışında uygulanır. Kayıtlar sonradan değiştirilmez (`data/test_portfoyleri/secim_gecmisi_<P>.json`). |
| Plasebo | Her kayıtta aynı sayıda hisse uygun evrenden rastgele (aynı sektör ve Banka+Holding sınırlarıyla), aynı hisse oranı; 1.000 simülasyon. |

## Portföyler

| Kod | Ad | Skor | Gerekçe |
|---|---|---|---|
| **P5** | Bilanço ivmesi | S = (YTD net kâr − bir yıl önceki aynı YTD) / bir yıl önceki aynı dönem özkaynağı (H6 F5 tanımı, TL). En yüksek S. Bilanço KAP açıklama tarihinden sonra kullanılır (yoksa dönem sonu + 60/70/60/80 gün). | H6'da örneklem dışında anlamlı kalan tek faktör. Sektör haberlerinin bilançoya yansıyan kısmını (satış, marj, maliyet şoku) sistematik olarak yakalar. |
| **P6** | Kalite + değer + ivme | ort(K, D, yüzdelik(S)); K ve D P3 tanımlarıyla (ROE USD, kalite bayrakları; normalize F/K USD, PD/DD ÷ ROE). Üçü de tanımlı olmalı. | Kurumsal çok faktörlü yaklaşım; ucuz ama kârı eriyen hisseleri ivme faktörü cezalandırır. |
| **P7** | Kurum görüşü | ort(yüzdelik(30 günlük ortalama hedef fiyat değişimi), yüzdelik(30 günlük ileri hisse başı kâr tahmini değişimi), yüzdelik(ortalama hedefe potansiyel)). En az 3 analist. Kaynak: Yahoo konsensüs günlük görüntüleri (`data/konsensus/`, 30.10.2026'dan beri). | Aracı kurum raporlarının yön değişimi (revizyon genişliği). Geçmiş veri yok; yalnız ileri dönem. |
| **P8** | Kurul seçimi (yargısal) | Haftalık kurul her ay uygun evrenden 10 hisseyi sektör haberleri, sektör verileri (ör. ODMD, trafik, emtia), KAP, kurum raporları ve makroya dayanarak, her hisse için yazılı gerekçeyle seçer: `data/test_portfoyleri/kurul/<YYYY-MM>.json` (Altuğ commit eder). Uygun olmayan ya da sınırı aşan hisse atılır, yerine hisse konmaz. Dosya ayın 1–7. günü iş akışı çalışana kadar depoda yoksa o ay P8 nakittir. | Haber ve rapor okumasına dayalı insan benzeri yargının ölçülmesi. Model listeleri (P3–P7) kopyalanmaz; kurul bağımsız seçer. |

## Hüküm

`ON_KAYIT_PORTFOY_KIYAS.md` ile aynı dört şart, her portföy için ayrı ayrı, P1'e ve kendi plasebosuna karşı (≥ 120 işlem günü; daha yüksek getiri; en fazla 1,25 kat düşüş; günlük fark Newey-West t > 1,65; plasebo p < 0,05). Ek olarak raporlanır (hüküm vermez): her portföyün P3'e karşı günlük farkı.

- Her portföy ayrı karar verir. Birden çok portföy test edildiği için tek bir GEÇTİ, diğerleri KALDI iken "çoklu test, dikkatle" notuyla yazılır.
- Hüküm başarısız çıkarsa aynı fikir parametre değiştirilerek yeniden denenmez (araştırma çerçevesi kural 6).
- Çerçeve kural 1 (en fazla iki açık soru) için: bu belge tek soru sayılır — "hangi seçim yöntemi P1'i ve rastgeleyi geçiyor".

## Geriye dönük test (yalnız P5 ve P6; keşif, bağlayıcı değil)

- `geriye_test.py`: 30.06.2021'den son tamamlanmış ay sonuna; aynı nokta-zaman yöntemi ve hisse oranı (P3 kuralı, 32 hisse); P5 ve P6 BIST 100'de, P3 (32 hisse) referans. Hacim şartı geçmişte uygulanmaz (günlük arşiv yok).
- Raporlanan: tam kural ve %100 hisse sürümleri, XU030, nakit, alt dönemler, plasebo (yalnız %100 hisse sürümünde), P5/P6 − P3 günlük fark.
- **Yorum (önceden yazıldı):** Geriye dönük sonuç hiçbir portföyü elemez ya da seçtirmez; yalnız "%100 hisse sürümü plasebodan kötü (p > 0,50)" ise o portföyün gerçek parayla kullanılmadan önce ileri dönemi beklenmesi önerilir.

## Bilinen zayıflıklar

- **Görülmüş veri:** P5'in seçimi H6 sonucuna dayanıyor (2021–2026 görüldü); P5'in geriye dönük testi H6'nın kısmen tekrarıdır. Bağlayıcı hüküm yalnız ileri dönemde.
- **Bilanço ivmesi uç değerleri:** Zarardan kâra geçen ya da özkaynağı küçük şirketlerde S çok büyüyebilir (ör. spor kulüpleri, döngüsel sanayi). Kural bunu düzeltmez; plasebo ve sektör sınırı tek koruma.
- **P7 veri kalitesi:** Yahoo konsensüsü bazı hisselerde az analistle ya da gecikmeli güncellenir; 30 günlük karşılaştırma ilk kez Aralık 2026'da yapılabilir.
- **P8 tekrarlanabilirlik:** Kurul seçimi bir dil modelinin yargısıdır; aynı veriyle her seferinde aynı sonucu vermeyebilir. Ölçülen şey bu sürecin kendisidir.
- **Likidite:** 50 milyon TL eşiği 5 milyon TL'lik portföy için yazıldı; daha büyük tutarlarda eşik yükseltilmelidir (yeni ön kayıt).
- **Hisse oranı ortak:** Bütün portföyler P3'ün oranını kullanır; oran kuralının kendisi P3/P1 kıyasında ölçülür.
