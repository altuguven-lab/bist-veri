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

---

# MP2 — MP1 + yalnız haber kararı (sürüm 1, 23.12.2026, paket202)

Altuğ 23.12.2026: "günlük haber akışı, piyasa, makro mikro ekonomi ve siyasi, askeri gelişmeleri doğru okuyup ... ikinci bir model portföy" ve "60 işlem günü çok uzun, haftalık ve aylık ölçüm ile başlayalım". Kurallar ilk karardan ve MP1'in giriş kapanışından önce yazıldı. Sanal para, KANIT YOK.

1. **Soru:** Haber okuyup hisse payını değiştirmek, hiçbir şey yapmamaya (MP1) göre kazandırıyor mu? Hisseler, ağırlıklar, giriş ve faiz MP1 ile aynıdır. MP1'e dokunulmaz.
2. **Duruş:** MP2 adedi = çarpan × MP1 adedi. NORMAL 1 (hisse payı ~%40), SAVUNMA 0,5 (~%20), ATAK 1,5 (~%60). Kalan nakit repo faizinde. Karar yoksa iki portföy kuruşu kuruşuna aynıdır.
3. **Zaman:** Karar d akşamı, kapanıştan sonra ve d+1 09:40'tan önce yazılır; d+1 açılışında uygulanır. Günün ilk satırı geçerlidir, sonradan değiştirilmez. Maliyet gölge defterle aynıdır. Tavan/taban açılışta işlem ertesi güne kalır.
4. **Yeni SAVUNMA ya da ATAK için kapı (biri yeter; yönü duruşla aynı olmalı):**

   | Alan | Şart | Kim ölçer |
   |---|---|---|
   | MAKRO | PPK kararı ile bir önceki kayıtlı beklenti farkı ≥ 1,0 puan **ya da** aylık TÜFE sürprizi ≥ 0,5 puan (yüksek = SAVUNMA, düşük = ATAK) | betik |
   | ASKERİ | En az 2 bağımsız kaynak **ve** aynı gün piyasa teyidi: XU100 %3, Brent %5 ya da USDTRY %1 hareket. Göstergeler zıt yöndeyse teyit yoktur | kaynak: Claude; teyit: betik |
   | SİYASİ | Resmî kaynak: Resmî Gazete, TCMB, SPK, BDDK vb. sayfası ya da depodaki birincil kaydı. Söylenti ve tek haber sayılmaz | betik (kaynak adresi) |

   Ölçülen tetikler her akşam `data/model_portfoy/mp2_tetik/<gün>.json` dosyasına bir kez yazılır ve dondurulur.
5. **Kapı açılması karar demek değildir.** Claude kapı açıkken de NORMAL kalabilir; gerekçesini yazar. Kapı kapalıyken duruş değiştiremez; yazsa bile araç uygulamaz.
6. **Süre:** Yeni tetikle uzatılmazsa duruş 10 işlem günü sonra NORMAL'e döner. Gerekçe ortadan kalkarsa daha erken dönülebilir.
7. **Sınır:** Takvim ayında en fazla 2 yeni SAVUNMA/ATAK. NORMAL'e dönüş ve uzatma sayılmaz.
8. **Şirket olayı:** On hisseden birinde ciddi resmî olay (işlem yasağı, tedbir, kayyum, temerrüt, ağır soruşturma vb.) varsa yalnız o hisse nakde geçer ("ÇIK KOD"). Resmî kaynak ya da iki bağımsız haber gerekir. Olay resmen kapanınca "GERİ AL KOD". Yerine hisse alınmaz; aylık sınıra girmez.
9. **Günlük okuma sınavı:** Her akşam "XU100 yarın yükselir" olasılığı yazılır (%). Duruş değişmese de her gün puan üretir: yön isabeti ve Brier (0,25 = yazı tura). Ayda ~20 gözlem demektir; portföy kararından çok daha hızlı birikir.
10. **Ölçüm:** `model_portfoy_mp2.py`, her Cumartesi kurulda.
    - **Haftalık:** MP1, MP2, fark, şans bandı.
    - **Aylık:** ayın son kurulunda karar sayısı, maliyet, tutan ve tutmayan kararlar, okuma sınavı. İlk aylık değerlendirme Ocak 2027 sonudur.
    - Haftalık ve aylık sayı *ölçümdür*, hüküm değildir. "Daha iyi/kötü" hükmü için en az 20 duruş kararı gerekir.
11. **Fren:** MP2, MP1'in 3 puan gerisine düşerse yeni duruş kararı durur ve konu kurula gelir.
12. **Değişiklik:** Eşik, çarpan ve süre sonuç görülüp değiştirilmez. Yeni fikir MP3 olarak, ileriye dönük açılır.
