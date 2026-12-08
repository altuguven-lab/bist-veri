# ÖN KAYIT: Satış/çıkış ailesi (TASLAK — yuva bekliyor)

**Kayıt tarihi:** Bu satırın ONAYLANDI olarak `main`'e commit edildiği commit'in tarihi. Taslak 07.12.2026'da yazıldı (paket83).
**Uygulayan betik:** henüz yok (onaydan önce yazılır; taslak yalnız ölçüt seçimini sabitler).
**Durum:** TASLAK. `ARASTIRMA_CERCEVESI.md` kural 1 gereği iki açık soru yuvası doluyken (PORTFOY_KIYAS, H10D) açılmaz. Yuva boşalınca Altuğ onaylar; onay commit'inin tarihi kayıt tarihidir.
**08.12 (paket91):** H10D kapandı (Aşama 1 H10d ve H10e KENAR_YOK; ön kayıt satır 55). Yuva boştur; bu taslak Altuğ'un ONAYLANDI commit'iyle açılabilir. Aşağıya "IRE kohortu" bölümü eklendi (onaydan önce, ileri veri görülmeden).

Bu belge salt ölçüm tasarımıdır. Yatırım tavsiyesi değildir. Pine koduna dokunmaz.

## Neden şimdi taslak

Çıkış alarmlarının değeri karşılaştırma ölçütüne bağlıdır (mutlak, XU100'e göre, sektöre göre). Ölçüt veriye bakmadan seçilmezse, sonradan en uygun ölçütü seçme riski doğar. Bu taslak ölçütü şimdiden sabitler.

## Birincil ölçüt: MUTLAK (nakde göre)

Portföy modellerinde (P3, P5–P8) çıkıştan sonra para bir sonraki aylık dengelemeye kadar nakitte bekler. Bu yüzden çıkışın değeri şöyle tanımlanır:

> kaçınılan getiri = (nakit getirisi − hissenin mutlak getirisi), aynı pencerede.

XU100'e ve sektöre göre olanlar ikincil ölçüttür; yalnız raporlanır, hükme girmez.

## Kapsam (`ARASTIRMA_CERCEVESI.md` aday 0)

- Tez bozulması: yeni bilanço kötüleşmesi, kâr beklentisi düşüşü, KAP risk olayı.
- Zaman stopu: 20 ve 40 gün.
- Göreli güç kaybı: hisse / XU100.
- Fiyat stopları yalnız R3c'den (STOP_PAHALI) farklı bir ekonomik gerekçeyle girer.

## Ölçüler (kural başına)

- Erken satış oranı.
- Kaçırılan getiri.
- Düşüşten korunma.
- Tekrar giriş süresi.
- Maliyet: `uygulanabilirlik.py`, tavan/taban dolmama ile.
- Portföy azami düşüşüne katkı.

Sektör ölçütünde resmi BIST sektör haritası kullanılır (`sektor_resmi.py`); ön kayıtlı SEKTOR100 kullanılmaz.

## Mevcut alarm karnesinden betimleyici bilgi (hüküm değildir; 05.12 karnesi, T+3, yön-ayarlı)

- ACIL_CIK ve POZ_AZALT üç ölçütte de negatif: çıkıştan sonra hisse yükselmiş.
- IC_STOP mutlak ölçütte pozitif (+1,35; t 2,59), XU100'e ve sektöre göre sıfıra yakın. Kaçınılan düşüş hisseye özgü değil, piyasa düşüşü.

Bu gözlemler ailenin hipotezlerini seçmede kullanılmaz; aile yeni kurallarla (tez/zaman/göreli güç) açılır.

## IRE kohortu — mevcut çıkış alarmları (08.12.2026 paket91, 08.12 paket92 revizyonu; onaydan önce, ileri veri görülmeden)

Bu bölüm yeni kural değildir; canlıda zaten gönderilen üç çıkış alarmını ileri dönemde, yeni kurallardan **ayrı** ölçer. İki grup birbirine eklenmez, ayrı hüküm alır.

### Olay ve pozisyon

- **Alarmlar:** ACIL_CIK, POZ_AZALT, IC_STOP (her biri ayrı; aile içi 3 deneme).
- **Olay kaynağı:** Kayıt tarihinden sonraki ilk işlem gününden itibaren canlı webhook arşivi (`data/tv_alerts_latest.json`, `data/arsiv/tv_alerts_*.json`). Gölge kayıtlar (`data/golge/`) girmez. Aynı sembolde aynı alarm 10 işlem günü içinde tekrar ederse ilki sayılır.
- **Pozisyon kaynağı her olayda görünür tutulur:** webhook `poz_kaynak` alanı (MANUAL, INTERNAL, RESEARCH, NONE). Pine'da ACIL_CIK gerçek pozisyonla sınırlı değildir; POZ_AZALT araştırma pozisyonlarını da kapsar.
- **İki kohort, veriden önce sabit:**
  - **S (sinyal kohortu, hükmün tabanı):** bütün olaylar. Soru: "Alarm, hisseyi tutmaya göre daha kötü bir sonraki dönemi öngörüyor mu?" İstatistiksel hüküm bu kohortta verilir.
  - **G (gerçek pozisyon kohortu):** alarm anında TradeMaster ekstresinden üretilen pozisyon kaydında (`data/portfoy.json`, kural 9) gerçekten açık olan pozisyonlar. Ekstre yoksa ya da pozisyon doğrulanamazsa olay G'ye girmez. G'de az olay beklenir. Ayrı hüküm verilmez; işaret ve büyüklük raporlanır.
  - Bir alarmın AKSIYON etiketinde "çıkış" olarak kullanılması için S'de GEÇTİ, G'de en az 10 olayda aynı işaret gerekir. G 10 olaya ulaşmazsa etiket "çıkış (yalnız sinyal kanıtı)" olur.
- **POZ_AZALT payı:** pozisyonun **%50'si** azaltılır, kalan %50 tutulur. Değer: payın 0,5 katı.

### Fiyat ve maliyet (08.12 paket93 revizyonu: alarm ve plasebo aynı giriş kuralı)

- **Karar anı:** alarmda köprü kabul zamanı (`zaman_utc`). Bu, bildirimin kullanıcıya ulaştığı anın **vekilidir**; Telegram teslimi ve kullanıcının görmesi ölçülmez. Sonuç raporunda bu açıkça yazılır.
- **Birincil giriş (alarm ve plasebo için aynı):** karar anından sonra **açılan** ilk işlem yapılabilir 15 dk barın açılışı (intraday15 arşivi). Plasebo gününde karar anı, alarmın karar anıyla **aynı seans saati** olarak yerleştirilir (ör. alarm 11:37'de kabul edildiyse plasebo günü 11:37; giriş 11:45 barının açılışı). Karar anı seans kapanışından sonraya düşerse iki tarafta da ertesi seansın ilk barı kullanılır.
- **İyimser (ikincil):** alarm barının kapanışından sonraki ilk 15 dk barın açılışı; plaseboda aynı seans saatinde başlayan barın açılışı.
- **Muhafazakâr (ikincil):** birincil barın **kapanışı** (+15 dk icra gecikmesi), iki tarafta da.
- **Yedek kural (veri yetmezse):** Bir olayın ya da plasebo gününün intraday15 verisi yoksa o olay için **iki taraf da** ertesi seans açılışından ölçülür ve bayraklanır. Bayraklı olay oranı %20'yi geçerse hüküm VERI_YETERSIZ olur. Ayrıca bütün olaylar için "ertesi açılıştan" sonucu ve seans içi kısım (giriş → o günün kapanışı) ayrı tabloda raporlanır; böylece gece/gün içi getiri farkı ayrılır.
- **Maliyet, iki ekonomi ayrı:**
  - **Nakitte kal (birincil):** tek yön %0,125 (satış). Değer = nakit getirisi − hisse getirisi − %0,125.
  - **Sat ve ufuk sonunda geri al (ikincil):** iki yön toplam %0,25.
  - Stres: maliyetlerin iki katı.

### Getiri, ufuk ve plasebo

- **Karşı olgu: aynı pozisyonu tutmak.** Değer = (nakit getirisi − hissenin mutlak getirisi), giriş fiyatından H işlem günü sonrasının kapanışına kadar. Pozitif = çıkış işe yaradı. Nakit getirisi: TCMB politika faizi, günlük bileşik (EVDS).
- **Ufuk:** birincil H = 10 işlem günü; H = 3 ve 20 yalnız raporlanır.
- **Plasebo:** her olay için aynı sembolde, olaydan **önceki** 11.–60. işlem günleri arasında, o sembolde aynı alarmın olmadığı rastgele 20 gün (sabit tohum 91). Plasebo değeri olayınkiyle **aynı giriş kuralı** (aynı seans saati) ve aynı ufukla hesaplanır. Yalnız geçmişe bakılır; plasebo için ileri veri beklenmez.

### Örneklem, belirsizlik ve hüküm

- **Olgunluk:** Hükme yalnız T+10 kapanışı hüküm tarihinden önce gerçekleşmiş olaylar girer. Olgunlaşmamış olay sayılmaz, ara raporda ayrıca gösterilir.
- **Bağımsızlık:** Asgari örneklem 60 olgun olay **ve** en az 30 farklı seans.
- **Belirsizlik:** Ana t, gün kümelemeli standart hatayla hesaplanır (aynı gün birden çok sembolde çıkış ortak piyasa hareketidir). Duyarlılık: hafta blokları ile blok bootstrap (10.000 tekrar, tohum 91).
- **Hüküm (alarm başına, S kohortu):**
  - GEÇTİ = ortalama > 0, gün kümeli t > 2,58, plasebo p < 0,05, blok bootstrap %95 alt sınırı > 0.
  - ZAYIF = işaret doğru, t 1,65–2,58.
  - TERS = t < −2,58 (alarm zarar veriyor).
  - KENAR_YOK = diğer.
  - VERI_YETERSIZ = 250 işlem günü dolduğunda asgari örneklem sağlanmadıysa.
- **Hüküm zamanı:** asgari örneklem olgun olaylarla sağlanınca ya da 250 işlem günü dolunca (hangisi önce). Ara bakış hüküm değildir; erken durdurma yoktur.
- **Sürüm:** V163.3 canlıya geçerse (`GECIS_V163_3.md`) olaylar `schemaVersion` ile etiketlenir. Hüküm havuzlanmış olaylarla verilir; sürüm ayrımı duyarlılık olarak raporlanır. V163.3 olay sayısını artırabilir (mandal, G7); bu bilinen bir farktır.
- **Alan uyarısı:** `stop0` IC_STOP olayında simüle dolum fiyatıdır; fiyat olarak kullanılmaz. Fiyat yalnız intraday15 arşivinden alınır.
- **Öldürme:** TERS ya da KENAR_YOK alan alarm, AKSIYON etiketinde "çıkış" olarak kullanılmaz (kural 6); model kartında "devreden çıkarıldı" yazılır.
- **Uygulayan betik:** `cikis_ailesi.py` (onaydan sonra, ilk ileri olaydan önce yazılır; sha256 bu dosyaya bağlanır).
