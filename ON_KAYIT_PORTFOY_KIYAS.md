# ÖN KAYIT: Portföy kıyası — XU030 + risk kuralı ↔ alarm sistemi (TASLAK)

**Kayıt tarihi:** 01.12.2026 (taslak; Altuğ onayıyla `main`'e commit edildiği an bağlayıcı olur).
**Uygulayan betik:** `portfoy_kiyas.py`
**Durum:** TASLAK. Onay için bu satır `**Durum:** ONAYLANDI` yapılıp `main`'e commit edilir; o commit'in tarihi **kayıt tarihidir** ve ileri dönem onun ertesi günü başlar. İş akışı Durum ONAYLANDI değilse çalışmaz. Betik her çalışmada bu dosyanın SHA-256 parmak izini sonuca yazar ve `data/portfoy_kiyas/deneme_kaydi.json`'a ekler. Commit tarihinden sonra yapılan her değişiklik ön kayıt değişikliğidir.

Bu belge salt ölçüm tasarımıdır. Yatırım tavsiyesi değildir. Pine koduna dokunmaz. Hiçbir portföy gerçek emir üretmez.

## Soru

Alarm sistemi (Pine alarmları + `RISK_KURALLARI.md` boyutlaması), basit bir alternatife göre **portföy düzeyinde** katkı veriyor mu? Alarm karnesi tek tek alarmların 3 günlük getirisini ölçüyor; bu kıyas ise pozisyon sınırı, nakit getirisi, maliyet ve çıkış kurallarıyla birlikte gerçek bir portföyün ne yapacağını ölçer.

## Portföyler

| Kod | Tanım |
|---|---|
| **P0** | XU030 al-tut. Her gün tam yatırımlı. Pasif kıyas. |
| **P1** | XU030 + oynaklık hedefi + nakit. Ağırlık w = min(1; hedef / σ̂). σ̂: XU030 günlük getirisinin EWMA oynaklığı (λ = 0,94, yıllık = √252). Hedef: 01.01.2021–07.07.2026 arasındaki σ̂ değerlerinin medyanı (sabit, başlangıçtan önce bilinen veri). w, t günü kapanışında hesaplanır ve t+1 getirisine uygulanır. Yalnız \|Δw\| > 0,10 ise yeniden dengelenir. Dayanak: R1 GEÇTİ (oynaklık tahmin edilebilir; `ON_KAYIT_RISK.md`). |
| **P2a** | Alarm sistemi, bütün giriş alarmları. Giriş sınıfı H14 tanımıdır: P1_KALITELI_AL, P1_AL, P2_ERKEN_AL, P2_DIP_DONUS, P2_DESTEK_DONUS, P2_ADAY, P3_SKOR_AL. |
| **P2b** | Alarm sistemi, yalnız karar alanı AL, ADAY AL ya da ERKEN AL olan giriş alarmları (sistemin kendi "al" kararı). |

### P2 kuralları (`RISK_KURALLARI.md`'den sadeleştirilmiş)

- **Giriş:** Alarmın taban gününden sonraki ilk işlem günü açılışı (ileriye bakış yok). Aynı hisse zaten portföydeyse yeni alarm yok sayılır.
- **Boyut:** P1_* ve P3_SKOR_AL portföyün %10'u; P2_* %5'i (P2 sinyali P1 boyutunun %50'si). Nakit yetmezse giriş yapılmaz.
- **Sınırlar:** En fazla 5 açık pozisyon; aynı sektörde en fazla 2; Banka + Holding toplam ağırlık en fazla %40 (sektörler `alarm_karne.SEKTOR`). Sınır aşılacaksa giriş yapılmaz.
- **Çıkış:** Aynı hissede çıkış sınıfı alarm (IC_STOP, ACIL_CIK, STOP_KIRILDI, POZ_AZALT) → sonraki işlem günü açılışı. Yoksa giriş günü dahil 10. işlem günü kapanışı (zaman stopu; alarm karnesinin en uzun ufku).
- Evren `config/universe.yml` (32 hisse). Evren dışı hisseye gelen alarm yok sayılır.

### Ortak kurallar

- **Nakit getirisi:** Yatırılmamış nakit, o günkü TCMB politika faizini (`data/tcmb_ppk.json` karar geçmişi; yürürlük karar tarihinden sonraki gün) gün sayısı / 365 ile kazanır. P0 hep yatırımlı olduğu için nakit getirisi almaz.
- **Maliyet:** Her alım ve satımda işlem tutarının %0,125'i (gidiş-dönüş %0,25, alarm karnesiyle aynı).
- **Fiyat:** yfinance günlük Open/Close (`h_testleri._cek` endeks, `h_testleri.panel_kur` hisse; bedelsiz düzeltmeli). İşlem takvimi XU030 işlem günleri.
- Temettü getirisi hiçbir portföyde hesaba katılmaz (iki tarafı benzer etkiler; sınırlılık olarak yazılır).

## Dönemler

- **Aşama A (geçmiş, betimleyici):** 08.07.2026 (alarm arşivinin ilk günü) → kayıt tarihi. Alarm karnesi bu dönemi zaten gördü; hüküm verilmez.
- **Aşama B (ileri, bağlayıcı):** Kayıt tarihinden sonraki ilk işlem günü başlar. Bütün portföyler o gün nakitle (P0, P1) ya da boş (P2) başlar. Haftalık ara bakış hüküm vermez, erken durdurma yoktur. **Hüküm en az 120 işlem gününde** (yaklaşık 6 ay) verilir.

## Ölçüler

Toplam getiri, yıllıklaştırılmış getiri, yıllık oynaklık, maksimum düşüş, günlük CVaR %5, getiri/oynaklık, ortalama yatırım oranı, işlem sayısı, isabet oranı (kârlı kapanan işlem %), ortalama işlem getirisi, ay bazında getiriler.

## Hüküm (Aşama B, ≥ 120 işlem günü)

P2a ve P2b ayrı ayrı P1 ile kıyaslanır. **KATKI_VAR** için üçü birden gerekir:

1. P2'nin toplam getirisi > P1'in toplam getirisi.
2. P2'nin maksimum düşüşü ≤ P1'in maksimum düşüşü × 1,25.
3. Günlük getiri farkı (P2 − P1) ortalaması > 0 ve Newey-West t > 1,65 (gecikme 10).

- Biri bile sağlanmazsa **KATKI_YOK**: alarm sistemi işlem kararında kullanılmaz, "yalnız bilgi" statüsünde kalır; portföy referansı P1'dir.
- P1 ile P0 kıyası bilgi olarak raporlanır (hüküm yok).
- 120 günden azsa **BEKLIYOR**.

## Sınırlılıklar

- Alarm geçmişi yalnız 08.07.2026'dan beri var; Aşama A kısa ve kriz dönemini (15.09) içeriyor.
- Gün içi alarm fiyatı yerine sonraki gün açılışı kullanılır; alarm anında girebilen birine göre farklı (çoğu zaman kötü değil, karne "alarm fiyatından" ölçümün daha kötü olduğunu gösteriyor).
- `RISK_KURALLARI.md`'deki günlük/haftalık fren ve ardışık zarar molası uygulanmaz (sade tutmak için); sonuç bu açıdan P2 lehine iyimser olabilir.
- Temettü dahil değil.

## Karar kuralı (bilgi için)

Hüküm otomatik işlem üretmez. KATKI_YOK durumunda alarmlar bilgi amaçlı kalır; KATKI_VAR durumunda bile gerçek pozisyon kararı Altuğ'undur.
