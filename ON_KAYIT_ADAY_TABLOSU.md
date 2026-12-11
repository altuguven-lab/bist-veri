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
