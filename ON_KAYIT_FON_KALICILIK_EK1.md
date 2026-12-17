# Ön kayıt eki: ON_KAYIT_FON_KALICILIK — Ek 1 (plasebo ve ölçüm düzeltmeleri)

**Durum: TASLAK 16.12.2026** — Altuğ bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Ek onaylanana kadar `fon_getiri.py` hüküm yazmaz.

Hazırlayan: Claude, 16.12.2026 (paket159). Dayanak: dış kurul incelemesi 16.12. Veri görülmeden yazıldı (oluşum 0/9). Gözlem amaçlıdır, tavsiye değildir.

## Değişiklikler

1. **Kalıcı plasebo.** Her simülasyonda fonlara tüm oluşumlarda **aynı** rastgele sıra verilir; üst/alt grup her oluşumda bu sırayla, gerçek grup büyüklükleriyle seçilir. Aylık oluşumların 3 aylık ileri pencereleri örtüştüğü ve aynı fon birçok oluşumda yer aldığı için önceki (oluşum içi bağımsız karıştırma) plasebo aylar arası bağlılığı yok sayıyordu.
2. **Örtüşmeyen alt örnek.** En az 85 gün arayla seçilen oluşumlarda (ilk oluşumdan başlayarak) ortalama fark da pozitif olmalıdır. KALICILIK_VAR için mevcut üç koşula dördüncü koşul olarak eklenir.
3. **Kayıp fonlar.** Ölçüm görüntüsünde bulunmayan (tasfiye, birleşme, ad değişikliği) fonlar üst ve alt grup için ayrı sayılır ve raporlanır.

## Bilinen ve çözülemeyen sınır

- TEFAS "Tüm Veri" çıktısında pay fiyatı yoktur; ileri getiri, 91 ± 10 gün sonraki görüntünün "3 Ay" getirisidir. Pencere oluşum gününe birkaç gün kayabilir. Kapanan fonda yatırımcının elde ettiği değer bu veriyle izlenemez. Pay fiyatı kaynağı (TEFAS fiyat çıktısı ya da KAP) erişilebilir olursa ölçüm tarihli yeni ekle fiyat tabanına taşınır.
