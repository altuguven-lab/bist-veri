# Ön kayıt: Aşırı satımdan al, aşırı alımda sat (DIP_SWING)

**Durum: ONAYLANDI 30.12.2026** — Altuğ'un 30.12 "hazırla" talimatı üzerine yazıldı; bu dosyayı ve çerçevedeki Ek 30.12'yi `main`'e yüklemesiyle yürürlüğe girer. Betik (`dip_swing.py`) bu satır olmadan çalışmaz.

Hazırlayan: Claude, 30.12.2026 (paket212). Gözlem amaçlıdır, tavsiye değildir.

## Soru
Altuğ, 30.12: "Dipten dönüşten aldığını sat diyebilir mi sistem?" Aşırı satımdan dönen hisseyi alıp aşırı alımda satan bir kural, aynı hisse oranıyla BIST 100'ü ve nakdi maliyet sonrası geçiyor mu?

## Ekonomik gerekçe (kural 2)
Zorunlu ve panik satışlarda alıcı bulmak zordur; satışı karşılayan taraf bunun için bir prim ister. Bireysel yatırımcı ağırlıklı bir piyasada bu baskı büyük olabilir. Prim, düşüşün sürme riskini taşımanın karşılığıdır; bu yüzden hemen kapanması gerekmez. Karşı görüş: aynı davranış kötü haber alan hissede düşen bıçağı tutmaktır ve prim maliyetle silinebilir.

## Daha önce görülenler (açıkça)
- `rsi_asiri_satim_swing_backtest.py` (07.08.2026): bugünün 30 hissesi, 08.2021–08.2026, 276 işlem. İşlem başına XU100'den +1,86 puan; işlemlerin %44'ü endeksi geçti. Nokta-zaman evren değil (kural 13), hayatta kalma yanlılığı var.
- P2_DIP_DONUS alarmı (30.12.2026): 35 olay; olumlu ortalama iki HALKB olayından geliyor. 9 çıkış kuralı betimlendi, hepsi mutlak zarar yazdı. Bu test o alarmı ölçmez.
- Bu nedenle hüküm **2016-01 – 2021-07** döneminden verilir; bu dönem bu fikir için hiç hesaplanmadı.

## Kural (değişmez; ayar taraması yok)
| | |
|---|---|
| Evren | Sinyal gününün çeyreğindeki gerçek BIST 100 üyeleri (kural 13) |
| AL | RSI14 (Wilder, günlük) dün < 30, bugün ≥ 30. Giriş ertesi açılış; açılış ≥ +%9,5 ise alınamaz |
| SAT | Kapanışta RSI < 30 (dönüş başarısız) ya da RSI ≥ 70 (aşırı alım) ya da girişten 90 takvim günü. Çıkış ertesi açılış; taban kilidinde ilk kilitsiz açılış |
| Portföy | Pozisyon başına 1 / max(20, açık pozisyon); kalan para TCMB ağırlıklı ortalama fonlama maliyetinde (bir önceki ayın son değeri) |
| Maliyet | Tek yön %0,125 (gidiş-dönüş %0,25) |

## Dönemler
- **A (hüküm):** sinyal 04.01.2016 – 30.07.2021.
- **B (tutarlılık):** sinyal 02.08.2021 – 30.11.2026. Eski test bu dönemi gördü; tek başına kanıt sayılmaz.

## Ölçü ve hüküm
- **Seçim farkı:** portföy − aynı hisse oranıyla eşit ağırlıklı BIST 100. **Nakit farkı:** portföy − tam nakit. Yalnız açık pozisyonlu günler; t Newey-West (gecikme 20).
- **Plasebo:** aynı günler ve aynı tutma süreleriyle rastgele BIST 100 üyesi, 500 tekrar.

| Hüküm | Koşul |
|---|---|
| **TARIHSEL_TEYIT** | A: seçim t ≥ 1,96 **ve** plasebo p < 0,05 **ve** nakit farkı > 0, t ≥ 1,65 **ve** B'de iki fark da > 0 |
| **ZAYIF** | A: seçim t ≥ 1,65 ve nakit farkı > 0, ama yukarıdaki koşullar tam değil |
| **TERS** | A: seçim t ≤ −1,96 |
| **VERI_YETERSIZ** | A'da 100'den az işlem |
| **KENAR_YOK** | diğer |

Koşulların hepsi birlikte arandığı için ayrıca çoklu test payı eklenmez; defterdeki global eşik bilgi olarak okunur.

## Bilgi satırları (hükme girmez)
- SAT kuralı yerine sabit 27 seans tutma: "sat" sinyalinin tek başına katkısını gösterir.
- İki kat maliyet, en iyi %5 işlem hariç, yıllara göre dağılım, medyan.

## Sonucun kullanımı
- Ölçüm **bir kez** yapılır. Fiyat kapsaması %90'ın altındaysa ya da fonlama serisi okunamazsa ölçüm yapılmaz ve hak harcanmaz.
- TARIHSEL_TEYIT: canlı kural değildir (kural 5, 11). Yalnızca ayrı ön kayıtlı, gerçek emirsiz bir **gölge ölçüme** aday olur; "sat" bildirimi ancak o ölçümden sonra konuşulur.
- Diğer hükümler: fikir kapanır; RSI eşiği, süre ya da stop değiştirilerek yeniden açılmaz (kural 6).
- Yeni alarm, Pine değişikliği, portföy ağırlığı ve brifing satırı üretmez (kural 7).

## Bilinen sınırlar
- Yahoo fiyatları (temettü ve bölünme düzeltmeli). Fiyatı bulunamayan eski üyeler dışarıda kalır ve listelenir; bu, sonucu olduğundan iyi gösterebilir.
- Günlük fiyat hatası için |açılıştan açılışa getiri| > %25 olan günler 0 sayılır ve sayısı yazılır.
- Kilit eşiği (%9,5) fiyat marjının %20 olduğu eski yıllarda bazı satışları gereksiz geciktirebilir.
- Alış-satış farkı yalnız maliyet varsayımının içindedir.
