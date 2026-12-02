# Model portföy (P3 kuralları) — 02.12.2026, sürüm 3 (momentum çıkarıldı)

`faktor_portfoy.py` kurallarının çıktısıdır. Kurallar ileri dönemde henüz test edilmedi. Yatırım tavsiyesi değildir; Claude yatırım
danışmanı değildir. Karar ve emir Altuğ'undur. Emir öncesi güncel fiyat TradeMaster panelinden alınır.

**Sürüm 3 değişikliği:** Seçim skoru yalnız kalite ve değerdir. Momentum, H8 (30.10) testinde kendi verimizde KENAR_YOK aldığı için
çıkarıldı (Altuğ kararı, 02.12). Önceki sürümle 7 hisse ortak; ASELS, ENJSA ve SAHOL çıktı; FROTO, TTKOM ve ALARK girdi.

## 1. Hisse oranı (makro kural) — değişmedi

| Girdi | Değer | Kaynak |
|---|---|---|
| Evren medyan kazanç getirisi (1/F/K, TL, son 12 ay) | %12,5 (29 hisse) | `temel_carpan.json` (30.11) |
| Ex-ante reel faiz | 14,82 puan | `makro_akim_reel.json` (TCMB EVDS) |
| Prim | −2,32 puan | hesap |
| Taban oran | 0,60 + 0,08 × (−2,32) = %41,4 | kural |
| XU030 oynaklığı | %27,1; hedef %25,1 → çarpan 0,926 | fiyat arşivi |
| **Hisse oranı** | **%38,4** | kural |

## 2. Seçim (kalite + değer; sektörde en fazla 2, banka + holding en fazla 4)

| Hisse | Sektör | Skor | Kalite | Değer | ROE USD % | Norm. F/K USD | Analist ort. hedefe potansiyel |
|---|---|---|---|---|---|---|---|
| VAKBN | Banka | 0,88 | 0,95 | 0,80 | 24,7 | 4,3 | %34,6 |
| AKBNK | Banka | 0,87 | 0,94 | 0,80 | 21,4 | 3,3 | %50,5 |
| TUPRS | Sanayi | 0,84 | 1,00 | 0,68 | 30,1 | 7,7 | %9,4 |
| THYAO | Ulaştırma | 0,80 | 0,59 | 1,00 | 15,5 | 1,7 | %43,1 |
| TOASO | Otomotiv | 0,79 | 0,98 | 0,59 | 29,3 | 5,4 | %60,5 |
| FROTO | Otomotiv | 0,68 | 0,62 | 0,73 | 18,9 | 2,5 | %85,0 |
| KCHOL | Holding | 0,64 | 0,72 | 0,56 | 8,8 | 5,4 | %66,8 |
| BIMAS | Perakende | 0,59 | 0,91 | 0,28 | 19,1 | 11,6 | %44,6 |
| TTKOM | İletişim | 0,59 | 0,53 | 0,66 | 10,6 | 4,7 | %70,7 |
| ALARK | Holding | 0,59 | 0,67 | 0,51 | 6,4 | 5,9 | (Yahoo'da konsensüs yok) |

- Banka sınırı (en fazla 2) yüzünden GARAN (0,86), ISCTR (0,73), YKBNK (0,71) ve HALKB (0,63) dışarıda kaldı.
- Analist potansiyeli medyanı (Yahoo ortalama hedefi, 01.12): seçilenler %50,5; önceki sürümde %43,8. Skora girmez, bilgi içindir.
- Değer verisi olmadığı için seçilemeyenler: TCELL, TRALT, OTKAR, PETKM.

## 3. 5.000.000 TL için dağılım (02.12 15:45 fiyatları, yuvarlak adet)

Fiyat: `data/bist_quotes.json` (Yahoo 15 dk bar, 02.12 15:45, birkaç dakika gecikmeli). Adet, hedef tutarın (≈192.000 TL) en yakın
yuvarlak katı (adım × fiyat hedefin %10'unu geçmeyecek en büyük adım: 50, 100, 250 ya da 500).

| Hisse | Fiyat (TL) | Adet | Tutar (TL) | Ağırlık |
|---|---|---|---|---|
| VAKBN | 30,76 | 6.000 | 184.560 | %3,69 |
| AKBNK | 60,75 | 3.250 | 197.438 | %3,95 |
| TUPRS | 351,75 | 550 | 193.463 | %3,87 |
| THYAO | 318,25 | 600 | 190.950 | %3,82 |
| TOASO | 247,90 | 750 | 185.925 | %3,72 |
| FROTO | 69,65 | 2.750 | 191.538 | %3,83 |
| KCHOL | 192,60 | 1.000 | 192.600 | %3,85 |
| BIMAS | 372,25 | 500 | 186.125 | %3,72 |
| TTKOM | 46,42 | 4.250 | 197.285 | %3,95 |
| ALARK | 109,60 | 1.800 | 197.280 | %3,95 |
| **Hisse toplamı** | | | **1.917.163** | **%38,3** |
| **Nakit (politika faizine yakın getirili araç)** | | | **3.082.838** | **%61,7** |

- Banka + holding: 4 hisse, portföyün %15,4'ü (sınır %40).
- **Koç grubu yoğunlaşması:** KCHOL, TOASO ve FROTO aynı grup; toplam %11,4 (hisse kısmının %30'u), aralarındaki korelasyon 0,59–0,67.
  Kurallar bunu engellemiyor (sektör sınırı grup bazlı değil); bilinçli kabul edilmeli.
- Likidite: en düşük işlem hacimli ALARK (son 10 gün ortalaması ≈263 mn TL/gün); emirler hacmin binde birinin altında.
- Alım maliyeti yaklaşık %0,125 (≈2.400 TL).

## 4. Risk görünümü (betimleyici, son 252 işlem günü)

- 10 hisselik eşit ağırlıklı sepetin yıllık oynaklığı %26,5 (XU030 %26,6); ortalama ikili korelasyon 0,45.
- Toplam portföyün tahmini yıllık oynaklığı yaklaşık %10.
- Sepetin son bir yılda en kötü günü −%5,9, en kötü 20 günü −%13,3, en büyük düşüşü −%21,9; portföy düzeyinde bunların yaklaşık %38'i.
- Sepetin son bir yıllık getirisi +%13,7 (XU030 +%17,0). Momentum çıktığı için geriye dönük görünüm artık yukarı yönlü taraflı değil;
  yine de geçmiş getiri ileri dönem için gösterge değildir.

## 5. Okumalar (depo, 26.11–02.12)

- **Bilanço:** 10 hissenin hepsinde son bilanço 2026/09.
- **Kurum hedefleri (son 7 gün):** AKBNK (İş 93, YKY 88, Phillip 93,95); VAKBN (İş 45, Phillip 48,7); TUPRS (Deniz 494, Tacirler 481,
  Gedik 501, Garanti BBVA 403,6 yukarı); THYAO (Garanti BBVA 536 yukarı); BIMAS (Garanti BBVA 596,1 yukarı); TOASO (Gedik 496,7).
  Tek rapor sinyal değildir; skora girmez.
- **KAP:** VAKBN'de SPK onaylı izahname bildirimleri (borçlanma aracı olduğu görünüyor; kontrol edilmeli); KCHOL özel durum açıklamaları.
  Seçilen hisselerde önümüzdeki günlere ait hak kullanımı görülmedi.
- **Makro (EVDS):** Yabancılar son 4 haftada net hisse alıcısı (+499 mn USD); DİBS'te 4 haftada −1.079 mn USD çıkış.

## 6. İşletme kuralları

- **Dengeleme:** Ayda bir (ayın ilk işlem günü kapanış verisiyle); yalnız değişen kısım işlem görür.
- **Emir:** Limit emir; açılışın ilk dakikalarından ve fiyat kovalamaktan kaçınılır; istenirse alım 2–3 güne yayılır.
- **Düşüş freni (ön kayıt dışı uygulama kuralı):** Toplam portföy zirveden %8 düşerse hisse kısmı yarıya indirilir, bir sonraki dengelemeye kadar öyle kalır.
- **Kıyas:** Her ay nakit (politika faizi) ve XU030. Gerçek işlemler TradeMaster ekstresinden ölçülür.

## 7. Bilinmesi gerekenler

- Kurallar ileri dönemde test edilmedi; ilk resmi hüküm ön kayıt onayından en az 120 işlem günü sonra. Kalite ve değer bizim verimizde hiç test edilmedi.
- Parametreler ve momentumun çıkarılması bugünkü veriyi görerek kararlaştırıldı.
- 32 hisselik evren küçük; banka ve holding korelasyonu ve Koç grubu yoğunlaşması yüksek.
- Kazanç getirisi TMS 29 sonrası TL kârla hesaplanıyor; TUPRS gibi döngüsel hisselerde yüksek kâr zirve kârı olabilir.
- Temettü getirisi hesaba katılmadı.

## 8. Sıradaki adımlar

1. `ON_KAYIT_PORTFOY_KIYAS.md` en geç 07.12'de ONAYLANDI (yoksa onaydan sonra "Faktor Portfoyu" iş akışı elle çalıştırılır).
2. TradeMaster aylık ekstresi örneği (hesap bilgileri karartılabilir) → gerçek getiri betiği.
3. Analist revizyon genişliği (veri Aralık sonunda hazır) ayrı bir soru olarak, araştırma çerçevesindeki yuva boşalınca.

Gözlem amaçlıdır, tavsiye değildir.
