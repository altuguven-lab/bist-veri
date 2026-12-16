# Ön kayıt eki: ON_KAYIT_ARDISIK — Ek 2 (aday tablosu eşik kalibrasyonu)

**Durum: ONAYLANDI 16.12.2026** — Altuğ bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Onaysızken `ardisik_karar.py` aday tablosu planını aynen uygular.

Hazırlayan: Claude, 16.12.2026 (paket158). Dayanak: `sifir_etki.py` GitHub çalışması 16.12 (run 49807572555). Gözlem amaçlıdır, tavsiye değildir.

## Bulgu

- Yöntem: BIST 100 (2015-09 → 2026-12, 2873 gün, yfinance). Her gün 20 günlük göreli güçte üst %20'den rastgele k hisse, kontrol aynı gün F dışından rastgele hisse; gün farkı = (d+1 açılış → d+10 kapanış) farkı − %0,25. Seri ortalaması çıkarılarak **sıfır etkiye** merkezlendi; örtüşen pencereler, tekrar seçim ve eksik fiyat düzeni korundu. 2000 simülasyon, tohum 20261216.
- Planlanan resmî bakışlar boyunca yanlış "GEÇTİ" oranı: **k=3 sabit %14,1; k 0–3 eşit %12,7.** Hedef **%2,5.** Yanlış geçişlerin çoğu ilk bakışlarda (15–25. ölçülen gün).
- Neden: Art arda iki ölçülen günün 10 günlük pencereleri 9 gün örtüşür. Az gözlemde Newey-West (gecikme 9) varyansı olduğundan küçük tahmin eder; t şişer.
- Sınır: Simülasyon plasebo koşulunu (p < 0,05) içermez; gerçek kural daha az yanlış geçiş verir. Oran bu yüzden **üst sınırdır**; düzeltme temkinli tarafta kalır.

## Değişiklik

- Aday tablosu etkinlik sınırları **1,701** ile çarpılır (k=3 varyantının kalibrasyonu; iki varyantın büyüğü). Simülasyonda yanlış geçiş %2,5.
- Yeni sınırlar (15, 20, …, 60. ölçülen gün): **7,63 · 6,38 · 5,61 · 5,13 · 4,74 · 4,37 · 4,13 · 3,92 · 3,73 · 3,58** (eski: 4,48 · 3,75 · 3,30 · 3,02 · 2,79 · 2,57 · 2,43 · 2,30 · 2,19 · 2,10).
- Ek koşul (ortalama > 0 ve plasebo p < 0,05), bakış günleri ve beyhudelik kuralı değişmez.
- Zamanlama: Aday tablosunda henüz hiç ölçülen gün yok (0/60); hiçbir resmî bakış yapılmadı. Ek veriyi görmeden yapılır.

## Bedeli

- Güç düşer: aynı gerçek etki için hüküm daha geç ya da hiç gelmeyebilir. Bu, yanlış "sistem çalışıyor" sonucuna karşı ödenen bedeldir.
- Alternatif (seçilmedi): İstatistiği örtüşmeyen alt örnekle (10 günde bir ölçülen gün) hesaplamak. Örtüşme sorununu kökten çözer ama gözlem sayısını onda birine indirir; 60 günde 6 gözlemle hüküm vermek anlamsızlaşır.

## Değişiklik kuralı

Çarpan her ay `sifir_etki.py` ile yeniden hesaplanır ama otomatik uygulanmaz; yalnız tarihli yeni ekle değişir.
