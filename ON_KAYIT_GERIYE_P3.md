# ÖN KAYIT: P3 faktör portföyünün geriye dönük testi (keşif, TASLAK)

**Kayıt tarihi:** 02.12.2026 (taslak; Altuğ onayıyla `main`'e commit edildiği an geçerli olur).
**Uygulayan betik:** `geriye_p3.py`
**Durum:** ONAYLANDI. Onay için bu satır `**Durum:** ONAYLANDI` yapılıp `main`'e commit edilir. İş akışı yalnız onaylıysa ve elle (workflow_dispatch) çalışır. Betik her çalışmada bu dosyanın SHA-256 parmak izini sonuca yazar.

Bu belge salt ölçüm tasarımıdır. Yatırım tavsiyesi değildir. Pine koduna dokunmaz. Emir üretmez.

## Amaç ve statü

P3 kurallarının (`ON_KAYIT_PORTFOY_KIYAS.md` P3 bölümü; kalite + değer, makro hisse oranı) 2021–2026 verisinde nasıl davranacağını görmek. Bu test **keşiftir, bağlayıcı değildir**: Kurallar 02.12'de yazıldı ve son dönem verisi (2026 Kasım) görüldü. Bağlayıcı hüküm yalnız portföy kıyasının ileri dönemidir (Aşama B).

Amaç "geçerse yatırım yap" değil, **büyük bir sorunu gerçek paradan önce yakalamaktır**: kural geçmişte sürekli nakitten ve XU030'dan kötü çalıştıysa bunu bilmek.

## Yöntem

- **Dönem:** 30.06.2021 (ilk seçim) → son tamamlanmış ay sonu. Her ayın son işlem günü kapanışında seçim; ertesi işlem günü açılışında dengeleme (`portfoy_kiyas.p3`).
- **Nokta-zaman veri:** Her bilanço dönemi yalnız KAP açıklama tarihinden sonra kullanılır (`data/kap_finansal_rapor_tarihleri.json`, 2021'den); KAP tarihi yoksa dönem sonu + 60/70 gün (`temel_carpan_gozlem.GECIKME`). Mali tablolar `data/temel/ham_*.json` (TL ve USD, 2020/03'ten).
- **Ölçüler:** `temel_carpan_gozlem` tanımlarıyla aynı: ROE USD, kalite bayrakları, normalize F/K USD (son 3 yıl sonu TTM ortalaması), PD/DD ÷ ROE, kazanç getirisi (TTM TL kâr / piyasa değeri).
- **Seçim:** Canlı kodun kendisi (`faktor_portfoy.secim`): skor = ort(kalite, değer), 10 hisse, sektörde en fazla 2, banka + holding en fazla 4.
- **Hisse oranı:** Canlı formül ve sabitler (0,60 + 0,08 × prim, sınır %20–%100, oynaklık çarpanı). Reel faiz = TCMB ağırlıklı ortalama fonlama maliyeti (EVDS TP.APIFON4, ay sonu) − 12 ay sonrası TÜFE beklentisi (Piyasa Katılımcıları Anketi). EVDS'ten fonlama çekilemezse aylık politika faizi (BIS serisi) kullanılır ve sonuçta yazılır.
- **Nakit:** Politika faizi (2020-09'dan aylık BIS serisi + `tcmb_ppk.json` kararları), günlük bileşik, fon gideri yok. Maliyet: işlem başına %0,125.
- **Evrenler:** E32 (`config/universe.yml`) ve E100 (`data/temel/` altındaki ~100 hisse; sektör eşlemesi yalnız 32 hissede var, diğerlerinde yalnız banka sınırı uygulanır).

## Kıyas portföyleri

| Kod | Tanım | Ne ölçer |
|---|---|---|
| P3 | Tam kural (seçim + hisse oranı) | Bütün sistem |
| P3_tam_yatirim | Aynı seçim, hisse oranı %100 | Yalnız seçimin değeri |
| Oran_kurali_XU030 | Hisse oranı kuralı, hisse yerine XU030 | Yalnız oran (zamanlama) kuralının değeri |
| XU030 | Al-tut | Pasif hisse |
| Nakit | Politika faizi | Risksiz kıyas |
| Plasebo (P3 ve P3_tam_yatirim) | Her ay aynı sayıda hisse evrenden rastgele, aynı sınırlar ve oran; 1.000 simülasyon | Seçim rastgeleden iyi mi |

## Raporlananlar

Toplam ve yıllık getiri, nakit yıllık getirisi ve farkı, oynaklık, en büyük düşüş, negatif 12 ay payı, nakitten kötü 12 ay payı, en kötü 12 ay, Altuğ'un hedefi (nakit + 20 puan; ayrıca nakit × 1,2) tuttu mu, alt dönemler (2021-07–2023-12 negatif reel faiz; 2024– sıkılaşma), plasebo p, P3 − nakit günlük fark Newey-West t.

## Yorum kuralları (önceden yazıldı; bağlayıcı değil)

- **KIRMIZI:** P3_tam_yatirim plasebo p > 0,50 (seçim rastgeleden kötü) **ya da** P3'ün yıllık getirisi nakitten düşük. Anlamı: gerçek parayla başlamadan önce ileri dönem ölçümünü bekle; kuralların değiştirilmesi bu testle yapılmaz (yeni ön kayıt gerekir).
- **YEŞİL:** P3_tam_yatirim plasebo p < 0,10 **ve** P3 her iki alt dönemde nakitten iyi.
- **SARI:** Diğer durumlar.
- Sonuç ne olursa olsun Aşama B (ileri dönem) ölçümü ve hükmü değişmez. Bu testten sonra P3 kuralları değiştirilirse bu, yeni bir ön kayıt ve yeni bir ileri dönem demektir.

## Bilinen zayıflıklar

- **Hayatta kalma:** E32 bugünkü evren; geçmişte küçük olup bugün büyüyen hisseler içeride, batan ya da küçülenler dışarıda. E100 bunu azaltır ama kaldırmaz.
- **Hisse adedi:** Piyasa değeri bugünkü ödenmiş sermaye × bölünme düzeltmeli fiyatla hesaplanır; geçmişteki bedelli sermaye artırımları geçmiş çarpanları saptırabilir.
- **TMS 29:** 2023 sonu sonrası TL tabloların birimi değişti; TL bazlı kazanç getirisi dönemler arasında tam karşılaştırılamaz (USD ölçüler daha kararlı).
- **Oynaklık hedefi:** Hedef (04.12.2023–07.07.2026 medyanı) canlı kuralla aynı sabittir; 2021–2023 için bu, o gün bilinmeyen bir değerdir (küçük bir ileriye bakış).
- **Nakit iyimser:** Fon gideri ve stopaj yok; politika faizi günlük bileşik.
- **Temettü yok:** Hisse getirileri temettüsüz.
- **Kısa dönem ve düşük güç:** Yaklaşık 65 aylık dengeleme; iki çok farklı faiz rejimi.
