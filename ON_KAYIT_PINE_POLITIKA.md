# Ön kayıt: Pine politikası gölge defteri — Pine teyidi zorunlu (Z) ile sıralama desteği (S)

**Durum: ONAYLANDI 21.12.2026** — Altuğ yalnız bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Onaysızken `pine_politika.py` yalnız bilgi üretir, hüküm yazmaz.

Onay notu: Altuğ 21.12.2026'da bekleyen kurul kararlarını Claude'a devretti ("sırayla hepsini yapalım, sana bıraktım"); onay, veri görülmeden (aktif gün / olgun olay 0) verildi ve Altuğ'un commit'iyle geçerlidir.

Hazırlayan: Claude, 18.12.2026 (paket183). Dayanak: dış kurul değerlendirmesi 18.12.2026 ("ilk deney alarmın bilgi değerini, ikinci deney alarmı portföy kuralı yapmanın sonuçlarını gösterir"). Veri görülmeden yazıldı: yazıldığı anda aktif gün 0. Gözlem amaçlıdır, tavsiye değildir; canlı emir, Pine alarm davranışı ya da portföy ağırlığı değişikliği ayrı komite kararı ister.

## Soru
Pine giriş onayını (A: canlı GİRİŞ sinyali + AL kararı) hisse seçiminde **zorunlu** kılmak, onu yalnız **sıralama desteği** olarak kullanmaya göre maliyet sonrası portföy getirisini değiştiriyor mu? (FTA deneyi A'nın aynı gün, aynı aday sayısıyla bilgi değerini ölçer; bu defter kuralın portföy sonucunu ölçer: alarm olmayan günlerde kaçırılan fırsat dahil.)

## Tasarım
1. **Veri:** aday tablosunun günlük kaydı (`data/aday_tablosu/gunluk/`; d kapanışında yazılır, değişmez). Uygun havuz: SPK ve çelişki vetosu olmayan F=1, T=1 hisseler.
2. **Politikalar (her karar günü):**
   - **Z:** A=1 olan uygun F+T hisseleri, RS20'ye göre ilk 3 (eşitlikte kod). Yoksa o günün dilimi nakit.
   - **S:** bütün uygun F+T hisseleri; önce A=1 olanlar, sonra RS20 (eşitlikte kod), ilk 3. Yoksa nakit.
3. **Portföy:** takvim-zaman, 10 dilim. Her karar gününün kohortu sermayenin 1/10'u ile d+1 açılışta girer, d+10 kapanışta çıkar. Boş dilim nakit: TCMB 1 hafta repo oranı (`data/tcmb_faiz_tablolari.json`), işlem günü başına oran/252. Kohort içi eşit ağırlık (günlük yeniden dengeleme yaklaşımı). Maliyet giriş ve çıkışta %0,125 (gidiş-dönüş %0,25). Geç yayımlanan (d+1 açılışından sonra) gün iki politikada da nakit. Eksik fiyatlı hisse o gün %0 sayılır ve sayılır.
4. **Başlangıç:** bu ön kaydın onay tarihi. Aktif gün: 10 dilimin hepsi başlangıçtan sonraki karar günlerinden gelen işlem günü.
5. **Birincil ölçü:** günlük net getiri farkı D = r_S − r_Z (puan).
6. **Hüküm:** ilk **120 aktif günde** bir kez (`data/pine_politika/resmi_hukum.json`, bir kez yazılır). Newey-West t (gecikme 9): t ≥ 2 → SIRALAMA_DESTEĞİ_LEHİNE; t ≤ −2 → PİNE_ZORUNLU_LEHİNE; aksi FARK_GÖSTERİLEMEDİ (= bu örneklemle fark gösterilemedi). Ara bakış yok. 24 ay içinde 120 aktif güne ulaşılamazsa ÖLÇÜLEMEDİ.
7. **Bilgi (hükmü değiştirmez):** işlem sayısı, nakit gün oranı, Z'nin nakitte olduğu günlerde S kohortlarının net getirisi (kaçırılan fırsat), net toplam, azami düşüş, en kötü 10 gün, maliyet stresi (gidiş-dönüş %0,50 ve %1,00), likidite dilimine göre kayma varsayımı (`data/aday_tablosu/kart.md`).
8. **Sınırlar:** FTA güç simülasyonu (18.12, `data/fta_kiyas/guc.md`) günlük küçük havuzda 1–3 puanlık etkiler için gücün düşük olduğunu gösterdi (60 günde %8–%40). Bu defterin farkı çoğunlukla Z'nin nakitte kaldığı günlerden gelir; nakit getirisi yüksek olduğu sürece fark işaretini nakit oranı belirleyebilir. Hüküm önceden yazılan bu kuralla verilir; güç simülasyonu ilk bakıştan önce bilgi olarak çalıştırılabilir, eşik değiştirmez. Çoklu test: PINE_POLITIKA ailesi, deneme 1.

Gözlem amaçlıdır, tavsiye değildir.
