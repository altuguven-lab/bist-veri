# Ön kayıt: Trendi yukarı ve bilançosu güçlü hisseyi al, trend bozulana kadar tut (TREND_BILANCO)

**Durum: ONAYLANDI 30.12.2026** — Altuğ'un 30.12 "hazırla" talimatı üzerine yazıldı; bu dosyayı ve çerçevedeki Ek 30.12-T'yi `main`'e yüklemesiyle yürürlüğe girer. Betik (`trend_bilanco.py`) bu satır olmadan çalışmaz.

Hazırlayan: Claude, 30.12.2026 (paket214). Gözlem amaçlıdır, tavsiye değildir.

## Soru
Altuğ, 30.12: "Çok sayıda yükseliş trendine giren kurumsal iyi hisse olmasına karşın ne onları yakalayabiliyoruz ne de düşüş trendlerini." Kârı artan ve uzun vadeli trendi yukarı hisseyi alıp ikisinden biri bozulana kadar tutmak, aynı hisse oranıyla eşit ağırlıklı BIST 100'ü ve nakdi maliyet sonrası geçiyor mu?

## Ekonomik gerekçe (kural 2)
Kâr haberleri fiyata yavaş yansıyabilir; yatırımcılar yeni bilgiye önce az tepki verir. Uzun ortalamanın altındaki hisseden uzak durmak, kötü haberin sürdüğü dönemleri dışarıda bırakır. Karşı görüş: ortalamanın altına inince satmak dipte satıp yukarıda geri almaya yol açar (testere); enflasyonist piyasada nominal trend çoğu zaman yukarıdır ve az bilgi taşır.

## Daha önce görülenler (açıkça)
**Görülmemiş dönem yoktur.** Bileşenler iki dönemde de ölçüldü; bu kuralın kendisi ölçülmedi.
- Yalnız bilanço (P5, %100 hisse): 2016–21 yıllık %39,5 (eşit ağırlıklı evren 28,3; XU030 9,3; nakit 16,1). 2021–26 yıllık %43,9 (evren 35,8; XU030 51,7; nakit 36,6).
- H6: bilanço sürprizi 2024–26'da ayda +1,18 (t 2,37); fiyat momentumu tek başına +0,20 (t 0,41).
- R3c: sabit yüzde stop pahalı. A4: oynaklığa göre stop kuyruk riskini azalttı.
- 11.08–29.12.2026 alarm incelemesi: erken çıkış ve düşen hissede tekrarlanan al alarmı. Bu fikir oradan doğdu.

Bu yüzden en iyi sonuç bile yalnız "ileriye dönük ölçmeye değer" demektir.

## Kural (değişmez; ayar taraması yok)
| | |
|---|---|
| Evren | Ay sonunda gerçek BIST 100 üyesi (kural 13), P5 uygunluk şartları (özkaynak > 0, bilançosu var, kapsam dışı değil) |
| Bilanço ölçüsü S | (Yıl içi net kâr − geçen yılın aynı dönemi) / geçen yılın özkaynağı; yalnız o gün KAP'ta açıklanmış bilanço |
| Trend | Kapanış > 200 günlük basit ortalama (200 gözlem yoksa trend yok sayılır) |
| AL | S sıralamasında ilk %30, S > 0 ve trend yukarı; en yüksek S'den başlayarak boş yer dolana kadar |
| TUT | Trend yukarı ve S sıralamada üst yarıda olduğu sürece. Zarar kes, kâr al ve süre sınırı **yok** |
| SAT | Trend aşağı döndü ya da S alt yarıya indi ya da hisse evrenden çıktı |
| Portföy | En fazla 10 hisse, her biri %10; dolmayan yer nakitte. Sektör sınırları P5 ile aynı (sektörde 2, banka + holding 4) |
| Zaman | Karar ay sonunda, işlem ertesi iş günü açılışında |
| Maliyet | Tek yön %0,125 (gidiş-dönüş %0,25) |

200 gün, %30 ve üst yarı yaygın yuvarlak değerlerdir; veride denenmedi, sonuçtan sonra değiştirilmez.

## Dönemler
- **2016:** seçimler 30.06.2016 – 31.05.2021. **2021:** seçimler 30.06.2021 – 30.11.2026; ölçüm en geç 31.12.2026 kapanışında biter.
- Aylık farklar iki dönemde ayrı hesaplanır; hüküm birleşik seriden ve iki dönemin işaretinden verilir.

## Ölçü ve hüküm
- **Seçim farkı:** portföy − aynı ay aynı hisse oranıyla eşit ağırlıklı evren. **Nakit farkı:** portföy − tam nakit. Aylık; t Newey-West (gecikme 3).
- **Plasebo:** her hisseye başka bir hissenin bilanço geçmişi verilir; trend kuralı, evren ve işlem düzeni aynı kalır; 1.000 tekrar. Bilançonun trendin üstüne bir şey ekleyip eklemediğini sınar.
- **Sharpe:** nakit üstü getiri / oynaklık, XU030 ile kıyas.

| Hüküm | Koşul |
|---|---|
| **TARIHSEL_TEYIT** | seçim t ≥ 1,96 **ve** nakit t ≥ 1,65 **ve** iki dönemde iki fark da > 0 **ve** plasebo p < 0,05 **ve** Sharpe > XU030 |
| **ZAYIF** | seçim t ≥ 1,65 ve iki dönemde iki fark da > 0, ama yukarıdaki koşullar tam değil |
| **TERS** | seçim t ≤ −1,96 |
| **VERI_YETERSIZ** | t hesaplanamıyor |
| **KENAR_YOK** | diğer |

## Bilgi satırları (hükme girmez)
- P5 (yalnız bilanço); her ay sıfırdan seçim (tutma kuralının katkısı); trendi yukarı bütün hisseler (trendin tek başına katkısı); eşit ağırlıklı evren; XU030.
- Ortalama hisse oranı, tutma süresi, yıllık devir, en büyük düşüş.

Üç deneme sayılır: kural, tutmadan sürümü, yalnız trend. P5 ve evren zaten defterdedir.

## Sonucun kullanımı
- Ölçüm **bir kez** yapılır. Bir dönemde bilanço kapsaması medyanı %80'in altındaysa, ayların %25'inden fazlası atlanıyorsa, hisselerin %10'undan fazlasının fiyatı yoksa ya da faiz serisi okunamazsa hiçbir sonuç yazılmaz ve hak harcanmaz.
- TARIHSEL_TEYIT: canlı kural değildir (kural 5, 11). Yalnız ayrı ön kayıtlı, gerçek emirsiz bir **gölge portföye** aday olur.
- Diğer hükümler: fikir kapanır; ortalama uzunluğu, eşik ya da hisse sayısı değiştirilerek yeniden açılmaz (kural 6).
- Yeni alarm, Pine değişikliği, portföy ağırlığı ve brifing satırı üretmez (kural 7).

## Bilinen sınırlar
- Mali tablolar bugünkü hâliyle çekilir; enflasyon muhasebesi geçmiş dönemleri değiştirmiş olabilir.
- Fiyatlar bölünme düzeltmelidir, temettü içermez; portföy, evren ve endeks aynı durumdadır, nakit kıyası bu yüzden portföyün aleyhinedir.
- Fiyatı bulunamayan eski üyeler dışarıda kalır (2016 döneminde önceki ölçümde 162 hissenin 9'u); bu, sonucu olduğundan iyi gösterebilir.
- Sektör, kapsam dışı ve fon krizi listeleri bugünküdür ve geçmişe uygulanır.
- 2016 döneminin ilk ayında 200 günlük ortalama ancak hesaplanabilir (fiyat verisi 09.2015'te başlar).
