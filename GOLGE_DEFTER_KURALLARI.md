# Gölge işlem defteri kuralları — sürüm 1.3 (ilk sürüm 21.12.2026)

Sanal para; gerçek emir yok. Gözlem amaçlıdır, tavsiye değildir. Altuğ 21.12.2026: "Sen kendin yöneteceğin, alım satım yapacağın bir gölge dosya kur; bir hafta sonunda bakalım, sonra backtest yaparsın." Kurallar veri görülmeden yazıldı: ilk karar 21.12 kapanışı, ilk giriş 22.12 açılışı. Kural değişikliği yeni sürüm olarak yazılır; eski işlemler eski sürümle kalır.

Aday listesi KANIT YOK. İlk hafta performans hükmü değildir: 10 günlük çıkış kuralı yüzünden 26.12'ye kadar zaman çıkışı olmaz. İlk haftanın çıktısı uygulanabilirliktir: atlanan girişler, kayma, kural ihlali, iki defterin farkı.

## Sürüm 1.3 — hata düzeltmesi ve etiket (23.12.2026, paket203; dış inceleme 23.12; ilk çıkıştan önce)

1. **Gecikmeli zaman çıkışı:** d+10 kapanışında hissenin fiyatı yoksa çıkış artık kaybolmaz: ZAMAN_ERTELENDI kaydı yazılır, fiyatın döndüğü ilk açılışta satılır (neden ZAMAN_GECIKMELI). Açılış fiyatı 0 ya da yoksa satış yazılmaz, bekler. Fiyatı olmayan bekleyen çıkış pozisyon yerini boşaltmaz. Kural (10 işlem günü) değişmedi; o güne kadar hiç çıkış olmamıştı.
2. **Etiket:** "Defter − ikiz" farkı *yalnız* seçimin katkısı değildir; seçim, giriş gününün açılış–kapanış hareketi ve maliyeti birlikte içerir. Hisse seçimi sorusu "aynı pencere sepeti" satırından okunur. Günlük raporda ikisi yan yana durur.
3. **Ölçü değişmedi:** Sürüm 1.2'nin resmî ölçüsü (defter − ikiz) yerinde kalır. İki sayı görüldükten sonra (22.12: ikize göre −3.800 TL, aynı pencereye göre +2.097 TL) ölçü değiştirmek sonuca göre seçim olurdu.

## Sürüm 1.2 — kayıt ve kıyas (21.12.2026, paket195; dış inceleme 21.12; ilk işlemden önce)

1. **Yayın kanıtı:** plan, uygulanmadan önce dosyasının depoya ilk commit zamanıyla kontrol edilir (aday tablosu, FTA, Pine politikası ve gölge kollarla ortak yayın kaydı). Commit yoksa PLAN_KANIT_YOK, d+1 09:40 TR'den sonraysa PLAN_GEC: ikisi de uygulanmaz. Üretim saati kanıt sayılmaz.
2. **Pasif ikiz:** her gün defterin önceki kapanıştaki hisse payı kadar BIST 100 eşit ağırlık + kalanı aynı nakit faizi (maliyetsiz). Defter − ikiz = seçimin katkısı (etiket sürüm 1.3'te düzeltildi); düşük düşüş ve faiz getirisi bu kıyasla ayrıştırılır.
3. **Kayıt:** her AL kaydında karar fiyatı, açılış, boşluk, dolum, hedef ve gerçekleşen tutar, komisyon ve kayma (TL); her SAT kaydında kayma (TL). Seçim, büyüklük, giriş ve çıkış kuralları değişmedi.

## Kıyas aracı — 23.12.2026, paket196 (kural ve sürüm DEĞİŞMEDİ)

1. **Tek motor:** CLAUDE satırları `golge_defter_kiyas.py` ile KURAL defterinin kendi motorundan geçirilir; elle hesap yapılmaz. Girdi, "Kararlar" sayfasının okunmuş hâlidir; depoya kayıt yazılmaz.
2. **Sessiz gün:** aday kaydı TAMAM olup d+1 09:40'a kadar satır yazılmayan gün KARAR_YOK diye raporlanır ve geriye doldurulmaz. 21.12.2026 böyle bir gündür: CLAUDE defterinin ilk kararı 22.12, ilk girişi 23.12 açılışıdır.
3. **Bilgi satırı:** pasif ikiz önceki kapanışın hisse payını kullandığından giriş gününün açılış–kapanış hareketini görmez. Araç, her işlemin yanına aynı açılıştan başlayan aynı tutarda BIST 100 eşit ağırlık sepetini de koyar. Sürüm 1.2'nin resmî ölçüsü değişmez.

## Sürüm 1.1 — yalnız hesap düzeltmesi (21.12.2026, paket193; ilk işlemden önce)

Geri test (21.12) boş nakdin faizsiz sayıldığını gösterdi; gerçekte nakit repo ya da para piyasası fonunda değerlenir. İki ekleme, ikisi de seçim, büyüklük, giriş ve çıkış kurallarını DEĞİŞTİRMEZ:
1. **Nakit faizi:** boş nakde TCMB 1 hafta repo oranı işlenir (basit faiz, takvim günü / 365; oran o gün bilinen son karar, `data/tcmb_faiz_tablolari.json`; geri testte yıllık ortalama politika faizi). Vergi ve fon gideri düşülmez (iyimser).
2. **Piyasaya göre fark:** her satışta aynı pencerede (giriş açılışı → çıkış fiyatı) o çeyreğin BIST 100 üyelerinin eşit ağırlıklı getirisi (`kiyas_pct`, maliyetsiz) ve `fazla_pct` = işlem net getirisi − kıyas yazılır. Seçimin değeri bu ölçüyle okunur.

Büyüklük kuralı (%1 risk / mesafe) geri testte sermayenin ortalama yalnız %9'unu yatırdı. Bunu değiştirmek strateji değişikliğidir: ancak ayrı ön kayıtla, sürüm 1 ile paralel üçüncü bir gölge defter olarak ve yalnız ileriye dönük sınanır.

## İki defter, aynı başlangıç (1.000.000 TL sanal)

| | KURAL | CLAUDE |
|---|---|---|
| Kim | `golge_defter.py`, mekanik (aday tablosu iş akışı, her akşam) | Claude, takdirle (zamanlanmış görev "Gölge defter – CLAUDE kararları", işlem günleri ~21:10 TR) |
| Kayıt | `data/golge_defter/kural/` (plan bir kez yazılır, işlemler yalnız eklenir) | Öngörü Defteri, "Gölge İşlem" sayfası; satır d+1 09:40'tan önce yazılmalı, yazılma saati satırda |
| Evren | aday tablosunun ARAŞTIR listesi | ARAŞTIR + İZLE (aynı gün kaydı); başka hisse yok |
| Bilgi | yalnız fiyat ve aday kaydı | + KAP/Resmî Gazete bilgi katmanı, haber ve kurum notları, alarm→şimdi, gölge kollar |

## KURAL defteri

1. **Plan (d kapanışı):** aday kaydı TAMAM ve ZAMANINDA olmalı. ARAŞTIR sırasıyla; eldeki hisse yok sayılır (ekleme yok); toplam en fazla 3 pozisyon; sektör başına 1 (resmî sektör haritası).
2. **Tez iptal seviyesi:** son 20 işlem gününün en düşük kapanışı (d dahil; aday kartıyla aynı). Mesafe = karar fiyatı / iptal − 1. Mesafe < %2 ise ATLANDI (risk tanımsız).
3. **Büyüklük:** hedef tutar = özsermayenin %1'i / mesafe; en fazla özsermayenin %25'i; nakitle sınırlı. Adet aşağı yuvarlanır.
4. **Giriş (d+1 açılışı):** açılış > karar × 1,03 → ATLANDI_BOŞLUK; açılış ≥ karar × 1,095 → ATLANDI_TAVAN. Dolum = açılış × (1 + kayma).
5. **Maliyet (her yön):** komisyon %0,05 + kayma (20 günlük işlem hacmi dilimi: ≥ 500 mn TL %0,05, ≥ 100 mn TL %0,10, altı %0,25; varsayım, gözlenmedi).
6. **Çıkış:** (a) ZAMAN: karar gününden sonraki 10. işlem günü kapanışı; (b) İPTAL: kapanış < iptal seviyesi → ertesi açılış. Aynı gün ikisi birden: ZAMAN. Takdirle kâr alma yok.
7. **Dürüstlük:** plan dosyası d+1 09:40 TR'den sonra yazıldıysa PLAN_GEC, uygulanmaz. Fiyat depo günlük arşivinden (yfinance, düzeltmesiz); bölünme/bedelsiz günlerinde elle not düşülür.

## CLAUDE defteri

1. Her işlem günü akşamı (~21:10 TR), KURAL planı yazıldıktan sonra Claude aynı gün kaydını, bilgi katmanını ve haberleri okuyup her ARAŞTIR hissesi için karar yazar: AL (ağırlık %), ALMA, ya da elde olan için TUT / ÇIK. İZLE'den en fazla 1 hisse gerekçesiyle eklenebilir.
2. Sınırlar KURAL ile aynı: en fazla 3 pozisyon, pozisyon başına en fazla %25, giriş d+1 açılışı aynı boşluk sınırıyla, maliyet aynı. Çıkış: d+10 kapanışı ya da Claude'un ÇIK kararı (ertesi açılış).
3. Her satırda gerekçe (en fazla 2 cümle) ve "KURAL'dan farkı" yazılır. Sonradan satır değiştirilmez; düzeltme yeni satırdır.
4. Değerleme: hafta sonunda Claude, satırları ve depo fiyat arşivini kullanarak KURAL ile aynı yöntemle hesaplar.

## Değerlendirme (26.12.2026 ve sonrası)

İşlem listesi, özsermaye eğrisi, atlanan girişler ve nedenleri, kayma varsayımı, iki defterin farkı. Ardından geriye dönük test: (a) alarm, temel ve fiyat arşivinin birlikte olduğu dönemde tam kural; (b) 2015–2026 yalnız fiyat kısmı (RS20 seçimi + boşluk sınırı + büyüklük + çıkış). Geriye dönük test iyimserdir; asıl kanıt ileriye dönük defterlerdir.
