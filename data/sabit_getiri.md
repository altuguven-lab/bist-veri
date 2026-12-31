# Sabit getiri karşılaştırması (stopaj sonrası; bilgi katmanı)

Üretim 2026-12-31T20:34 UTC. Tam mükellef gerçek kişi varsayımı. Ölçüm ve sıralamadır; kişisel yatırım tavsiyesi değildir.
Mevduat faizleri TCMB'nin haftalık yeni açılan hesap ortalamasıdır (✅ EVDS); bankadan bankaya ve tutara göre değişir.

Kur senaryoları: anket: TL yılda %19.72 değer kaybı (PKA 12 ay USD/TRY (2026-12) / spot); vadeli: TL yılda %33.31 değer kaybı (VIOP 2026-12-30 likit vade 2027-03-31). Enflasyon beklentisi (PKA 12 ay): %24.11 (2026-12).

| Araç | Son veri | Brüt % | Stopaj % | Net yıllık % | TL (anket) % | TL reel (anket) % | USD (anket) % | TL (vadeli) % | TL reel (vadeli) % | USD (vadeli) % | Başabaş değer kaybı % | Fiyat türü |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TL DİBS 2 yıl (gösterge) | 2026-12-31 | 38.03 | 0 | 41.65 | 41.65 | 14.13 | 18.32 | 41.65 | 14.13 | 6.26 | - | gosterge |
| TL DİBS 5 yıl (gösterge) | 2026-12-31 | 36.4 | 0 | 39.71 | 39.71 | 12.57 | 16.7 | 39.71 | 12.57 | 4.8 | - | gosterge |
| TL DİBS 10 yıl (gösterge) | 2026-12-31 | 34.69 | 0 | 37.7 | 37.7 | 10.95 | 15.02 | 37.7 | 10.95 | 3.29 | - | gosterge |
| TL mevduat 3 aya kadar | 25-12-2026 | 45.22 | 17.5 | 42.86 | 42.86 | 15.11 | 19.33 | 42.86 | 15.11 | 7.16 | - | ortalama |
| TL mevduat 1 yıla kadar | 25-12-2026 | 40.56 | 15 | 34.48 | 34.48 | 8.36 | 12.33 | 34.48 | 8.36 | 0.88 | - | ortalama |
| TL mevduat 1 yıldan uzun | 25-12-2026 | 40.41 | 10 | 35.81 | 35.81 | 9.43 | 13.44 | 35.81 | 9.43 | 1.88 | - | ortalama |
| Para piyasası fonu (TLREF − %1,5 ücret varsayımı) | 30-12-2026 | 38.9912 | 17.5 | 35.87 | 35.87 | 9.48 | 13.49 | 35.87 | 9.48 | 1.92 | - | varsayim |
| USD mevduat 3 aya kadar | 25-12-2026 | 3.09 | 25 | 2.34 | 22.52 | -1.28 | 2.34 | 36.43 | 9.93 | 2.34 | 39.59 | ortalama |
| USD mevduat 1 yıldan uzun | 25-12-2026 | 1.68 | 25 | 1.26 | 21.23 | -2.32 | 1.26 | 34.99 | 8.77 | 1.26 | 41.08 | ortalama |
| EUR mevduat 3 aya kadar | 25-12-2026 | 2.06 | 25 | 1.55 | 21.58 | -2.04 | 1.55 | 35.38 | 9.08 | 1.55 | 40.68 | ortalama |

Sıralama (TL nominal net, senaryoya göre): anket: TL mevduat 3 aya kadar > TL DİBS 2 yıl (gösterge) > TL DİBS 5 yıl (gösterge) > TL DİBS 10 yıl (gösterge) · vadeli: TL mevduat 3 aya kadar > TL DİBS 2 yıl (gösterge) > TL DİBS 5 yıl (gösterge) > TL DİBS 10 yıl (gösterge)

Fiyat türü: **gösterge** = piyasa gösterge getirisi (gerçek alım kotasyonu farklı olabilir; aracı kurumda alış fiyatı ve komisyon); **ortalama** = TCMB haftalık yeni hesap ortalaması (bankanın size vereceği oran farklıdır); **varsayım** = ücret varsayımlı tahmin. Alım kararı için banka/aracı kurum kotasyonu ve net nakit akışı ayrıca alınmalıdır; bu tablo karşılaştırma altyapısıdır.
Stopajı belirsiz araçlar net sıralamaya girmez (16.12 kuralı); kural Resmî Gazete ile netleşince otomatik geri girer.

Veri bulunamayan araçlar: Hazine eurobondu (USD) (Ucretsiz birincil getiri kaynagi yok (EVDS yalniz stok ve piyasa degeri veriyor). Kesif: TradingView'de bir TR eurobond getiri sembolu varsa kopru ile tasinabilir.); Hazine kira sertifikası (TL) (Ayri getiri serisi yok; stopaji DIBS ile ayni (%0, 31.12.2026'ya kadar), getirisi ayni vadeli DIBS'e yakindir (◐).); Özel sektör tahvili / finansman bonosu (Ihraca gore degisir; toplu getiri serisi yok.); Döviz cinsi DİBS (Hazine yurt ici USD/EUR) (Ihale sonuclari HMB'de; okuyucu yok, stopaj satiri teyit edilmedi.)

Brüt % kotasyon oranıdır (basit). Net yıllık % stopaj sonrası bileşiktir: tahvilde kupon, mevduatta vade sonu tutar aynı faizle yeniden yatırılır varsayılır. 29.12.2026'da (paket210) DİBS satırlarının basit getirisi bileşiğe çevrildi; daha eski arşiv satırları 3–4 puan düşüktür.

Notlar: EUR araçları USD kur senaryosuyla çevrilir (yaklaşık). Kısa vadeli mevduat ve fon aynı faizle yenileme varsayar. EVDS mevduat faizi hacim ağırlıklıdır; büyük tutarlı hesapların yüksek faizi ortalamayı yukarı çeker. Tahvil getirileri vadeye kadar tutma varsayar; fiyat riski (faiz değişince değer kaybı/kazancı) ayrıca vardır. Stopaj kaynakları ◐ (banka tablosu ve haber); asıl kaynak Resmî Gazete.
