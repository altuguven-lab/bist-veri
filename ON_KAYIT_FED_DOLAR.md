# Ön kayıt: Fed net likiditesi ve dolar, Nasdaq-100'ün sonraki 3 ayını önceden gösteriyor mu? (FD1)

**Durum: ONAYLANDI 24.12.2026** — Altuğ kaydın hazırlanmasını 24.12.2026'da sohbette istedi ("evet hazırlayalım"). Bu dosyayı `main`'e commit etmesiyle geçerli olur. Vazgeçilirse "ONAYLANDI" kelimesi "TASLAK" yapılır; o zaman `fed_dolar_oncu.py` hiçbir şey ölçmez.

Hazırlayan: Claude, 24.12.2026 (paket204). Uygulayan: `fed_dolar_oncu.py`. Aile: FED_DOLAR. Salt ölçümdür, yatırım tavsiyesi değildir; alarm, Telegram, AKSIYON, Pine ve portföy ağırlığı üretmez.

## Soru
Fed net likiditesi son 3 ayda arttığında ve dolar zayıfladığında, Nasdaq-100 sonraki 3 ayda daha yüksek getiri sağlıyor mu?

## Ekonomik gerekçe (kural 2)
Net likidite (Fed varlıkları − Hazine hesabı − ters repo) bankacılık sistemindeki rezervlerin yaklaşık ölçüsüdür; artınca bilanço ve teminat kısıtı gevşer. Zayıf dolar, dolar borçlusu küresel yatırımcının risk taşıma kapasitesini artırır (Rey'in küresel finansal döngüsü). Etki yavaş yayılabilir, çünkü büyük fonlar portföylerini aylık ya da çeyreklik değiştirir. Hemen arbitrajla kapanmayabilir, çünkü bu bir fiyat hatası değil, zamanla değişen risk primidir. Karşı görüş: likidite krizlere tepki olarak artar; ilişki, "kriz sonrası toparlanma"nın başka adı olabilir. Eşleştirilmiş kontrol bunun için vardır.

## Fikir nereden çıktı (dürüstlük notu)
24.12.2026'da Ocak 2015 – Kasım 2026 verisinde, M2, üç merkez bankası bilançosu, Fed net likiditesi ve dolar için; bitcoin, altın ve YZ sepetinde yaklaşık 48 ilişkiye bakıldı. FD1 bunların **en iyi çıkanlarından** seçildi. Ay sonu ve yayım gecikmeli hâliyle, dört hisselik YZ sepetinde r = 0,51; QQQ'da (2017+) r = 0,46. Seçim yanlılığı nedeniyle bu sayılar kanıt değildir. **2003–2014 verisine bu kayıt yazılmadan önce bakılmadı.** Dönemin genel tarihi (2008 krizi, QE1–QE3) biliniyordu.

## Kural (sabit; parametre araması yok)
- **Net likidite:** FRED WALCL − WTREGEN − RRPONTSYD, milyar USD (`likidite_pano.fed_net`; birim denetimi dahil). Yayım gecikmesi 2 gün.
- **Dolar zayıflığı:** 0,5 × ln(DEXUSEU) − 0,5 × ln(DEXJPUS). Artış = dolar zayıflar. Gecikme 1 gün.
- **Tarih:** Ayın son takvim günü; yalnız o gün yayımlanmış son değerler.
- **x1, x2:** Net likidite ve dolar ölçüsünün 3 aylık log değişimi, %.
- **Skor:** ((x1 − 0,605) / 7,07 + (x2 + 0,415) / 3,826) / 2. Her z ±3'te kırpılır. Sabitler 2015–2026 döneminden alındı ve **dondurulmuştur**.
- **Hedef:** ^NDX, ay sonu kapanışından 3 ay sonraki ay sonu kapanışına log getiri, %.

## Ölçüm
Birincil: hedefin skora regresyonunda eğim ve Newey-West t (gecikme 3). Ayrıca:
- **Plasebo (kural 4):** Skor dizisi en az 12 ay dairesel kaydırılır (bütün kaydırmalar). p = kaydırılmış korelasyonun gerçeğe eşit ya da büyük olma oranı.
- **Kontrol (kural 4):** NDX'in kendi son 3 aylık getirisi regresyona eklenir. Skorun t'si eşiğin altına inerse bilgi fiyatın zaten bildiğidir.
- **Yalnız bilgi:** x1 ve x2'nin tek başına korelasyonları; 2008-09 – 2009-06 hariç sonuç.

## Aşama A — görülmemiş geçmişte tekrar (bir kez)
- Skor ayları 2003-06 – 2014-09; hedefler 2014-12'de biter. Bir kez koşulur, sonuç varsa yeniden koşulmaz.
- Eşik: t ≥ **2,03**. Sıfır etkili, 3 ay örtüşen simülasyonda %5 tek yönlü hataya karşılık gelir (n = 136; alışılmış 1,645 eşiği örtüşme yüzünden %8 hata verir).

| Hüküm | Koşul |
|---|---|
| **TARIHSEL_TEYIT** | eğim > 0, t ≥ 2,03, plasebo p < 0,05 ve kontrollü t ≥ 1,645 |
| **KONTROLU_GECEMEDI** | ilk üçü sağlanır, kontrol sağlanmaz. Kapanır. |
| **KENAR_YOK** | diğer durumlar. Kapanır; Aşama B başlamaz (kural 6). |
| **VERI_YETERSIZ** | 120'den az ay. Aşama B başlamaz. |

- **Güç:** Gerçek korelasyon 0,50 ise testin yakalama olasılığı ~%100, 0,35 ise %88, 0,25 ise %62.
- TARIHSEL_TEYIT işlem izni değildir (kural 5).

## Aşama B — ileri dönem (yalnız TARIHSEL_TEYIT sonrası)
- İlk skor ayı: bu kaydın onayından sonraki ilk ay sonu (2026-12). Her ayın skoru `data/fed_dolar/ileri_kayit.json`'a bir kez eklenir, sonra değiştirilmez; hedefi olgunlaşınca ayrı dosyada hesaplanır.
- **Hüküm:** İlk 36 olgun ayda bir kez (yaklaşık Mart 2030). t ≥ **2,47** (n = 36 için aynı %5 kalibrasyonu) ve plasebo p < 0,05 → GEÇTİ; aksi KENAR_YOK.
- **Güç düşüktür:** Gerçek korelasyon 0,50 ise %68, 0,25 ise yalnız %25. Ara okuma hüküm değildir. Bu süre istatistiğin gereğidir: ayda bir bağımsız olmayan gözlem birikir.

## Sınırlar
- Tek ülke, tek hedef. BIST'e ilişkin bir iddia taşımaz.
- FRED'in bugünkü veri sürümü kullanılır; WTREGEN haftalık ortalamadır, RRPONTSYD 2003 öncesinde yoktur.
- 2008 sonundaki bilanço sıçraması ±3 kırpma ile sınırlanır.
- Deneme sayısı: seçim sırasında bakılan ~48 ilişki `config/arastirma_aileleri.yaml`'da deneme olarak sayılır; Aşama A 1 deneme ekler.

Gözlem amaçlıdır, tavsiye değildir.
