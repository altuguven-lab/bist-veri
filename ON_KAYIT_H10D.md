# ÖN KAYIT: H10d–H10e — H10c'nin zamanlama mı, hisse özelliği mi olduğu (ONAYLANDI)

**Kayıt tarihi:** Bu satırın ONAYLANDI olarak `main`'e commit edildiği commit'in tarihi (Altuğ onayı, 03.12.2026). Taslak 01.12.2026'da yazıldı.
**Uygulayan betik:** `h10d_eslestirilmis.py`
**Durum:** ONAYLANDI. Onay için bu satır `**Durum:** ONAYLANDI` yapılıp `main`'e commit edilir; o commit'in tarihi **kayıt tarihidir** ve ileri dönem onun ertesi günü başlar. İş akışı Durum ONAYLANDI değilse çalışmaz. Betik ancak bu dosya `main` dalına commit edildikten sonra çalıştırılır. Betik her çalışmada bu dosyanın SHA-256 parmak izini sonuca yazar ve `data/h10d/deneme_kaydi.json`'a ekler.

Bu belge salt ölçüm tasarımıdır. Yatırım tavsiyesi değildir. Pine koduna dokunmaz.

## Neden

H10c (03.11.2026) GEÇTİ aldı: yabancı payı en uzun süredir kesintisiz artan 5 hisse, 10 işlem gününde BIST 100 eşit ağırlıklı ortalamasını ortalama +%1,22 geçti (t 3,38, örneklem dışı +%1,05). Ancak aynı hisselerin giriş günü 63 işlem günü geriye kaydırılınca (plasebo) sonuç **daha yüksek** çıktı: +%1,44, t 4,04. H10 ön kaydı plasebo şüphesini yalnız H10a ve H10b için tanımlamıştı; H10c için tanımlamamıştı.

Bu tablo iki açıklamayla uyumludur:

1. **Zamanlama:** "Kesintisiz artış" haberi, sonraki 10 günü öngörür.
2. **Hisse özelliği:** Bu listeye giren hisseler zaten her dönemde kıyası geçen türden hisselerdir (küçük/orta ölçek, yüksek momentum, yüksek oynaklık). Sinyalin zamanı bilgi taşımaz.

İkinci açıklama doğruysa H10c bir alım sinyali değil, bir hisse sepeti tanımıdır ve "rapor günü al" kuralı ek değer üretmez. Bu ön kayıt iki açıklamayı ayırmak için tasarlandı.

## Önemli sınırlılık: veri daha önce görüldü

2021–2026 verisi H10 çalışmasında kullanıldı ve sonucu biliniyor. Bu yüzden geçmiş veri üzerindeki sonuç **yeniden analizdir** (Aşama 1); bağımsız bir doğrulama değildir. Bağlayıcı hüküm yalnız **ileri dönemde** (Aşama 2) verilir.

## İddialar

- **H10d (birincil, aynı hisse kontrolü):** SÜREKLİ listesindeki bir hissenin olaydan sonraki 10 günlük fazla getirisi, **aynı hissenin** olaydan önceki iki dönemdeki 10 günlük fazla getirisinin ortalamasını geçer.
  - Fazla getiri = hisse getirisi − o pencerenin BIST 100 eşit ağırlıklı kıyası (H10 tanımı).
  - Kontrol pencereleri: giriş gününden 63 ve 126 işlem günü önce başlayan 10 günlük pencereler. İkisi de giriş anında bilinen geçmiştir; ileriye bakış yoktur.
  - Soru: "Bu hisse zaten hep böyle mi gidiyor, yoksa olay sonrası farklı mı?"
- **H10e (birincil, eşleştirilmiş kontrol):** SÜREKLİ listesindeki her hisse, aynı gün olay listesinde olmayan, benzer özellikli 3 hisseyle eşleştirilir. Olay hissesinin 10 günlük getirisi, eşlerinin ortalamasını geçer.
  - Eşleştirme ölçütleri: giriş gününden önceki son 63 işlem gününün getirisi (momentum) ve aynı dönemin günlük getiri standart sapması (oynaklık).
  - Eşleştirme havuzu: H10'daki sembol kümesi (arşivde herhangi bir gün ARTAN, AZALAN ya da SÜREKLİ listesinde görünen hisseler ∪ dönemsel BIST 100 üyeleri). O günün olay hisseleri ve `config/kapsam_disi.txt` hariçtir.
  - Mesafe: iki ölçütün o günkü havuzdaki kesitsel z-puanları arasındaki Öklid mesafesi; en yakın 3 hisse. Eş adayının iki ölçütü de tanımlı olmalıdır.
  - Soru: "Benzer momentum ve oynaklıktaki başka hisselerden daha iyi mi?"
- **H10f (bilgi, hüküm vermez):** H10e − %0,25 gidiş-dönüş maliyeti. Uygulanabilirlik göstergesidir.

## Zamanlama ve veri

H10 ön kaydıyla aynıdır: giriş R günü açılışı (yayın 06:55 UTC'den önceyse) ya da sonraki ilk işlem günü açılışı; çıkış giriş günü dahil 10. işlem günü kapanışı. Fiyat `h_testleri.panel_kur` (yfinance, `auto_adjust=False`, bedelsiz düzeltmeli). Olaylar `data/yabanci_oran_arsiv.json`, `ayristi: true`. Kıyas `data/endeks_uyelik/donemsel.json`.

## Ölçüm ve istatistik

- **Gün değeri:** O rapor gününde SÜREKLİ hisselerinin (fiyatı ve kontrolü olanlar) farklarının ortalaması. En az 1 hisse gerekir.
- **İstatistik:** Newey-West t, gecikme 10 (`h_testleri.newey_west`).
- **Dönemler:** Örneklem içi R < 2024-01-01, örneklem dışı R ≥ 2024-01-01 (Aşama 1 için yalnız rapor edilir).

## Aşama 1 — geçmiş veri (yeniden analiz)

| Test | GEÇTİ şartı |
|---|---|
| H10d | Ortalama > 0, **t > 2,58**, örneklem dışı ortalama > 0, en az 200 gün |
| H10e | Ortalama > 0, **t > 2,58**, örneklem dışı ortalama > 0, en az 200 gün |

- **ZAYIF:** işaret doğru, t 1,65–2,58. **TERS:** t < −2,58. **KENAR_YOK:** diğer. **VERI_YETERSIZ:** 200'den az gün.
- **Yorum kuralı:** H10d ve H10e ikisi de KENAR_YOK ya da TERS ise H10c'nin kenarı **hisse özelliğidir**; "rapor günü al" kuralı geçerli sayılmaz ve Aşama 2 başlatılmaz.

## Aşama 2 — ileri dönem (bağlayıcı)

- Yalnız Aşama 1'de H10d **ve** H10e en az ZAYIF ise başlar.
- Olaylar: bu dosyanın `main`'e commit edildiği günden sonraki rapor günleri (R > commit tarihi).
- Ölçüm aynıdır. En az **60 rapor günü** birikince hüküm verilir (yaklaşık 3 ay).
- **GEÇTİ:** H10e ortalaması > 0 ve t > 1,65 (tek yönlü %5; küçük örneklem nedeniyle). H10f (maliyet sonrası) ortalaması > 0 olmalıdır.
- Ara bakış aylık yapılır, hüküm vermez; erken durdurma yoktur.

## Kontroller

- **Pozitif kontrol:** Olay hisselerinin getirisine yapay +%3 eklenir; yöntem H10d ve H10e'de GEÇTİ bulmalıdır.
- **Eşleştirme kalitesi:** Olay hisseleri ile eşlerinin momentum ve oynaklık ortalamaları ve z-puanı farkları raporlanır. Ortalama mutlak z farkı 0,5'ten büyükse eşleştirme zayıf sayılır ve H10e hükmünün yanına "eşleştirme zayıf" yazılır.
- **Tavan şüphesi:** Giriş açılışı önceki kapanışın %9,5 üstünde olan olay sayısı raporlanır.

## Karar kuralı (ön kayıt dışı, bilgi için)

H10 ailesinin hiçbir sonucu otomatik işlem üretmez. Aşama 2 GEÇTİ olursa yalnız "H10c gölge portföyü" (izleme) önerilir; gerçek işlem kararı Altuğ'undur.

## Raporlanacaklar

Gün ve olay sayısı, fiyat ve kontrol kapsaması; H10d, H10e, H10f ortalama ve t; örneklem içi/dışı; yıllar; pozitif kontrol; eşleştirme kalitesi; tavan şüphesi; en büyük 5 katkı.
