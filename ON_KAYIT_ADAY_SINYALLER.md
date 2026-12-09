# Ön kayıt: Aday sinyal ailesi A1–A4 (TASLAK — 09.12.2026, paket97)

**Durum:** ONAYLANDI. Altuğ'un ONAYLANDI commit'iyle açılır; o commit'in tarihi kayıt tarihidir. Aynı commit'te `ARASTIRMA_CERCEVESI.md` kural 1 ve 7 değişikliği (09.12) de onaylanmış olmalı.
**Dayanak:** Literatür incelemesi Aşama 1 (09.12): BIST'te 1988–2018 verisinde orta vadeli momentum anlamlı değil, kısa vadeli ters dönüş anlamlı; hacim ve stop kurallarının değeri koşullu. Altuğ'un 09.12 kararı: yeni sinyal adayları P2 hükmüne bırakılmaz.
**Uygulayan betik:** `aday_sinyaller.py` (sha256 onay commit'inde bu dosyaya yazılır). Salt ölçümdür, yatırım tavsiyesi değildir.

## Aile ve eşik

Dört birincil test tek aile sayılır. Eşik aile içi Bonferroni, tek yönlü %5: **z ≥ 2,24** (N = 4). Raporda ayrıca defterin toplam deneme sayısına göre global eşik bilgi olarak yazılır (09.12'de 130 + 4 deneme için z ≈ 3,37). Global eşiğin altında kalan bir TARIHSEL_TEYIT "deneme sayısına göre şansla açıklanabilir" notunu taşır.

## Ekonomik gerekçe (kural 2)

- **A1 Kısa vadeli ters dönüş:** Likidite sağlayanlar, ani satış baskısı yaşayan hisseyi geçici iskontoyla alır; iskonto kapanınca getiri oluşur. BIST'te bireysel yatırımcı payının yüksek olması aşırı tepkiyi büyütür. Arbitrajla hemen kapanmaz, çünkü stres anında sermaye ve risk iştahı kısıtlıdır. Kanıt: Atılgan ve Günaydın, 1988–2018 BIST.
- **A2 Büyüklük:** Küçük şirketler likidite ve bilgi riski primi taşır. Kurumsal yatırımcılar likidite kısıtı yüzünden bu hisselere giremez. Kanıt: aynı çalışma, aylık yaklaşık %1,6.
- **A3 Olağandışı hacim (görünürlük):** Hacim şoku hisseyi görünür kılar, alıcı tabanını genişletir; satış tarafındaki açığa satış kısıtı fiyatın yukarı uyumunu kolaylaştırır. Fiyat sıçraması olmadan gelen hacim bilgi değil dikkat şokudur. Kanıt: Gervais, Kaniel ve Mingelgrin 2001 (ABD); BIST'te test edilmedi.
- **A4 Oynaklığa göre stop:** Kuyruk riskini sınırlar. Ortalama getiriyi ancak fiyatta momentum varsa artırır (Kaminski ve Lo 2014); bu yüzden birincil ölçüt ortalama değil kuyruk (CVaR %5).

## Tanımlar

| Test | Evren | Sinyal (kapanış t) | Giriş / çıkış | Birincil ölçüt |
|---|---|---|---|---|
| A1 | `config/universe.yml` (32) | Her 10 seansta, son 20 seansın getirisine göre en kötü %20 | t+1 açılış / t+11 açılış, eşit ağırlık | 10 seanslık net getiri − eşit ağırlıklı evren getirisi; dönem t'si (dönemler örtüşmez) |
| A2 | BIST 100 (o günkü üyelik) | Her 10 seansta, piyasa değerine göre en küçük %20 − en büyük %20 | Aynı | Fark portföyü net getirisi; yalnız ileri dönem |
| A3 | 32 | Hacim ≥ 2 × önceki 50 gün ortalaması ve \|getiri\| ≤ önceki 20 günün σ'sı; aynı sembolde 10 seans içinde tek olay | t+1 açılış / t+11 açılış | Net getiri − evren; gün kümeli t (aynı gün olayları tek gözlem) |
| A4 | A1 pozisyonları | Kapanış < giriş − 2 × ATR14 (kapanıştan kapanışa) | Ertesi açılışta çıkış, kalan süre nakit (faiz 0 varsayılır) | CVaR %5 farkı (stoplu − stopsuz), haftalık blok bootstrap %95 aralığı |

- **Maliyet:** her dönem gidiş-dönüş %0,25 stratejiye (kural 3). Kıyas evreni al-tut, maliyetsiz.
- **Nakit:** TCMB ağırlıklı ortalama fonlama maliyeti (EVDS TP.APIFON4) bilgi satırı olarak raporlanır.
- **Plasebo (kural 4):** A1: her dönemde aynı sayıda rastgele hisse, 200 tekrar; gerçek ortalama plasebonun %95'lik değerini geçmeli. A3: her olay için aynı sembolde ±60 seans içinde olay olmayan rastgele gün, 500 tekrar (tohum 97).
- **Eşleştirilmiş kontrol:** A1 için orta kantil (benzer sayıda, sıralamanın ortası). Raporlanır.

## Hüküm

| Sonuç | A1 / A3 | A4 |
|---|---|---|
| TARIHSEL_TEYIT | ort > 0, t ≥ 2,24, plasebo geçti | CVaR farkının bootstrap alt sınırı > 0 ve ortalama fark t > −2,24 |
| ZAYIF | ort > 0, 1,65 ≤ t < 2,24 (ya da plasebo geçmedi) | CVaR iyileşiyor ama aralık 0'ı içeriyor |
| TERS | t ≤ −2,24 | ortalama fark t ≤ −2,24 |
| KENAR_YOK | diğer | diğer |

**İki aşama (kural 5 ve 7, 09.12 değişikliği):**

1. **Tarihsel (yayın sonrası dış örneklem):** 2019-01-01 – 2026-11-30. Literatürdeki BIST bulgusu 2018'de bitiyor, bu dönem o bulgu için dış örneklemdir. 2016-07 – 2018-12 TASARIM dönemi yalnız bilgi. TARIHSEL_TEYIT alan aday **gölge izlemeye** alınır: günlük hesaplanır, brifingde "aday (gölge)" etiketiyle görünür. Telegram'a gitmez, AKSIYON etiketi almaz, işlem kararı için kullanılmaz.
2. **İleri (hüküm):** Onay commit'inden sonraki ilk işlem günü başlar. A1, A2 ve A4: 25 dönem (250 işlem günü). A3: 60 bağımsız gün ya da 250 işlem günü, hangisi önce. Aynı tanım ve eşik. GEÇTİ alan aday canlı kullanıma (bildirim, AKSIYON adayı) aday olur; P2 ile birlikte değerlendirilir. TARIHSEL_TEYIT almayan aday ileri döneme alınmaz (kural 6).

**Güç uyarısı:** 25 dönemlik bir ileri test, dönem başına standart sapma s ise ancak yaklaşık 3,1 × s / √25 = 0,62 × s büyüklüğündeki ortalama farkı %80 güçle görebilir (z 2,24 + 0,84). Küçük kenarlar ölçülemez; KENAR_YOK "fark yok" değil "ölçülemedi" demektir ve hükümle birlikte yazılır.

## Bilinen yanlılıklar ve sınırlar

- **Hayatta kalma:** Evren bugünün 32 büyük hissesidir. Geçmişte batan ya da küçülen kaybedenler örneklemde yok; A1 ve A3 tarihsel sonucu yukarı yanlıdır. Tarihsel hüküm bu yüzden canlı kullanım için yetmez; ileri hüküm zorunludur.
- **A2:** Geçmişe dönük piyasa değeri ve BIST 100 üyeliği depoda yok; tarihsel test yapılmaz. İleri dönemde `data/arsiv/endeks_agirlik/` günlük ağırlıklarından ölçülür; o veri yoksa A2 VERI_YETERSIZ olur ve ailenin eşiği N = 3 ile yeniden yazılmaz (eşik sabit kalır).
- **Bölünme:** Fiyatlar `bolunme_duzelt` ile (KAP doğrulamalı bedelsizler dahil) düzeltilir; bölünme günü hacmi A3'te olay sayılmaz.
- **ATR:** Yüksek/düşük verisi kullanılmadığı için ATR kapanıştan kapanışa yaklaşıktır.
- Değişiklik ancak ileri dönem başlamadan bu dosyada "Değişiklik n" başlığıyla yapılır.

## Değişiklik 1 (09.12.2026, paket98 — ileri dönem başlamadan önce; tarihsel sonuç görüldükten sonra)

Tarihsel ölçüm 09.12'de yapıldı (`data/aday_sinyaller/sonuc.md`, ön kayıt SHA-256 `f79b934189a52822…`). Dış örneklem hükümleri: **A1 KENAR_YOK**, **A3 TERS**, **A4 TARIHSEL_TEYIT**, A2 tarihsel ölçüm yok. Bu değişiklik hükümleri ve tarihsel tanımları değiştirmez; yalnız ileri dönemin uygulamasını yazar.

1. **Kural 6:** A1 ve A3 ileri döneme alınmaz. A3'ün ters yönü (olağandışı hacim sonrası evrenin gerisinde kalma; t −2,40, global eşik 3,37'nin altında) yeni bir soru olarak ancak ayrı ön kayıtla açılabilir; bu aileye eklenmez.
2. **İleri dönem başlangıcı:** 10.12.2026 (onay commit'i 09.12 11:03'ten sonraki ilk işlem günü). Uygulayan betik `aday_ileri.py`; hüküm 25 dönemde.
3. **A4 ileri:** A1 kuralıyla kurulan portföy yalnız A4'ün taşıyıcısıdır; A1'in kendi getirisi hüküm konusu değildir. İleri hüküm adı GEÇTİ (tarihsel adı TARIHSEL_TEYIT idi); ölçüt ve eşik aynı.
4. **A2 tanımı netleştirildi (ileri veri görülmeden):** Tablodaki "en küçük %20 − en büyük %20" fark portföyü açığa satış gerektirir; BIST'te uygulanabilir değil. Birincil ölçüt: **en küçük %20'lik dilim (eşit ağırlık, net %0,25) − BIST 100 eşit ağırlıklı**, A1 ile aynı yapı. Piyasa değeri: sinyal gününden **önce** yayımlanmış en son Borsa İstanbul endeks ağırlık dosyasındaki toplam pay sayısı × sinyal günü kapanışı. Bilinen sınır: dosyalar arasında bedelsiz olursa pay sayısı eski kalır; sıralama hatası olabilir.
5. **Süreç notları:** Çerçeve değişikliği ve ön kayıt iki ayrı commit'te onaylandı (09.12 11:01 yükleme, 11:03 ön kayıt ONAYLANDI, 11:09 çerçeve ONAYLANDI); kayıt tarihi her ikisinde de 09.12. İlk tarihsel çalışma (09.12 08:12 UTC) TAVHL hacim verisi eksikliğinde kod hatasıyla sonuç yazmadan durdu; düzeltilen kodla aynı tanımlar bir kez çalıştırıldı (08:16 UTC). Sonuç görülmeden yapılan bu tekrar yeni deneme sayılmaz.
