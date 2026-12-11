# ÖN KAYIT — S1: Yabancı akımı adayları (ADAY ailesi, yuva 3)

**Durum: ONAYLANDI 10.12.2026** — Altuğ onaylayınca bu satır `ONAYLANDI GG.AA.YYYY` olarak değiştirilip commit edilir. Betik (`s1_yabanci.py`) onay satırı yoksa hiçbir şey hesaplamaz. İleri dönem onay gününden sonraki yayımlarla başlar.

Hazırlayan: Claude, 10.12.2026 (paket109). Gözlem amaçlıdır, tavsiye değildir.

## 1. Soru ve ekonomik gerekçe (kural 2)
- **S1A (aylık, hisse bazında):** Yabancının bir ayda net aldığı BIST 100 hisseleri, veri yayımlandıktan sonraki 10 ve 20 seansta evrenin eşit ağırlıklı ortalamasını maliyet sonrası geçer mi?
  - Gerekçe: Froot, O'Connell & Seasholes (2001, JFE) — uluslararası akımlar kalıcıdır ve sonraki getiriyi öngörür. Ülkü & Weber (İMKB) — akımın fiyat etkisi geri dönmüyor (bilgi/yatırımcı tabanı açıklaması).
  - Karşı kanıt da var: yabancı akımı çoğunlukla fiyatı izliyor (Ülkü–Weber), depodaki H10d/H10e'de kenar zamanlamadan çıkmadı. Beklenti düşük tutulur.
- **S1A ek kol "sessiz birikim":** Yabancının net aldığı ama veri ayında getirisi evren medyanının altında kalan hisseler. Amaç, akım etkisini kısa vadeli ters dönüşten ayırmak.
- **S1H (haftalık, toplam akım × hisse duyarlılığı):** TCMB'nin haftalık toplam yabancı hisse akımı güçlü girişteyken akıma en duyarlı hisseler, güçlü çıkıştayken en az duyarlı hisseler sonraki 10 seansta evreni geçer mi?
  - Gerekçe: akım kalıcılığı (Froot ve ark.) ve akımın fiyat etkisi. Hisse bazında günlük/haftalık yabancı verisi ücretsiz ve izinli olarak bulunmadığı için en kısa vadeli meşru vekil budur.

## 2. Veri ve nokta-zaman kuralları
| Kol | Kaynak | Ne | Kullanılabilir gün |
|---|---|---|---|
| S1A | KAP — Borsa İstanbul A.Ş. "Yabancı Yatırımcı İşlemleri" bildirimi, Türkçe PDF eki | Pay bazında aylık alış/satış (ABD$) | KAP yayım gününden **sonraki** ilk seans kapanışı (yayım çoğu kez akşam) |
| S1H | TCMB EVDS `TP.MKNETHAR.M7` | Yurt dışı yerleşiklerin haftalık hisse net alımı (toplam, mn $) | Hafta tarihi + 8 takvim günü (likidite panosuyla aynı temkinli gecikme) |
| Ortak | Yahoo (temettü/bölünme düzeltmeli), `data/arsiv/endeks_uyelik_geri/bist100.json` | Fiyat, o tarihteki gerçek BIST 100 üyeliği | — |

- Aynı ay için birden çok bildirim varsa **ilk yayım** geçerlidir (sonradan düzeltme geçmişe uygulanmaz).
- Sektör eşleştirmesi resmi BIST sektör haritasıyla yapılır; harita tek tarihlidir (sınır olarak raporlanır).

## 3. Tanımlar (veriden önce sabit)
- **S1A skoru:** (alış$ − satış$) / (alış$ + satış$). Evren: giriş günü çeyreğinin BIST 100 üyeleri; yabancı brüt işlemi (alış$ + satış$) evrenin alt %10'unda kalanlar dışlanır. Seçim: en yüksek %20 (Q5).
- **S1H:** Her hisse için son 104 bilinen haftada (hisse − evren EW haftalık getirisi) ile standartlaştırılmış akım arasındaki eğim (beta). Her 10 seansta bir, bilinen son akımın 156 haftalık z-skoru > +0,5 ise beta Q5, < −0,5 ise beta Q1 alınır; arada pozisyon yok.
- **Getiri:** seçilen grubun eşit ağırlıklı getirisi − evren eşit ağırlıklı getirisi − %0,25 gidiş-dönüş. Ufuk: S1A h=10 (birincil) ve h=20 (ikincil); S1H h=10. Dönemler örtüşmez.
- **Nakit (kural 3):** EVDS TP.APIFON4 ile dönem ortalaması 10 seanslık nakit getirisi bilgi olarak yazılır.

## 4. Kontroller (kural 4)
- **Plasebo:** S1A — skorlar aylar arasında rastgele karıştırılır (100 permütasyon, tam yeniden hesap). S1H — akım serisi dairesel kaydırılır (50 kaydırma). p = plasebo ortalamasının gerçek ortalamaya eşit ya da büyük olma oranı. Tohum 20261210.
- **Eşleşmiş kontrol:** her seçilen hisse için aynı sektörden, seçilmemiş, 21 günlük getiri ve 63 günlük oynaklıkta en yakın hisse. Seçilen − kontrol farkı raporlanır.

## 5. Hüküm kuralları
- **Tarihsel keşif (kural 5 ve 7b):** dönem 2018-01'den (KAP'taki ilk bildirim) onay gününe kadar, **bir kez** çalışır; ayrıca 2024 öncesi/sonrası ayrı gösterilir. En fazla `TARIHSEL_TEYIT`:
  - `TARIHSEL_TEYIT`: n ≥ 12, t ≥ 2,0, plasebo p < 0,05 ve eşleşmiş kontrol farkı > 0
  - `TERS`: maliyet **öncesi** t ≤ −2,0 (maliyet tek başına negatif t üretmesin) · `KENAR_YOK`: diğer · n < 12 → bekleyen
  - Onaydan önce teyit edilecek koşul (7b): tarihsel dönem literatür örneklemlerinin **dışında** olmalı. Froot ve ark. 1994–1998; Ülkü–Weber İMKB örneklem yılları ⛔ henüz teyit edilmedi.
- **İleri dönem (hüküm burada):** S1A en az 12 aylık dönem, S1H en az 24 dönem. `GECTI`: t ≥ 2,0 ve kontrol farkı > 0; `TERS`: maliyet öncesi t ≤ −2,0; aksi `KENAR_YOK` → kural 6 ile kapanır.
- `TARIHSEL_TEYIT` alan kol yalnız **gölge** izlenir (brifingde "aday (gölge)"; Telegram yok, AKSIYON yok, Pine yok).
- Her hükmün yanında defterin toplam deneme sayısına göre düzeltilmiş eşik bilgi olarak yazılır (kural 7e).

## 6. Deneme sayımı (kural 10)
4 deneme: S1A_H10, S1A_H20, S1A_SESSIZ, S1H_H10. ADAY ailesi içinde aile içi çoklu test düzeltmesiyle değerlendirilir. Kayıt: `data/s1_yabanci/deneme_kaydi.json`.

## 7. Veri politikası (10.12)
- Borsa İstanbul telif metni: bilgiler yazılı izin olmadan "kısmen veya tamamen kopya edilemez, uygulamaya konulamaz, dağıtılamaz". Depo herkese açık.
- Bu nedenle ham PDF hiçbir yere yazılmaz (yalnız bellekte ayrıştırılır). Pay bazında değer, skor ve seçilen hisse listesi **depoya yazılmaz**; ayrıştırılmış tablolar yalnız GitHub Actions önbelleğinde tutulur. Depoya yalnız toplu istatistik ve dönem başına tek sayı (portföy fazla getirisi) yazılır.
- "Uygulamaya konulamaz" ifadesi nedeniyle bu ara çözüm de risksiz değildir. Kalıcı çözüm: BIST'ten yazılı izin (vyk-marketing@borsaistanbul.com) ya da deponun özele alınması. İzin veya özel depo olursa `S1_PAY_YAZ=1`.

## 8. Değiştirilemezlik
Onaydan sonra tanımlar, eşikler ve ufuklar değiştirilmez. Hata düzeltmesi yapılırsa bu dosyaya tarihli not düşülür ve tarihsel keşif yeniden çalıştırılmaz.

## Notlar
- **10.12.2026 (paket109b, hata düzeltmesi):** İlk çalışmada (run 48500601271) KAP sayfası ek adresini `www`'siz verdiği için 118 bildirimin hiçbirinde PDF bulunamadı; S1A tarihsel keşfi **veri almadan** boş kaldı (sonuç görülmedi). Düzeltmeden sonra S1A tarihsel keşfi bir kez hesaplanır; S1H tarihsel sonucu (n 48, KENAR_YOK) görüldüğü için değiştirilmez. Tanım, eşik ve ufuk değişmedi.
- **10.12.2026:** Tarihsel hükmü KENAR_YOK/TERS olan kol, 09.12 A1/A3 emsaliyle (kural 6) ileri dönemde izlenmez (`KAPANDI_TARIHSEL`). S1H bu nedenle kapandı. S1A'da üç alt koldan hiçbiri TARIHSEL_TEYIT almazsa S1A da kapanır.
- **Sınır:** EVDS `TP.MKNETHAR.M7` bu çalışmada 325 hafta döndü; beta için gereken 156 hafta nedeniyle S1H'nin tarihsel dönemi kısa kaldı (48 dönem).
- **10.12.2026 (paket109e, veri tamamlama — sonuç görülmeden önce yazıldı):** S1A tarihsel keşfi (run 48543952881) 118 bildirimin yalnız 70'ini okuyabildi. 2021-12 ile 2024 arası bildirimler ayrışmadı (büyük olasılıkla ".E" eki kalktı) ve bazı aylarda satırların bir kısmı kayıp. Bu eksik veriyle çıkan hüküm KENAR_YOK'tur ve **görülmüştür**. Ayrıştırıcı düzeltildikten sonra, Altuğ iş akışını `s1a_tam` seçeneğiyle başlatırsa **bir kez** `S1A_TAM` bloğu hesaplanır:
  - tanım, eşik, ufuk, plasebo ve kontrol aynıdır;
  - **3 ayrı deneme** sayılır (S1A_TAM_H10, S1A_TAM_H20, S1A_TAM_SESSIZ); ilk S1A sonucu defterde kalır;
  - ileri dönem kararı bu bloğa göre verilir: üç alt koldan biri TARIHSEL_TEYIT alırsa S1A ileri dönemde gölge izlenir, aksi halde kapalı kalır;
  - ilk sonucun görülmüş olması bir yanlılık kaynağıdır; bu nedenle S1A_TAM yalnız TARIHSEL_TEYIT verebilir, ileri dönem 12 ay şartı değişmez.
- **10.12.2026 (paket109f):** `s1a_tam` koşusu (run 48552836485) ayrıştırıcı düzelmeden, aynı 70 ayla çalıştı; sonuçlar S1A ile birebir aynı çıktı, yeni bilgi yok. Bu blok `S1A_TAM_gecersiz` olarak saklanır; defterde 3 deneme olarak sayılmaya devam eder (temkinli sayım). Ayrıştırıcı düzeltildi (virgüllü binlik ayırıcı, ada yapışık ilk sayı). Tamamlama koşusu artık yalnız okunan ay ≥ 100 ise çalışır; tanım, eşik ve kurallar 10.12e notundaki gibidir.
- **10.12.2026 (paket110, sonuç görülmeden önce):** Tamamlama koşusu için veri kabul koşulu eklendi: okunan ay ≥ 100, PDF'in kendi TOPLAM satırlarıyla mutabakat yapılan ay ≥ 100, mutabakat oranı medyanı ≥ 0,90 ve 0,90–1,01 dışında kalan ay ≤ 5. Koşul sağlanmazsa koşu reddedilir.
- **10.12.2026 (paket111):** Geçersiz tamamlama koşusunun 3 deneme kaydı (S1A_TAM_*) 14:21 commit'inde kayıttan düşmüştü (eski yazıcı dosyayı yeniden yazıyordu). Bu kayıtlar `S1A_TAM1_H10/H20/SESSIZ` adıyla yeniden eklenir; deneme sayımı korunur. Geçmiş ihlal `config/kayit_butunluk_istisna.json` dosyasında nedeniyle kayıtlıdır.
- **11.12.2026 (paket112):** İlk mutabakat (run 48570163036) okunan payların toplamını PDF'teki en büyük TOPLAM satırına bölüyordu; medyan 1,077, 117 ay bant dışı, koşu kuralı gereği reddedildi. İnceleme: (1) en büyük TOPLAM genel toplam değil, bir bölüm toplamı olabiliyordu; (2) ".E"siz biçimde "GENEL TOPLAM" satırı "GENEL" adlı pay sanılabiliyordu (BIST 100 evreninde olmadığından skorları etkilemez). Düzeltme: TOPLAM içeren satır pay sayılmaz; mutabakat bölüm bazında yapılır (her TOPLAM, kendinden önceki pay satırlarıyla). Kabul koşulu ve bandı (0,90–1,01, sapan ≤ 5) **değişmedi**.
