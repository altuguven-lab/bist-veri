# ÖN KAYIT: Aşamalı geriye test — tam sistem, XU030 kıyası, hisse oranı kuralı, maliyet, düzeltme, literatür faktörleri, bağımsız dönem (keşif, TASLAK)

**Kayıt tarihi:** Bu satırın ONAYLANDI olarak `main`'e commit edildiği commit'in tarihi. Taslak 03.12.2026.
**Uygulayan betik:** `geriye_asamali.py` (iş akışı: "Geriye Asamali", yalnız elle, `asama` girdisi 1 / 2 / 3)
**Durum:** ONAYLANDI. Onay için bu satır `**Durum:** ONAYLANDI` yapılıp `main`'e commit edilir. İş akışı yalnız onaylıysa çalışır.

Bu belge salt ölçüm tasarımıdır. Yatırım tavsiyesi değildir. **Hiçbir portföy kuralını (P3, P5–P8) değiştirmez**; ileri dönem kayıtları aynen sürer. Sonuçlar yalnız gerçek para kararına bilgi verir.

## Neden

`ON_KAYIT_SAGLAMLIK.md` sonucu (03.12, KISMEN) iki şey gösterdi:

1. Bugünkü BIST 100 listesini geçmişe uygulamak P6'nın yıllık getirisini ~30 puan şişirmişti (%80,4 → %50,7). Aynı hata P3'ün geriye testinde de var (`ON_KAYIT_GERIYE_P3.md`: 32 hisse ve BIST 100 sabit liste). P3'ün "%58,9" ve "%60,7" sonuçları bu yüzden düzeltme olarak işaretlenir.
2. Doğru evrende P6 (%100 hisse) kendi evrenini geçiyor ama XU030'u geçmiyor. Gerçek parayı asıl belirleyen tam sistem, yani hisse oranı + nakit, doğru evrenle hiç ölçülmedi.

## Çerçeveyle ilişki (`ARASTIRMA_CERCEVESI.md`)

- Bu çalışma geçmiş veride **keşiftir** (kural 5). Açık soru yuvası kullanmaz (kural 1). Hiçbir sonucu "hüküm" değildir.
- Aşama 2'de "ADAY" çıkan bir faktör ancak bir yuva boşalınca kendi ön kaydıyla, ileri dönem testi olarak açılabilir. Parametresi değiştirilmiş hali yeni soru sayılmaz (kural 6).
- Maliyet temel varsayımı gidiş-dönüş %0,25'tir (kural 3).

## Ortak kurallar

- **Dönem:** Aşama 1 ve 2'de ilk seçim 30.06.2021, son tamamlanmış ay. Aşama 3'te 30.06.2016 → 31.05.2021 seçimleri, sonuncusu bir ay taşınır.
- **Evren:** Her ay sonu o günün XU030 ve XU100 üyeleri (`data/endeks_uyelik/donemsel.json`). 07.2016 öncesi için `ONCESI_2016-07-01` listesi kullanılır.
- **Veri:** O gün bilinen veri kullanılır (KAP açıklama tarihi; yoksa dönem sonu + 60/70 gün). Mali tablolar iş akışında İş Yatırım'dan `data/temel_genis/` dizinine çekilir. Bu dizin commit edilmez.
- **İşlem:** Seçim ay sonu kapanışla yapılır, ertesi işlem günü açılışında dengelenir (`portfoy_kiyas.p3`). Kalan nakit faiz kazanır.
- **Seçim kuralları:** P3 `faktor_portfoy.secim`, P5/P6 `test_portfoyleri`, sektör sınırları aynen. Uygunluk: kapsam dışı/fon krizi listesi dışı ve özkaynak > 0. Geçmişte mutlak hacim şartı uygulanmaz.
- **Hisse oranı (P3 kuralı):** taban = kırp(0,60 + 0,08 × prim; 0,20; 1,00) × min(1, hedef σ / σ).
  - Prim = o ayın XU030 üyelerinin medyan kazanç getirisi − (fonlama maliyeti − 12 ay TÜFE beklentisi).
  - σ = XU030 EWMA (λ 0,94). Hedef σ sabit, 2023-12-04..2026-07-07 medyanı (canlı kuralın sabiti, değişmez).
- **Bir ay atlanır (nakit) eğer:** temel verili XU030 üyesi < 10 ya da uygun BIST 100 hissesi < 30.
- **Plasebo:** 1.000 simülasyon. Her ay yalnız o ayın uygun evreninden aynı sayıda hisse, aynı sektör sınırlarıyla seçilir.
- **Çoklu test:** Deflated Sharpe'ta deneme sayısı **45** (40 + oran ayrıştırması 2 + F1–F3).

## Aşama 1 — Tam sistem, doğru evrenle

| Kod | Ölçüm |
|---|---|
| 1A | **P3_E30** (o günkü XU030 üyeleri), **P3_E100** (o günkü XU100), **P6**, **P5**. Her biri iki biçimde: "sistem" (hisse oranı × eşit ağırlık + nakit) ve "tam" (%100 hisse). Kıyaslar: Nakit, XU030 al-tut, P1 (XU030 + oynaklık hedefi), eşit ağırlıklı uygun evren. |
| 1B | **XU030 karşısında** günlük fark, Newey-West t (10 gecikme): P6_tam − XU030; P6_lik25_tam − XU030 (hacimce üst çeyrek); P3_E30_tam − XU030. Ayrıca P6_sistem − Oran_kurali_XU030 ve P3_E30_sistem − Oran_kurali_XU030; ikisinde de oran aynı olduğu için fark yalnız seçimdir. |
| 1C | **Hisse oranı kuralının değeri** (XU030 üzerinde, seçim yok). Oran_kurali_XU030 şunlarla karşılaştırılır: sabit oran (dönem ortalaması), yalnız oynaklık (ortalama taban × σ çarpanı), yalnız prim (taban), P1. **Plasebo:** aylık oran dizisi 3 aylık bloklar hâlinde karıştırılır (1.000 kez). p = plasebo toplam getirisi ≥ gerçek payı. |
| 1D | **Maliyet:** tek yön %0,125 (temel), %0,25 ve %0,50 ile P6_sistem, P6_tam, P3_E30_sistem, Oran_kurali_XU030. Yıllık devir raporlanır. |
| 1E | **Gecikme ve düzeltme:** (i) kullanılabilirlik tarihine +91 gün eklenmiş P6_sistem ve P6_tam. (ii) Git geçmişinde `data/temel/ham_*.json` ilk ve son sürümü karşılaştırılır: aynı dönemin net kâr/özkaynak değeri %1'den fazla değişmiş mi (TL ve USD), sıfıra dönen var mı. |

**Yorum (önceden yazıldı; bağlayıcı değil):**

| Şart | Eşik |
|---|---|
| k1 | P6_sistem tam dönemde nakitten iyi (fark > 0 puan) |
| k2 | P6_sistem sıkılaşma döneminde (2024–26) nakitten iyi |
| k3 | P6_sistem − Oran_kurali_XU030, NW t > 1,65 (seçim XU030'a katkı yapıyor) |
| k4 | Tek yön %0,25 maliyetle P6_sistem nakitten iyi |
| k5 | Oran permütasyon plasebosu p < 0,10 |

- **SİSTEM_DESTEKLİ** (beşi birden): P6 sistemi gerçek parada kullanılabilir. Sağlamlık sonucu KISMEN olduğu için pozisyonlar ileri dönem sonucuna kadar küçük tutulur; hisseler likit olanlardan seçilir.
- **SEÇİM_KATKILI_NAKİT_RİSKİ** (k3 ve k1 var, diğerlerinden biri yok): Seçim değer katıyor ama sistem dönemlere göre nakdin gerisinde kalabiliyor. Küçük pozisyon, likit hisse.
- **ENDEKS_YETER** (önceki iki durum yok; k5 var ve Oran_kurali_XU030 nakitten iyi): Hisse seçimi yerine XU030 benzeri sepet + oran kuralı.
- **NAKİT** (diğer durumlar).

## Aşama 2 — Ölçülmemiş literatür faktörleri

Evren: nokta-zaman BIST 100 uygun evren. 10 hisse, eşit ağırlık, %100, aylık. Sektör sınırları P6 ile aynı.

| Kod | Faktör | Tanım (yön önceden sabit) | Ekonomik gerekçe |
|---|---|---|---|
| F1 | Değer | Ana ortaklık özkaynağı / piyasa değeri; **yüksek** olan (özkaynak > 0) | Fama-French (1993); Türkiye için Günaydın ve Atılgan (1988–2018) değer primini buluyor. Gerekçe: yüksek risk (sıkıntı) primi ve yatırımcıların büyüme hikâyelerine aşırı tepkisi. Sınırlı açığa satış ve kurumsal yatırımcının küçük payı nedeniyle arbitrajla hızla kapanmaz. |
| F2 | Yatırım | Toplam varlığın yıllık büyümesi (TL, aynı çeyrek bir yıl önce); **düşük** olan | Fama-French (2015) CMA; Cooper, Gulen ve Schill (2008). Gerekçe: aşırı yatırım yapan şirketlerde getiri sonradan düşük; yöneticilerin büyüme eğilimi ve yatırımcıların büyümeyi fiyatlamadaki iyimserliği. Toplam varlık büyümesi 30'dan az hissede varsa F2 o ay nakit. |
| F3 | MAX | Son 21 işlem gününün en yüksek 5 günlük getirisinin ortalaması; **düşük** olan | Bali, Cakici ve Whitelaw (2011). Gerekçe: bireysel yatırımcıların "piyango" hisselerine aşırı talebi bu hisseleri pahalı yapar. Bireysel yatırımcı ağırlığı yüksek BIST'te güçlü olması beklenebilir; açığa satış zorluğu arbitrajı sınırlar. |

**Her faktör için ölçülenler:**
- Düz plasebo ve büyüklük eşleşmeli plasebo (aynı büyüklük beşlisi).
- Üçte bir fark: aylık, beklenen yönde üst üçte bir − alt üçte bir, NW t, 2 gecikme.
- Piyasa/SMB/HML regresyonu (evren eşit ağırlığa göre fazla getiri; F1 için HML doğal olarak yüksek çıkar).
- Blok bootstrap ve DSR (45 deneme).
- XU030 karşısında günlük fark NW t.

**Yorum (faktör başına):**

| Şart | Eşik |
|---|---|
| c1 | Düz plasebo p < 0,05 |
| c2 | Büyüklük eşleşmeli plasebo p < 0,05 |
| c3 | Üçte bir fark NW t > 2,0 |
| c4 | DSR > 0,95 |

- **ADAY:** dördü birden. **ZAYIF_ADAY:** 2–3. **YOK:** 0–1.
- ADAY yalnız ileri dönem testi önerisi doğurur; hiçbir portföye geçmez.

## Aşama 3 — Bağımsız dönem (30.06.2016 → 31.05.2021)

P5/P6 kuralları ve P3'ün hisse oranı kuralı 2021–26 verisi görülerek kuruldu. Bu dönem o kararlarda kullanılmadı. Kurallar **değiştirilmeden** uygulanır: P3_E30, P6, P5, F1–F3 (sistem ve tam), Oran_kurali_XU030, XU030, eşit ağırlıklı evren, nakit.

**Veri:**
- Mali tablolar 2012'den itibaren çekilir.
- Nakit getirisi 10.2020 öncesi için TCMB ağırlıklı ortalama fonlama maliyeti (EVDS TP.APIFON4, günlük); sonrası Aşama 1 ile aynı.
- Reel faiz: TP.APIFON4 − TP.BEK.S01.E.U (EVDS).
- EVDS anahtarı yoksa Aşama 3 çalışmaz (VERİ_YETERSİZ).

**Veri yeterliliği:** Aylık temel veri kapsaması medyanı (BIST 100 üyelerinin yüzdesi) < %60 ya da atlanan ay > %25 ise sonuç **VERİ_YETERSİZ**, yorum yazılmaz.

**Yorum (P6, P3_E30, F1, F2, F3 için ayrı ayrı):**
- **BAĞIMSIZ_TEYİT:** tam sürümde düz plasebo p < 0,05 ve evren eşit ağırlığa göre aylık fazla getiri NW t > 1,65.
- **KISMİ:** biri. **TEYİT_YOK:** hiçbiri.
- **Oran kuralı:** BAĞIMSIZ_TEYİT = nakitten iyi ve oran permütasyon plasebosu p < 0,10; değilse TEYİT_YOK.
- Alt dönemler: 2016–2018 (kur krizi dahil) ve 2019–2021.

## Sıra

1. Aşama 1 çalıştırılır, sonuç okunur.
2. Sonra Aşama 2, sonra Aşama 3.
3. Bütün eşikler bu belgede şimdiden sabittir. Önceki aşamanın sonucu sonraki aşamanın tasarımını değiştirmez. Aşama 3, Aşama 2'nin sonucundan bağımsız olarak F1–F3'ü de ölçer (seçici raporlama yok).
4. Bir aşama hata nedeniyle tamamlanamazsa yalnız hata düzeltilip yeniden çalıştırılır. Bu, başarısız testin tekrarı sayılmaz; düzeltme commit'te açıklanır.

## Bilinen zayıflıklar

- **Sonradan düzeltilmiş mali tablolar.** Enflasyon muhasebesinde (TMS 29) geçmiş dönemler her çeyrek güncel alım gücüne yeniden ifade edilir.
  - Ön kontrol (03.12): depodaki 96 şirketin Ekim ve Kasım sürümleri arasında aynı dönemin net kâr/özkaynak değerlerinin %5,1'i %1'den fazla değişmiş; 2 değer sıfıra dönmüş.
  - "İlk açıklanan" değer arşivi yok. 1E bunu ölçer, düzeltemez.
  - TL bazlı kazanç getirisi (dolayısıyla prim ve hisse oranı) 2024 sonrasında olduğundan yüksek görünebilir.
  - Bankalar TMS 29 uygulamadığı için bankalar ile diğer şirketler arasında kıyas bozulabilir.
- **Pay sayısı:** Piyasa değeri son bilinen ödenmiş sermaye × o günkü (bölünme düzeltmeli) fiyatla hesaplanır. Bedelli sermaye artırımları geçmiş piyasa değerini bozabilir; 2016–2021'de etkisi daha büyük olabilir.
- **Fiyat ve kod değişiklikleri:** Kodu değişmiş ya da borsadan çıkmış hisselerin Yahoo fiyatı olmayabilir. Eksik kapsama raporlanır (kalan hayatta kalma yanlılığı).
- **Sektör eşlemesi:** Bugünkü sektör listesinden yapılır. Geçmiş üyelerin bir kısmında sektör yoktur; bunlar kendi başına sektör sayılır, yani sınır uygulanmaz.
- **Hedef σ:** 2023–2026 penceresinden alınmış canlı sabittir. Aşama 3 için de değiştirilmez; bu, Aşama 3'te bile kuralın küçük bir örneklem içi parçası olduğu anlamına gelir.
- **F2 ve TMS 29:** Yıllık varlık büyümesi 2023/12 geçişinde şişebilir.
- **Kalan riskler:** Kapsam dışı ve fon krizi listeleri bugünkü listelerdir (geçmişe uygulanır). 66 ay ve 59 ay kısa dönemlerdir.
