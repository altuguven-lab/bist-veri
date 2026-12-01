# Araştırma çerçevesi (01.12.2026)

> Bu belge Altuğ'un kuralıdır. Claude öneriyi yazar; `main`'e birleştirildiği an geçerli olur. Değişiklik = bu dosyada commit.
> Salt araştırma düzenidir, yatırım tavsiyesi değildir.

## Neden

18.08–01.12 arasında 13 alarm türü ve 20'den fazla ön kayıtlı test üretildi. Depodaki hükümlerin büyük çoğunluğu KENAR_YOK (49), seçim tarafında GEÇTİ alan tek test H10c ve onun plasebosu gerçekten iyi çıktı. Giriş alarmlarının hiçbiri kenar göstermedi; bazıları anlamlı biçimde negatif (P3_HACIM_BEKLE T+3 −%0,64, t −2,88; alarm fiyatından −%1,40, t −6,56). Emeğin çoğu altyapıya ve doğrulamaya gitti; kâr-zarar ölçülmedi (pozisyon kaydı 94 gün bayat).

Sorun çalışmanın azlığı değil, sorulan sorudur: "Hangi teknik kalıp 3 gün sonra XU100'ü geçer?" sorusu, makronun sürüklediği 32 büyük hissede ve %36 nakit faizinin olduğu bir ortamda yanlış sorudur.

## Ana soru

**Politika faizi getirisinin üzerine, XU030 al-tut'tan daha küçük düşüşle getiri sağlayan, tekrarlanabilir ve uygulanabilir bir kural var mı?**

- Kıyas her zaman iki çizgidir: **nakit** (TCMB politika faizi) ve **P1** (XU030 + oynaklık hedefi + nakit; `ON_KAYIT_PORTFOY_KIYAS.md`).
- Bir kural ancak ikisini de maliyet sonrası ve ileri dönemde geçerse "katkı var" sayılır.

## Kurallar

1. **Tek seferde en fazla iki açık soru.** Her soru ön kayıtla açılır, hükümle kapanır. Yeni soru, açık sorulardan biri kapanmadan açılmaz.
2. **Ekonomik gerekçe zorunlu.** Ön kayıtta "bu kenar neden var ve neden hemen arbitrajla kapanmaz?" sorusu bir paragrafla cevaplanır. Cevapsız kalıp taraması yapılmaz.
3. **Ufuk en az 10 işlem günü**, maliyet dahil (gidiş-dönüş %0,25), nakit getirisi kıyasın içinde.
4. **Kontrol zorunlu:** plasebo (zaman kaydırma) ve eşleştirilmiş kontrol (benzer momentum/oynaklık). Plasebo gerçek sonuca yakınsa hüküm GEÇTİ olamaz.
5. **Geçmiş veri keşiftir, ileri dönem hükümdür.** Daha önce görülmüş veride çıkan her sonuç ileri dönemde (ön kayıtta yazılı süre) doğrulanmadan kullanılmaz.
6. **Öldürme kuralı:** İleri dönemde KENAR_YOK alan fikir kapatılır; aynı fikrin parametre değiştirilmiş hali yeni soru sayılmaz, açılmaz.
7. **Dondurma:** Portföy kıyası (P2) hüküm verene kadar yeni alarm türü, yeni Pine sinyali ve yeni brifing altyapısı eklenmez. Hata düzeltmeleri ve veri bakımı serbesttir.
8. **Giriş alarmları "yalnız bilgi" statüsündedir.** İşlem kararı için kullanılmaları portföy kıyasının KATKI_VAR hükmüne bağlıdır.
9. **Gerçek sonuç ölçülür.** Pozisyon kaydı (`data/portfoy.json`, `islem_gunlugu.json`) en az haftada bir güncellenir (kurul K1). Aylık gerçekleşen getiri nakit ve P1 ile karşılaştırılır.

## Açık sorular

| # | Soru | Ön kayıt | Hüküm ne zaman |
|---|---|---|---|
| 1 | Alarm sistemi portföy düzeyinde P1'i geçiyor mu? | `ON_KAYIT_PORTFOY_KIYAS.md` | Onaydan ≥ 120 işlem günü sonra |
| 2 | H10c'nin kenarı zamanlama mı, hisse özelliği mi? | `ON_KAYIT_H10D.md` | Aşama 1 ilk çalışmada; Aşama 2 ≥ 60 rapor günü |

## Sıradaki aday sorular (sırayla; açık soru kapanınca biri açılır)

1. **Makro rejim filtresi P1'i iyileştirir mi?** Gerekçe: bu evrende hareketi makro sürüklüyor. Aday göstergeler: ağırlıklı fonlama maliyeti − politika faizi farkı, TL tahvil 2 yıllık faizin 20 günlük değişimi, kurdaki sıçrama, yabancı haftalık hisse akımı. Soru, P1'in nakit/XU030 ağırlığını iyileştirip iyileştirmediğidir; hisse seçimi değil.
2. **Analist hedef revizyon genişliği** (`data/analist_hedef/revizyon.md`; ilk 21 günlük karşılaştırma Aralık sonunda). Gerekçe: revizyonlar yavaş yayılır, birden çok kurumun aynı yöndeki revizyonu bilgi taşır.
3. **Bilanço sonrası fiyat kayması** (H4 ZAYIF çıkmıştı). Yalnız yeni ve ekonomik gerekçeli bir tasarımla (sürpriz ölçüsü, 20 günlük ufuk) açılabilir.

## Sadeleştirme önerisi (Altuğ kararı)

Günde üç brifing yerine bir brifing (sabah) ve yalnız olay bildirimleri (KAP kritik kurum bildirimi, TCMB kararı, stop ihlali). Kazanılan süre açık sorulara ayrılır.
