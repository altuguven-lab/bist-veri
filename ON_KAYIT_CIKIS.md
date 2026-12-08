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

## IRE kohortu — mevcut çıkış alarmları (08.12.2026, paket91; onaydan önce eklendi)

Bu bölüm yeni kural değildir; canlıda zaten gönderilen üç çıkış alarmını ileri dönemde, yeni kurallardan **ayrı** ölçer. İki grup birbirine eklenmez, ayrı hüküm alır.

- **Alarmlar:** ACIL_CIK, POZ_AZALT, IC_STOP (her biri ayrı; aile içi 3 deneme).
- **Olay:** Kayıt tarihinden sonraki ilk işlem gününden itibaren canlı webhook arşivindeki (`data/tv_alerts_latest.json`, `data/arsiv/tv_alerts_*.json`) her kayıt. Gölge kayıtlar (`data/golge/`) girmez. Aynı sembolde aynı alarm 10 işlem günü içinde tekrar ederse ilki sayılır.
- **Giriş zamanı:** alarm barının kapanışından sonraki ilk 15 dk barın açılışı (intraday15 arşivi; yoksa ertesi seansın açılışı, bayrakla).
- **Karşı olgu: aynı pozisyonu tutmak.** Çıkışın değeri = (nakit getirisi − hissenin mutlak getirisi), giriş zamanından H işlem günü sonrasının kapanışına kadar. Pozitif = çıkış işe yaradı. Nakit getirisi: TCMB politika faizi, günlük bileşik (EVDS).
- **Ufuk:** birincil H = 10 işlem günü; H = 3 ve 20 yalnız raporlanır.
- **Maliyet:** tek yön %0,125 bir kez düşülür (çıkış ve ufuk sonunda yeniden giriş varsayımıyla toplam %0,25); stres %0,50.
- **Plasebo:** her olay için aynı sembolde, olay tarihinden ±60 işlem günü içinde, alarm olmayan rastgele 20 gün (sabit tohum 91). Alarmın ortalaması plasebo dağılımının %95'inin üstünde olmalı.
- **Hüküm (alarm başına):** GEÇTİ = ortalama > 0, t > 2,58, plasebo p < 0,05 ve en az 60 bağımsız olay. ZAYIF = işaret doğru, t 1,65–2,58. TERS = t < −2,58 (alarm zarar veriyor). KENAR_YOK = diğer. VERI_YETERSIZ = 250 işlem günü dolduğunda 60 olaya ulaşılmadıysa.
- **Hüküm zamanı:** alarm 60 olaya ulaşınca ya da 250 işlem günü dolunca (hangisi önce). Ara bakış hüküm değildir; erken durdurma yoktur.
- **Sürüm:** V163.3 canlıya geçerse (`GECIS_V163_3.md`) olaylar `schemaVersion` ile etiketlenir. Hüküm havuzlanmış olaylarla verilir; sürüm ayrımı duyarlılık olarak raporlanır. V163.3 risk mandalı bekleme süresinde kaybolan olayları geri getirdiği için olay sayısı artabilir; bu bilinen bir farktır.
- **Öldürme:** TERS ya da KENAR_YOK alan alarm, AKSIYON etiketinde "çıkış" olarak kullanılmaz (kural 6); model kartında "devreden çıkarıldı" yazılır.
- **Uygulayan betik:** `cikis_ailesi.py` (onaydan sonra, ilk ileri olaydan önce yazılır; sha256 bu dosyaya bağlanır).
