# Ön kayıt eki: Çıkış ailesi — portföy çıkış kuralları (EK-1)

**Durum:** TASLAK — 09.12.2026, paket101. Onay için bu satırın başı `**Durum:** ONAYLANDI.` yapılıp `main`'e commit edilir; o commit'in tarihi kayıt tarihidir, ileri dönem ertesi gün başlar.
**Ana ön kayıt:** `ON_KAYIT_CIKIS.md` (ONAYLANDI 09.12; IRE kohortu). Bu ek onu değiştirmez; ayrı dosyadır, çünkü onaylı ön kaydın içeriği (ve SHA'sı) sonradan değişmemelidir.
**Aile ve yuva:** CIKIS ailesi, araştırma çerçevesi kural 1'deki yuva 2. Defterde `CIKIS_EK1` satırıyla izlenir; ailenin toplamı 3 + 2 = **5 deneme** olur (aile içi çoklu test buna göre).
**Uygulayan betik:** `cikis_kurallari.py`. Betik bu dosyanın SHA-256'sını sonuca yazar.

Salt ölçümdür; yatırım tavsiyesi değildir. Pine koduna dokunmaz, emir üretmez.

## Soru

P3 faktör portföyünde (ve ikincil P3_E100'de) aylık dengeleme arasında tutulan bir hisse aşağıdaki kurallardan birini tetiklediğinde, o hisseyi satıp nakitte beklemek, aynı portföyde tutulmaya devam eden hisselere göre sonraki 10 işlem gününde daha iyi mi?

## Kurallar (sabit; parametre araması yok)

| Kod | Kural | Ekonomik gerekçe |
|---|---|---|
| **GG10** | Hissenin, dengeleme girişinden bu yana XU100'e göre getirisi bir gün kapanışında **−%10 veya daha kötü**. Bir dengeleme döngüsünde hisse başına bir kez tetiklenir. | Seçimi yapan faktörlerin göremediği hisseye özgü kötü haber fiyata yansımış olabilir. Ancak BIST'te momentum zayıf, kısa vadeli ters dönüş güçlü (Atılgan ve Günaydın). Kaminski ve Lo'ya göre stop kuralları ancak momentum varsa değer katar. **Önsel beklenti zayıf**; sorunun cevabı buna rağmen portföy riski için gereklidir. |
| **KAP_RISK** | Hisse için KAP'ta konu (`subject`) ya da özet (`summary`) alanında şu ifadelerden biri geçen bir bildirim: "Aleyhine Dava", "Temerrüt", "Konkordato", "İflas", "Yakın İzleme", "İşlem Sırası Durdur", "Tedbir", "İdari Para Ceza", "Vergi İnceleme". Bildirim seans içindeyse o gün, seans sonrasındaysa ertesi işlem günü sayılır. Döngüde hisse başına bir kez. "Pay Bazında Devre Kesici" bildirimleri iki yönlü olduğu için girmez. | Hukuki, finansal sıkıntı ya da düzenleyici risk olayları bilgi içerir ve yavaş fiyatlanabilir. Liste veriye bakılmadan, olayın türünden seçildi. Olay seyrek beklenir. |

**Kapsam dışı (gerekçeli):**
- **Zaman stopu (20/40 gün):** P3 her ay dengelenir (yaklaşık 21 işlem günü). 20 günlük stop dengelemeyle örtüşür; 40 günlük stop hiç tetiklenmez.
- **Bilanço kötüleşmesi:** Depoda nokta-zaman finansal tablo serisi yok. Veri altyapısı kurulunca ayrı bir ekle açılır.

## Ölçüm

- **Pozisyonlar:** `data/faktor_portfoy/secim_gecmisi.json` (P3) ve `secim_gecmisi_e100.json` (P3_E100) kayıtları. Döngü, seçim kaydının fiyat tarihinden sonraki ilk işlem günü açılışından bir sonraki seçim kaydının fiyat tarihine kadar sürer.
- **Fiyatlar:** 15 dakikalık bar arşivi (`data/arsiv/intraday15`), işlem yapılabilir barlar.
- **Çıkış zamanı:** Tetikleme günü kapanışından sonraki ilk seansın ilk işlem barının açılışı. KAP_RISK seans içindeyse, bildirim zamanından sonra açılan ilk bar. Giriş kuralı `ON_KAYIT_CIKIS.md` ile aynıdır.
- **Değer (H = 10 işlem günü; H = 3, H = 20 ve "dengelemeye kadar" yalnız raporlanır):** nakit getirisi − hisse getirisi − %0,125.
- **Birincil istatistik (eşleştirilmiş kontrol):** olay değeri − kontrol ortalaması.
  - Kontrol: aynı gün, aynı portföyde tutulan ve o döngüde kuralı tetiklememiş diğer hisselerin aynı çıkış zamanı ve aynı ufuktaki değeridir.
  - Kontrol yoksa olay sayılmaz.
- **Plasebo:**
  - Aynı hissenin aynı döngüde tetiklemeden en az 3 işlem günü önceki günleri arasından en çok 10 gün seçilir; aynı fark hesaplanır. Rastgele seçim tohumu 91'dir.
  - Plasebo p: plasebo farklarından her olay için birinin rastgele seçilip ortalamanın alınması 10.000 kez tekrarlanır. p, gerçek ortalamaya eşit ya da büyük çıkan tekrarların oranıdır.
- **Belirsizlik:** gün kümeli t ve hafta blok bootstrap (10.000 tekrar, tohum 91).

## Hüküm (kural başına; P3 ve P3_E100 olayları birlikte, portföy ayrımı raporlanır)

| Hüküm | Koşul |
|---|---|
| **GEÇTİ** | ortalama fark > 0, gün kümeli t > 2,58, plasebo p < 0,05 ve hafta bootstrap %95 alt sınırı > 0 |
| **ZAYIF** | işaret doğru, t 1,65 ile 2,58 arasında |
| **TERS** | t < −2,58 |
| **KENAR_YOK** | diğer durumlar |
| **VERI_YETERSIZ** | 250 işlem gününde ≥ 40 olgun olay ve ≥ 20 farklı seans sağlanmadıysa |

- **Hüküm zamanı:** asgari örneklem sağlanınca ya da 250 işlem günü dolunca (hangisi önce gelirse). Ara rapor hüküm değildir; erken durdurma yoktur.
- **Güç notu:** 20 hisselik iki portföyde olay seyrek beklenir. VERI_YETERSIZ olasılığı yüksektir ve bu "kural işe yaramıyor" anlamına gelmez.
- **Öldürme:** TERS ya da KENAR_YOK alan kural model portföylere eklenmez (kural 6).

## Bilinen zayıflıklar

- 15 dakikalık arşivde olmayan seçilmiş hisseler ölçülemez; sayıları raporlanır.
- KAP sözlüğü Türkçe ifade eşleşmesidir. Farklı yazımları kaçırabilir; bu yüzden eşleşmeyen ama benzer konu başlıkları raporda bilgi olarak listelenir, hükme girmez.
