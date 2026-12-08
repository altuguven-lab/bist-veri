# V163.3 geçiş planı (TASLAK — 08.12.2026, paket91)

**Durum:** TASLAK. Altuğ'un ONAYLANDI commit'iyle yürürlüğe girer.
**Dayanak:** `ARASTIRMA_CERCEVESI.md` kural 7, son cümle: "Hata düzeltmeleri ve veri bakımı serbesttir." V163.3 yalnız hata düzeltmesidir. Yeni alarm türü ve yeni sinyal içermez. Bu yüzden kural 7 ve P2 ön kaydı **değiştirilmez**.

Bu belge ölçüm ve işletim planıdır. Yatırım tavsiyesi değildir.

## Neden P2 hüküm tarihi 31.12'ye çekilmiyor

P2 ön kaydı (`ON_KAYIT_PORTFOY_KIYAS.md`, Aşama B) hükmü en az 120 işlem gününe bağlar ve ileri veri akmaya başlamıştır. 31.12'ye kadar yaklaşık 20 işlem günü vardır. Hüküm tarihini veri akarken kısaltmak ön kaydı bozar (kural 5). 20 günlük bir hüküm, gerçek bir farkı ayırt edemez. Kısa vadeli çözüm hükmü öne çekmek değildir. Bilinen hataları düzeltip canlıya almaktır; kural 7 buna zaten izin verir.

31.12'de P2 için yapılacak şey **ara bakıştır**. Ön kayıt buna izin verir; ara bakış hüküm vermez.

## Değişiklikler (V163.2 → V163.3)

| Kod | Hata | Düzeltme |
|---|---|---|
| G1 | HTF EMA'lar 15 dk grafik barında hesaplanıyordu; `close[1]` + `lookahead_off` canlı ile geçmiş arasında fark üretiyordu | EMA kendi zaman diliminde, son tamamlanmış HTF barı: `[x[1]]` + `lookahead_on` |
| G2 | XBANK 60 dk gelişen barı okuyordu (repaint) | `[close[1], close[4]]` + `lookahead_on` |
| G3 | ACIL_CIK ve POZ_AZALT yalnız yükselen kenarda gidiyordu. Bekleme süresi (canAlert) içinde oluşan kritik olay hiç gitmiyordu | Risk mandalı: koşul sürdükçe bekleme biter bitmez bir kez gider. POZ_AZALT'ta mandal, debounce'tan geçip gerçekten gönderilince temizlenir |
| G5 | Webhook'ta karar barı ile 1 bar gecikmeli alanlar karışıktı | Ek alanlar: `bar_kapanis_utc`, `stop0`, `rejim0`, `pozsebep0`. Eski alanlar aynen kalır |
| (G4) | STOP_TEMAS | **Çıkarıldı.** Yeni sinyal olurdu (kural 7). P2 hükmünden sonra aday |

## Takvim

1. **Gölge kurulum (Altuğ, ~09–10.12):** V163.3 TradingView'a ayrı gösterge olarak eklenir. Canlıyla aynı semboller ve 15 dk grafik kullanılır. Alarmlar aynı köprü adresine gider. `schemaVersion "v163.3-golge"` olduğu için köprü bunları `data/golge/` altına yazar. Bu kayıtlar Telegram'a gitmez; karneye, H14'e ve P2'ye girmez.
2. **Gölge dönemi (~10.12 → 30.12):** `golge_kiyas.py` her gün `data/golge/kiyas.md` üretir.
3. **31.12 karar (Altuğ):** Aşağıdaki teknik kabul ölçütlerinin hepsi sağlanırsa V163.3, 2027'nin ilk işlem gününde canlıya geçer. Canlıya geçerken `schemaVersion "v163.3"` yapılır (`-golge` eki silinir). Biri sağlanmazsa V163.2 sürer, gölge devam eder ve hata giderilip yeniden denenir.

## Teknik kabul ölçütleri (veriye bakmadan sabit)

| # | Ölçüt | Eşik |
|---|---|---|
| T1 | Gölge çalışma süresi | ≥ 8 işlem günü, canlıyla aynı sembol listesi |
| T2 | Derleme ve çalışma | Derleme hatası yok; `request.security` ≤ 40; çalışma zamanı hatası yok |
| T3 | Ek alan bütünlüğü (K-e) | Gölge kayıtlarında `bar_kapanis_utc`, `stop0`, `rejim0`, `pozsebep0` eksik sayısı 0 |
| T4 | Risk alarmı kaybı (K-c) | ACIL_CIK ve POZ_AZALT için "yalnız canlıda" = 0. Mandal, canlının gönderdiği bir risk alarmını kaçırmamalı |
| T5 | Gecikme (K-f) | Bar kapanışından kayda medyan ≤ 120 sn |
| T6 | Ortak barlarda aynı sinyal seti (K-b) | **Bilgi.** G1/G2 kararları değiştirebilir, fark beklenir. Oran < 0,50 ise Kurul farkın kaynağını açıklamadan geçiş yapılmaz |

Getiri bu ölçütlerde **yoktur**. Gölge dönemindeki getiri farkı hiçbir kararda kullanılmaz; 15 günlük getiri gürültüdür.

## Geçişten sonra ölçüm

- **Sürüm etiketi:** Her kayıt `schemaVersion` taşır. Karne, H14, P2 ve çıkış ailesi raporları sürüm ayrımlı tabloyu ek olarak verir. Hükümler ön kayıtlarında yazdığı gibi havuzlanmış veriyle verilir.
- **Karne rejim alanı:** `rejim0` olan kayıtlarda karne karar barı rejimini kullanır, olmayanlarda eski `rejim` alanını.
- **Geri dönüş:** Canlıda T3 ya da T4 bozulursa V163.2'ye dönülür. Dönüş tarihi ve gerekçe bu dosyaya eklenir.
