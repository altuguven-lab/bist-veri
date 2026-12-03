# ÖN KAYIT: Portföy kıyası — XU030 + risk kuralı ↔ alarm sistemi (ONAYLANDI)

**Kayıt tarihi:** Bu satırın ONAYLANDI olarak `main`'e commit edildiği commit'in tarihi (Altuğ onayı, 03.12.2026). Taslak 01.12.2026'da yazıldı.
**Uygulayan betik:** `portfoy_kiyas.py`
**Durum:** ONAYLANDI. Onay için bu satır `**Durum:** ONAYLANDI` yapılıp `main`'e commit edilir; o commit'in tarihi **kayıt tarihidir** ve ileri dönem onun ertesi günü başlar. İş akışı Durum ONAYLANDI değilse çalışmaz. Betik her çalışmada bu dosyanın SHA-256 parmak izini sonuca yazar ve `data/portfoy_kiyas/deneme_kaydi.json`'a ekler. Commit tarihinden sonra yapılan her değişiklik ön kayıt değişikliğidir.

Bu belge salt ölçüm tasarımıdır. Yatırım tavsiyesi değildir. Pine koduna dokunmaz. Hiçbir portföy gerçek emir üretmez.

## Soru

Alarm sistemi (Pine alarmları + `RISK_KURALLARI.md` boyutlaması), basit bir alternatife göre **portföy düzeyinde** katkı veriyor mu? Alarm karnesi tek tek alarmların 3 günlük getirisini ölçüyor; bu kıyas ise pozisyon sınırı, nakit getirisi, maliyet ve çıkış kurallarıyla birlikte gerçek bir portföyün ne yapacağını ölçer.

## Portföyler

| Kod | Tanım |
|---|---|
| **P0** | XU030 al-tut. Her gün tam yatırımlı. Pasif kıyas. |
| **P1** | XU030 + oynaklık hedefi + nakit. Ağırlık w = min(1; hedef / σ̂). σ̂: XU030 günlük getirisinin EWMA oynaklığı (λ = 0,94, yıllık = √252). Hedef: 01.01.2021–07.07.2026 arasındaki σ̂ değerlerinin medyanı (sabit, başlangıçtan önce bilinen veri). w, t günü kapanışında hesaplanır ve t+1 getirisine uygulanır. Yalnız \|Δw\| > 0,10 ise yeniden dengelenir. Dayanak: R1 GEÇTİ (oynaklık tahmin edilebilir; `ON_KAYIT_RISK.md`). |
| **P2a** | Alarm sistemi, bütün giriş alarmları. Giriş sınıfı H14 tanımıdır: P1_KALITELI_AL, P1_AL, P2_ERKEN_AL, P2_DIP_DONUS, P2_DESTEK_DONUS, P2_ADAY, P3_SKOR_AL. |
| **P2b** | Alarm sistemi, yalnız karar alanı AL, ADAY AL ya da ERKEN AL olan giriş alarmları (sistemin kendi "al" kararı). |
| **P2a-plasebo, P2b-plasebo** | (02.12 eki) P2a ve P2b ile aynı günlerde, aynı saat sırasında, aynı sayıda ve aynı türde (dolayısıyla aynı boyutta) giriş; yalnız hisse `config/universe.yml` evreninden düzgün dağılımlı rastgele seçilir. Boyut, sınır, nakit faizi, maliyet ve çıkış kuralları aynıdır; çıkış alarmları gerçek sembolleriyle aynen uygulanır (rastgele portföyde o hisse varsa). 1.000 simülasyon, tohum **20261202**. |

**Plasebonun gerekçesi (02.12 eki):** P2 en fazla %50 yatırımlıdır (5 × %10) ve giriş alarmları seyrektir (Eylül 30, Ekim 18 giriş alarmı); P2 çoğu gün büyük ölçüde nakitte durur ve politika faizini kazanır. Bu yüzden P2 ↔ P1 kıyası büyük ölçüde "dönemde XU030 faizi geçti mi" sorusuna bağlıdır, alarmın hisse seçme becerisini ayırmaz. Plasebo aynı yatırım oranını ve aynı kuralları taşır; fark yalnız hangi hissenin alındığıdır.

### P3 — Faktör portföyü (02.12 eki)

Alarm kullanmaz. Ayda bir, o gün depoda bilinen veriyle kurulur (`faktor_portfoy.py`; seçim `data/faktor_portfoy/secim_gecmisi.json`'a eklenir ve sonradan değiştirilmez). P3 simülasyonu yalnız bu kayıtlardan yapılır; geçmiş dönem için kayıt olmadığından P3'ün Aşama A'sı yoktur.

| Konu | Kural |
|---|---|
| Hisse oranı | prim = evren medyan kazanç getirisi (1/F/K, TL, son 12 ay; `temel_carpan.json`) − ex-ante reel faiz (`makro_akim_reel.json`). taban = sınırla(0,60 + 0,08 × prim; 0,20; 1,00). Oynaklık çarpanı = min(1; hedef/σ̂), σ̂ XU030 EWMA (λ 0,94), hedef 04.12.2023–07.07.2026 medyanı. Hisse oranı = taban × çarpan. Kalan nakit politika faizi kazanır. |
| Kalite (K) | ort(yüzdelik(ROE USD), (kalite_kar_usd + kalite_ozkaynak_usd)/2) |
| Değer (D) | ort(yüzdelik(1/normalize F/K USD), yüzdelik(1/(PD/DD ÷ ROE))); biri yoksa diğeri |
| Skor | ort(K, D); ikisi de tanımlı olmalı. (02.12: momentum çıkarıldı — aşağıdaki nota bakın; 12-1 ay getirisi yalnız bilgi olarak raporlanır.) |
| Seçim | En yüksek skordan 10 hisse; aynı sektörde en fazla 2; Banka + Holding en fazla 4. Yasal son tarihi geçmiş ve açıklanmamış bilançosu olan hisse seçilmez. |
| Ağırlık | Hisse kısmı eşit ağırlık (hisse oranı / 10). |
| Dengeleme | Ayın ilk işlem günü kapanış verisiyle kayıt; ertesi işlem günü açılışında hedef ağırlıklara geçilir; maliyet yalnız değişen kısım için. |
| Plasebo | Her kayıtta aynı sayıda hisse evrenden rastgele (aynı sektör ve Banka+Holding sınırlarıyla), aynı hisse oranı; 1.000 simülasyon. |

**Momentum neden yok (02.12):** H8 keşif bataryasında (30.10) 6-1 ay momentumu kendi verimizde KENAR_YOK aldı (aylık +0,62 puan, t 1,03; örneklem dışı t 1,27). 12-1 ay aynı fikrin parametre değişikliğidir; araştırma çerçevesinin kural 6 ruhuna uygun olarak skora alınmadı. Kalite ve değer bizim verimizde test edilmedi; bu ön kayıt onları ilk kez ileri dönemde sınar.

**Ekonomik gerekçe:** Kalite (yüksek ve istikrarlı kârlılık) ve değer (düşük çarpan), gelişmiş ve gelişen piyasalarda uzun dönemde belgelenmiş getiri kaynaklarıdır (risk primi ve yatırımcı davranışı açıklamaları). Hisse oranı kuralı, hisse kâr getirisinin reel faize göre primi düşükken hisse riskini azaltır; Türkiye'de getiriyi büyük ölçüde makro ve faiz belirlediği için seçimden önce bu karar gelir. Bu kenarın BIST'in 32 büyük hissesinde ve bugünkü rejimde var olup olmadığı bilinmiyor; test bunun için.

**Bilinen zayıflıklar:** Parametreler (0,60, 0,08, 10 hisse) ve momentumun çıkarılması 02.12 verisini gördükten sonra kararlaştırıldı; o günkü prim (−2,3 puan) biliniyordu. Hüküm yalnız ileri dönemle verildiği için bu bir uydurma değildir, ama ilk ayın hisse oranı bu bilgiyle seçilmiş sayılır. TCELL ve TRALT'ta değer verisi (normalize F/K, PD/DD÷ROE) yok; veri gelene kadar seçilemezler. Temel veri 30 sembollük dosyadan, eksikler 100 sembollük dosyadan alınır.

### P3_E100 — BIST 100 evreninde faktör portföyü (03.12 eki, İKİNCİL ÖLÇÜM)

- **Statü:** İkincil. Tek başına bağlayıcı değildir; P3 (32 hisse) ana ölçümdür. P3 KALDI iken P3_E100 GEÇTİ çıkarsa sonuç "ikincil, tek başına bağlayıcı değil" diye yazılır.
- **Evren:** `config/bist100_uyeler.txt` (dönemlik BIST 100 üyeleri). Liste dönem değişince güncellenir; her ayın seçimi o gün dosyadaki listeyle yapılır.
- **Temel ölçüler:** 100 hisse için aynı yöntemle, mali tablolardan o gün hesaplanır (`geriye_p3.olcu_pit`: ROE USD, kalite bayrakları, normalize F/K USD, PD/DD ÷ ROE, kazanç getirisi). Kullanılabilirlik tarihi KAP açıklaması; yoksa dönem sonu + 60/70 gün.
- **Hisse oranı ve seçim:** P3 ile aynı formül ve sınırlar; prim bu evrenin medyan kazanç getirisiyle hesaplanır. Sektör eşlemesi olmayan hisselerde yalnız banka sınırı uygulanır.
- **Kayıt ve simülasyon:** `data/faktor_portfoy/secim_gecmisi_e100.json` (ayda bir, sonradan değişmez). Plasebo aynı evrenden rastgele seçer.
- **Neden eklendi:** Geriye dönük testte (02.12, keşif) seçim etkisi 100 hissede 32 hisseden güçlü çıktı (plasebo p < 0,001'e karşı 0,079). Evreni bu sonuca bakarak değiştirmek uydurma olacağı için ana ölçüm 32 hissede kaldı; 100 hisse ayrıca izlenir.
- **Bilinen zayıflık:** Küçük hisselerde likidite düşük (ör. CLEBI, GWIND, GRSEL: son 10 gün ortalaması günde 19–49 milyon TL); gerçek uygulamada kayma simülasyondan büyük olabilir.

### P2 kuralları (`RISK_KURALLARI.md`'den sadeleştirilmiş)

- **Giriş:** Alarmın taban gününden sonraki ilk işlem günü açılışı (ileriye bakış yok). Aynı hisse zaten portföydeyse yeni alarm yok sayılır.
- **Boyut:** P1_* ve P3_SKOR_AL portföyün %10'u; P2_* %5'i (P2 sinyali P1 boyutunun %50'si). Nakit yetmezse giriş yapılmaz.
- **Sınırlar:** En fazla 5 açık pozisyon; aynı sektörde en fazla 2; Banka + Holding toplam ağırlık en fazla %40 (sektörler `alarm_karne.SEKTOR`). Sınır aşılacaksa giriş yapılmaz.
- **Çıkış:** Aynı hissede çıkış sınıfı alarm (IC_STOP, ACIL_CIK, STOP_KIRILDI, POZ_AZALT) → sonraki işlem günü açılışı. Yoksa giriş günü dahil 10. işlem günü kapanışı (zaman stopu; alarm karnesinin en uzun ufku).
- Evren `config/universe.yml` (32 hisse). Evren dışı hisseye gelen alarm yok sayılır.

### Ortak kurallar

- **Nakit getirisi:** Yatırılmamış nakit, o günkü TCMB politika faizini (`data/tcmb_ppk.json` karar geçmişi; yürürlük karar tarihinden sonraki gün) gün sayısı / 365 ile kazanır. P0 hep yatırımlı olduğu için nakit getirisi almaz.
- **Maliyet:** Her alım ve satımda işlem tutarının %0,125'i (gidiş-dönüş %0,25, alarm karnesiyle aynı).
- **Fiyat:** yfinance günlük Open/Close (`h_testleri._cek` endeks, `h_testleri.panel_kur` hisse; bedelsiz düzeltmeli). İşlem takvimi XU030 işlem günleri.
- Temettü getirisi hiçbir portföyde hesaba katılmaz (iki tarafı benzer etkiler; sınırlılık olarak yazılır).

## Dönemler

- **Aşama A (geçmiş, betimleyici):** 08.07.2026 (alarm arşivinin ilk günü) → kayıt tarihi. Alarm karnesi bu dönemi zaten gördü; hüküm verilmez.
- **Aşama B (ileri, bağlayıcı):** Kayıt tarihinden sonraki ilk işlem günü başlar. Bütün portföyler o gün nakitle (P0, P1) ya da boş (P2) başlar. Haftalık ara bakış hüküm vermez, erken durdurma yoktur. **Hüküm en az 120 işlem gününde** (yaklaşık 6 ay) verilir.

## Ölçüler

Toplam getiri, yıllıklaştırılmış getiri, yıllık oynaklık, maksimum düşüş, günlük CVaR %5, getiri/oynaklık, ortalama yatırım oranı, işlem sayısı, isabet oranı (kârlı kapanan işlem %), ortalama işlem getirisi, ay bazında getiriler.

## Hüküm (Aşama B, ≥ 120 işlem günü)

P2a, P2b, P3 ve P3_E100 (ikincil) ayrı ayrı P1 ile ve kendi plasebosuyla kıyaslanır. **KATKI_VAR** için dördü birden gerekir:

1. P2'nin toplam getirisi > P1'in toplam getirisi.
2. P2'nin maksimum düşüşü ≤ P1'in maksimum düşüşü × 1,25.
3. Günlük getiri farkı (P2 − P1) ortalaması > 0 ve Newey-West t > 1,65 (gecikme 10).
4. (02.12 eki) **Plasebo:** P2'nin toplam getirisi plasebo simülasyonlarının en az %95'inden yüksek (p = plasebo toplam getirisi ≥ gerçek olanların oranı; **p < 0,05**).

- 1–3 uygulanabilirliği (nakit ve XU030 karşısında), 4 seçim becerisini (alarmın ya da faktör skorunun) ölçer. P3'te işlem sayısı şartı yoktur (aylık dengeleme). 1–3 sağlanıp 4 sağlanmazsa sonuç "getiri yatırım oranından/nakitten geliyor, seçimden değil" diye yazılır ve KATKI_YOK sayılır.

- Biri bile sağlanmazsa **KATKI_YOK**: alarm sistemi işlem kararında kullanılmaz, "yalnız bilgi" statüsünde kalır; portföy referansı P1'dir.
- P1 ile P0 kıyası bilgi olarak raporlanır (hüküm yok).
- 120 günden azsa **BEKLIYOR**.

## Sınırlılıklar

- **P2b örneklemi (02.12 eki):** Arşivdeki giriş alarmlarında `karar` alanı Kasım 2026'dan önce yoktur. 01.12'ye kadar görülen değerlerden yalnız "ADAY AL" (P2_ADAY ve P3_SKOR_AL'de, 60 olay) AL_KARAR kümesine girer; "AL" ve "ERKEN AL" hiç görülmedi. Giriş kümesindeki P1_AL, P2_ERKEN_AL ve P2_DESTEK_DONUS türleri arşivde hiç yoktur. Aşama A'da P2b bu yüzden anlamsızdır; Aşama B'de günde ortalama yaklaşık 2 olay beklenir. 120 günde P2b'de 30'dan az işlem olursa P2b hükmü "VERİ YETERSİZ" notuyla yazılır.

- Alarm geçmişi yalnız 08.07.2026'dan beri var; Aşama A kısa ve kriz dönemini (15.09) içeriyor.
- Gün içi alarm fiyatı yerine sonraki gün açılışı kullanılır; alarm anında girebilen birine göre farklı (çoğu zaman kötü değil, karne "alarm fiyatından" ölçümün daha kötü olduğunu gösteriyor).
- `RISK_KURALLARI.md`'deki günlük/haftalık fren ve ardışık zarar molası uygulanmaz (sade tutmak için); sonuç bu açıdan P2 lehine iyimser olabilir.
- Temettü dahil değil.

## Karar kuralı (bilgi için)

Hüküm otomatik işlem üretmez. KATKI_YOK durumunda alarmlar bilgi amaçlı kalır; KATKI_VAR durumunda bile gerçek pozisyon kararı Altuğ'undur.
