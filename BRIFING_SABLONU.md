# Brifing şablonu (18.11.2026; 19.11, 20.11, 26.11, 30.11, 01.12, 01.12-paket64 ve 18.12-paket179 güncellemeleri)

**Neden:**
- **18.11:** Açılmamış kaynaklar için "yeni duyuru görmedim" yazıldı.
- **19.11:** Öğle brifinginde depoda hazır duran veri ("BIST öğle seviyesi") ve açılabilecek bir PDF (Takasbank pozisyon limitleri) için "kontrol edilemedi" yazıldı.
- **26.11:** "Teyit edilemeyenler" bölümü her gün aynı 8-10 maddeyle doluyordu. Çoğu, brifing ortamının erişemediği ama depoda artık özeti bulunan kaynaklardı (KAP PDF, SPK bülteni, TCMB kuru), saati gelmemiş veriye yazılan ✖'lerdi ya da kısa geçmişli klon yüzünden yanlış "commit yok" tespitleriydi.

- **30.11:** Sabah ve öğle brifinglerinde resmi sayfaların hiçbiri açılamadı (WebFetch izin kuralı, "PROVENANCE_REQUIRED"). "Teyitsiz" listesi bu ✖'lerle ve gerçek olmayan çelişkilerle doldu: arama motorunun eski kopyasından okunan PPK sayfası, aylık EVDS serisi ile PPK kararı, farklı vade kontratlarına ait Brent kapanışları.

Bu şablon iki şeyi önler: kontrol edilmemiş bir şeyin "yok" diye yazılmasını ve denenmemiş bir şeyin "kontrol edilemedi" diye yazılmasını.

## İşaretler

| İşaret | Anlamı | Ne yazılır |
|---|---|---|
| ✅ | Birincil kaynak açıldı: kurumun kendi sayfası, KAP, PDF, tcmb.gov.tr ya da depodaki veri dosyası | Bağlantı ya da dosya adı ve kaynağın kendi tarihi/saati |
| ◐ | İkincil kaynak (haber sitesi) | Sitenin adı. Birincil teyit bekleniyor. |
| ⛔ | Erişim kuralı gereği açılamıyor (robots.txt sayfayı **yasaklıyor**, site izni, oturum gerekiyor) | Neden yazılır. İkincil kaynak aranır, bulunursa ◐ ile verilir. Bulunamazsa "panelden bakılmalı" yazılır. **01.12:** "robots.txt okunamadı" (ROBOTS_UNREACHABLE, zaman aşımı) yasak değildir, ✖'dir; "Kalıcı kapsam dışı"na yazılmaz. |
| ✖ | Açılmaya **çalışıldı** ama açılamadı (zaman aşımı, hata, bayat sayfa) | **Neden zorunludur** ("açılamadı: zaman aşımı"). "Açmadım" bir ✖ gerekçesi değildir. |
| 🕒 | Henüz yayımlanmadı ya da depodaki okumanın saati gelmedi | "Henüz yayımlanmadı, beklenen saat ..." (saat `takvim.json`'dan; depo okumaları için `cloudflare/cloudflare_kopru.js` ZAMANLI tablosundan). Bu bir boşluk sayılmaz, "Teyit edilemeyenler"e yazılmaz. |

**Kurallar:**
- Bir maddeye ✖ yazılmadan önce açılması mutlaka denenir.
- **Önce depo, sonra her zaman resmi sayfa (27.11; 01.12 güncellemesi):** Önce depo özeti ✅ okunur, ardından resmi kurumun kendi sayfası her zaman denenir (Altuğ'un 27.11 talimatı; eski "doğrudan denenmez" kuralı kaldırıldı). Depo kaynakları:
  - KAP bildirim PDF'leri → `data/kap_pdf_ozet.json` / `.md` (GitHub Actions, robots.txt'e uyar).
  - SPK bülteni PDF → `data/kurum_taramasi.json` → `son_bulten_ozet` (karar_turleri, karar_kodlari, bist100_gecen).
  - TCMB basın duyurusu metinleri → `data/tcmb_duyuru.json` (`metin` alanı, 30.11'den beri).
  - TCMB gösterge kuru → `data/tcmb_evds_veri.json` → `doviz_kayitlar` (USD/EUR alış ve satış ayrı). Hangi seri verildiği yazılır ("TCMB gösterge, USD satış"). EVDS'te bugün 15:30'da ilan edilen kur ertesi günün tarihiyle kayıtlıdır; 16:20 sonrası ikinci çekim bu kaydı getirir.
  - Politika faizi → `data/tcmb_ppk.json` (PPK basın duyurularından, TCMB'nin PPK RSS akışıyla güncel; son karar ve gecelik oranlar ✅ depo). Teyit için TCMB faiz tabloları (1 Hafta Repo, Gecelik, GLP). PPK karar **liste sayfası** güncel değildir (30.11'de son kayıt 23.07 görünüyordu); o sayfa kullanılmaz.
  - TÜİK veri yayımlama takvimi → `data/tuik_takvim.json` (01.12; Actions, TÜİK'in kendi sayfaları). `durum: OK` ise olaylar ✅ birincil (depo) verilir; `durum: KESIF` ise henüz ayrıştırılamadı ve madde "Teyitsiz"de kalır. e-Devlet takvim sayfası oturum istediği için kullanılmaz. **03.12:** düz okumada olay çıkmazsa takvim sayfaları Playwright ile açılır.
  - **TÜİK haber bültenleri (03.12)** → `data/tuik_bulten.json` / `.md` (Actions; www.tuik.gov.tr bülten listesi + veriportali bülten metni). Bültenin `icerik_durum: OK` ise değerler (aylık, yıllık, yıl başına göre, 12 ay ort.) ✅ depo verilir; değilse rakam ◐ haberden verilir ve nedeni (`icerik_durum`) yazılır. Brifing ortamından veriportali denemesi ROBOTS_UNREACHABLE verirse bu ✖'dir, ⛔ değildir.
  - **TCMB faiz tabloları (03.12)** → `data/tcmb_faiz_tablolari.json` (Actions; 1 Hafta Repo, Gecelik, GLP son satırları ve `ppk_karsilastirma`). Politika faizi teyidi buradan ✅ depo verilir; sayfa brifing ortamından ayrıca denenir, açılmazsa "Teyitsiz"e yazılmaz.
  - KAP PDF özetlerinde (03.12) `alanlar.tur` önce bildirim konusundan belirlenir; kâr payında `brut_kar_payi_tl` ve `odeme_tarihi`, metni saklanan bildirimlerde `metindeki_tutarlar` (koda bağlanmaz) bulunur.
- **Web erişimi (18.12, paket179; 01.12 "Resmi sayfa erişimi" kuralının ve başvuru adresleri listesinin yerine geçer):**
  Neden: Gözetimsiz çalışmada WebFetch, bu oturumdaki bir WebSearch sonucunda görünmeyen bir adres için izin ister. Kimse yanıtlamayınca istek zaman aşımına düşer ve **ondan sonraki izin gerektiren istekler sorulmadan reddedilir** (18.12 öğle brifinginde 10 sayfa bu yüzden açılamadı: depodaki tam adresler ve başvuru adresleri izin isteği tetikledi). Görevin onay ayarının otomatik olması bunu değiştirmez. Ayrıca açılan sayfa saklanmış bir kopya olabilir (18.12'de TCMB basın sayfası 16.12 kopyası geldi; 2026-55 listede yoktu).
  (1) **Resmi kurum maddeleri depodan ✅ birincil verilir** (GitHub Actions okumaları): TCMB duyuru ve PPK metinleri (`tcmb_duyuru.json`, `tcmb_ppk.json`), faiz tabloları ve reeskont/avans (`tcmb_faiz_tablolari.json`; bir sayfada `ozet_kaynagi: son_basarili` ise değer son başarılı okumanın tarihiyle verilir), Resmî Gazete başlıkları ve içerik alanları (`resmi_gazete.md`: yayımlayan kurum, yürürlük cümlesi, oran/tutar/tarih alıntıları; paket178), SPK/Takasbank/BIST (`kurum_taramasi`), TÜİK (`tuik_bulten`), kurum notları (`kurum_notlari.md`: ING THINK vb. notların sayfa tarihi, kurumun kendi kısa özeti ve rakamlı cümleleri; paket179). Brifing ortamında kurum sayfasının ayrıca açılması ek teyittir; açılamazsa madde "Teyitsiz"e girmez.
  (2) **WebFetch'e yalnız bu oturumdaki bir WebSearch sonucunda görünen adres verilir** (ya da açılmış o sayfanın içindeki bağlantı). Depodaki adresler, eski başvuru adresleri, arşivdeki bağlantılar ve hafızadaki adresler WebFetch'e doğrudan verilmez.
  (3) Hedef sayfayı bulmak için WebSearch'ün `allowed_domains` alanı kullanılır (ör. sorgu "reeskont avans faiz oranları 17 Aralık 2026", `allowed_domains: ["resmigazete.gov.tr"]`; "ECB press conference December 2026", `["think.ing.com"]`). Sonuçta adres çıkmazsa ✖ "aramada adres çıkmadı (doğrudan adres, izin kuralı gereği denenmez)" yazılır; arama yapılmış olduğu için bu bir denemedir.
  (4) Önce bütün aramalar yapılır, sonra yalnız aramadan gelen adresler açılır. Buna rağmen bir PROVENANCE_REQUIRED hatası alınırsa (aramadan gelen adres de izin isteyebilir) o adres tekrar denenmez; iki PROVENANCE_REQUIRED'dan sonra o çalışmada WebFetch durdurulur, kalan maddeler depodan verilir ve tek satır yazılır: "web erişimi PROVENANCE_REQUIRED sonrası durduruldu (<adresler>)".
  (5) Açılan sayfanın kendi tarihi ya da aracın bildirdiği kopya tarihi yazılır; aranan maddeden eskiyse ✖ "bayat kopya (<tarih>)".
  (6) Politika faizi: `tcmb_ppk.json` + `tcmb_faiz_tablolari.json` (1 Hafta Repo son satırı) ✅; yedek EVDS. PPK liste sayfası güncel değildir. TCMB gösterge kuru: `tcmb_evds_veri.json` ya da EVDS aracı (bugün 15:30'da ilan edilen kur ertesi günün tarihiyle kayıtlıdır).
  (7) KAP: kap.org.tr robots.txt HTTP 666 döndürür; ana depo kaynağı `data/kap_ikincil.md` (◐; haber siteleri + Yahoo hak kullanımı günleri). `data/kap_liste/` (elle yükleme ✅) **isteğe bağlıdır** (Altuğ, 23.12.2026; paket200): varsa kullanılır, eski ya da boş olması eksik sayılmaz; "KAP listesi yüklenmemiş" uyarısı, aksiyonu ya da veri açığı maddesi YAZILMAZ. Bu kural görev metinlerindeki eski ifadenin yerine geçer. Bildirim sayfası yalnız aramada kap.org.tr adresi çıkarsa açılmaya çalışılır.
  Arama sorgusu önerileri (allowed_domains ile): TCMB basın duyuruları 2026 (`tcmb.gov.tr`) · SPK bülteni 2026/<no> (`spk.gov.tr`) · Takasbank duyuru (`takasbank.com.tr`) · Borsa İstanbul duyuru (`borsaistanbul.com`) · Resmî Gazete <konu> <tarih> (`resmigazete.gov.tr`) · <kurum> <konu> (`think.ing.com` vb.).
- **Commit ve iş akışı sayımı:** Depo kısa geçmişle klonlanmışsa commit sayılmaz; sayım GitHub API'den yapılır (`https://api.github.com/repos/altuguven-lab/bist-veri/commits?since=...` ve `/actions/runs`). Köprü commit adları (11.12.2026: Pipedream 08.12'den beri devre dışı, tek köprü Cloudflare): `TV sinyal: CF <n> kayit` (ana hat; işlem gününde 0 ise sorun yazılır) ve `Piyasa gunluk: CF <tarih>` (TL tahvil, ~18:12). Eski `TV sinyal: <SEMBOL> <TÜR>` biçiminin 0 olması normaldir ve brifinge yazılmaz.
- **Önceki gün işareti (01.12):** `kuresel_gosterge.json`'da `onceki_gun` alanı yoktur. Bölümün `seans_tarihleri` bugün değilse o bölüm "dünkü/son kapanış" diye verilir; bölüm bugünün okuması değilse (Avrupa 12:20'den, ABD 17:50'den önce) 🕒 yazılır. Avrupa/ABD'de `degisim_yuzde` bugünkü AÇILIŞA göredir; `onceki_seans_son_bara_gore_yuzde` önceki seansa göre yaklaşık değişimdir. `endeks_intraday.json` ve `bist_resmi.json` endeks kayıtlarında `uyari` ya da `onceki_kapanis_kaynak` alanı varsa yazılır (ör. `degisim_yaklasik_sifir`).
- **Hak kullanımı günü:** `data/kap_ikincil.md` "Hak kullanimi gunleri" bölümünde (◐ Yahoo; 23.12) bugün hak kullanımı (temettü, bedelsiz, bedelli) olan hissede gün içi düşüş ve o hissedeki çıkış alarmları "fiyat düzeltmesi kaynaklı olabilir (teorik fiyat X TL; depoda yoksa "teorik fiyat depoda yok")" notuyla verilir.
- Hafızadan tarih, saat ya da sayı yazılmaz.
- Takvim bilgisi `data/takvim.json` (olaylar ve kurallar) ile `data/makro_takvim.json`'dan alınır.
- "Kurala göre" ve "teyitli" olaylar saatiyle yazılır. Diğerleri "teyitsiz" diye yazılır.

## Hazırlık dosyası (30.11)

Brifing yazılmadan önce klonda `python3 brifing_on_kontrol.py --cikti /tmp/hazirlik` **mutlaka** çalıştırılır (ağ erişimi gerekmez, depoya yazmaz). Brifing (c) bölümünde "hazırlık dosyası: X açık madde, Y çelişki" diye tek satır yazılır; çalıştırılamazsa nedeni yazılır. `celiskiler` içindeki `cozuldu` maddeler "çözüldü: <karar>" diye bir kez verilir, "Teyitsiz"e girmez (01.12: Brent −%7,69 yüzdesi `degisim_guvenilir: false` iken tek başına yazılmıştı). Çıktı `brifing_hazirlik.json` / `.md`:
- `resmi_maddeler`: TCMB duyuruları (numara, oranlar, tutarlar, yürürlük ifadeleri; `data/tcmb_duyuru.json`), politika faizi (`data/tcmb_ppk.json` esas), TCMB gösterge kuru, TÜİK takvimi (`data/tuik_takvim.json`), BIST resmi endeks uyarıları, SPK bülteni, KAP PDF özetleri ve hak kullanımı adayları, BIST resmi kapanış, endeks uyarıları, bugünün takvimi.
- `celiskiler`: her biri için iki değer, karar ve durum (`cozuldu` / `acik`).
- `acik_maddeler`: "Teyitsiz" listesinin başlangıcıdır. Brifing kendi bulduğu gerçek açıkları buna ekler.
- `tazelik`: dosya yaşları (iş günü ve tatil hesabıyla).

Depoda birincil kaydı olan resmi madde ✅ ile verilir ("kurumun kendi sayfası, Actions okuması, saat"). Brifing ortamında aynı sayfanın açılması izin kuralı yüzünden başarısız olursa madde "Teyitsiz"e yazılmaz; birincil kayıt depodadır. Başarısız denemeler "Teyit edilemeyenler" altında tek satırda toplanır: "Brifing ortamından açılamayan resmi sayfalar (izin kuralı): ...".

## Sıra

1. **Depo verisi** (önce bunlar okunur; web aramasından önce gelir):

   | Dosya | İçerik |
   |---|---|
   | `data/kurum_kumesi.json` | Son 14 günde 5 ve daha fazla hisseyi kapsayan kurum kümeleri |
   | `data/kurum_taramasi.json` / `.md` | Kaynak durum tablosu; Takasbank'ın bütün PDF özetleri; SPK bülteninin karar türleri ve karar bölümüne göre kodları; KAP kurum bildirimleri; izleme listesi ve devre kesici sayımı; takvim |
   | `data/kap_pdf_ozet.json` / `.md` | KAP bildirim PDF özetleri (09:02, 12:56, 18:56): BIST 100'ün önemli bildirimleri ve kurum duyuruları; hak kullanımı türü, temettü, teorik fiyat, kredi notu alanları. Kişi içerebilecek konularda metin yoktur, yalnız kod |
   | `data/tcmb_evds_veri.json` | TCMB gösterge kurları (USD/EUR alış-satış, `doviz_kayitlar`). Politika faizi alanı AYLIK BIS serisidir (TP.BISPOLFAIZ.TUR); karar için `tcmb_ppk.json` |
   | `data/tcmb_duyuru.json` | TCMB basın duyurusu ve PPK sayfalarının metni (6000 karakter) ve alanları: duyuru no, oranlar, tutarlar, yürürlük ifadeleri (Actions, tcmb.gov.tr ✅) |
   | `data/tcmb_ppk.json` | PPK karar geçmişi: politika faizi, önceki oran, karar türü, gecelik borç verme/alma (duyuru metninden ✅). Politika faizi için esas |
   | `data/endeks_intraday.json` | XU100, XU030, XBANK, XHOLD, XUSIN, USDTRY, EURTRY, Brent, S&P/Nasdaq vadelileri, ABD 10 yıllık, dolar endeksi, altın (15 dk, Yahoo, gecikmeli) |
   | `data/piyasa_gunluk.json` | TL tahvil getirileri TR02Y, TR05Y, TR10Y (günlük, TradingView TVC → köprü; seans sonu son değer). Bugünün tarihi yoksa 🕒 (seans bitmedi) ya da ✖ (alarm/köprü sorunu) |
   | `data/bist_resmi.json` / `bist_resmi_gecmis.json` | borsaistanbul.com ana sayfasından XU100, XU030, XBANK vb. gün sonu değerleri (18:20 TR). Durum OK değilse ✖ + neden |
   | `data/risk_raporu.md` | H6 bileşik ve gölge portföylerin risk ölçüleri (quantstats; aylık) |
   | `data/arastirma_akisi.md` | Aracı kurum hedef/tavsiye değişiklikleri (İş Yatırım ✅, hedeffiyat.com.tr ✅ toplayıcı), yabancı kurum ve kredi notu haberleri (◐). Garanti BBVA, YKY/Ziraat PDF ve yabancı banka raporları ⛔ |
   | `data/tcmb_yayin.md` | TCMB'nin son 7 günde yayımladıkları (RSS: veriler, yayınlar, basın, PPK, Başkan konuşmaları) ve önümüzdeki 14 günün Veri Yayımlama Takvimi (✅ birincil; saatler buradan alınır) |
   | `data/makro_akim_reel.md` (ek bölüm) | Reel Kesim Güven Endeksi ve alt kalemleri, KKO, tüketici güveni, öncü göstergeler, sektörel enflasyon beklentileri, UYP, banka kredileri eğilim anketi (EVDS ✅) |
   | `data/bist_intraday.json` | Evrendeki 32 hissenin 15 dakikalık barları (öğle seviyesi, gün içi seyir) |
   | `data/kuresel_gosterge.json` | Asya, Avrupa ve ABD özeti |
   | `data/makro_takvim.json` | TCMB ve Fed tarihleri (birincil kaynakla teyitli) |
   | `data/makro_akim_reel.json` / `.md` | Yabancıların haftalık hisse ve DİBS net alımı (TCMB EVDS, milyon USD), ex-ante reel faiz, piyasa faiz beklentisi |
   | `data/bist100_tarama.md` | BIST 100 taraması (K1, K2, K3) ve **H10c**: yabancı payı kesintisiz artan 5 hisse (10 gün ufku, GEÇTİ) |
   | `data/analist_hedef/revizyon.md` | Analist hedef revizyon genişliği (en az 21 günlük karşılaştırma; ilk karşılaştırma Aralık'ta) |
   | `data/msci_turkiye.json` | MSCI dondurması (15.10.2026), Haziran 2027 takvimi, izlenecekler |
   | `data/endeks_intraday.json` (ek) | VIX, EEM (gelişen piyasalar ETF'i), TUR (MSCI Türkiye ETF'i, USD) |
   | `data/makro_akim_reel.md` (ek) | TCMB brüt rezervleri (haftalık), TÜFE bazlı reel efektif kur (aylık) |
   | `data/tv_alerts_latest.json`, `data/gunluk_ozet_kapsama.json`, `data/alarm_karne.md` | Alarmlar, kapsama, karne ve H14 |

2. **Kurum taraması:**
   - Kaynak durum tablosu olduğu gibi verilir. OK olmayan kaynak elle açılmaya çalışılır.
   - Takasbank PDF özeti eksikse PDF elle açılır.
   - KAP bildirim içeriği `data/kap_pdf_ozet.json`'dan okunur (✅). Özet yoksa nedeniyle yazılır; brifing ortamından PDF denenmez.
   - Bir listede adı geçmek, ilgili şirket hakkında bir hüküm değildir.
3. **Sistem kontrolleri:** Kapsama, köprü ("TV sinyal: ..." ve "Piyasa gunluk: CF" commit'leri, GitHub API ile sayılır; bkz. kurallar), başarısız iş akışları, H14, V195 ve IP-8.
4. **Türkiye 5 yıllık CDS (her brifingte):** Güncel değer, tarihi ve kaynağıyla yazılır. Sırası şöyle: (a) kullanıcının panelinden paylaştığı değer ✅ (panel esastır); (b) toplayıcı kurulunca `data/cds_gunluk.json` (kaynağına göre ✅ ya da ◐); (c) o gün tarihli bir haber ◐ (kaynak S&P Global, Bloomberg, LSEG vb. yazılır). Bugüne ait değer bulunamazsa ✖ yazılır ve "son bilinen: değer, tarih, kaynak" verilir. Tarihi belli olmayan sayfalardaki değer kullanılmaz.
5. **Piyasa:** Endeks ve kur için önce `endeks_intraday.json` kullanılır ("Yahoo, gecikmeli" diye belirtilir). Resmi kapanış için önce `data/bist_resmi.json` (borsaistanbul.com, ✅), sonra TCMB; haber siteleri ◐.
6. **Makro ve siyasi:** Her veri için ✅ ya da ◐ kullanılır. Bugün açıklanan TCMB/TÜİK verileri `data/tcmb_yayin.md` ve `data/makro_akim_reel.md`'den "son · önceki · yön" biçiminde verilir. Henüz açıklanmamış veri için 🕒 ve beklenen saat (`data/tcmb_yayin.md` takviminden) yazılır.
6b. **Kurum raporları:** `data/arastirma_akisi.md`'den takip setindeki hedef/tavsiye değişiklikleri (revizyon yönüyle), yabancı kurum ve kredi notu haberleri (◐, tarihli). Rapor metni aktarılmaz. Tek bir rapor sinyal sayılmaz; revizyon genişliğiyle (`data/analist_hedef/revizyon.md`) birlikte okunur.
7. **Savaş ve jeopolitik:** Haberin tarihi yazılır. Bugünden eski haber "son bilinen" diye işaretlenir.
8. **İzlenecekler:** Yalnızca takvimden alınır, saatleriyle.
9. **Teyit edilemeyenler (26.11 biçimi):** Bu başlık her zaman bulunur ve üç alt başlıktan oluşur:
   - **(i) Teyitsiz:** Yalnız gerçekten açık kalanlar: denenip açılamayan (✖ + neden), kaynaklar arasında çelişen rakam (iki değer, iki kaynak) ve karara etkisi olabilecek önemli ◐ iddialar. Her birine aynı gün için kontrol saati. Boşsa "(yok)".
   - **(ii) İkincil kaynaklı:** Doğası gereği haber olan maddeler (VİOP açılışı, jeopolitik, yabancı kurum haberleri) tek satırda, kaynak adlarıyla. Bunlar eksiklik sayılmaz.
   - **(iii) Kalıcı kapsam dışı:** Tek sabit satır: "⛔ Garanti BBVA (üye girişi), YKY/Ziraat PDF (robots.txt), yabancı banka raporları (müşteriye özel); CDS için ücretsiz birincil kaynak yok (kurul K5)." Her gün madde madde tekrarlanmaz. CDS değeri yine bölüm 4'teki sırayla aranır.
   - 🕒 maddeleri bu bölüme yazılmaz.
10. Kaynaklar (markdown bağlantı) ve "Gözlem amaçlıdır, tavsiye değildir".

## Çelişki kuralları (20.11.2026; 30.11 eki)

- **Aynı tarih, aynı tanım (30.11):** Çelişki ancak iki değer aynı tarihe/ana ve aynı tanıma aitse yazılır (aynı günün kapanışı, aynı seri, aynı kontrat). Tanım ya da zaman farkından doğan fark "çözüldü: <neden>" diye bir kez yazılır, "Teyitsiz"e girmez.
- **Arama özeti (30.11):** Arama motoru özeti tek başına çelişki kaynağı olamaz. Sayfanın kendi tarihi görülmeden kullanılmaz.
- **Öncelik (30.11):** Depodaki birincil kayıt (kurumun kendi sayfasından Actions ile okunmuş) > TCMB EVDS > haber sitesi.
- **Politika faizi (30.11):** Esas `data/tcmb_ppk.json`. EVDS'teki aylık BIS serisi farklı görünürse bu tanım farkıdır.
- **Vadeli kontratlar (30.11):** `endeks_intraday.json`'da `degisim_guvenilir: false` olan göstergenin değişim yüzdesi tek başına yazılmaz; `uyari` ve `degisim_son_bara_gore_yuzde` birlikte verilir (Brent, S&P ve Nasdaq vadelilerinde vade geçişi).

- **Veri tarihi:** `data/bist_resmi.json` içindeki `veri_tarihi` ve `okuma_notu` alanları kullanılır. Seans öncesi okuma bir önceki işlem gününün kapanışıdır. "Bugün %0,00" diye yazılmaz, "<veri_tarihi> kapanışı" diye yazılır.
- **Takvim önceliği:** TCMB veri saatlerinde `data/tcmb_yayin.json` (TCMB Veri Yayımlama Takvimi) önce gelir. `takvim.json`'daki saatsiz ya da "bekliyor" kaydı TCMB takvimiyle çelişirse TCMB takvimi esas alınır. Çelişki "Teyit edilemeyenler"de belirtilir.
- **Bayatlık:** Bir dosya beklenen saatte güncellenmemişse (ör. `kuresel_gosterge.json` sabah 08:20 çalışmasından gelmemişse) veri yine verilir. Yanına "bayat: son güncelleme <saat>" yazılır, bugünün verisi gibi sunulmaz.
- **Kaynak farkı:** Aynı veri için iki kaynak farklıysa (XU100: borsaistanbul.com ↔ Yahoo; USDTRY: TCMB ↔ Yahoo) ikisi saatleriyle yan yana yazılır ve hangisinin esas olduğu belirtilir: kapanışta borsaistanbul.com, kurda TCMB. Model sessizce birini seçmez.

## Brifing denetimi kuralları (01.12, paket64: 18.11–01.12 brifinglerinin gözden geçirilmesinden)

1. **◐ değerler (CDS vb.):** Önce brifing arşivinde o göstergenin son tarihli değeri aranır. Web araması günde bir kez yapılır (sabah). Öğle ve akşam yalnız yeni tarihli bir değer bulunursa günceller. Yeni değer eskisinden daha eski tarihliyse yazılmaz. Değer her zaman tarihiyle verilir: "◐ 2xx bp (<kaynak>, <tarih>)". Bulunamazsa son arşiv değeri "son bilinen, <tarih>" notuyla yazılır.
2. **Alarm sayıları:** Yalnız hazırlık dosyasındaki `alarm_sayimi` bölümünden alınır (aylık arşiv + latest, eventId tekil). `tv_alerts_latest.json`'daki `sinyal_gecmisi` yaklaşık 200 kayıtlık bir penceredir ve gün toplamı için kullanılmaz. `GUNLUK_OZET` alarm sayısına katılmaz; ayrı yazılır.
3. **`karar` alanı:** Webhook'taki `karar`, giriş motorunun o anki durumudur ve çıkış alarmlarında da (IC_STOP, ACIL_CIK, TASIMA) gönderilir. "Çıkış alarmında karar AL/PAS GEÇ" çelişki değildir; Teyitsiz'e yazılmaz.
4. **Hedef/fiyat:** Hazırlık dosyasındaki `hedef_fiyat_tuhaf` listesindeki kayıtlar (hedef/kapanış > 2,2 ya da < 0,6) hedef fiyat olarak yazılmaz. "İkincil kaynaklı" altına "oran tuhaf, kaynağa bakılmalı" notuyla tek satır girer.
5. **Anket göstergeleri:** Tüketici güveni, kapasite kullanımı, sektörel güven, PMI gibi göstergeler yalnız yayımlandıkları gün (TCMB/TÜİK takvimi) yazılır. Diğer günlerde statik liste olarak tekrarlanmaz.
6. **"Bugün izlenecekler":** Yalnız dışarıdan gelecek olaylar yazılır (veri yayınları, PPK, KAP, bilanço, ihale, yurt dışı veriler). Sistemin kendi iş akışı saatleri (tcmb_yayin, kurum taraması, karne, öğle/akşam brifingi) bu listeye yazılmaz.
7. **Kurul K numaraları:** K numaraları kurul tutanağındaki numaradır ve sabittir. Brifing yeni K numarası vermez, numaraları yeniden sıralamaz. Kurulda olmayan bir konu "kurula öneri" diye numarasız yazılır.
8. **Kontrol saatleri (01.12 paket65 ile değişti):** Sabahın Teyitsiz listesindeki her kontrol saatli madde ertesi sabah "Dünden devreden" alt başlığında ✅/✖/"hâlâ açık" olarak kapatılır (öğle brifingi çalışıyorsa önce orada). Aynı madde 3 iş günü açık kalırsa haftalık kurula taşınır ve günlük brifingden çıkar.
9. **Bilanço:** Bilanço bölümü `data/denetim/bilanco_uyari.json`'dan (hazırlık dosyasında `bilanco`) yazılır. `son_tarihi_gecmis_eksik` maddeleri Teyitsiz'e "yasal son tarih geçti, KAP'ta açıklama yok" diye girer. `kosu_sirasinda_eklenen` doluysa takvim dosyasına işlenmesi gerektiği bir satırla belirtilir.
10. **SPK bülteni:** Son 7 günde birden çok bülten varsa her biri hazırlık dosyasındaki `spk_bulten_ozetleri`'nden ayrı satırla verilir. Rapor metni aktarılmaz; yalnız karar türleri ve BIST100'den geçen kodlar yazılır.
11. **Tek brifing düzeni (01.12, paket65):** Akşam denetimi ve bilanço görevi sabah brifingine birleşti.
    - Sabah brifingi bölüm (c)'nin başında `data/denetim/aksam_denetim.md` okunur (betik; 19:56 TR, yedeği 07:30 TR). `denetlenen_gun` önceki işlem günü değilse "bayat" yazılır ve aynı kontroller GitHub API ile brifingde yapılır.
    - Denetimden yalnız sorunlar yazılır: EKSİK/HATA slotları, başarısız adımlar, kapsama eksikleri, bayat dosyalar, açık çelişkiler. "Sorun yok" tek satırdır.
    - Bilanço: `data/denetim/bilanco_uyari.json` `aciklayan` alanında dün akşam ya da bu sabah açıklayan takip seti şirketi varsa ayrı bir "(b3) Bilanço" bölümü yazılır (gerçekleşen, beklenti, kurum hedef revizyonları). Yoksa tek satır: "Bilanço açıklaması yok; sıradaki: <tarih – hisseler>".

## Haftalık bakım (Cuma)

- `data/takvim.json`: Gelecek haftanın tek seferlik olayları birincil kaynaktan eklenir. Düzenli yayınlar için `kurallar` bölümüne kural yazılır; kuralın kaynağı açılmış olmalıdır.
- `config/kurum_izleme.yml`: Yeni konular eklenir (şirket adı, konu ve kod; kişi adı yazılmaz).
- `data/kurum_taramasi.md`: BAYAT ya da KAYIT_BULUNAMADI kalan kaynak varsa `data/kurum_taramasi_ham/` klasöründeki ham HTML'e bakılarak ayrıştırıcı düzeltilir.
