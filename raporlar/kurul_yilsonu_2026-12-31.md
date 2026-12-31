# Yıl sonu kurulu — 31.12.2026 (paket220)

Hazırlayan: Claude. Altuğ 31.12.2026: "Yılı kapatmadan … kurul önerileri getirsin, uygulayalım." Ayrı ajan çalıştırılmadı; dört bakış (veri, risk, araştırma, işletim) tek incelemede toplandı. Gözlem amaçlıdır, yatırım tavsiyesi değildir. Kararlar Altuğ'un commit'iyle geçerli olur.

## 1. Bulgular ve uygulananlar

| No | Bulgu | Etkisi | Uygulanan |
|---|---|---|---|
| B1 | 30.12 akşamından beri Yahoo dört sürekli vadeli kodunu boş döndürüyor: Brent, ons altın, S&P 500 ve Nasdaq vadelileri | Petrol, altın ve S&P uyarı eşikleri sessizce "veri yok" oldu | Vadesi belli kontratlardan yedek okuma; o da olmazsa eşik, en fazla 5 günlük son değeri tarihiyle kullanır; 2 iş gününü geçen kesinti sağlık kaydına düşer |
| B2 | Tatil takviminde 2027 için yalnız 1 Ocak vardı | Mart, Nisan, Mayıs, Temmuz, Ağustos ve Ekim tatillerinde yanlış "veri gelmedi" uyarısı; işlem günü sayan testlerde yanlış hüküm tarihi | 2027'nin 12 tatil günü ve 2 yarım günü eklendi; gelecek yıl eksikse 15 Aralık'tan itibaren uyarı |
| B3 | `takvim.json` içinde Ocak için makro olay yoktu | PPK ve Fed ayrı dosyada vardı; ABD istihdamı, ABD TÜFE ve Hazine ihaleleri brifinge girmeyebilirdi | 20 olay eklendi, her birinde kaynak ve teyit durumu var |
| B4 | DİBS'te %0 stopaj 31.12.2026'da bitiyor görünüyordu | 4 Ocak'tan itibaren tahvil net getirisi yaklaşık 4,5 puan düşük hesaplanacaktı | 12187 sayılı Karar (RG 31.12.2026) işlendi: 31.12.2027 |
| B5 | SPK kredili işlem esnekliği bugün bitiyor görünüyordu | Yanlış "Ocak başı teminat satışı" uyarısı | 29.01.2027 (SPK Bülteni 2026/93) |
| B6 | SPK bülten taraması yalnız içinde bulunulan yılın sayfasına bakıyor | Yıl dönümünde çıkan bülten kaçabilir | Ocak ayında iki yılın sayfası birlikte okunur |

**Sınır (B1):** Yedek kodlar buradan denenemedi; ilk gerçek sınav paket yüklendikten sonraki "BIST Veri Guncelleme" çalışmasıdır. Kesintinin nedeni (Yahoo tarafında geçici arıza mı, kalıcı değişiklik mi) bilinmiyor.

## 2. Kurul önerileri

| No | Öneri | Gerekçe | Karşı görüş | Durum |
|---|---|---|---|---|
| K1 | `ON_KAYIT_FON_KALICILIK_EK1` onaylansın | Veri görülmeden yazıldı; plaseboyu sıkılaştırıyor; onaysız hüküm yazılamıyor | Pay fiyatı olmadığı için ölçüm kaba kalacak | **Altuğ'un kararı** |
| K2 | `ON_KAYIT_CIKIS_EK1` geri çekilsin | İki kuraldan biri 17.12'de kapanan KAP akışına bağlı; belgenin kendisi de sonucu "zayıf" bekliyor | GG10 kuralı KAP'sız ölçülebilir; istenirse yeni ve tek kurallı ek yazılır | **Altuğ'un kararı** |
| K3 | 2027'nin ilk yarısında yeni **geçmiş veri** testi açılmasın | Defterde 394 deneme var. Aynı geçmişe tekrar tekrar bakmak şans eseri "kazanan" üretir. Bilgi artık ileri kayıtlardan gelir | Yeni bir veri kaynağı bulunursa fırsat kaçabilir; istisna: yeni kaynak ve yazılı gerekçe | **Altuğ'un kararı** |
| K4 | V163.4 dışında Pine değişikliği yapılmasın | 8 seanslık karşılaştırma bitmeden ikinci değişiklik, farkın nedenini belirsizleştirir | Hata düzeltmesi serbest | Çerçeve kural 7 gereği zaten yürürlükte |
| K5 | Yılda bir depo yedeği alınsın | Alarm geçmişi yalnız GitHub'da | Depo herkese açık ve git geçmişi var; risk düşük | Öneri: Code → Download ZIP |

## 3. 2027 hüküm takvimi (düzeltilmiş tatillerle)

| Tarih | Ne |
|---|---|
| 04.01 | V163.4 ilk tam seans; BIST 100 yeni dönem; TÜFE 10:00 |
| 09.01 sonrası | H5 kesin hüküm |
| 13.01 | V163.4 sekizinci seans |
| 21.01 | H2 ileri pencere sonu; TCMB PPK |
| Ocak sonu | H16 ilk karar mümkün bakış (40 geçerli gün) |
| 26.02 | Etiket kaydının 40. seansı; ölçüm en erken Mart |
| 23.03 | MP1 60 işlem günü (gözlem, kanıt değil) |
| 31.03 | Model kartlarının gözden geçirilmesi |
| 30.04 | H16 son hüküm |
| Haziran başı | P2/P3 portföy kıyası, 120 işlem günü |

## 4. Yılın dürüst özeti

- Giriş alarmlarında kanıtlanmış üstünlük yok; alarm skoru sonraki getiriyle ilişkili çıkmadı.
- Son 12 ayda nakit +%40,4; XU030 +%12,1; P6 −%7,8; P5 −%24,7.
- "Faiz + 20 puan" hedefi 2021–2026 arasındaki 12 aylık pencerelerin yarısından azında tutturuldu (P5, P6, XU030).
- Karşı görüş: ileri kayıtlar henüz kısa; hüküm için Haziran beklenmeli. Bu, sistemin çalıştığı anlamına da gelmez.

## 5. Teyit edilemeyenler

- Hazine'nin Ocak ihale tarihleri haberden alındı (◐); hmb.gov.tr'den teyit edilmedi.
- Kira sertifikası stopajının aynı kararla uzadığı haberden alındı (◐).
- TL mevduat stopajında bitiş tarihi olmadığı haberden alındı (◐).
