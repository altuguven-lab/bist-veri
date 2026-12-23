# Görev: Sabah brifingi (işlem günleri 09:40 TR)

Tek günlük ana brifing; akşam denetimi ve bilanço da buradadır. Kısa ama eksiksiz. Önce `BRIFING_SABLONU.md`.

**0. İşlem günü mü?** `config/market_calendar.yml` ve hafta sonu. Değilse tek satır: "Bugün işlem günü değil, sabah brifingi yok"; bitir.

**1. Hazırlık.** Klonun kökünde `python3 brifing_on_kontrol.py` çalıştır, `data/brifing_hazirlik.md`'yi oku (alarm sayımı, tuhaf hedefler, SPK bültenleri, bilanço, aday tablosu, XU100 haftalık, beklentiler, görüş akışı, Resmî Gazete, kurum notları, çelişkiler, açık maddeler). Dosyaların üretim zamanını yaz; 26 saatten eskiyse "bayat".

**2. Resmi sayfalar.** Brifingde geçen resmi kurum maddelerinin kurum sayfasını gerçekten dene (WebSearch + `allowed_domains`, sonra çıkan adres). En az tcmb.gov.tr ve o gün yeni maddesi olan kurumlar aranır. **Arama yapılmadan ✖ yazılmaz.**

**3. Bölümler (bu sırayla):**
- **(a) Kurum kümeleri:** `data/kurum_kumesi.json`; brifing bununla başlar. Son 14 gün, dün/bugün yeni olanlar.
- **(b) Kurum taraması:** `kurum_taramasi.json/.md` kaynak durumu (BIST duyurusu eski olabilir; durum OK ise sorun değildir) · son 7 günün her SPK bülteni ayrı satır (numara, karar türleri, kodlar, BIST 100'den geçenler) · Takasbank PDF özetleri · TSPB · fon tasfiye gelişmeleri · Resmî Gazete'de dün ve bugün piyasa başlıkları (kurum, yürürlük, oran/tutar) · KAP (şablon "PDF ve KAP") · `config/kurum_izleme.yml` eşleşmeleri.
- **(b3) Bilanço:** `data/denetim/bilanco_uyari.json`. Dün akşam ya da bu sabah açıklayan takip seti şirketi varsa 4–6 satır: gerçekleşen net kâr, hasılat, FAVÖK, yıllık değişim; beklenti ◐; kârın kaynağı (operasyonel/tek seferlik); kurum revizyonları; değerlendirme ve bir cümle karşı görüş. Yeni hedefler `data/arastirma_hedef_fiyat.json` şemasında JSON olarak SendUserFile ile gönderilir. Yoksa: "Bilanço açıklaması yok; sıradaki: <tarih – hisseler>" (bilinmiyorsa "takvimde tarih yok"). `son_tarihi_gecmis_eksik` → Teyitsiz.
- **(c) Sistem:** `data/denetim/aksam_denetim.md` (19:56, yedek 07:30). `denetlenen_gun` önceki işlem günü değilse "bayat" yaz ve aynı kontrolleri GitHub API ile yap (Actions çalışmaları; beklenen saatler `cloudflare/cloudflare_kopru.js` ZAMANLI). **Yalnız sorunlar:** eksik/hatalı slot, başarısız adım, GUNLUK_OZET x/32 ve eksik semboller, bayat dosya, açık çelişki; sonradan düzelen "giderildi". Sorun yoksa tek satır. Tek köprü Cloudflare'dir: işlem gününde "TV sinyal: CF" 0 ise sorun; Pipedream yazılmaz. Dünkü alarmlar hazırlık dosyasındaki `alarm_sayimi`'ndan. `tcmb_faiz_tablolari.json`'da HATA + `son_basarili` → tek satır, değer son başarılı tarihle. H14/V195/IP-8 yalnız yeni bakış varsa.
- **(c2) Aday tablosu:** şablondaki kural.
- **(d) Piyasa:** resmi kapanış `bist_resmi.json` (veri_tarihi, uyarı) · haftalık XU100 yalnız hazırlık dosyasındaki tanımlı tabanla · TL tahvil `piyasa_gunluk.json` · `endeks_intraday.json` (Yahoo, gecikmeli; `uyari`, `degisim_guvenilir`, `onceki_kapanis_kaynak`) · VİOP `data/viop_genis/`, yoksa ◐ · `kuresel_gosterge.json` (bugün olmayan seans "son seans"; `son_deneme_notu`) · TCMB gösterge kuru (serisi yazılır) · politika faizi · CDS (denetim kuralı 1).
- **(e) Makro ve siyasi:** `makro_akim_reel.md`, `makro_aktivite.md`, `tcmb_yayin.md` (son 24 saat ve bugünkü takvim), TCMB duyuruları, Resmî Gazete düzenlemeleri, hükümet ve siyaset gündemi. Her biri için piyasaya etkisi bir cümle.
- **(e2) Kurum raporları:** `arastirma_akisi.md` (takip setinde son 24 saat: kurum, hedef, tavsiye, yön), `kurum_notlari.md`, yabancı kurum ve kredi notu haberleri, `analist_hedef/revizyon.md`.
- **(e3) Beklentiler ve görüşler:** `makro_beklenti.md`, `gorus_akisi.md`. Yalnız yeni olanlar: PKA beklentileri ve revizyonları, hanehalkı dağılımı, ilk PPK beklentisi ile fonlama farkı (bp), TÜFE sürprizi, yeni dönemi gelen aylık veriler; son 24 saatte ilk görülen ekonomist, düşünce kuruluşu, uluslararası kurum ve sektör başlıkları. Görüşün yönü yalnız başlıktan ya da açılan metinden. Dosya yoksa "henüz üretilmedi". Kaynak durumunda robots ⛔ → (h)(iii); SAYFA_OKUNAMADI/BASLIK_YOK → (h)(i) "adres doğrulanmalı", bir kez.
- **Karşı görüş:** (e), (e2), (e3) için şablondaki kural.
- **(f) Savaş ve jeopolitik (her zaman):** İran/Körfez/Hürmüz/Husi, Rusya–Ukrayna, Türkiye'yi ilgilendirenler; haberin tarihi, eskiyse "son bilinen"; petrol ve risk iştahına etkisi. Haber adresi yalnız WebSearch'ten.
- **(g) Bugün izlenecekler:** yalnız dış olaylar, saatleriyle (`tcmb_yayin.md` > `tuik_takvim.json` > `takvim.json` > `makro_takvim.json`); bugün hak kullanımı olan evren hisseleri (`kap_ikincil.md` "Hak kullanimi gunleri") "fiyat düzeltmesi kaynaklı olabilir" notuyla.
- **(h) Teyit edilemeyenler:** önce "Dünden devreden" (dünkü sabah brifinginin Teyitsiz maddeleri: ✅ çözüldü / ✖ / "hâlâ açık (n. gün)"; 3 iş günü dolan "kurula taşındı"; sessizce düşürülmez), sonra şablondaki üç alt başlık. Teyitsiz maddelere bugün için kontrol saati.

**4. Denetle ve gönder.** `brifing_denetle.py --tur sabah`; HATA'ları düzelt. Önce tek cümlelik özet. Kaynaklar markdown bağlantı. SendUserMessage ile **mutlaka** gönder, sonra arşivle ("Sabah brifingi").
