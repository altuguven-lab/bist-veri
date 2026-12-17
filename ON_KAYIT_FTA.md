# Ön kayıt: F+T ve F+T+A sepet karşılaştırması (Pine giriş bileşeninin ek değeri)

**Durum: ONAYLANDI 17.12.2026** — Altuğ bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Onaysızken `fta_kiyas.py` yalnız bilgi üretir, hüküm yazmaz.

Hazırlayan: Claude, 17.12.2026 (paket171). Dayanak: dış değerlendirme 17.12 ("Alarmın ek değerini ölçmenin yolu, aynı gün ve aynı aday sayısıyla F+T sepetini F+T+A sepetine karşı izlemek"). Veri görülmeden yazıldı: onay sonrası ölçülmüş gün 0. Gözlem amaçlıdır, tavsiye değildir.

## Soru
Pine giriş bileşeni A (canlı GİRİŞ sinyali + AL kararı), F (20 seanslık göreli güç üst %20) ve T (P3 sepeti ya da H6 G1/G2) zaten sağlanmışken ek getiri katıyor mu?

## Tasarım
1. **Veri:** aday tablosunun günlük kaydı (`data/aday_tablosu/gunluk/`; d kapanışında yazılır, değişmez). Uygun havuz: SPK ve çelişki vetosu olmayan BIST 100 üyeleri. Ölçüm, aday tablosu ön kaydının onay tarihinden başlar.
2. **Sepetler:** FTA = F=1, T=1, A=1; FT = F=1, T=1, A=0. İkisi de doluysa k = min(|FTA|, |FT|, 3); her gruptan RS20'ye göre ilk k hisse. Biri boşsa gün ölçülmez (sayılır).
3. **Getiri:** aday tablosunun bağlayıcı ölçümüyle aynı: d+1 açılış → d+10 kapanış, gidiş-dönüş %0,25 maliyet. Gün farkı = ort(FTA) − ort(FT). Geç yayımlanan gün ölçüme girmez.
4. **İstatistik:** günlük farkların ortalaması; Newey-West t (gecikme 9, pencereler örtüşür); plasebo: aynı gün F+T havuzunda A etiketleri karıştırılır (grup boyları aynı), 2000 tekrar, tohum 20261218, tek yönlü p.
5. **Hüküm:** ilk **60 ölçülen günde** bir kez. A_EK_DEGER_VAR: ortalama > 0, NW t ≥ 2 ve plasebo p < 0,05. Aksi hâlde A_EK_DEGER_YOK (= "bu örneklemle ek değer gösterilemedi"; A'nın değersiz olduğu anlamına gelmez). Ara bakış yok. 18 ay içinde 60 güne ulaşılamazsa ÖLÇÜLEMEDİ.
6. **Sınırlar:** 17.12 itibarıyla son beş kayıtta FTA hissesi olan gün 3/5; günde çoğunlukla tek FTA hissesi var (k = 1), bu da ölçümü oynak yapar. Güç hesaplanmadı; sıfır-etki simülasyonu onaydan önce istenebilir. Sonuç alım-satım önerisi değildir.

Gözlem amaçlıdır, tavsiye değildir.
