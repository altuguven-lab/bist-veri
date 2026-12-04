# ÖN KAYIT: Manipülasyon duyarlılığı — fon soruşturması ve SPK yaptırımlarıyla anılan hisselerin geriye testlere etkisi (keşif, TASLAK)

**Kayıt tarihi:** Bu satırın ONAYLANDI olarak `main`'e commit edildiği commit'in tarihi. Taslak 04.12.2026.
**Uygulayan betik:** `manipulasyon_duyarlilik.py` (iş akışı: "Manipulasyon Duyarlilik", yalnız elle). Veri: `spk_arsiv.py` (iş akışı: "SPK Arsiv"), önce o çalıştırılır.
**Durum:** TASLAK. Onay için bu satır `**Durum:** ONAYLANDI` yapılıp `main`'e commit edilir.

Salt ölçüm, keşif. Tavsiye değildir. **Hiçbir portföy kuralını değiştirmez**. Yeni seçim kuralı değildir; mevcut kuralların evren tanımına duyarlılığını ölçer. Bu yüzden deneme defterinde 0 deneme olarak kayıtlıdır.

## Soru

Aşamalı testte P5, P6 ve F1–F3 bugünkü kapsam dışı ve fon krizi listelerini 2016'dan beri her aya uyguladı; bu geriye dönük bilgi kullanımıdır. P3'te ise hiç filtre yoktu ve ASTOR, PEKGY, ANELE seçildi. SPK yaptırımlarıyla anılan diğer hisseler hiç ayıklanmadı. Bu tercihler sonuçları değiştiriyor mu?

## Veri

- `spk_arsiv.py`, SPK bülten PDF'lerini 2016'dan bugüne okur (robots.txt'ye uyar, istekler arasında 1 sn bekler).
- Bölüm başlığına göre "işlem yasağı", "tedbir" ve "suç duyurusu" bölümlerinde parantez içinde geçen borsa kodlarını tarihleriyle kaydeder.
- Metin ve kişi adı saklanmaz.
- Bültende adı geçmek hüküm değildir. İşlem yasaklarının çoğu kişiler hakkındadır; kod, işlemin yapıldığı paydır.

## Varyantlar (her ay sonu)

| Varyant | P5, P6, F1 evreni | P3 |
|---|---|---|
| TEMEL | İki liste bütün tarihlerde hariç (aşamalı testteki gibi) | Filtresiz |
| A_LISTESIZ | Liste yok; hisseler endekste oldukları aylarda evrende | Filtresiz |
| B_SPK_NOKTA | Liste yok; SPK yaptırım bölümünde ilk geçtiği tarihten **sonra** hariç (o gün bilinen) | Aynı hariç |
| C_SPK_HEPSI | 2016–2026'da yaptırım bölümünde geçen her kod + iki liste bütün tarihlerde hariç (geriye dönük bilginin üst sınırı) | Aynı hariç |

- **Dönemler:** 2021-06 → 2026-11 ve 2016-06 → 2021-06. Aşamalı testin yöntemi aynen kullanılır.
- **Ölçüler:** nakde göre fark (P6 ve P5 tam ve sistem, F1, P3_E30 tam ve sistem, P3_E100, eşit ağırlıklı evren); P6 tam − evren (aylık NW t); P6 tam − XU030 (günlük NW t); P6 tam düz plasebo (500); seçimlere giren işaretli hisseler.

## Yorum kuralı (önceden yazıldı; bağlayıcı değil)

Bir varyant TEMEL'e göre **DUYARLI** sayılır, eğer şunlardan biri olursa:
- P6 sistem, P3_E30 sistem ya da P6 tam için nakde göre fark en az 5 puan değişiyor;
- P6 − evren t sınıfı değişiyor (> 1,65 olup olmama);
- P6 plasebo sınıfı değişiyor (p < 0,05 olup olmama).

Hiçbir varyantta bunlar olmazsa genel karar **SONUÇ_DEĞİŞMEZ**.

C − B farkı, geriye dönük bilginin sonuçları ne kadar iyi gösterdiğinin ölçüsüdür.

## Bilinen zayıflıklar

- 2016–2019 bültenlerinde biçim farklı olabilir. Kod parantez içinde yazılmamışsa ya da PDF metni okunamazsa kaçırılır. Okunamayan bülten sayısı `data/spk_tedbir/yaptirim.json` içinde raporlanır.
- Bilinen kod kümesi endeks üyelik geçmişi, bugünkü BIST 100 ve son 90 günün KAP arşivinden oluşur. Bunların dışında kalan kodu değişmiş ya da borsadan çıkmış şirketler kaçabilir.
- Bölüm başlığı birden fazla karar türü sayıyorsa (birleşik etiket) kod yine dahil edilir.
- Yahoo'da fiyatı olmayan hisseler bütün varyantlarda evren dışıdır (hayatta kalma yanlılığı); bu çalışma bunu ölçmez.
