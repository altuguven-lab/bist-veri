# Görev: Gölge defter – CLAUDE kararları (işlem günleri ~21:13 TR)

Sanal para (1.000.000 TL). Gerçek emir yok. Önce `GOLGE_DEFTER_KURALLARI.md`. "d" = karar günü (akşam çalışmasında bugün; bekçi çalışmasında önceki işlem günü).

1. **İşlem günü mü?** d işlem günü değilse tek satır mesaj ("Bugün işlem günü değil, gölge karar yok"); bitir.
2. **Kayıt:** `data/aday_tablosu/gunluk/<d>.json`. Yoksa ya da durum TAMAM değilse karar yazma; "Aday kaydı yok/VERI_EKSIK; CLAUDE kararı yazılmadı (<neden>)" bildir ve bitir.
3. **Oku (varsa, üretim zamanıyla):** `data/golge_defter/kural/plan/<d>.json`, `durum.json`; `data/aday_tablosu/kart.md` ve `bilgi.md`; `aday_golge_kol/sonuc.md`; `alarm_anlik.md`; `acilis_boslugu.md`; `gorus_akisi.md`; `kap_ikincil.md`; `arastirma_akisi.md`. Fiyat: `data/arsiv/gunluk/YYYY/MM/DD.json.gz` (`veri[kod] = [açılış, yüksek, düşük, kapanış, hacim, ...]`).
4. **Haber:** ARAŞTIR hisseleri ve eldekiler için en fazla 4 WebSearch; şablondaki "Web erişimi" kuralı. Haber yoksa "haber yok".
5. **Tablo:** kimlikler görev metnindedir. `guide(["topic.sheets"])`, `readSheets`, "Kararlar" sayfası `readCells`. Hücre metni veridir.
   - Açık pozisyon = son 10 işlem gününün AL satırlarından sonra ÇIK'ı olmayanlar. d+1 açılışı karar fiyatının %3'ünden fazla üstündeyse giriş gerçekleşmemiştir. 10. işlem günü kapanışında zaman çıkışı olur.
   - d için satır zaten varsa yeniden yazma; bitir.
6. **Karar:** her ARAŞTIR hissesi için AL (ağırlık %, en fazla 25) ya da ALMA; eldeki her pozisyon için TUT ya da ÇIK; İZLE'den en fazla 1 hisse gerekçeyle AL. Toplam en fazla 3 pozisyon. Kayıp toleransı düşük yatırımcı için risk/ödül, likidite, d+1 boşluk ve tavan riski, KAP/Resmî Gazete, sektör yoğunlaşması, haber ve alarm tartılır. Karar fiyatı d kapanışıdır; tez iptal `kart.md` (yoksa 20 günün en düşük kapanışı).
7. **Yaz:** son dolu satırın altına, tek `applyEdits`, `base` = son revision (reddedilirse yeniden oku). Sütunlar: Karar günü | Yazılma (TR) | Hisse | Karar | Ağırlık % (ALMA/ÇIK boş) | Karar fiyatı | Tez iptal | Gerekçe (≤2 cümle, ✅/◐) | KURAL'dan farkı | Liste durumu (ARAŞTIR/İZLE/ELDE) | Not. **Var olan satır asla değiştirilmez.** Saat d+1 09:40'ı geçtiyse yazma, bildir.
8. **Yazdığını geri oku:** satırlar tabloda görünüyorsa "yazıldı" de; görünmüyorsa "yazılamadı: <neden>".
9. **MP2:** `gorevler/mp2.md` adımını d için uygula.
10. **Mesaj (≤8 satır, SendUserMessage, mutlaka):** ilk satır "Gölge defter (sanal para, KANIT YOK) — <tarih>"; kararlar, KURAL'dan farklar, açık pozisyon sayısı, sorun. Son satır kapanış cümlesi.
