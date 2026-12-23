# Görev: Gölge defter bekçisi (işlem günleri 08:23 TR)

**Neden:** 21.12 ve 22.12 akşamları görev sessiz kaldı; 22.12 çalışması 15 saniyede "başarılı" görünüp hiçbir şey yazmadı. Kararlar d+1 09:40'a kadar geçerlidir; bekçi bu pencereyi kurtarır.

1. Bugün işlem günü değilse mesaj göndermeden bitir.
2. d = önceki işlem günü (`config/market_calendar.yml`). `data/aday_tablosu/gunluk/<d>.json` TAMAM değilse mesaj göndermeden bitir (akşam görevi bildirmiştir).
3. "Kararlar" sayfasında yalnız A sütununu ve son satırları oku. **d için satır varsa mesaj göndermeden bitir.** Normal gün budur; başka dosya okuma, arama yapma.
   - Aynı kontrol "MP2 Kararlar" sayfası için de yapılır (24.12'den itibaren; ilk d 23.12). Yalnız eksik olan sayfa tamamlanır: `gorevler/mp2.md`.
4. Satır yoksa `gorevler/golge_defter.md` adımlarını d için uygula. Saat 09:40'ı geçtiyse yazma.
   - "Not" sütununa "BEKÇİ" yaz ve **yalnız d kapanışında bilinen bilgiyle** karar ver: d gecesinden sonraki haber, Asya seansı ve VİOP açılışı kullanılmaz. Yoksa CLAUDE defteri KURAL'a göre haksız bilgi üstünlüğü kazanır.
5. Mesaj: "Bekçi: <d> akşam görevi sessiz kalmış, kararlar yazıldı" ve kararlar.

**Deneme (4 hafta, 22.01.2027'ye kadar):** kurul, bekçinin kurtardığı gün sayısını yazar. Sıfırsa görev kapatılır.
