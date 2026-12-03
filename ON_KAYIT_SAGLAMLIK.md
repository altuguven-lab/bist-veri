# ÖN KAYIT: P5/P6 sağlamlık çalışması — hayatta kalma, büyüklük, likidite, temettü, çoklu test (keşif, TASLAK)

**Kayıt tarihi:** Bu satırın ONAYLANDI olarak `main`'e commit edildiği commit'in tarihi. Taslak 03.12.2026.
**Uygulayan betik:** `geriye_saglamlik.py` (iş akışı: "Geriye Saglamlik", yalnız elle)
**Durum:** ONAYLANDI. Onay için bu satır `**Durum:** ONAYLANDI` yapılıp `main`'e commit edilir. İş akışı yalnız onaylıysa çalışır.

Bu belge salt ölçüm tasarımıdır. Yatırım tavsiyesi değildir. **P5/P6 kurallarını değiştirmez** (`ON_KAYIT_TEST_PORTFOYLERI.md`); yalnız gerçek para kararına bilgi verir.

## Soru

P5 ve P6'nın 03.12 geriye dönük testindeki seçim üstünlüğü (plasebo p ≤ 0,001), aşağıdaki iyimserlik kaynakları ayıklanınca da duruyor mu?

## Yöntem (hepsi %100 hisse sürümleri; yalnız seçim ölçülür; aylık; 30.06.2021 → son tamamlanmış ay)

| Kod | Ayıklanan | Nasıl |
|---|---|---|
| A | **Hayatta kalma** | Her ay sonu yalnız o günün BIST 100 üyeleri (`data/endeks_uyelik/donemsel.json`, 2016'dan). Geçmiş üyelerin mali tabloları iş akışında İş Yatırım'dan çekilir (`temel_veri_topla.py`, `EVREN=LISTE`); bu dosyalar commit edilmez. Fiyatı ya da mali verisi bulunamayan geçmiş üye sayısı raporlanır (kalan hayatta kalma yanlılığı). Karşılaştırma: bugünkü üyelerle aynı kural (P6_sabit). |
| B | **Büyüklük** | Plasebo her seçilen hisse yerine aynı ay, aynı büyüklük beşlisinden (piyasa değeri, uygun evren içinde) rastgele hisse seçer. 1.000 simülasyon. |
| C | **Faktör maruziyeti** | Aylık (P6 − evren eşit ağırlıklı) = α + β·piyasa + s·SMB + h·HML; SMB küçük−büyük üçte bir, HML yüksek−düşük defter/piyasa üçte bir, nokta-zaman evrende eşit ağırlıklı. Newey-West (2 gecikme) t. |
| D | **Likidite** | Aynı kural yalnız evrenin son 20 gün işlem hacmine göre üst %50 ve üst %25'inde; plasebo da aynı likit alt kümeden. |
| E | **Temettü** | Aynı seçimler temettü düzeltmeli fiyatla. |
| F | **Sağlamlık** | 5 ve 15 hisse; üç ayda bir dengeleme; en iyi 3 ay çıkarılınca ortalama; 3 aylık blok bootstrap %95 aralığı (2.000). |
| G | **Çoklu test** | Şişirilmiş getiri/risk oranı (Bailey ve López de Prado 2014, Deflated Sharpe Ratio), aylık fazla getiri üzerinden. **Deneme sayısı 40** (P3, P3-E100, P5, P6, P7, P8, H1–H17 ve risk testleri; muhafazakâr). |

Uygunluk ve seçim kuralları `test_portfoyleri.py` ile aynıdır (geçmişte mutlak 50 milyon TL hacim şartı yerine D'deki göreli likidite kullanılır). Düz plasebo her ay yalnız o ayın uygun evreninden seçer.

## Yorum kuralları (önceden yazıldı; bağlayıcı değil)

| Şart | Eşik |
|---|---|
| 1 | A: nokta-zaman evrende P6 düz plasebo p < 0,05 |
| 2 | B: büyüklük eşleşmeli plasebo p < 0,05 |
| 3 | C: α t > 2,0 |
| 4 | D: likit üst %50'de düz plasebo p < 0,10 |
| 5 | G: DSR > 0,95 |

- **SAĞLAM:** beşi birden. P6 seçimi gerçek parayla kullanılırken kanıt "güçlü" sayılır.
- **KISMEN:** 3–4 şart. Kullanılırsa pozisyonlar küçük tutulur ve ileri dönem sonucu beklenir.
- **ZAYIF:** 0–2 şart. Üstünlük büyük olasılıkla hayatta kalma, büyüklük ya da likidite kaynaklıdır; gerçek parayla P6 seçimi yerine endeks benzeri sepet (P1) ya da nakit tercih edilir.
- P5 için aynı tablo raporlanır, karar P6'ya göre yazılır.
- Sonuç ne olursa olsun P5/P6 ileri dönem ölçümü değişmez.

## Bilinen zayıflıklar

- Yahoo'da işlem görmekten çıkmış ya da kodu değişmiş hisselerin fiyatı olmayabilir; İş Yatırım'da eski şirketlerin tablosu eksik olabilir. Kalan kapsama raporlanır.
- Mali tablolar sonradan düzeltilmiş (özellikle enflasyon muhasebesi geçişi) değerler olabilir; "ilk açıklanan" veri yok.
- Faktörler aynı evrenden ve basit üçte bir ayrımıyla kurulur; akademik faktör setleriyle birebir aynı değildir.
- 66 ay kısa; iki çok farklı faiz rejimi var.
