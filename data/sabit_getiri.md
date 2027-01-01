# Sabit getiri karşılaştırması (stopaj sonrası; bilgi katmanı)

Üretim 2027-01-01T13:18 UTC. Tam mükellef gerçek kişi varsayımı. Ölçüm ve sıralamadır; kişisel yatırım tavsiyesi değildir.
Mevduat faizleri TCMB'nin haftalık yeni açılan hesap ortalamasıdır (✅ EVDS); bankadan bankaya ve tutara göre değişir.

Kur senaryoları: anket: TL yılda %19.5 değer kaybı (PKA 12 ay USD/TRY (2026-12) / spot); vadeli: TL yılda %33.03 değer kaybı (VIOP 2026-12-31 likit vade 2027-04-30). Enflasyon beklentisi (PKA 12 ay): %24.11 (2026-12).

| Araç | Son veri | Brüt % | Stopaj % | Net yıllık % | TL (anket) % | TL reel (anket) % | USD (anket) % | TL (vadeli) % | TL reel (vadeli) % | USD (vadeli) % | Başabaş değer kaybı % | Fiyat türü |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TL DİBS 2 yıl (gösterge) | 2026-12-31 | 38.03 | 0 | 41.65 | 41.65 | 14.13 | 18.54 | 41.65 | 14.13 | 6.48 | - | gosterge |
| TL DİBS 5 yıl (gösterge) | 2026-12-31 | 36.4 | 0 | 39.71 | 39.71 | 12.57 | 16.91 | 39.71 | 12.57 | 5.02 | - | gosterge |
| TL DİBS 10 yıl (gösterge) | 2026-12-31 | 34.69 | 0 | 37.7 | 37.7 | 10.95 | 15.23 | 37.7 | 10.95 | 3.51 | - | gosterge |
| TL mevduat 3 aya kadar | 25-12-2026 | 45.22 | 17.5 | 42.86 | 42.86 | 15.11 | 19.55 | 42.86 | 15.11 | 7.39 | - | ortalama |
| TL mevduat 1 yıla kadar | 25-12-2026 | 40.56 | 15 | 34.48 | 34.48 | 8.36 | 12.54 | 34.48 | 8.36 | 1.09 | - | ortalama |
| TL mevduat 1 yıldan uzun | 25-12-2026 | 40.41 | 10 | 35.81 | 35.81 | 9.43 | 13.65 | 35.81 | 9.43 | 2.09 | - | ortalama |
| Para piyasası fonu (TLREF − %1,5 ücret varsayımı) | 31-12-2026 | 38.9928 | 17.5 | 35.87 | 35.87 | 9.48 | 13.7 | 35.87 | 9.48 | 2.13 | - | varsayim |
| USD mevduat 3 aya kadar | 25-12-2026 | 3.09 | 25 | 2.34 | 22.3 | -1.46 | 2.34 | 36.14 | 9.7 | 2.34 | 39.59 | ortalama |
| USD mevduat 1 yıldan uzun | 25-12-2026 | 1.68 | 25 | 1.26 | 21.01 | -2.5 | 1.26 | 34.71 | 8.54 | 1.26 | 41.08 | ortalama |
| EUR mevduat 3 aya kadar | 25-12-2026 | 2.06 | 25 | 1.55 | 21.35 | -2.22 | 1.55 | 35.09 | 8.85 | 1.55 | 40.68 | ortalama |

Sıralama (TL nominal net, senaryoya göre): anket: TL mevduat 3 aya kadar > TL DİBS 2 yıl (gösterge) > TL DİBS 5 yıl (gösterge) > TL DİBS 10 yıl (gösterge) · vadeli: TL mevduat 3 aya kadar > TL DİBS 2 yıl (gösterge) > TL DİBS 5 yıl (gösterge) > TL DİBS 10 yıl (gösterge)

Fiyat türü: **gösterge** = piyasa gösterge getirisi (gerçek alım kotasyonu farklı olabilir; aracı kurumda alış fiyatı ve komisyon); **ortalama** = TCMB haftalık yeni hesap ortalaması (bankanın size vereceği oran farklıdır); **varsayım** = ücret varsayımlı tahmin. Alım kararı için banka/aracı kurum kotasyonu ve net nakit akışı ayrıca alınmalıdır; bu tablo karşılaştırma altyapısıdır.
Stopajı belirsiz araçlar net sıralamaya girmez (16.12 kuralı); kural Resmî Gazete ile netleşince otomatik geri girer.

Veri bulunamayan araçlar: Hazine eurobondu (USD) (Ucretsiz birincil getiri kaynagi yok (EVDS yalniz stok ve piyasa degeri veriyor). Kesif: TradingView'de bir TR eurobond getiri sembolu varsa kopru ile tasinabilir.); Hazine kira sertifikası (TL) (Ayri getiri serisi yok; stopaji DIBS ile ayni (%0, 31.12.2026'ya kadar), getirisi ayni vadeli DIBS'e yakindir (◐).); Özel sektör tahvili / finansman bonosu (Ihraca gore degisir; toplu getiri serisi yok.); Döviz cinsi DİBS (Hazine yurt ici USD/EUR) (Ihale sonuclari HMB'de; okuyucu yok, stopaj satiri teyit edilmedi.)

Brüt % kotasyon oranıdır (basit). Net yıllık % stopaj sonrası bileşiktir: tahvilde kupon, mevduatta vade sonu tutar aynı faizle yeniden yatırılır varsayılır. 29.12.2026'da (paket210) DİBS satırlarının basit getirisi bileşiğe çevrildi; daha eski arşiv satırları 3–4 puan düşüktür.

Notlar: EUR araçları USD kur senaryosuyla çevrilir (yaklaşık). Kısa vadeli mevduat ve fon aynı faizle yenileme varsayar. EVDS mevduat faizi hacim ağırlıklıdır; büyük tutarlı hesapların yüksek faizi ortalamayı yukarı çeker. Tahvil getirileri vadeye kadar tutma varsayar; fiyat riski (faiz değişince değer kaybı/kazancı) ayrıca vardır. Stopaj kaynakları ◐ (banka tablosu ve haber); asıl kaynak Resmî Gazete.
