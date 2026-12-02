# Model portföy (P3 kuralları) — 02.12.2026

Bu belge `faktor_portfoy.py` kurallarının 01.12.2026 kapanış verisiyle çıktısıdır. Kurallar ileri dönemde henüz test edilmedi.
Yatırım tavsiyesi değildir; Claude yatırım danışmanı değildir. Karar ve emir Altuğ'undur. Fiyatlar 01.12 kapanışı (depo arşivi);
emir öncesi güncel fiyat TradeMaster panelinden alınmalıdır.

## 1. Hisse oranı (makro kural)

| Girdi | Değer | Kaynak |
|---|---|---|
| Evren medyan kazanç getirisi (1/F/K, TL, son 12 ay) | %12,5 (29 hisse) | `temel_carpan.json` (30.11) |
| Ex-ante reel faiz | 14,82 puan (fonlama maliyeti %38,86, 12 ay TÜFE beklentisi %24,04) | `makro_akim_reel.json` (TCMB EVDS, 01.12 / 2026-11) |
| Prim | −2,32 puan | hesap |
| Taban oran | 0,60 + 0,08 × (−2,32) = %41,4 | kural |
| XU030 oynaklığı (EWMA, yıllık) | %27,1; hedef %25,1 → çarpan 0,926 | fiyat arşivi |
| **Hisse oranı** | **%38,4** | kural |

Okuma: Hisselerin kâr getirisi reel faizin altında; kural bu yüzden hisse payını yarının altında tutuyor. Faiz indirimi beklentisi
(12 ay sonrası politika faizi beklentisi %28,9) bu primi yükseltirse sonraki aylarda oran kendiliğinden artar.

## 2. Seçim (kalite + değer + momentum; sektörde en fazla 2, banka+holding en fazla 4)

| Hisse | Sektör | Skor | Kalite | Değer | Momentum | ROE USD % | Norm. F/K USD | 12-1 ay % |
|---|---|---|---|---|---|---|---|---|
| TUPRS | Sanayi | 0,88 | 1,00 | 0,68 | 0,97 | 30,1 | 7,7 | 74,6 |
| VAKBN | Banka | 0,84 | 0,95 | 0,80 | 0,75 | 24,7 | 4,3 | 4,4 |
| AKBNK | Banka | 0,78 | 0,94 | 0,80 | 0,59 | 21,4 | 3,3 | −0,7 |
| KCHOL | Holding | 0,69 | 0,72 | 0,56 | 0,78 | 8,8 | 5,4 | 15,2 |
| BIMAS | Perakende | 0,69 | 0,91 | 0,28 | 0,88 | 19,1 | 11,6 | 30,9 |
| ASELS | Sanayi | 0,68 | 0,92 | 0,13 | 1,00 | 19,9 | 44,7 | 85,8 |
| TOASO | Otomotiv | 0,67 | 0,98 | 0,59 | 0,44 | 29,3 | 5,4 | −4,1 |
| THYAO | Ulaştırma | 0,67 | 0,59 | 1,00 | 0,41 | 15,5 | 1,7 | −4,7 |
| ENJSA | Enerji | 0,64 | 0,77 | 0,24 | 0,91 | 10,1 | 41,0 | 37,8 |
| SAHOL | Holding | 0,60 | 0,69 | 0,42 | 0,69 | 6,7 | 21,3 | 1,3 |

Sınır yüzünden dışarıda kalanlar: YKBNK (0,71), GARAN (0,69), HALKB (0,69) — banka sınırı; ISCTR, ALARK. Değer verisi olmadığı için
seçilemeyenler: TCELL, TRALT, OTKAR, PETKM.

## 3. 5.000.000 TL için dağılım (01.12 kapanışı, tam lot)

| Hisse | Fiyat (TL) | Adet | Tutar (TL) | Ağırlık |
|---|---|---|---|---|
| TUPRS | 346,75 | 553 | 191.753 | %3,8 |
| VAKBN | 30,12 | 6.374 | 191.985 | %3,8 |
| AKBNK | 59,60 | 3.221 | 191.972 | %3,8 |
| KCHOL | 192,80 | 995 | 191.836 | %3,8 |
| BIMAS | 371,50 | 516 | 191.694 | %3,8 |
| ASELS | 337,50 | 568 | 191.700 | %3,8 |
| TOASO | 255,50 | 751 | 191.880 | %3,8 |
| THYAO | 319,25 | 601 | 191.869 | %3,8 |
| ENJSA | 108,90 | 1.763 | 191.991 | %3,8 |
| SAHOL | 77,95 | 2.463 | 191.991 | %3,8 |
| **Hisse toplamı** | | | **1.918.671** | **%38,4** |
| **Nakit (politika faizine yakın getirili araç)** | | | **3.081.329** | **%61,6** |

Banka + holding: 4 hisse, portföyün %15,4'ü (sınır %40). Alım maliyeti yaklaşık %0,125 (≈2.400 TL).

## 4. Risk görünümü (betimleyici, son 252 işlem günü)

- 10 hisselik eşit ağırlıklı sepetin yıllık oynaklığı %26,4 (XU030 %26,6); ortalama ikili korelasyon 0,41.
- Toplam portföyün tahmini yıllık oynaklığı yaklaşık %10 (hisse payı %38,4).
- Sepetin son bir yılda en kötü günü −%5,7, en kötü 20 günü −%11,4, en büyük düşüşü −%17,5. Portföy düzeyinde bunların yaklaşık %38'i.
- **Uyarı:** Sepetin son bir yıllık getirisi (+%28,9, XU030 +%17,0) bir performans göstergesi DEĞİLDİR: momentum skoru tam bu dönemin
  getirisiyle seçildiği için geriye dönük sonuç kendiliğinden iyi görünür.

## 5. Okumalar (depo, 26.11–02.12)

- **Bilanço:** Seçilen 10 hissenin hepsinde son bilanço 2026/09 (3. çeyrek açıklanmış). Bilanço takvimi uyarısındaki EKGYO
  "açıklanmadı" maddesi temel veride 2026/09 olarak görünüyor; uyarı yanlış alarm olabilir (EKGYO seçilmedi).
- **Kurum hedefleri (son 7 gün, `arastirma_akisi.json`):** TUPRS (Deniz 494, Tacirler 481, Gedik 501, Garanti BBVA 403,6 yukarı);
  AKBNK (İş 93, YKY 88, Phillip 93,95); VAKBN (İş 45, Phillip 48,7); THYAO (Garanti BBVA 536 yukarı); BIMAS (Garanti BBVA 596,1
  yukarı); ENJSA (Gedik 204,92 yukarı); TOASO (Gedik 496,7). Tek rapor sinyal değildir; skora girmez.
- **KAP:** ASELS brüt temettü 0,4276 TL (24.11, geçti). VAKBN'de SPK onaylı izahname bildirimleri (borçlanma aracı olduğu
  görünüyor; kontrol edilmeli). KCHOL, SAHOL özel durum açıklamaları. Bedelsiz/sermaye artırımı görülmedi.
- **Makro (EVDS):** Yabancılar son 4 haftada net hisse alıcısı (+499 mn USD), son haftada −48 mn USD; DİBS'te son 4 haftada
  −1.079 mn USD çıkış. Yabancı hisse stoku 13 haftada 43,1 mlr → 31,7 mlr USD (fiyat ve kur etkisi dahil).

## 6. İşletme kuralları

- **Dengeleme:** Ayda bir (ayın ilk işlem günü kapanış verisiyle). Hisse oranı ve seçim yeniden hesaplanır; yalnız değişen kısım işlem görür.
- **Arada çıkış yok:** Gün içi stop yerine portföy düzeyinde fren: toplam portföy zirveden %8 düşerse hisse kısmı yarıya indirilir ve
  bir sonraki dengelemeye kadar öyle kalır (bu kural ön kayıt dışı, uygulama tercihi).
- **Kıyas:** Her ay nakit (politika faizi) ve XU030 ile. Gerçek işlemler TradeMaster ekstresinden ölçülür.

## 7. Bilinmesi gerekenler

- Kurallar ileri dönemde test edilmedi; ilk resmi hüküm ön kayıt onayından en az 120 işlem günü sonra.
- Parametreler bugünkü veriyi görerek yazıldı (prim −2,3 biliniyordu).
- 32 hisselik evren küçük; banka ve holdingler arası korelasyon yüksek.
- Kazanç getirisi TMS 29 sonrası TL kârla hesaplanıyor; döngüsel hisselerde (TUPRS) yüksek kâr zirve kârı olabilir.
- Temettü getirisi hesaba katılmadı.

Gözlem amaçlıdır, tavsiye değildir.
