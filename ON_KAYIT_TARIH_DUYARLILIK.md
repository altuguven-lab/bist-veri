# Ölçüt: Bilanço tarihi duyarlılığı (TARIH_DUYARLILIK)

**Durum: ONAYLANDI 31.12.2026** — Altuğ'un 31.12 "hazırla" talimatı üzerine yazıldı; bu dosyayı `main`'e yüklemesiyle yürürlüğe girer. Betik (`tarih_duyarlilik.py`) bu satır olmadan çalışmaz.

Hazırlayan: Claude, 31.12.2026 (paket215). **Yeni strateji ya da yeni soru değildir**; P5 ve P6'nın geçmiş sonuçlarına hata payı koyar.

## Sorun
Geçmiş testler bir bilançoyu, KAP'ta açıklandığı günden sonra kullanır. KAP tarihi bilinmiyorsa dönem sonuna sabit gecikme eklenir (3. ay 60, 6. ay 70, 9. ay 60, yıl sonu 80 gün). KAP tarihi listesi 2020 sonunda başlıyor; 2016–2020'de hiç tarih yok. 31.12 sayımında gerçek tarihi bilinen 2.195 bilançonun %10'u sabit gecikmeden **geç** açıklanmıştı. Bu bilançolar test sırasında açıklanmadan önce kullanılmış olabilir.

## Senaryolar
Seçim kuralları, evren, fiyat, maliyet ve dönemler P5/P6 ile aynıdır (%100 hisse, tek yön %0,125). Yalnız KAP tarihi **olmayan** bilançoların tarihi değişir.

| Senaryo | Eksik tarih |
|---|---|
| MEVCUT | Sabit gecikme (bugüne kadarki testler) |
| GERCEKCI | Her hisseye, tarihi bilinen rastgele bir hissenin gerçek gecikme geçmişi verilir; 60 çekiliş, tohum sabit |
| KOTUMSER | Gerçek gecikmelerin %95'lik değeri |
| KAP_YOK | Yalnız 2021 dönemi: bilinen tarihler de silinir. Sabit gecikmenin gerçek tarihlere göre yanılgısını gösterir |

- 2020 ve öncesi için 2021–2022 gecikmeleri kullanılır; 2023–2024'teki enflasyon muhasebesi ek süreleri eski yıllara taşınmaz.
- Özel hesap dönemli şirketler (bir gecikmesi 150 günü aşan) gecikme kaynağı olmaz.

## Etiket (evrene göre yıllık puan farkı üzerinden, dönem dönem)

| Etiket | Koşul |
|---|---|
| **DAYANIKLI** | GERCEKCI medyan ≥ MEVCUT farkın %75'i **ve** %5'lik değer > 0 |
| **DUYARLI** | medyan > 0, ama yukarıdaki koşul tam değil |
| **ERIYOR** | medyan ≤ 0 |
| **KENAR_ZATEN_YOK** | MEVCUT fark ≤ 0 |

## Sonucun kullanımı
- Bir kez çalışır. Veri yetersizse sonuç yazılmaz.
- Hiçbir hükmü, P5/P6 kuralını ya da ileri kayıtlarını değiştirmez. İleri kayıtlar gerçek zamanlı veriyle tutulduğu için bu sorundan etkilenmez.
- DUYARLI ya da ERIYOR çıkarsa 2016–2021 P5/P6 rakamları bundan sonra yalnız bu aralıkla birlikte anılır.
- Sabit gecikme varsayımı bu ölçümle değiştirilmez; değişiklik ayrı karar ister.

## Bilinen sınırlar
- Tarihi bilinen hisseler ağırlıkla bugünün üyeleridir. Endeksten çıkmış şirketler daha geç açıklıyor olabilir; GERCEKCI bu yüzden iyimser kalabilir, KOTUMSER üst sınıra yakındır.
- Mali tabloların sonradan düzeltilmiş olması burada ölçülmez.
