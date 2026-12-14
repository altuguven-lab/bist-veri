# Ön kayıt: H2 ileri dönem teyidi (H2_ILERI)

**Durum: ONAYLANDI 14.12.2026** — Onay için yalnız bu satırın başındaki TASLAK kelimesini ONAYLANDI yapıp commit et (tarih aynı kalabilir). Betik (`h2_ileri.py`) yalnız bu satırı okur; onaysız çalışmaz.

Hazırlayan: Claude, 11.12.2026 (paket128). Dayanak: `ON_KAYIT_H1_H3.md` H2 ("GEÇTİ alırsa bile sonraki 60 işlem gününde teyit zorunlu") ve kural 13 (PIT envanterinde H2 ZAYIF işaretli). Gözlem amaçlıdır, tavsiye değildir.

## Soru
27.10'daki H2 ölçümü (Temmuz–Ekim alarmları, n=670 olay / 57 gün): kapanışta girmek alarm anında girmekten ortalama +0,123 puan daha ucuz, t=0,98 → **ZAYIF**. Bu sonuç, 27.10'dan **sonra** gelen ve o testte görülmemiş alarmlarda tekrarlanıyor mu?

## Neden nokta-zaman sorunu yok
H2 hisse evreni seçmez: her olay, o gün canlı çalışan alarmın kendisidir (sembol listesi o tarihte izlenen listedir). PIT envanterindeki işaret, aynı klasördeki H1/H3'ün bugünkü listeyle yapılan sağlamlık satırlarından gelir. H2 için doğru tekrar, **ileri dönem** (görülmemiş veri) tekrarıdır. Deneme kaydına evren türü `ILERI` yazılır.

## Kurallar (27.10 tanımının aynısı; parametre değişmez)
- Veri: `data/alarm_karne_olaylar.csv`, YUKARI yönlü alarmlar; alarm günü seans içinde (10:00–18:10 TSI); aynı sembolde aynı gün ilk olay; fiyat uyuşmazlığı olanlar dışarıda.
- `avantaj = (alarm_fiyat / kapanış − 1) × 100`; gün kümelenmiş t (`alarm_karne.kumelenmis`).
- **Pencere:** 28.10.2026 (27.10 testinin son gününden sonraki ilk işlem günü) → **60. işlem günü (21.01.2027)**, iki uç dahil. Pencere sonu sabittir; sonuç bir kez yazılır.
- **GEÇTİ:** ortalama > 0,10 puan **ve** t > 2,39 · **ELENDİ:** ortalama ≤ 0 · **ZAYIF:** diğer · **VERI_YETERSIZ:** 40 günden az olaylı gün.
- Ara rapor: pencere dolana kadar haftalık (Cumartesi) yalnız gözlem olarak yazılır; **hükme girmez, erken durdurma yapılmaz.**
- Bilgi satırları (hükme girmez): yalnız 27.10'da var olan 7 sinyal türüyle aynı hesap; seans dilimine ve türe göre kırılım; Temmuz → pencere sonu birleşik dönem (11.12 arşiv kurtarmasından sonra).

## Bilinen sınırlar
- Pencerede yeni sinyal türleri var (P3_HACIM_BEKLE, TASIMA, EKLEME_ADAYI; V163 sürümleri). Hüküm 27.10 tanımıyla "tüm YUKARI alarmlar" üzerindendir; 7 türle sınırlı hesap bilgi olarak raporlanır.
- 28.10 yarım gündür (Cumhuriyet Bayramı arifesi); kural gereği dahildir.
- Alarm karnesi giriş kayması ortalamasını zaten haftalık gösteriyor; bu ön kayıt parametre seçmediği için bu görünürlük serbestlik derecesi yaratmaz.

## Sonucun kullanımı
- **GEÇTİ:** "AL türü alarmda kapanışa kadar bekle" bir **uygulama notu** olarak brifinge girer. Pine, alarm ve Telegram değişmez (dondurma, kural 7).
- **ZAYIF / ELENDİ:** H2 kapanır; giriş zamanlaması için bir kural yazılmaz. PIT envanterindeki işaret kalkar.

## Not (14.12.2026, paket132; dış inceleme) — onay ve pencere adları
- 14.12'deki ilk ara rapor, onay denetiminin belgenin herhangi bir yerindeki "ONAYLANDI <tarih>" ifadesini kabul etmesi yüzünden üretildi; Durum satırı TASLAK'tı. Denetim artık yalnız Durum satırını okur. O ara rapor ve deneme kaydındaki BEKLIYOR satırı yerinde kalır (yalnız ekleme kuralı); hüküm etkisi yoktur.
- Pencere iki parçadır ve ikisi ayrıca raporlanır: **28.10–11.12 tarihsel tekrar** (ön kayıt yazıldığında veri vardı ama bakılmamıştı; görülmemiş veri, ama gerçek ileri dönem değil) ve **12.12–21.01 ileri dönem**. Hüküm tanımı değişmez (tüm pencere).
- Arşiv kapsamı: girdi dosyasının parmak izi ve aylık olay sayısı her raporda yazılır; 14.12 arşiv kurtarmasından (Ekim'e 929 sinyal) önce ve sonra sonuç değişirse kapsam farkı izlenebilir. Kurtarma ileri pencereyi (28.10 sonrası) etkilemez.
