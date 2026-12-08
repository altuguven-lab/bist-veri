# MODEL KARTLARI (04.12.2026, paket79)

Kurallar `ARASTIRMA_CERCEVESI.md` 10–12. Rakamlar `data/pbo/sonuc.md` (2016-07 → 2026-11, 125 ay, nakde göre) ve `data/geriye_asamali/` dosyalarından alınmıştır. Hepsi geçmiş veride keşiftir; hüküm değildir.

**Aile PBO'su:** 12 kural birlikte 0,28 (ZAYIF). Rejim ayrımında 2016–21 için 0,44, 2021–26 için 0,14.

**Örneklem içinden dışına eğim:** −0,96. Bir dönemde en iyi görünen kural, öbür dönemde ortalamanın altına düşme eğiliminde. Rejimler arasında sıralama tersine dönüyor.

**Deneme defteri:** 129 deneme (alt sınır). Hiçbir kuralın DSR'ı 0,95'e yaklaşmıyor.

**Canlı karar standardını (kural 11) sağlayan model: YOK.** Bütün modeller en çok "Gölge portföy (ileri kayıt)" aşamasında.

| Model | Ekonomik hipotez | Sinyal / evren | İşlem ve maliyet | Aşama | Bağımsız dönem (2016–21) | 10 yıl yıllık % / maks. düşüş % | DSR @129 | Bilinen sınırlamalar | Gözden geçirme |
|---|---|---|---|---|---|---|---|---|---|
| **P3** faktör portföyü | Ucuz ve kaliteli şirketler; hisse oranı reel faize göre | 32 hisse (canlı) / o günkü XU030; skor = ort(kalite, değer); 10 hisse; sektör ≤ 2 | Ay sonu kapanış → ertesi açılış; tek yön %0,125 (stres %0,25–0,50) | Gölge (ileri kayıt 03.12'den) | Seçim evrenin gerisinde (t −2,32) | %100: 31,3 / −28,8; sistem: 36,9 / −26,0 | 0,04 / 0,12 | Sabitler 2021–26 verisi görülerek seçildi; momentum veriye bakılarak çıkarıldı | Portföy kıyası hükmü (≥ 120 işlem günü) |
| **P5** bilanço ivmesi | Bilanço sürprizine yavaş tepki (H6/F5) | Uygun BIST 100; ivme S; 10 hisse | Aynı | Gölge (03.12) | Evrene göre ölçülmedi | %100: 41,2 / −41,3; sistem: 48,8 / −28,8 | 0,13 / 0,39 | 91 gün gecikmeye çok duyarlı; büyüklük eşleşmeli plasebo p 0,11 | TEST_PORTFOYLERI hükmü |
| **P6** bileşik | Kalite + değer + ivme | Uygun BIST 100; ort(K, D, sıra S) | Aynı | Gölge (03.12) | TEYİT_YOK (p 0,074; t 0,65) | %100: 41,5 / −31,2; sistem: 48,1 / −24,6 | 0,14 / 0,42 | XU030'u geçmiyor (t 0,77); gecikmeye duyarlı | TEST_PORTFOYLERI hükmü |
| **P7** kurum görüşü | Analist hedef/kâr revizyonları yavaş yayılır | Yahoo konsensüsü (≥ 3 analist) | Aynı | Gölge (03.12) | Geçmiş veri yok | — | — | Yalnız ileri dönem; konsensüs kapsamı sınırlı | TEST_PORTFOYLERI hükmü |
| **P8** kurul seçimi | Kurul nitel bilgiyi sisteme katar | Aylık kurul dosyası | Aynı | Gölge (ilk dosya 05.12) | Geçmiş veri yok | — | — | Öznel; yalnız ileri dönem | TEST_PORTFOYLERI hükmü |
| **Oran kuralı** (XU030 + nakit) | Hisse primi (kazanç getirisi − reel faiz) yüksekken hisse, düşükken nakit | Medyan kazanç getirisi, fonlama − TÜFE beklentisi; EWMA oynaklık | Ay sonu → ertesi açılış | Gölge (P3 kaydı içinde) | TEYİT_YOK (oran plasebosu p 0,70) | 33,1 / −23,1 | 0,07 | 2021–26'da çalıştı (p 0,017), 2016–21'de çalışmadı; oynaklık bileşeni zararlı | P3 ile birlikte |
| **F1** değer (defter/piyasa) | Sıkıntı primi + aşırı tepki (Fama–French; Türkiye literatürü) | Uygun BIST 100; yüksek özkaynak / piyasa değeri; 10 hisse | Aynı | İç doğrulama sonrası aday (yuva bekliyor) | KISMİ (p 0,019; t 1,09) | 45,8 / −36,2 | 0,20 | TMS 29 düzeltmeleri; XU030'u geçmiyor | İlk boş test yuvası |

**paket80 ekleri (04.12):**
- **Durum kaynağı:** Model durumları artık `config/model_kayit.yaml` dosyasında. Kapı kontrolü `model_kapilari.py` ile CI'da yapılıyor; sonuç `data/model_kapilari/durum.md`.
- **Deneme senaryoları:** alt 129, merkez 175, üst 350. Merkez DSR'lar:

  | Model | Merkez DSR |
  |---|---|
  | P6 sistem | 0,38 |
  | P5 sistem | 0,35 |
  | F1 | 0,18 |
  | P3 sistem | 0,10 |
  | Oran kuralı | 0,05 |

- **Anlık kapasite** (`data/kapasite/anlik.md`; hisse oranı 0,38). Kapasite şartı: bütün pozisyonlar günlük hacmin %10'u altında ve tek yön maliyet ≤ %0,25. Hisse oranı %100 olursa kapasite yaklaşık 2,6'da birine iner.

  | Model | Kapasite | Sınırı belirleyen hisse |
  |---|---|---|
  | P3 | ≥ 100 mn TL | |
  | P6 | 25 mn TL | GLYHO |
  | P7 | 25 mn TL | AGHOL |
  | P5 | 5 mn TL | TSPOR |

- **Sektör eşleşmesi** (`data/sektor_dogrulama/sonuc.md`): 89 hisseden 22'si piyasadan arındırılmış getiride başka sektöre daha yakın. Örnekler: TRENJ → Madencilik (0,71), ECZYT → Sağlık, holdingler → ana iştiraklerinin sektörü. Bu sonuç sektör sınırının korelasyon yoğunlaşmasını tam engellemediğini gösteriyor. P5–P8 kuralları ön kayıtlı olduğu için değiştirilmez; yeni bir kuralda korelasyon kümesi sınırı adayı olarak kayda geçti.

**paket81 ekleri (04.12):**
- **Uygulanabilirlik** (`data/uygulanabilirlik/sonuc.md`): P6 **SINIRLI**. 5 mn TL'de gerçekçi işlemle 2021–26'da farkın %94'ü, 2016–21'de %63'ü korunuyor; kapasite 10 mn TL. P3 maliyet açısından sorunsuz (≥ 50 mn TL), ama 2016–21'de nakdin altında. Tavan/tabanda dolmayan emir pratikte yok. Kapasite değerleri `config/model_kayit.yaml`'a işlendi.
- **SPK süzgeci** (`data/spk_tedbir/suzgec.md`): Gerçek para seçiminde son 90 günde SPK yaptırım bölümünde geçen kodlar, fon krizi listesi ve kapsam dışı hisseler hariç tutulur. P5–P8 kuralları değişmez.
- **Düzenleme takvimi** brifinge girdi: 31.12 kredili işlem esnekliği bitişi ve 31.12 fon portföy sınırlarına tam uyum.
- **Manipülasyon duyarlılığı** (`ON_KAYIT_MANIPULASYON.md`): Sonuç gelince ilgili kartlara işlenecek.

**paket82 ekleri (07.12):**
- **Manipülasyon duyarlılığı** (`raporlar/manipulasyon_yorum_2026-12-07.md`). Ön kayda göre DUYARLI, ama yorum:
  - Geriye dönük fon krizi dışlaması sonuçları şişirmemiş; P6 listesiz varyantta 2–3 puan daha iyi.
  - 2016–21'deki duyarlılık, büyük şirketlerin (KCHOL, TCELL …) SPK kaydından sonra kalıcı dışlanmasından geliyor.
  - 2021–26'da P6 – XU030 farkı hiçbir varyantta anlamlı değil.
  - Kapı durumları değişmedi.
- **SPK süzgeci süreli ve gerekçeli:** Gerçek parada yalnız manipülasyon/bilgi suistimali gerekçeli kararlar ve suç duyuruları, max(90 gün, tedbir süresi) boyunca dışlanıyor.

**paket83 notları (07.12.2026):**
- **Veri kusurları düzeltildi:**
  - 11 sembolde "delik çeyrek" (servis bütün kalemleri 0 döndürmüş; AKBNK ve GARAN 2025/09 dahil) boş veriye çevrildi (`temel_delik.py`). Toplayıcı bu çeyrekleri yeniden ister.
  - Resmi BIST sektör haritası kuruldu (`sektor_resmi.py`; endeks ağırlık dosyası). SEKTOR100'ün 101 payından 87'si resmiyle uyumlu, 5'i farklı (ASTOR, DOAS, KORDS, TABGD, TRENJ). SEKTOR100 ön kayıtlı olduğu için P5–P8'de değişmedi.
  - KAP'la doğrulanmış küçük bedelsizler fiyat düzeltmesine eklenebiliyor (`fiyat_duzeltme_kontrol.py` → `bedelsiz_ek.json`).
- **Kapı durumları değişmedi.**

**paket84 notları (07.12.2026, ölçüm bütünlüğü):**
- **Kapı 4:** Yalnız modelin kendi ileri sonuç dosyasındaki değişmez 120 seans hükmüyle açılır. Ön kayıt parmak izi tutmalıdır. Elle yazılan `ileri_hukum` kapıyı açmaz.
- **Oran gölge:** Geriye testle aynı muhasebeyle ölçülür (Değişiklik 1; ileri veri yokken).
- **SPK süzgeci:** Geçmiş günlere nokta-zaman uygulanır.

**Her kart için ortak varsayımlar:**
- **Veri:** Yahoo (bölünme düzeltmeli kapanış), İş Yatırım mali tabloları, KAP tarihleri, EVDS.
- **Gecikme:** KAP tarihi; yoksa dönem sonu + 60/70 gün.
- **Evren:** nokta-zaman (2016'dan).
- **Beklenen risk:** Hisse ağırlıklı sürümlerde en uzun su altı 19–33 ay; aylık ES %5 −10 … −17. Nakit için azami düşüş 0.
- **Kapsam dışı testler:** Satış/stop kuralları portföy modellerinde yok; çıkış = aylık dengeleme. Alarm sistemi (P2) ayrı değerlendirilir.

**Onay:** Bu kartlar komite önerisidir; Altuğ commit ettiğinde geçerlidir. Bir sonraki tam gözden geçirme: ilk ileri dönem hükmü ya da 31.03.2027, hangisi önceyse.

Gözlem amaçlıdır, tavsiye değildir.

## Alarm aileleri (08.12.2026, paket91 — Kurul K5)

Kaynak: `data/alarm_karne.json` (üretim 08.12.2026 05:26 UTC), T+3 net, küme t'si. Hepsi geçmiş veride betimlemedir, hüküm değildir. Giriş alarmları kural 8 gereği "yalnız bilgi" statüsündedir.

| Aile | Alarmlar | Karne (08.12) | Bilinen hatalar | Ölçüm yolu | Devreden çıkarma koşulu |
|---|---|---|---|---|---|
| **Giriş — kalite/momentum** | P3_SKOR_AL, P3_RADAR, P4_HAZIRLIK, P2_ADAY | Dördü de KENAR_YOK (olay 322 / 197 / 485 / 101) | V163.2 HTF EMA ve XBANK repaint (G1, G2); webhook alanları 1 bar gecikmeli | P2 (ileri, ≥ 120 işlem günü), H14 | P2 KATKI_YOK → AKSIYON etiketinde giriş olarak hiç kullanılmaz |
| **Giriş — hacim** | P3_HACIM_BEKLE | KENAR_YOK, T+3 net −0,509 (t_küme −3,07) | Aynı | P2, H14 | Zaten olumsuz: AKSIYON'da kullanılmaz; P2 sonrasında kaldırma adayı |
| **Giriş — dönüş/ekleme** | P2_DIP_DONUS, EKLEME_ADAYI, TASIMA | YETERSIZ_ORNEK (olay < 30) | Aynı | Karne birikimi | 30 olaya ulaşınca karne hükmüne göre |
| **Rotasyon** | SEKTOR_ROTASYONU | ADAY, anlamlı değil (olay 425) | Aynı | Karne | KENAR_YOK'a düşerse bilgi notuna indirilir |
| **Çıkış — IRE** | ACIL_CIK, POZ_AZALT | İkisi de KENAR_YOK (olay 37 / 39) | Bekleme süresinde olay kaybı (G3; V163.3'te mandal) | `ON_KAYIT_CIKIS.md` IRE kohortu (onay bekliyor) | Kohort hükmü TERS ya da KENAR_YOK → "çıkış" etiketi kaldırılır (kural 6) |
| **Çıkış — stop** | IC_STOP, STOP_KIRILDI | IC_STOP ADAY, anlamlı değil (olay 137); STOP_KIRILDI YETERSIZ_ORNEK | STOP_KIRILDI yalnız kapanışla ihlal; bar içi temas görülmez (yeni sinyal gerektirdiği için P2 hükmüne kadar ertelendi) | IC_STOP: IRE kohortu | Aynı |

**Genel kural:** Bir aile karnede ya da ileri dönemde TERS (t < −2,58) çıkarsa brifingde "ters işaret" olarak gösterilir ve AKSIYON etiketinden çıkarılır. Sürüm geçişi (`GECIS_V163_3.md`) karne geçmişini sıfırlamaz; sürüm ayrımlı tablo ek olarak verilir.

**08.12 eki (H12 hükmü):** `data/h12/durum.md` (08.12 08:17 UTC): yüksek hacimli P4_HAZIRLIK (relvol ≥ 1) KENAR_YOK. Ana grup 107 olay, net T+3 −%0,776 (gün kümeli t −3,4). Düşük hacimli grup da negatif: 206 olay, −%0,346 (t −2,25). P4_HAZIRLIK yalnız relvol ≥ 1 diye alım alarmına yükseltilmez (kural 6). Kapsam P4 ve H12 ön kaydıdır. P3 için hacim ayrı bir sorudur ve yeni yuva ister.
