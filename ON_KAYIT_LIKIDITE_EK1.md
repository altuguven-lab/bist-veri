# Ön kayıt eki: ON_KAYIT_LIKIDITE — Ek 1 (birim düzeltmesi)

**Durum:** ONAYLANDI 23.12.2026 — Altuğ düzeltmeyi ve testin yeniden koşulmasını 23.12.2026'da sohbette istedi ("Evet hazırla"); bu dosyayı `main`'e commit etmesiyle geçerlidir.

Hazırlayan: Claude, 23.12.2026 (paket199). Gözlem amaçlıdır, tavsiye değildir.

## Hata

`likidite_pano.py`, FRED `WTREGEN` (ABD Hazinesi'nin Fed hesabı) serisini milyar dolar sayıyordu. Seri **milyon** dolardır. Bu yüzden KU_FED_NET_LIKIDITE bileşeni net likiditeyi değil, neredeyse yalnız Hazine hesabının ters işaretini ölçtü. Hata 09.12.2026'dan 23.12.2026'ya kadar panoda, ilk tarihsel koşuda ve ileri dönemin ilk üç haftasında (04.12, 11.12, 18.12) vardır.

## Değişiklikler

1. **Birim:** WTREGEN × 0,001. Kuralın kendisi, eşikler, gecikmeler, işaretler ve diğer 7 bileşen değişmez.
2. **Birim denetimi:** Üç FRED serisinin milyar dolara çevrilmiş son değeri makul aralığın dışındaysa Fed bileşeni o hafta kullanılmaz ve hata yazılır.
3. **Tarihsel koşu bir kez daha yapılır** (`tarihsel_ek1`): aynı dönem, aynı kural, aynı tohum. İlk sonuç (`tarihsel`: KENAR_YOK) silinmez. Aynı günün verisi eski hatalı birimle de koşulur; böylece fark, veri revizyonundan değil yalnız birimden okunur.
4. **İleri dönem:** `rejim_kayit.json` satırları değiştirilmez. Düzeltilmiş rejimler yan yana raporlanır. İleri hüküm, kayıtlı satırlarla verilir; ilk üç haftanın düzeltilmiş rejimi kayıtlıdan farklı çıkarsa hüküm yanında bu belirtilir.

## Dürüstlük notları

- İlk sonuç görüldükten sonra yapılan bir düzeltmedir. Gerekçesi sonuç değil, FRED'in birim tanımıdır.
- Yeni koşu defterde 1 ek deneme sayılır (L1_tarihsel_EK1). En fazla TARIHSEL_TEYIT verebilir; işlem kararı için kullanılmaz.
- Koşudan önce bilinen: bileşen tümüyle çıkarıldığında 776 haftanın 56'sında rejim değişiyor; son üç hafta SIKI kalıyor. Sonucun yönü bilinmiyor.
