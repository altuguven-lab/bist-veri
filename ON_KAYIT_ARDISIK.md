# Ön kayıt: Grup-ardışık karar (erken hüküm ve beyhudelik durdurması)

**Durum: ONAYLANDI 15.12.2026** — Onay için yalnız bu satırın başındaki TASLAK kelimesini ONAYLANDI yapıp commit et. Onay yoksa aşağıdaki testlerin hükmü kendi ön kayıtlarındaki sabit örneklem kuralıyla verilir; `ardisik_karar.py` yalnız bilgi üretir.

Hazırlayan: Claude, 15.12.2026 (paket134). Dayanak: Altuğ'un 15.12 talebi ("hüküm tarihlerini erkene çekmek; daha hızlı ve doğru karar"). Gözlem amaçlıdır, tavsiye değildir.

## Ne değişir, ne değişmez
Sabit örneklemli testler hükmü yalnız sonda verir. Bu ek, **belirlenmiş haftalık resmi bakışlarda** iki erken çıkış ekler:
1. **ERKEN_GECTI (etkinlik):** z, o bakışın Lan-DeMets O'Brien-Fleming tipi alfa harcama sınırını aşarsa ve testin diğer koşulları da o anda sağlanıyorsa hüküm erken verilir. Erken bakışta sınır çok yüksektir (ör. aday tablosu 15. günde z ≥ 4,48), sona doğru sabit testin eşiğine iner. **Toplam yanlış pozitif oranı testin kendi alfa'sında kalır.**
2. **BEYHUDE (futility, bağlayıcı olmayan):** Bilgi oranı ≥ 1/3 iken, tasarım etkisi (sabit testte %80 güç veren etki) kalan sürede gerçekleşse bile sonda eşiği aşma olasılığı (koşullu güç) < %10 ise test "kenar beklenmiyor" diye durur ve hüküm **KENAR_YOK (erken, beyhude)** olur. Bu kural yanlış pozitifi artırmaz; yalnız gücü biraz düşürür (simülasyon: %80 → %78).
- Değişmeyenler: ölçüm tanımları, maliyet, plasebo, kontrol grubu, tek yönlü alfa, azami süre. En kötü durumda test eski süresinde biter.
- Resmi bakış dışındaki günlük/haftalık raporlar bilgi amaçlıdır; erken karar yalnız aşağıdaki bakışlarda verilir.

## Testler ve plan (sınırlar `ardisik_karar.sinirlar`, Monte Carlo 400.000 yol, tohum 20261215)
| Test | Azami (N) | Resmi bakışlar (n) | Tek yönlü alfa | Etkinlik sınırları (z) | Ek koşul (erken geçiş için) |
|---|---|---|---|---|---|
| Aday tablosu (`ON_KAYIT_ADAY_TABLOSU.md`) | 60 ölçülen gün | 15, 20, …, 60 | 0,025 | 4,48 · 3,75 · 3,30 · 3,02 · 2,79 · 2,57 · 2,43 · 2,31 · 2,19 · 2,10 | ortalama fark > 0 ve plasebo p < 0,05; z = Newey-West t (gecikme 9) |
| H2_ILERI (`ON_KAYIT_H2_ILERI.md`) | 60 işlem günü (28.10 → 21.01) | 32, 37, 42, 46, 51, 56, 60 (haftanın son işlem günü; 32 = 14.12 ara raporunda görülen bakış, harcamaya dahil) | 0,0084 | 3,42 · 3,20 · 2,99 · 2,86 · 2,71 · 2,58 · 2,49 | ortalama avantaj > 0,10 puan; z = gün kümelenmiş t |
| P2 (`ON_KAYIT_PORTFOY_KIYAS.md`; P2a, P2b, P3, P3_E100 ayrı ayrı) | 120 işlem günü | 40, 60, 80, 100, 120 | 0,05 | 3,20 · 2,56 · 2,18 · 1,93 · 1,75 | koşul 1, 2 ve 4 (getiri, düşüş, plasebo) o bakışta sağlanmalı; z = günlük fark NW t (gecikme 10) |

Sabit testin son eşiği biraz yükselir (aday 2,00 → 2,10; H2 2,39 → 2,49; P2 1,65 → 1,75): erken bakma hakkının bedeli budur.

## Beklenen süre (simülasyon, `ardisik_karar.beklenen_sure`)
| Test | Etki yokken ortalama durma | Tasarım etkisinde ortalama durma | Güç |
|---|---|---|---|
| Aday tablosu | 36,5 / 60 gün (%39 daha kısa) | 44,1 / 60 | %78 |
| H2 | 36,9 / 60 | 45,9 / 60 | %78 |
| P2 | 83,9 / 120 | 90,2 / 120 | %78 |

Şimdiye kadarki testlerin çoğu KENAR_YOK çıktığı için en olası kazanç beyhudelik durdurmasından gelir: kenar yoksa bu, yaklaşık üçte bir daha erken anlaşılır.

## Bilinen sınırlar
- z süreci Brown hareketi varsayılır; örtüşen pencereler NW ile düzeltilir, ama küçük örneklerde (n < 20) NW t oynaktır. İlk bakış bu yüzden aday tablosunda 15. gün.
- H2'de 32. gün bakışı ön kayıttan önce görüldü (t 1,67); planın içine konarak alfa'dan payını alır.
- H6 (aylık, sayım kuralı) ve H14 (zaten haftalık grup-ardışık) bu eke girmez. H6 için karar panosu yalnız "GEÇTİ artık matematiksel olarak mümkün değil" bilgisini verir.
