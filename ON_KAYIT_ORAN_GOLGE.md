# ÖN KAYIT: Oran kuralı ileri gölge ölçümü (TASLAK)

**Kayıt tarihi:** Bu satırın ONAYLANDI olarak `main`'e commit edildiği commit'in tarihi. Taslak 07.12.2026'da yazıldı (paket83).
**Uygulayan betik:** `oran_golge.py`
**Durum:** ONAYLANDI. Onay için bu satır `**Durum:** ONAYLANDI` yapılıp `main`'e commit edilir; o commit'in tarihi **kayıt tarihidir** ve ileri dönem onun ertesi işlem günü başlar. Betik, onay satırı yokken ileri dönem hesaplamaz. Her çalışmada bu dosyanın SHA-256 parmak izi sonuca yazılır. Onaydan sonra yapılan her değişiklik ön kayıt değişikliğidir.

Bu belge salt ölçüm tasarımıdır. Yatırım tavsiyesi değildir. Emir üretmez. Yeni araştırma sorusu değildir: `config/model_kayit.yaml`'daki `ORAN_KURALI` modelinin 4. kapısı (canlı gölge ≥ 120 gün) için ölçümdür; iki açık soru yuvasından birini kullanmaz.

## Neden

Hisse oranı kuralı (`faktor_portfoy.hisse_orani`) geriye testte 2021-06..2026-11 döneminde nakdin yılda 24,7 puan üstünde kaldı (blok permütasyon p 0,017; sabit orana göre t 2,61). 2016-06..2021-05 bağımsız döneminde nakdin gerisinde kaldı (TEYİT_YOK). Kural rejime bağlı olabilir. Geriye test bunu çözemez; yalnız ileri dönem çözer.

## Portföyler (günlük)

| Kod | Tanım |
|---|---|
| ORAN | w × XU030 + (1 − w) × nakit. w = t günü kapanışında bilinen son aylık kayıt (`data/faktor_portfoy/secim_gecmisi.json`, kaydın üretim tarihinden sonraki işlem günü geçerli); t+1 getirisine uygulanır. |
| SABİT | 0,526 × XU030 + 0,474 × nakit. 0,526, geriye testte 2021-06..2026-11 aylık oranlarının ortalamasıdır (`data/geriye_asamali/asama1/sonuc.json`); sabittir. |
| XU030 | Al-tut. |
| NAKİT | Politika faizi (`data/tcmb_ppk.json`; karar ertesi gün yürürlüğe girer), takvim günü / 365. |

Maliyet: oran değişiminde |Δw| × %0,125 (tek yön). Fiyat: Yahoo XU030 günlük kapanış.

## Hüküm

- En az **120 işlem günü** sonra (ikinci bakış 250. gün):
  - **İLERİ_TEYİT:** ORAN toplam getirisi hem NAKİT'ten hem SABİT'ten büyük.
  - **İLERİ_RED:** ikisinden de küçük.
  - **KARIŞIK:** diğer durumlar.
- Günlük farkın t değeri yalnız raporlanır; 120 günde istatistiksel güç düşüktür ve hükme girmez.
- Azami düşüş ve XU030 farkı betimleyicidir.
- Hüküm, `ORAN_KURALI` modelinin durumunu kendiliğinden değiştirmez; karar Altuğ'dadır.

## Sınırlar

- Oran aylık hesaplanır; ay içi değişmez.
- Tek ileri dönem tek rejimdir. İLERİ_TEYİT, kuralın her rejimde çalıştığını göstermez.
