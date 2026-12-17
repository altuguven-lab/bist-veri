# Ön kayıt: 2×2 seçim ve zamanlama deneyi (IKI_IKI)

**Durum: ONAYLANDI 17.12.2026** — Altuğ bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Onaysızken tablo yalnız bilgi olarak raporlanır.

Hazırlayan: Claude, 17.12.2026 (paket160). Dayanak: dış kurul incelemesi 16.12 ("Kayıp hisse seçiminden mi, giriş-çıkış anlarından mı, işlem devrinden mi geliyor?"). Altuğ 17.12'de sabit hisse payını %22,6 olarak onayladı. Gözlem amaçlıdır, tavsiye değildir.

## Tasarım

| | Sabit hisse payı (w = %22,6) | Dinamik hisse payı (P2a'nın günlük payı) |
|---|---|---|
| Pasif sepet (XU030) | **A** | **B** = P1e |
| Sistemin hisseleri | **C** | **D** = P2a |

- **w = 0,226:** P2a'nın Aşama A (08.07–03.12.2026) ortalama hisse payı. Bir tasarım ayarıdır; getiri sonucundan değil maruziyet ortalamasından alındı ve ileri dönemde değişmez. Yatırım önerisi değildir; stratejik referansın hisse payı ayrıca risk bütçesiyle belirlenecek.
- **Ortak kurallar:** Aynı takvim, aynı nakit faizi (PPK serisi), aynı tek yön maliyet (`YON_MALIYET`, %0,125).
- **A:** Hisse payı her ayın ilk işlem günü w'ya dengelenir, arada kayar.
- **B:** Mevcut P1e motoru: her gün P2a'nın önceki kapanış payı kadar XU030; ağırlık değişiminde maliyet.
- **C:** Hisse dilimi P2a'nın bir önceki kapanışta tuttuğu hisselere eşit ağırlıkla yatırılır. P2a hiç hisse tutmuyorsa dilim XU030'da bekler (pay sabit kalsın diye; XU030'da geçen gün sayısı raporlanır). Sepet değiştiğinde ve her ayın ilk işlem günü dilim yeniden kurulur, pay w'ya döner; işlem gören tutar kadar maliyet.
- **D:** P2a (mevcut simülasyon).

## Karşıtlar

Günlük getiri farkları üzerinden toplam fark (puan) ve Newey-West t (gecikme 10):

1. **C − A: seçim katkısı (sabit payda)** — ana karşıt
2. **B − A: zamanlama katkısı (pasif sepette)** — ana karşıt
3. D − B: dinamik payda seçim katkısı — ikincil, bilgi
4. D − B − C + A: etkileşim — ikincil, bilgi

## Hüküm (tek bakış)

- Yalnız Aşama B (ileri dönem), P2'nin son bakışıyla aynı gün: **120. seans** (Haziran 2027 başı civarı).
- İki ana karşıt için Bonferroni: karşıt başına tek yönlü α = 0,025 → **NW t ≥ 1,96 ve toplam fark > 0** ise "KATKI_VAR", aksi hâlde "KATKI_YOK".
- Aşama A (geçmiş) tablosu keşiftir, hüküm vermez: alarm karnesi bu dönemi gördü.

## Yorum

- C − A > 0, B − A ≤ 0: değer hisse seçiminde; geliştirme emeği sıralamaya ve seçime.
- B − A > 0, C − A ≤ 0: değer piyasa payı zamanlamasında; hisse seçimi pasif sepetten iyi değil.
- İkisi de ≤ 0: P2a'nın stratejik referansa bir katkısı yok; yeni filtre eklemek yerine yapı gözden geçirilir.

## Bilinen sınırlar

- C kapanıştan kapanışa çalışır; P2a açılışta işlem yapar. Fark küçüktür ama sıfır değildir.
- XU030 fiyat endeksidir (temettü yok); getiri endeksi verisi erişilebilir olursa tarihli ekle değiştirilir.
