# Ön kayıt: Yakalama oranı ve getiri ayrıştırması (YAKALAMA)

**Durum: ONAYLANDI 16.12.2026** — Altuğ bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Onaysızken `yakalama.py` yalnız bilgi üretir, hüküm yazmaz.

Hazırlayan: Claude, 16.12.2026 (paket153). Dayanak: Altuğ'un sorusu (16.12) — "Doğru hisseyi doğru zamanda alabilirsek faiz + 20 puan bile düşük kalır." Bu ön kayıt, sistemin getirisinin ne kadarının **zamanlamadan**, ne kadarının **hisse seçiminden**, ne kadarının **piyasadan** geldiğini ölçer. Veri görülmeden yazıldı (16.12 itibarıyla olgun olay sayısı 0). Gözlem amaçlıdır, tavsiye değildir.

## Ne ölçülür

Yalnız sistemin **seçtiği** hisseler ölçülür; BIST 100 karşılaştırma havuzudur.

- **ADAY:** Aday tablosunun her ARAŞTIR hissesi (aday tablosu onay tarihinden itibaren; geç yayımlanan günler hariç). Giriş d+1 açılış, çıkış d+10 kapanış.
- **P2a, P2b:** `data/portfoy_kiyas/islemler.csv`'deki kapanmış işlemler. Giriş ve çıkış açılış fiyatıyla (P2 simülasyonu gibi); getiri P2'nin kendi kaydıdır.

Her olay için (maliyet sonrası, gidiş-dönüş %0,25):

| Simge | Tanım |
|---|---|
| R | Sistemin getirisi |
| Kaydırılmış pencereler | Aynı hisse, aynı elde tutma süresi; giriş günü −10…+10 işlem günü kaydırılır (0 hariç, 20 pencere) |
| P (piyasa) | Kaydırılmış pencerelerde o çeyreğin BIST 100 üyelerinin eşit ağırlıklı getirisi, ortalama (maliyetsiz) |
| S (seçim) | Kaydırılmış pencerelerde hissenin ortalama getirisi − P |
| Z (zamanlama) | R − kaydırılmış pencerelerde hissenin ortalama getirisi |
| Tavan | Pencere içinde en iyi tek alış-satış getirisi |
| Yakalama | R / Tavan (Tavan > 0 iken) |

Özdeşlik: R = P + S + Z.

**Olgunluk:** Olay, 20 kaydırılmış pencerenin hepsi fiyatlanabildiğinde (çıkıştan yaklaşık 10 işlem günü sonra) sayıma girer; sonuç sonradan değişmez.

## Hüküm (tek bakış; ardışık bakış yok)

- Gerekli olgun olay: ADAY ≥ 60, P2a ≥ 40, P2b ≥ 40. Bu sayıya ulaşılan ilk çalışmada hüküm verilir; ilk hüküm sabittir.
- **ZAMANLAMA_KATKISI_VAR:** Z ortalaması > 0 **ve** giriş günü kümelenmiş t ≥ 2 **ve** plasebo p < 0,05.
- Plasebo: her olaya kaydırılmış pencerelerinden rastgele biri seçilir; ortalama getiri hesaplanır. 10.000 tekrar, tohum 20261216. p = plasebo ortalamasının gerçek ortalamaya eşit ya da üstünde olduğu oran.
- Aksi hâlde **ZAMANLAMA_KATKISI_YOK.**
- Üç grup ayrı hükümdür; aile geneli düzeltme yapılmaz, bu yüzden "en az bir grupta VAR" sonucu tek başına kanıt sayılmaz. Karar için ADAY esas gruptur.
- S ve P için hüküm yoktur; bilgi olarak raporlanır.

## Yorum kuralı

- Z > 0 ama S ≤ 0: sistem zamanlıyor ama yanlış hisseyi seçiyor.
- S > 0 ama Z ≤ 0: hisse seçimi değerli, zamanlama katkısız; daha basit (örn. sabit dengelemeli) bir uygulama yeterli olabilir.
- R'nin çoğu P ise getiri piyasadan gelir; "faiz + 20" hedefi sistemin değil, piyasanın getirisine bağlıdır.

## Değişiklik

Bu belge onaydan sonra yalnız tarihli ek maddeyle değişir; eşikler ve pencere geriye dönük değişmez.
