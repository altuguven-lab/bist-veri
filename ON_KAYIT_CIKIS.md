# ÖN KAYIT: Satış/çıkış ailesi (TASLAK — yuva bekliyor)

**Kayıt tarihi:** Bu satırın ONAYLANDI olarak `main`'e commit edildiği commit'in tarihi. Taslak 07.12.2026'da yazıldı (paket83).
**Uygulayan betik:** henüz yok (onaydan önce yazılır; taslak yalnız ölçüt seçimini sabitler).
**Durum:** TASLAK. `ARASTIRMA_CERCEVESI.md` kural 1 gereği iki açık soru yuvası doluyken (PORTFOY_KIYAS, H10D) açılmaz. Yuva boşalınca Altuğ onaylar; onay commit'inin tarihi kayıt tarihidir.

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
