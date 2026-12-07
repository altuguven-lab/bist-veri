# ÖN KAYIT: Oran kuralı ileri gölge ölçümü (TASLAK)

**Kayıt tarihi:** Bu satırın ONAYLANDI olarak `main`'e commit edildiği commit'in tarihi. Taslak 07.12.2026'da yazıldı (paket83).
**Uygulayan betik:** `oran_golge.py`
**Durum:** ONAYLANDI. Onay için bu satır `**Durum:** ONAYLANDI` yapılıp `main`'e commit edilir; o commit'in tarihi **kayıt tarihidir** ve ileri dönem onun ertesi işlem günü başlar. Betik, onay satırı yokken ileri dönem hesaplamaz. Her çalışmada bu dosyanın SHA-256 parmak izi sonuca yazılır. Onaydan sonra yapılan her değişiklik ön kayıt değişikliğidir.

Bu belge salt ölçüm tasarımıdır. Yatırım tavsiyesi değildir. Emir üretmez. Yeni araştırma sorusu değildir: `config/model_kayit.yaml`'daki `ORAN_KURALI` modelinin 4. kapısı (canlı gölge ≥ 120 gün) için ölçümdür; iki açık soru yuvasından birini kullanmaz.

## Neden

Hisse oranı kuralı (`faktor_portfoy.hisse_orani`) geriye testte 2021-06..2026-11 döneminde nakdin yılda 24,7 puan üstünde kaldı (blok permütasyon p 0,017; sabit orana göre t 2,61). 2016-06..2021-05 bağımsız döneminde nakdin gerisinde kaldı (TEYİT_YOK). Kural rejime bağlı olabilir. Geriye test bunu çözemez; yalnız ileri dönem çözer.

## Portföyler (günlük; Değişiklik 1 ile)

Muhasebe, geriye testteki oran kuralıyla aynıdır (`geriye_p3.endeks_oranli`).

| Kod | Tanım |
|---|---|
| ORAN | XU030 adedi ve nakit bakiyesi ayrı taşınır; ağırlık getirilerle kayar. Kayıt tarihinde bilinen son aylık oran ve sonraki her aylık kayıt (`data/faktor_portfoy/secim_gecmisi.json`, üretim tarihi), bir sonraki işlem gününün açılışında uygulanır. |
| SABİT | Aynı tarihlerde 0,526'ya dengelenir. 0,526, geriye testte 2021-06..2026-11 aylık oranlarının ortalamasıdır (`data/geriye_asamali/asama1/sonuc.json`); sabittir. |
| XU030 | Kayıt günü kapanışından al-tut. |
| NAKİT | Politika faizi (`data/tcmb_ppk.json`; karar ertesi gün yürürlüğe girer), takvim günü / 365. |

Maliyet yalnız gerçekleşen işlemde alınır: |işlem tutarı| × %0,125 (tek yön). Fiyat: Yahoo XU030 günlük açılış ve kapanış.

## Hüküm (Değişiklik 1 ile)

- Kayıt gününden sonraki **ilk 120 seans** tamamlanınca hüküm **bir kez** yazılır. İkinci bakış **ilk 250 seansın** ölçüsüyle bir kez yazılır.
  - Seans = Yahoo XU030 serisindeki işlem günü; BIST tatilleri sayılmaz.
  - Kayıt `data/oran_golge/hukumler.json`'a eklenir ve sonradan değişmez (`kayit_butunluk.py`). Sonraki günlerin getirisi hükmü değiştirmez.
- Hüküm türleri:
  - **İLERİ_TEYİT:** ORAN toplam getirisi hem NAKİT'ten hem SABİT'ten büyük.
  - **İLERİ_RED:** ikisinden de küçük.
  - **KARIŞIK:** diğer durumlar.
- Her hüküm kaydında şunlar yer alır: ön kayıt SHA-256, kayıt tarihi, git SHA, yöntem sürümü, verinin son tarihi.
- Günlük farkın t değeri yalnız raporlanır; 120 seansta istatistiksel güç düşüktür ve hükme girmez.
- Azami düşüş ve XU030 farkı betimleyicidir.
- Hüküm, `ORAN_KURALI` modelinin durumunu kendiliğinden değiştirmez; karar Altuğ'dadır. Model kapısı 4 bu hüküm dosyasını okur.

## Sınırlar

- Oran aylık hesaplanır; ay içi değişmez.
- Tek ileri dönem tek rejimdir. İLERİ_TEYİT, kuralın her rejimde çalıştığını göstermez.

## Değişiklik 1 (07.12.2026, paket84; ileri dönem verisi yokken)

Onay commit'i 07.12.2026 16:30'da atıldı. İleri dönemin ilk ölçüm seansı 08.12.2026 kapanışıdır. Bu değişiklik ondan önce yapıldı; hiçbir ileri dönem verisi görülmedi.

1. **Muhasebe:** İlk metin her gün sabit ağırlık ve yalnız hedef değişiminde maliyet varsayıyordu. Geriye testteki kural ise bakiye taşıyor, ayda bir açılışta dengeliyor ve maliyeti gerçek işlemden alıyordu (`geriye_p3.endeks_oranli`). İleri ölçüm, geriye test edilen kuralı ölçmeli; muhasebe aynı yapıldı.
2. **Hüküm anı:** İlk metin "en az 120 işlem günü sonra" diyordu ve her çalışmada son güne göre hüküm verilebiliyordu. Hüküm artık ilk 120 ve ilk 250 seansın ölçüsüyle bir kez yazılır ve değişmez.

Kayıt tarihi değişmez: ilk ONAYLANDI commit'inin tarihi (07.12.2026).
