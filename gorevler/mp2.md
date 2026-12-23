# Ek adım: MP2 günlük kararı (gölge defter görevinin sonunda)

Sanal para. Kural: `MODEL_PORTFOY_KURALLARI.md`, MP2 bölümü. "d" gölge defterdeki karar günüdür. Gölge defter satırları yazıldıktan **sonra** yapılır; birinin başarısız olması diğerini durdurmaz. **Her işlem günü tam bir satır yazılır**, karar NORMAL olsa da.

1. **Tablo:** "MP2 Kararlar" sayfası (kimlik görev metninde). d için satır varsa bitir. Son satırlardan geçerli duruşu, başlangıç gününü ve bu ayki yeni duruş sayısını çıkar.
2. **Tetik:** `data/model_portfoy/mp2_tetik/<d>.json` (makro ve piyasa yönü). Dosya yoksa ya da EKSIK ise MAKRO/ASKERİ duruşu alınamaz; NORMAL ya da mevcut duruş yazılır.
3. **Oku (yalnız d'de yeni olan):** `tcmb_yayin.md`, `resmi_gazete.md`, `kurum_taramasi.md`, `kap_ikincil.md` (on MP1 hissesi), `gorus_akisi.md`, `kuresel_gosterge.json`, `endeks_intraday.json`; bugünkü brifinglerin makro ve jeopolitik bölümleri (arşiv kimliği görev metnindeyse).
4. **Arama:** en fazla 3 WebSearch (askeri/jeopolitik, Türkiye siyasi/ekonomi, gerekirse şirket olayı). Şablondaki "Web erişimi" kuralı.
5. **Karar:**
   - Kapı kapalıysa mevcut duruş sürer (ya da NORMAL'e dönülür). Kapı açıksa SAVUNMA/ATAK **ya da** NORMAL; olay fiyata zaten girmişse NORMAL doğru karardır.
   - Alan sütunu yalnız yeni duruşta ya da uzatmada doldurulur; duruş aynen sürüyorsa boş kalır.
   - Karşı senaryo zorunlu: "yanılırsam nedeni".
   - Olasılık: XU100 yarınki kapanışı bugünkünün üstünde olur mu (%5–%95). Bilgi yoksa 50 yaz; her gün 50'den kaçmak için zorlama.
6. **Yaz:** son dolu satırın altına tek satır. Sütunlar: Gün | Yazılma (TR) | Duruş (NORMAL/SAVUNMA/ATAK) | Alan (MAKRO/ASKERİ/SİYASİ) | Hisse işlemi ("ÇIK KOD" / "GERİ AL KOD") | Gerekçe (≤2 cümle) | Karşı senaryo (1 cümle) | Kaynaklar (tam bağlantı ya da `data/...` yolu) | P yükseliş % (sayı) | Tetik özeti ("makro 0, piyasa -1: Brent +5,4") | Not. **Var olan satır asla değiştirilmez.** d+1 09:40 geçtiyse yazma. Geri oku.
7. **Mesaj:** gölge defter mesajına bir satır: "MP2: <duruş>, P %xx, <neden>".
