# Ön kayıt eki: ON_KAYIT_ARDISIK — Ek 3 (aday tablosu: takvim zamanlı portföy ölçümü)

**Durum: ONAYLANDI 17.12.2026** — Altuğ bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Onaysızken aday tablosu mevcut kuralla (Ek 2) sürer; takvim zamanlı ölçüm yalnız bilgi olarak raporlanır.

Hazırlayan: Claude, 17.12.2026 (paket162). Dayanak: tam zincir sıfır-etki simülasyonu 17.12 (run 49999621897). Ek 2 eşikleriyle yanlış geçiş %1,7 (hedef %2,5) ama güç çok düşük: aday başına 10 günde 2 puanlık gerçek etki yalnız %12,7 olasılıkla yakalanıyor, gerçek etkilerin %86'sında erken beyhudelik. Neden: örtüşen 10 günlük pencereler. Veri görülmeden yazıldı (ölçülen gün 0/60). Gözlem amaçlıdır, tavsiye değildir.

## Değişiklik: ölçüm birimi

- **Takvim zamanlı portföy:** Her ARAŞTIR adayı d+1 açılıştan d+10 kapanışa tutulur; eşleşmiş kontrol (mevcut kural) aynı pencerede. Her takvim günü, o gün tutulan bütün pozisyonların günlük göreli getirisinin (aday − kontrol) eşit ağırlıklı ortalaması alınır. Maliyet %0,25 gidiş-dönüş, giriş ve çıkış gününe yarı yarıya.
- **Gözlem birimi:** "Aktif gün" (en az bir pozisyonun tutulduğu takvim günü). Pencereler örtüşmez.
- **İstatistik:** Günlük serinin Newey-West t'si (gecikme 5). Ek koşul: ortalama > 0 ve plasebo p < 0,05 (havuzdan rastgele aynı sayıda aday, aynı kontrol kuralı, aynı takvim ölçümü; 1000 tekrar).
- Geç yayımlanan ve yayın kanıtı olmayan günler ölçüme girmez (mevcut kural).

## Plan seçimi (kural şimdiden sabit; sayı simülasyondan çıkar)

1. `sifir_etki.py`'nin bu ekten sonraki **ilk** çalışması, N ∈ {60, 120, 180, 250} aktif gün için (bakışlar N × 1/3, 1/2, 2/3, 5/6, 1; tek yönlü α 0,025, O'Brien-Fleming) beyhudelik açık ve kapalı olarak yanlış geçiş ve güç (gerçek etki 0,5 / 1 / 1,5 / 2 puan / 10 gün / aday) hesaplar.
2. **Uygun plan:** Yanlış geçişin MC %95 alt sınırı ≤ 0,025 olan planlar.
3. **Seçim:** Uygun planlar içinde 1 puan etkide gücü ≥ %50 olan **en küçük N**. Aynı N'de beyhudelik açık ve kapalı ikisi de ≥ %50 ise **beyhudelik açık** seçilir (daha erken durur); yalnız biri sağlıyorsa o seçilir.
4. Hiçbir plan %50'ye ulaşmazsa: N = 250, beyhudelik kapalı; test raporda "DÜŞÜK GÜÇ" etiketiyle sürer ve 250 aktif günde "KENAR_YOK" sonucu "etki yok" diye değil "ölçülemedi" diye okunur.
5. Seçilen plan, simülasyon çıktısıyla birlikte bu eke tarihli not olarak yazılır; Ek 3'ün onayı bu notla birlikte geçerli olur.

## Ek 2 ile ilişki

Ek 3 onaylanırsa aday tablosunun hükmü takvim zamanlı ölçümle verilir; Ek 2 çarpanı (1,701) yalnız eski (örtüşen pencere) ölçüm için geçerli kalır ve o ölçüm bilgi olarak raporlanmaya devam eder.

## Not (17.12.2026, paket163) — plan seçimi (madde 5)

Kaynak: `sifir_etki.py` Ek 3 sonrası ilk çalışma, run 50002039095 (data/sifir_etki/sonuc.json, üretim 2026-12-17T07:35 UTC); 1000 yol, tohum 20261217.

| Etki (puan / 10 gün / aday) | N60 | N120 | N180 | N250 (beyhudeliksiz) |
|---|---|---|---|---|
| 0 (yanlış geçiş) | 0,031 | 0,015 | 0,010 | **0,006** |
| 1,0 | 0,114 | 0,139 | 0,169 | **0,216** |
| 2,0 | 0,300 | 0,475 | 0,612 | **0,712** |

(Beyhudelik açık ve kapalı arasında fark en çok 0,004.)

- Madde 2: dört N de uygun (yanlış geçiş MC %95 alt sınırı ≤ 0,025).
- Madde 3: hiçbir plan 1 puanda %50 güce ulaşmadı.
- **Madde 4 uygulandı: N = 250 aktif gün, beyhudelik kapalı, "DÜŞÜK GÜÇ" etiketi.** Bakışlar 83 · 125 · 167 · 208 · 250; tek yönlü α 0,025, O'Brien-Fleming eşikleri 3,697 · 2,971 · 2,538 · 2,252 · 2,040. 250 aktif günde "KENAR_YOK" sonucu "ölçülemedi" diye okunur.
- Karşılaştırma: Ek 2 ile eski ölçüm 2 puanda %12,7 güç veriyordu; takvim zamanlı ölçüm 250 günde %71.
- Kodda plan adı `ADAY_TAKVIM`; resmî bakış kaydı `data/ardisik/ADAY_TAKVIM.jsonl`.

## Uygulama notu — 17.12.2026 (paket169; onaylı kuralları DEĞİŞTİRMEZ)

Onaydan sonra, ilk resmî bakıştan (83. aktif gün) önce ve 0 ölçülmüş gün varken, dış değerlendirme (17.12) üzerine üç uygulama hatası düzeltildi. Eşikler, bakış günleri, α, maliyet ve plasebo tanımı aynıdır.
1. **Kesinleşmiş gün.** Bir takvim gününün değeri, o günü kapsayan bütün giriş grupları (d−10…d−1) olgunlaşınca kesinleşir. Kesinleşmemiş son günler seriye ve aktif gün sayısına girmez; serinin her öneki sonraki çalışmalarda değişmez.
2. **Atlanan bakışta önek plasebosu.** Rapor eşik günü tam yakalamazsa (ör. 82'den 84'e), bakış ilk 83 aktif günle yeniden kurulur ve plasebo da yalnız o güne kadarki günler ve o günlere etki eden girişlerle, aynı tohumla yeniden hesaplanır. Canlı bakış da aynı fonksiyonla hesaplanır. Kabul testi (`tests/test_paket169.py`): aynı veri gün gün ve toplu işlendiğinde istatistik, plasebo koşulu, karar ve parmak izi birebir aynı.
3. **Tam arşiv ve kontrol önbelleği.** Ölçüm 260 günlük kayan pencere yerine tam arşivle yapılır. Plasebo, gerçek ölçümün eşleşmiş kontrol önbelleğini (kontrol seçimi dışlanan hisselere bağlı olduğu hâlde) yanlışlıkla yeniden kullanabiliyordu; önbellek anahtarına dışlanan hisseler eklendi.
