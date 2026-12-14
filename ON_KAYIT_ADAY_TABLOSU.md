# Ön kayıt: Günlük aday tablosu — gölge ölçüm (ADAY_TABLOSU)

**Durum: ONAYLANDI 11.12.2026** — Altuğ "TASLAK 11.12.2026" ifadesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Betik (`aday_tablosu.py`) onaysız çalışmaz. Onayla birlikte `ARASTIRMA_CERCEVESI.md`'deki **Ek 11.12-Y** (yuva) ve isteğe bağlı **Ek 11.12-B** (brifing) maddelerinden seçilenler de onaylanmış olur.

Hazırlayan: Claude, 11.12.2026 (paket124). Dayanak: dış kurul önerisi (11.12, "sıralamayı gölgede ölçün"). Gözlem amaçlıdır, tavsiye değildir.

## Soru
Sistemin mevcut katmanlarını (fiyat göreli gücü, temel/bilanço sepetleri, canlı alarm kararı) aynı veri kesiminde birleştiren basit bir günlük sıralama, seçtiği hisseleri **aynı sektörde ve benzer likiditedeki** hisselere göre 10 seans sonra maliyet sonrası öne geçiriyor mu?

**Ekonomik gerekçe (kural 2):** Tek tek katmanlar kenar göstermedi (momentum PIT'te anlamsız, alarm seçimi eşit maruziyetli XU030'un gerisinde, H6 ve P3 henüz ölçülüyor). Birleşimin değeri, **birbirinden bağımsız** bilgi kaynaklarının (fiyat, temel, alarm) aynı anda aynı hisseyi göstermesinden gelebilir: fiyat hareketi temel bir değişime dayanıyorsa yavaş yayılan bilgi hipotezi (bilanço sonrası kayma, analist revizyonu) devam eden bir göreli getiri öngörür. Bu yüzden aynı fiyat hareketinden türeyen ölçüler (RS, KGS, kırılım) **tek oy** sayılır. Beklenti düşüktür; ölçümün asıl amacı kurulun inceleme sırasının bir değeri olup olmadığını kanıtla görmektir.

## Tanım (veriden önce sabit)
- **Evren:** o günün BIST 100 üyeleri (`data/arsiv/endeks_uyelik_geri/bist100.json`), fiyatı olanlar. **Veri:** BIST resmi günlük arşivi (`data/arsiv/gunluk`), yalnız tamamlanmış seans.
- **Bileşenler (her biri 0/1):**
  - **F (fiyat):** son 20 seans getirisi evren eşit ağırlıklı getirisine göre üst %20'de.
  - **T (temel):** P3 faktör sepetinde (`data/faktor_portfoy/secim.json`) ya da H6'nın son dondurulmuş G1/G2 listesinde.
  - **A (alarm):** o gün canlı V163 akışında giriş kararı (ADAY AL / AL / TEYİTLİ AL / ERKEN AL).
- **Çelişki:** aynı gün canlı akışta IC_STOP, ACIL_CIK, POZ_AZALT ya da CIK → ARAŞTIR olamaz (İZLE).
- **SPK:** `data/spk_tedbir/suzgec.json` "gerçek para hariç" listesindeki hisse ELENDİ.
- **Durum:** ARAŞTIR = F+T+A ≥ 2, çelişki yok, SPK temiz; skor ve sonra göreli güce göre **ilk 3**. İZLE = skor ≥ 2 ama çelişkili ya da ilk 3 dışı. ELENDİ = diğerleri (neden kodlu). **Boş liste geçerli çıktıdır.**
- **Değişmez kayıt:** `data/aday_tablosu/gunluk/<gün>.json` bir kez yazılır, değiştirilmez.

## Ölçüm
- **Ufuk:** gün d kapanışı → d+10 kapanışı (kural 3).
- **Fark:** aday getirisi − **eşleşmiş kontrol** getirisi − %0,25. Kontrol: aynı resmi sektör, aday olmayan, 20 günlük ortalama TL hacmi en yakın üye (sektörde yoksa tüm evren). Günün adaylarının ortalaması bir gözlemdir (gün kümeli).
- **Ayrıca:** adayın 10 seans içindeki en kötü ara getirisi (olumsuz hareket), kapsama (boş liste günü sayısı).
- **Plasebo (kural 4):** her gün aynı sayıda rastgele üye, aynı kontrol kuralıyla; 1000 tekrar, tohum 20261211; p = plasebo ortalaması ≥ gerçek ortalama oranı.
- **Nakit:** fark göreli olduğu için nakit kıyası bilgi satırıdır (P2 raporunda zaten var).

## Hüküm
- **Yalnız ileri dönem** (geçmiş test yok; alarm akışının geçmişi değişmez kayıt değildir). Başlangıç: onaydan sonraki ilk tamamlanmış seans.
- **Hüküm anı:** ölçülen (adaylı) gün sayısı ≥ **60**.
  - **GEÇTİ:** ortalama fark > 0, t ≥ 2,0 ve plasebo p < 0,05
  - **TERS:** t ≤ −2,0 · **KENAR_YOK:** diğer → kural 6 ile kapanır
- **GEÇTİ'nin anlamı:** ARAŞTIR listesi "inceleme sırası" olarak brifinge girebilir. **İşlem yetkisi değildir.** İşlem yetkisi kural 11'e (P2 KATKI_VAR, V163.3 kabulü) bağlı kalır.
- **Güç uyarısı:** 60 gözlemle ancak yaklaşık 0,36 × (günlük fark std'si) büyüklüğünde bir ortalama %80 güçle görülebilir. KENAR_YOK "fark yok" değil "ölçülemedi" de olabilir; hükümle birlikte yazılır.

## Deneme sayımı
1 deneme (ADAY_TABLOSU). Kayıt `data/aday_tablosu/deneme_kaydi.json`; evren türü ILERI (her gün o günün listesi).

## Bilinen sınırlar
- T bileşeni P3 ve H6'nın kendi seçimlerine dayanır; o ölçümler değişirse T de değişir (tanım değil, girdi değişir; kayıtta tarihlidir).
- A bileşeni canlı V163.2 akışıdır; V163.3'e geçilirse geçiş tarihi buraya not edilir.
- Eşleşmiş kontrol sektör haritası tek tarihlidir.
- Aynı hisse ardışık günlerde aday olabilir; gözlemler örtüşür. t bu yüzden iyimser olabilir; hüküm için ayrıca **örtüşmeyen alt örneklem** (her 10. gün) bilgi olarak raporlanır.

## Notlar
- **11.12.2026 (paket125):** İlk koşu (run 48794522144) onay günü öğleden sonra çalıştığı için son tamamlanmış seans olan **10.12**'yi kaydetti. Bu kayıt onaydan önceki seansa aittir; değişmez kayıtta kalır ama **hükme girmez**. İleri dönem 11.12 seansıyla başlar. Tanım değişmedi.

## Değişiklik 1 (11.12.2026, paket126 — dış kurul değerlendirmesi; **ileri veri görülmeden**, 11.12 seans kaydı yazılmadan önce)
Hükme giren hiçbir gün henüz kaydedilmedi (yalnız onay öncesi 10.12 var). Bu yüzden aşağıdaki değişiklikler yeni deneme sayılmaz; eski ölçüm tanımı da bilgi satırı olarak korunur.
1. **Bağlayıcı ölçüm gerçekleşebilir fiyatla:** aday ve eşleşmiş kontrol **d+1 açılışından d+10 kapanışına** (10 seans). Liste akşam üretildiği için d kapanışı kullanıcının erişebileceği fiyat değildir. Eski tanım (d kapanış → d+10 kapanış) "tahmin kalitesi" bilgi satırı olarak raporlanır.
2. **Nokta-zaman girdiler ve VERI_EKSIK:** Her kayıt fiyat dosyası, P3 seçim üretim tarihi, H6 dondurulmuş ay ve dondurma zamanı, SPK süzgeç tarihi, alarm dosyaları, alarm kapsaması (GUNLUK_OZET gönderen sembol sayısı) ve hepsinin parmak izini (SHA-256 ilk 12) yazar. T bileşeni yalnız **seans gününde bilinen** P3/H6 sürümünü kullanır. Şu durumlarda gün **VERI_EKSIK** olur ve hükme girmez (ayrı sayılır; temiz boş listeden ayrıdır): P3 seçimi seanstan sonra üretilmiş ya da okunamıyor; H6'da o gün bilinen dondurulmuş liste yok; SPK snapshot'ı seanstan 3 günden fazla sonra (ileriye bakış) ya da 7 günden eski; canlı GUNLUK_OZET kapsaması 20 sembolün altında; fiyat yetersiz.
3. **A bileşeninin tanımı netleştirildi:** alarmın seansı eventId'deki bar zamanından alınır; canlı dosyaya ek olarak aylık arşiv okunur. A yalnız **giriş türü** sinyallerden gelir (`portfoy_kiyas.GIRIS`: P1_KALITELI_AL, P1_AL, P2_ERKEN_AL, P2_DIP_DONUS, P2_DESTEK_DONUS, P2_ADAY, P3_SKOR_AL) ve karar AL / ADAY AL / ERKEN AL / TEYİTLİ AL olmalıdır. TASIMA, SEKTOR_ROTASYONU, GUNLUK_OZET, IC_STOP gibi olaylar karar alanında "AL" taşısa da A vermez. Çelişki kümesi: ACIL_CIK, POZ_AZALT, IC_STOP, CIK.
4. **Puan kuralı dondurulur** (F+T+A ≥ 2). F+A kombinasyonunun aynı fiyat hareketinden etkilenebileceği bilinmektedir; ağırlık ileri veriyi gördükten sonra seçilmez. Sonuç **F+T, T+A, F+A, F+T+A** kırılımında bilgi olarak raporlanır; farklı bir kural ancak ayrı deneme olarak açılabilir.
5. **Plasebo aynı havuzdan:** her gün yalnız o gün uygun (SPK ve çelişki vetosu uygulanmış) üyelerden aynı sayıda rastgele seçim; T+10 fiyatı olmayan hisse her iki tarafta aynı kuralla dışlanır ve ayrıca sayılır.
6. **Belirsizlik:** hüküm için t, örtüşen 10 seanslık pencereler nedeniyle **Newey-West (gecikme 9)** ile hesaplanır; ayrıca 10 günlük bloklu bootstrap %95 aralığı ve ardışık günlerde aynı hissenin tekrar oranı raporlanır. Hüküm ölçütü: ortalama fark > 0, **NW t ≥ 2,0**, plasebo p < 0,05.
7. **Tüm evren kaydı ve değişmezlik denetimi:** günlük JSON tüm üyeleri elenme nedeniyle saklar; `kayit_butunluk.py` günlük kayıtların ilk commit'ten sonra değiştirilmesini ya da silinmesini CI'da hata sayar.

## Değişiklik 2 (14.12.2026, paket132 — dış inceleme; olgunlaşmış ölçüm günü yokken: ilk ölçülebilir gün 11.12, T+10'u 25.12)
1. **SPK süzgeci nokta-zaman:** Güncel `suzgec.json` ve "seanstan 3 gün sonrasına kadar" toleransı kaldırıldı. Süzgeç her kayıtta `spk_suzgec.hesapla(seans günü)` ile yeniden hesaplanır; yalnız tarihi ≤ seans günü olan bültenler girer (Perşembe akşamı bülteni aynı akşam yazılan listeye girer; liste d+1 açılışından önce yayımlandığı için bilinir sayılır). Bülten arşivinin parmak izi ve son bülten tarihi kayda yazılır; son bülten 21 günden eskiyse VERI_EKSIK.
2. **Yayın zamanı:** Her kayda karar kesimi (seans kapanışı 18:10 TR), ilk yayın zamanı (`uretim_utc`) ve d+1 açılışı (10:00 TR) yazılır. d+1 açılışından **sonra** yazılan kayıt **GEC_YAYIN** sayılır, gerçekleşebilir ölçüme girmez, ayrıca sayılır. (11.12 kaydı 12.12 Cumartesi 08:56 UTC'de, 15.12 Pazartesi açılışından önce yazıldı: ZAMANINDA.) Asıl tetik 14.12'den itibaren Cloudflare 20:36 TR; GitHub zamanlayıcısı yedek.
3. **Düzeltme:** Günlük kayıt değişmez. Bir kaynak sonradan düzeltilirse ilk kayıt korunur; düzeltme yeni bir dosyada ilk kayda bağlanır ve Başkan onayı olmadan ölçüme girmez.
4. **Sayım:** Adaylı gün, olgun gün (T+10 doldu), ölçülemeyen gün (bütün adaylar fiyat yüzünden dışlandı) ve geç yayın günü ayrı raporlanır. Kombinasyon kırılımı **aday bazında** hesaplanır (aynı gündeki F+T+A ve F+T adayları ayrı gruplara gider). Bilgi; hüküm kuralı değişmez.
Puan kuralı, ölçüm tanımı (d+1 açılış → d+10 kapanış), plasebo, NW t ve hüküm eşikleri değişmez.
