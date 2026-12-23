# Model portföy takibi (MP1) — kurallar, 23.12.2026 (paket197)

Sanal para; gerçek emir yok. KANIT YOK. Gözlem amaçlıdır, tavsiye değildir. Altuğ 23.12.2026: "bu hisseleri bugünkü fiyatları ile alsak nasıl bir kazanç elde ederdik, bir takip sistemi kuralım." Kurallar 23.12 kapanışı görülmeden yazıldı.

1. **Liste:** `data/model_portfoy/mp1.json` (10 hisse, ağırlıklar, hisse oranı %40,3; kalan nakit). Seçim: BIST 100 uygun evreninde üç eşit ölçü (kalite ve değer, kâr artışı, analist görüşü); ağırlık puan / oynaklık. Veri 22.12.2026.
2. **Alış:** 23.12.2026 kapanış fiyatı + kayma (likidite dilimi) + %0,05 komisyon (gölge defterle aynı). Adet aşağı yuvarlanır. Karar gün içinde verildiği için açılış değil kapanış kullanılır.
3. **Tutma:** Al ve tut; hisse, ağırlık ve hisse oranı değişmez, yeniden dengeleme ve stop yok. Yeni liste ayrı bir portföydür (MP2).
4. **Nakit:** TCMB 1 hafta repo oranı, basit faiz, takvim günü / 365 (iyimser: vergi ve fon gideri yok).
5. **Kıyas:** (a) aynı hisse oranıyla BIST 100 eşit ağırlık + aynı faiz (seçimin katkısı bununla okunur); (b) XU100 resmî kapanış; (c) tamamı faizde; (d) hedef: politika faizi + 20 puan (gün sayısıyla orantılı).
6. **Hak kullanımı:** Fiyat arşivi düzeltilmemiştir. Bir hissede günlük değişim %11'i aşarsa rapor uyarır; bölünme ya da temettü `duzeltmeler` listesine elle eklenir: `{"gun": "...", "kod": "...", "carpan": 2.0, "temettu_tl": 0.0}` (çarpan: 1 pay kaç pay oldu; temettü: hisse başına net TL). BIST 100 sepetinde %11'i aşan günlük değişimler o gün dışarıda bırakılır.
7. **Okuma:** Ara sonuçlar hüküm değildir. İlk değerlendirme 60 işlem günü sonra; tek liste ve tek dönem olduğu için o da kanıt değil, gözlemdir.
8. **P8 değildir:** P8 (kurul seçimi) model listesinin kopyalanmasını yasaklar; bu liste P8'e konmaz.
