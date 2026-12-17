# Ön kayıt: POZ_AZALT gölge testi — koru / yarısını azalt / tamamen çık

**Durum: ONAYLANDI 17.12.2026** — Altuğ bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Onaysızken `poz_azalt_golge.py` yalnız bilgi üretir. Bu test Pine'daki POZ_AZALT alarmını değiştirmez; olası bir değişiklik ayrıca karar ister.

Hazırlayan: Claude, 17.12.2026 (paket171). Dayanak: dış değerlendirme 17.12 ve çıkış bilançosu (POZ_AZALT 39 olay / 19 gün; XU100'e göre maliyetli net T+1 −1,08, T+3 −2,06 puan). Olaylar gerçek pozisyon şartıyla seçilmediği için alarmı kapatma kararı çıkmaz; bu ön kayıt soruyu pozisyon şartıyla yeniden sorar. Veri görülmeden yazıldı. Gözlem amaçlıdır, tavsiye değildir.

## Tasarım
1. **Pozisyon:** sistemin kendi portföyü P2a (portföy kıyası motoru). Yalnız P2a'nın o gün tuttuğu hisselerde gelen POZ_AZALT olayları sayılır. Altuğ'un gerçek pozisyon kaydı (TradeMaster ekstresi) depoya girerse aynı test o pozisyonlarla ayrıca yapılır.
2. **Kurallar** (diğer her şey aynı: alarm arşivi, fiyat, %0,125 tek yön maliyet, pozisyon/sektör/nakit sınırları, zaman stopu, diğer çıkış alarmları tam çıkış):
   - **çık:** ertesi açılışta tam çıkış (mevcut P2a kuralı);
   - **yarı:** ertesi açılışta pozisyonun yarısı satılır; pozisyon başına yalnız ilk POZ_AZALT uygulanır;
   - **koru:** POZ_AZALT yok sayılır.
3. **Birincil ölçü:** olay düzeyinde *koru − çık* = aynı pozisyonun koru kuralındaki çıkış fiyatı / çık kuralındaki çıkış fiyatı − 1. Olaylar olay gününe göre sıralanır; hüküm **ilk 40 olayla**, ileri dönemde (portföy kıyası kayıt tarihinden sonra) bir kez verilir. Gün kümelenmiş t (aynı gündeki olayların ortalaması).
4. **İkincil ölçüler (karar kuralına bağlı):** dönem toplam getirisi, en büyük düşüş, en kötü 5 işlemin ortalaması (kuyruk), çık kuralında 10 seans içinde aynı hisseye yeniden giriş sayısı ve fiyat farkı (yeniden giriş maliyeti), T4a olayı (TRALT 15.12.2026 POZ_AZALT) ayrıca raporlanır.
5. **Hüküm:**
   - KORU_LEHİNE: koru − çık ortalaması > 0, gün-t ≥ 2 **ve** koru kuralının en büyük düşüşü çık kuralınınkinden 2 puandan fazla kötü değil;
   - ÇIK_LEHİNE: ortalama < 0 ve gün-t ≤ −2;
   - aksi hâlde FARK_GÖSTERİLEMEDİ. Yarı kuralı bilgi olarak raporlanır.
   - 12 ay içinde 40 olaya ulaşılamazsa ÖLÇÜLEMEDİ.
6. **Sınırlar:** P2a pozisyonları Altuğ'un gerçek pozisyonları değildir; kapasite sınırları nedeniyle kural değişikliği sonraki girişleri de değiştirir (yol bağımlılığı; P2a sürüm farkı analizinde görüldü) — birincil ölçü bu yüzden olay düzeyindedir, portföy toplamı ikincildir. Sonuç bir Pine değişikliğine dönüşmeden önce ayrıca karar gerekir.

Gözlem amaçlıdır, tavsiye değildir.
