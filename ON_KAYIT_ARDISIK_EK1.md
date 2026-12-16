# Ön kayıt eki: ON_KAYIT_ARDISIK — Ek 1 (P2 aile düzeltmesi, H2 eşik kalibrasyonu)

**Durum: ONAYLANDI 16.12.2026** — Altuğ bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Onaysızken `ardisik_karar.py` planı aynen uygular (bu ekteki hiçbir değişiklik devreye girmez).

Hazırlayan: Claude, 16.12.2026 (paket157). Dayanak: dış inceleme (16.12) — "P2'nin dört kolu için yanlış pozitif sınırı kol başına mı, aile genelinde mi açık olmalı" ve "alfa harcamasını gerçek ölçüm zinciriyle sınayın". Gözlem amaçlıdır, tavsiye değildir.

## Zamanlama (neden şimdi)

- **P2:** İlk resmî bakış 40. işlem günündedir (Şubat 2027 başı). Bu ek, hiçbir P2 resmî bakışı yapılmadan yazılmıştır (16.12 itibarıyla 5/120 gün).
- **H2:** 32. gün bakışı kayıtlıdır (z 1,67; DEVAM). Ek eşikleri yalnız **yükseltir**; daha önce verilmiş bir hükmü değiştirmez ve yanlış pozitifi artırmaz. Sonraki bakışlar (37. gün ve sonrası) yeni eşiklerle yapılır.

## 1. P2 ailesi: dört kol için Bonferroni

- Mevcut durum: `ON_KAYIT_PORTFOY_KIYAS.md` P2a, P2b, P3 ve P3_E100'ü ayrı ayrı hükme bağlar; `ON_KAYIT_ARDISIK.md` her kola tek yönlü %5 alfa verir. Dört kol birlikte sınandığında "en az bir kolda yanlış KATKI_VAR" olasılığı %5'in üstündedir (bağımsız olsalar ~%18,5; kollar ilişkili olduğu için gerçek oran arada).
- **Değişiklik:** Aile = {P2a, P2b, P3, P3_E100}. Kol başına tek yönlü alfa **0,05 / 4 = 0,0125**; aile geneli yanlış pozitif ≤ %5. Etkinlik sınırları aynı Lan-DeMets O'Brien-Fleming harcamasıyla 0,0125 için yeniden hesaplanır (bakış günleri değişmez: 40, 60, 80, 100, 120).
- Yeni sınırlar (z): **4,03 · 3,36 · 2,88 · 2,54 · 2,31** (eski, kol başına %5: 3,20 · 2,56 · 2,18 · 1,93 · 1,75).
- Ek koşullar (getiri, düşüş, plasebo p < 0,05) değişmez. Not: `ON_KAYIT_PORTFOY_KIYAS.md`'deki 120. gün sabit kuralı (NW t > 1,65) grup-ardışık plan onaylıyken son bakış sınırıyla (2,31) yer değiştirir.
- **Kapsam düzeltmesi:** P5–P8 test portföyleri bu ailede değildir; kendi ön kayıtları (`ON_KAYIT_TEST_PORTFOYLERI.md`) geçerlidir. Kodda bu portföylere grup-ardışık hüküm uygulanmaz ve resmî bakış kaydı yazılmaz (16.12 düzeltmesi, onaydan bağımsız).
- Alternatif (seçilmedi): Tek birincil kol belirleyip (ör. P2a) %5 ile sınamak, diğerlerini yalnız birincil geçerse sınamak (sabit sıra). Birincil kolun gücünü korur ama hangi kolun birincil olacağı bugün bilgiyle seçilmiş sayılabilir; Bonferroni bu seçimi gerektirmez.

## 2. H2_ILERI: eşiklerin sıfır-etki simülasyonuyla kalibrasyonu

- `sifir_etki.py` (16.12): Gerçek H2 olaylarından (1458 olay, 103 işlem günü) ortalaması çıkarılmış (sıfır etki) seriler, 5 günlük bloklarla 60 günlük pencerelere dizildi; 4000 simülasyon, tohum 20261216.
- Ön kayıttaki gün kümelenmiş t ile yanlış geçiş oranı **%1,7** (MC %95: %1,3–2,1); hedef **%0,84**. Aynı motor bağımsız normal olaylarla %0,47 verdi; yani fark motor hatası değil, gerçek veri düzeninden (günler arası bağlılık) geliyor. Haftalık kümeleme (%2,7) ve gün ortalaması NW(4) (%3,2) daha kötü çıktı; istatistik değiştirilmez.
- **Değişiklik:** H2 etkinlik sınırları **1,138** ile çarpılır (simülasyonda yanlış geçiş %0,83): 3,89 · 3,64 · 3,40 · 3,25 · 3,09 · 2,93 · 2,83 (eski: 3,42 · 3,20 · 2,99 · 2,86 · 2,71 · 2,58 · 2,49). Ek koşul (ortalama > 0,10 puan) değişmez.

## 3. ADAY_TABLOSU

- Sıfır-etki simülasyonu yfinance verisi gerektirir; GitHub iş akışında çalışacak. Sonuç UYUMLU değilse aynı yöntemle çarpan **Ek 2** olarak ayrıca önerilir; bu ek ADAY eşiklerini değiştirmez.

## Değişiklik kuralı

Bu ek onaydan sonra yalnız tarihli yeni ekle değişir. Kalibrasyon çarpanları her ay yeniden hesaplanır ama **otomatik uygulanmaz**; yalnız rapor edilir.
