# Ön kayıt eki: ON_KAYIT_FTA — EK1 (resmi küme kilidi, plasebo seçim kuralı, eksik fiyat)

**Durum: ONAYLANDI 18.12.2026** — Altuğ bu satırdaki "ONAYLANDI" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Onaysızken `fta_kiyas.py` kuralları uygular ve bilgi üretir, ama resmi hüküm YAZMAZ.

Hazırlayan: Claude, 18.12.2026 (paket182). Dayanak: dış kurul değerlendirmesi 18.12.2026 (inceleme tabanı 0febf403). Yazıldığı anda FTA ön kaydı altında **olgunlaşmış ölçülen gün 0** (5 aday günü, 3'ü T+10 bekliyor, 2'sinde FTA hissesi yok); hiçbir sonuç görülmeden yazıldı. Ana ön kaydın sorusu, sepet tanımı, getiri penceresi, maliyet, istatistik, eşikler (ortalama > 0, NW t ≥ 2, plasebo p < 0,05) ve 60 gün DEĞİŞMEZ. Gözlem amaçlıdır, tavsiye değildir.

## Neden
Kod incelemesinde ön kayıtla uygulama arasında üç ayrım bulundu:
1. Kod 60 güne ulaşınca o ana kadar birikmiş **bütün** günlerle hüküm veriyordu; ön kayıt "ilk 60 ölçülen günde bir kez" diyor. Geç tamamlanan veri ya da 61. gün hükmü sessizce değiştirebilirdi.
2. Plasebo A etiketini karıştırırken her gruptan **rastgele** k hisse alıyordu; gerçek deney her gruptan **RS20'ye göre ilk k** hisseyi alıyor. Günlük havuz küçük (3–5 hisse, çoğunlukla tek FTA hissesi) olduğu için bu fark önemlidir: sıfır etkide bile FT grubu havuzun en yüksek RS20'li hissesini alır, FTA grubu rastgele bir hisseyi. Plasebo bu asimetriyi taşımalıdır.
3. Fiyatı olmayan hisse iki gruptan **ayrı ayrı** düşülüyordu; raporda başlangıçtaki k kalıyordu (2 hisseye karşı 1 hisse ölçülürken k = 2 görünebilirdi).

## Kurallar (ana ön kayda eklenir)
1. **Resmi küme:** Hüküm, başlangıçtan itibaren tarih sırasıyla **ilk 60 ölçülen günden** bir kez üretilir ve `data/fta_kiyas/resmi_hukum.json` dosyasına yazılır. Dosya bir kez yazılır, sonra değiştirilmez. Kayıtta: günler, her günün fiili k'sı ve sepetleri, gün farkları, veri kesimi, kural sürümü, tohum, plasebo tekrar sayısı, girdi parmak izi (o günlerin `data/aday_tablosu/gunluk/` dosyalarının sha256'sı) ve ölçüm parmak izi. 61. ve sonraki günler yalnız **izleme** çıktısıdır.
2. **Plasebo:** Aynı günün uygun F+T havuzunda yalnız A etiketi yeniden dağıtılır (|FTA| kadar hisse A olur; grup boyları aynı). Her permütasyonda gerçek deneyle **aynı seçim kuralı** uygulanır: k = min(|A|, |B|, 3), her gruptan RS20'ye göre ilk k. Uygulama: her gün için bütün etiket dağılımları sayılır (C(havuz, |FTA|) ≤ 10), her permütasyonda her gün için biri eşit olasılıkla seçilir. Bu, ön kayıttaki rastgele karıştırma ile aynı dağılımdır. Tekrar 2000, tohum 20261218, tek yönlü p = plasebo ortalamasının gerçeğe eşit ya da üstünde olduğu oran.
3. **Eşitlik kırıcı:** RS20 eşitliğinde hisse kodu alfabetik.
4. **Eksik fiyat (ortak kural):** Seçilen hisselerden herhangi birinin d+1 açılış ya da d+10 kapanış fiyatı yoksa gün **iki kol için birlikte** dışlanır ve "fiyat eksik" olarak sayılır; yerine sıradaki hisse alınmaz. Plasebo aynı kuralı uygular (o permütasyonda o gün dışlanır). Raporda her gün için havuz boyları ve fiili adetler yazılır.
5. **Yayın kanıtı:** Ana aday ölçümüyle aynı kural (`aday_tablosu.yayin_durumu`): depoya ilk commit zamanı, yoksa üretim zamanı; d+1 açılışından sonra yayımlanan gün (GEÇ_YAYIN) dışlanır. Yayın kaynağı günlük satırda yazılır.
6. **Başlangıç:** Ana ön kayıttaki gibi aday tablosu ön kaydının onay tarihi. FTA ön kaydı bu tarihten sonra (17.12.2026) onaylandı; onay öncesi aday günleri (seçim listeleri görülmüştü, olgun ölçüm 0 idi) resmi kümeye girer ve sayıları resmi kayıtta ayrıca yazılır.
7. **Süre:** Başlangıçtan itibaren 18 ay içinde 60 ölçülen güne ulaşılamazsa resmi kayıt "ÖLÇÜLEMEDİ" olarak bir kez yazılır.
8. **Sıfır etki ve güç:** İlk resmi bakıştan önce `fta_guc.py` ile sıfır-etki ve güç simülasyonu çalıştırılır (aynı sembolün tekrarı, örtüşen T+10 pencereleri, A'nın seyrek olduğu günler). Sonuç bilgi amaçlıdır; **eşikler simülasyon sonucuna göre kendiliğinden değiştirilmez**. Değişiklik gerekirse yeni tarihli ek ve Altuğ onayı ister.

## Etki
Kurallar, olgun ölçüm yapılmadan uygulanmaktadır; geçmiş sonuç yeniden yazılmaz. Eksik fiyat kuralı daha az gün ölçer ama iki kolu aynı hisse sayısıyla karşılaştırır.

Gözlem amaçlıdır, tavsiye değildir.
