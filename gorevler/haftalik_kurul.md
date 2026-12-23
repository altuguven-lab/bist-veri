# Görev: Haftalık kurul (Cumartesi 11:37 TR)

Cuma kapanışı ve Cumartesi 10:40 karne/H14 bakışından sonra. Kısa ama eksiksiz. Yatırım tavsiyesi yok; karar Başkan'ındır (Altuğ). Belge ve tablo kimlikleri görev metnindedir.

## 1. Önce oku

`BRIFING_SABLONU.md` (ortak kurallar) · `KURUMSAL_KOMITE_PROMPTU.md` (ilkeler, 3.4 gündem, 5 çıktı, 6 eskalasyon, 7 veri edinme, 8 kalite) · `KOMITE_TUZUGU.md` · `RISK_KURALLARI.md` · `roller/README.md` · `raporlar/2027_kurum_gorunumleri.md` · `ON_KAYIT_H14.md`, `ON_KAYIT_H16.md`. `KURUMSAL_KOMITE_PROMPTU.md` yoksa tutanağın başında belirt, `KOMITE_TUZUGU.md` bölüm E ile devam et.

**Haftanın brifingleri** arşivden okunur (outline, sonra ilgili başlıklar). Denetlenen: aynı Teyitsiz maddesi kaç gün tekrarlandı · 🕒/✖ ve üçlü bölüm kuralı · resmi maddeler önce depodan ✅ verildi mi · WebFetch'e aramadan gelmeyen adres verildi mi, kaç PROVENANCE_REQUIRED · PDF ve KAP kuralı; "denenmedi" bırakılan · ikincil KAP notu; eski KAP kaydı güncel gibi kullanıldı mı · TCMB metinleri birincil mi, politika faizi doğru kaynaktan mı · karşı görüş kuralı (aynı yöndeki veri karşı görüş sayılmaz) · KANIT YOK satırı. Her brifing metni `brifing_denetle.py` ile de ölçülür; HATA sayısı güne göre verilir.

## 2. Gündem

**1. Operasyon.** Son 7 gün Actions başarı oranı (GitHub API, sayfalı; başarısızlar ada göre) · Cloudflare tetiklerinin gelme oranı (`cloudflare/cloudflare_kopru.js` ZAMANLI, ZAMANLI_CUMA, ZAMANLI_CMT; `repository_dispatch` ile eşleştir; `kap_ikincil_tetikle` slotları gelmiyorsa Worker yeniden yayımlanmamıştır, yaz) · `gunluk_ozet_kapsama.json` (x/32) · köprü commit'leri ("TV sinyal: CF", "Piyasa gunluk: CF") · kaynak durumları: `kurum_taramasi`, `arastirma_akisi`, `kurum_notlari`, `tcmb_yayin`, `tcmb_faiz_tablolari` (kaç HATA, kaç `son_basarili`), `resmi_gazete` (okunamayan içerik), `kap_ikincil.md` (IZINLI/YASAK; en yeni başlık), `gorus_akisi` · açık sağlık Issue'ları · veri açıkları (CDS, eurobond getirisi, birincil KAP) · Pipedream bitişine (31.03.2027) kalan süre ve taşınmamış tetikler (`bist_veri_tetikle`, `haber_tetikle`) · robots kuralı RFC 9309 (4xx izinli, 5xx/ağ hatası istek yok) · `config/bist100_uyeler.txt` "GECIS" listesiyse belirt · gölge defter bekçisinin kurtardığı gün sayısı · ajan denemesi sayıları (`roller/README.md` kural 5).

**2. Model riski.** `data/h14/ara_bakis.json` (ERKEN_GECTI/ERKEN_DURDUR/DEVAM) · `alarm_karne.md` (plasebo) · H16 (24.11'den beri geçerli gün; ilk resmi bakış 31.12) · `h6/golge.md`, `h6/capraz_alphalens.md` · `risk_raporu.md` · `bist100_tarama.md` (H10c) · `karar_panosu.md` · likidite ve dört sütun (KOMITE_PROMPTU 3.4 madde 4; L1 sonucu `ON_KAYIT_LIKIDITE_EK1.md` ile okunur) · model envanteri (5.3). Hak kullanımı günlerindeki alarmlar `kap_ikincil.md` / `hak_yahoo.json` ◐ ile işaretlenir; yoksa "hak kullanımı bilgisi depoda yok": karne getirisi fiyat düzeltmesinden etkilenmiş olabilir mi?

**2b. Ön kayıtlı testler.** Her test için: dosyanın üretim zamanı ✅, ön kaydı ve EK'leri, kural sürümü. Yalnız ön kayıttaki ölçüt, eşik ve takvimle yorumlanır; ara bakış hüküm değildir; resmi bakışlar `data/ardisik/<TEST>.jsonl` (ilk hüküm sabittir). Her başlıkta en az bir sınırlama (örneklem, güç, çoklu test, maliyet).
- (i) **2×2** (`ON_KAYIT_2X2`; `portfoy_kiyas/sonuc.md`, `ayristirma.md`): A pasif XU030, B P1e, C sabit ağırlıklı P2a hisseleri, D P2a; w=0,226. B−A zamanlama, C−A seçim (maliyetsiz satırla), D−B, etkileşim, t; geçen kurula göre değişim.
- (ii) **Çıkış alarmları** (`cikis_bilanco/sonuc.md`, `cikis/sonuc.md`): tür bazında T5 net, isabet, t; zarar önleme/fırsat kaçırma. İş akışı 11:47'de çalışır; dosya bugünkü değilse "geçen haftanın çalışması".
- (iii) **Sıfır etki ve aday** (`ON_KAYIT_ARDISIK_EK1–3`; `sifir_etki/sonuc.md`, `aday_tablosu/sonuc.md`, `ardisik/ADAY_TAKVIM.jsonl`): yanlış geçme oranı, güç, aktif gün, sıradaki bakış ve eşik, "DÜŞÜK GÜÇ", KANIT YOK. Her ARAŞTIR hissesi için `aday_tablosu/bilgi.md`'den bir satır. Gölge kollar (KAPSAM, ICSTOPSUZ x/60) ve Pine politika defteri. Açık aksiyon: P2 sıfır etki simülasyonu Şubat başından önce yeniden.
- (iv) **Yakalama** (`ON_KAYIT_YAKALAMA`, EK1; `yakalama/sonuc.md`): R = P + S + Z, gün bloklu plasebo, sabit karar kümesi.
- (v) **Fon kalıcılığı** (`ON_KAYIT_FON_KALICILIK`, EK1; `fon_getiri/`): görüntü sayısı ve tarihleri, ~91±10 günlük görüntüye kalan süre; Ocak başı TEFAS dosyası yüklendi mi.
- (vi) **Gölge defterler** (SANAL PARA, KANIT YOK; `GOLGE_DEFTER_KURALLARI.md`): KURAL ✅ `golge_defter/kural/` (özsermaye, nakit faizi, açık pozisyon, AL/SAT/ATLANDI/PLAN_GEC ve nedenleri, `getiri_pct`, `kiyas_pct`, `fazla_pct`).
  - **Kıyas yalnız araçla:** CLAUDE tablosunu SALT OKU (`guide(["topic.sheets"])`, `readSheets`, "Kararlar" A1:K<son>). `readCells` cevabındaki `rows` nesnesini hücreye dokunmadan `{"rows": {...}}` biçiminde klonun dışında `kararlar.json`'a yaz. `python3 golge_defter_kiyas.py --kararlar <yol>/kararlar.json --cikti <yol>/kiyas.md` (gerekirse `pip install --break-system-packages numpy PyYAML`). Tabloyu, KARAR_YOK günlerini ve uygulanmayan satırları nedenleriyle tutanağa aynen al. Hata verirse "iki defter bu hafta kıyaslanamadı" de; elle hesap yok.
  - Resmî ölçü "Defter − pasif ikiz" (sürüm 1.2) kalır ama "seçimin katkısı" diye yazılmaz: giriş günü zamanlamasını ve maliyeti de içerir. Hisse seçimi sorusu "İşlemler − aynı pencere sepeti" satırından okunur; ikisi hep yan yana verilir (sürüm 1.3). KARAR_YOK varsa fark seçim farkı diye okunmaz ve Operasyon ile aksiyon tablosunda da görünür. 21.12.2026 bilinen KARAR_YOK günüdür; 22.12 kararları 23.12 09:30'da sohbet oturumunda yazıldı. "BEKÇİ" notlu satırlar ayrıca sayılır. CLAUDE'un KURAL'dan ayrıldığı kararlar ve sonuçları kısa liste.
  - Geri test ✅ `geri_test/uzun.md`, `yakin.md`. Kapanmış işlem 20'den azsa "performans hükmü değildir; uygulanabilirlik raporudur". Kural değişikliği yalnız yeni sürüm ve ileriye dönük ayrı defter.
- (vii) **Model portföy MP1** (`MODEL_PORTFOY_KURALLARI.md`; `data/model_portfoy/`): giriş 23.12 kapanışı; getiri, kıyas, ağırlık sapması. Sanaldır.
  - **MP2 (haber kararı; kuralı aynı dosyada):** "MP2 Kararlar" sayfasını SALT OKU (A1:K<son>); `rows` nesnesini hücreye dokunmadan `{"rows": {...}}` olarak klonun dışında `mp2.json`'a yaz. `python3 model_portfoy_mp2.py --kararlar <yol>/mp2.json --cikti <yol>/mp2.md`. Haftalık tabloyu, okuma sınavını, kararları, KARAR_YOK ve uygulanmayan satırları tutanağa aynen al. Ayın son kurulunda aylık değerlendirme: her duruş kararı tuttu mu, maliyet, karşı senaryo gerçekleşti mi. Şans bandı içindeki fark başarı ya da başarısızlık diye yazılmaz; 20 duruş kararından önce hüküm yok. MP2 toplamda MP1'in 3 puan gerisindeyse fren (kural 11). Araç hata verirse elle hesap yok.
- **Getiri hedefi (Altuğ, 23.12):** politika faizi + 20 puan (%36 iken yıllık %56). "Faiz × 1,2" kullanılmaz.

**3. Risk.** Gerçek pozisyon takibi yok (şablon, Güvenlik 6). K1 ve pozisyon aksiyonu (#1) yalnız 26.12 tutanağında "Başkan talimatıyla kapatıldı (23.12)" diye bir kez yazılır. Evren düzeyinde haftalık getiri dağılımı: `bist_quotes.json`, `endeks_intraday.json`, `bist_resmi_gecmis.json`.

**4. Makro.** `makro_akim_reel.md`, `makro_aktivite.md`, `makro_beklenti.md`, `vadeli_reel_faiz.md`, `tcmb_yayin.md`, `resmi_gazete.md` ve arşivi, `kurum_notlari.md`, `piyasa_gunluk.json`, `endeks_intraday.json`, CDS, gelecek haftanın takvimi. "Haftanın TCMB kararları" tablosu: duyuru no · tarih · karar · ✅ kaynak. Her başlıkta karşı görüş. Aylık senaryo kartı 4 senaryoyla. `takvim.json`'daki "bekliyor/kismi" ve `kontrol_edilemeyenler` takvim maddeleri birincil kaynaktan doğrulanır → "takvim.json'a eklenecekler" (tarih, saat_tr, olay, teyit, bağlantı). Tatil haftasında ABD verisinin gün kayması kurumun kendi takviminden.

**4b. Sabit getiri masası (Altuğ, 16.12; her kurulda).** `sabit_getiri.md/.json` ve arşivi, `config/stopaj_kurallari.yml`; 26 saatten eskiyse "bayat". (i) stopaj sonrası net getiri sırası iki kur senaryosunda (anket, vadeli), geçen haftaya göre değişim ve nedeni; (ii) TL nominal ve reel (PKA 12 ay); (iii) döviz araçlarında başabaş değer kaybı ile anket/vadeli; (iv) **stopaj takvimi:** bitişine 30 gün ya da az kalan veya geçmiş her kural için Resmî Gazete araması (önce depo ve arşiv, sonra WebSearch `["resmigazete.gov.tr"]`). Teyitli değişiklik → güncel `stopaj_kurallari.yml` dosyası gönderilir; teyitsiz → Teyitsiz; (v) her araç için tek satır risk (faiz/vade, kur, likidite, karşı taraf; TMSF kapsamı yalnız resmi kaynaktan); (vi) veri açıkları ve kapatma önerisi; (vii) sıralamaya en az bir karşı görüş. Ölçüm ve sıralamadır; "şunu tercih et" denmez.

**5. Kurum ve uyum.** Haftanın SPK bültenleri, yeni kümeler, Takasbank duyuruları ve PDF'leri, KAP (şablon kuralı), `msci_turkiye.json` ve yeni MSCI duyurusu (WebSearch `["msci.com"]`), haftanın revizyonları ve genişliği, kurum notları, görüş yelpazesi özeti.

**6. Kullanılabilirlik.** Alarm sayısı türe göre, giriş/çıkış karar çelişkileri, gürültü/sinyal; `alarm_anlik.md` ve `acilis_boslugu.md` özetleri.

**7. Savaş ve jeopolitik** (her zaman, tarihli; adres yalnız WebSearch'ten).

**8. Şeytanın Avukatı:** en az 3 itiraz; cevaplanır ya da açık kalır.

**8b. Öngörü defteri ve kırmızı takım:** bölüm 3.

**9. Karar gerektirenler** (seçenekler, tavsiye, karşı görüş, geri dönülebilirlik) ve aksiyon tablosu (madde · sahip · son tarih · durum; önceki açık aksiyonların durumu). Tetiklenen eskalasyon var mı (bölüm 6).

**10. Teyit edilemeyenler** (şablondaki üç alt başlık; CDS: ücretsiz birincil kaynak yok, K5) ve kaynaklar.

## 3. Öngörü defteri (Altuğ, 18.12)

Her seferinde "Kurallar" sayfası da okunur. Sütunlar: A No · B Öngörü · C Olasılık ("65%") · D Çözüm tarihi · E Durum (Açık / Gerçekleşti / Gerçekleşmedi / İptal (ölçüt belirsiz)) · **F Brier ve G Sonuç formüldür, ASLA YAZILMAZ** · H Kategori (Para politikası, Enflasyon, Kur ve rezerv, Büyüme ve aktivite, Maliye ve düzenleme, Jeopolitik, Küresel piyasa, BIST ve şirket) · I Açılış · J Çözüm ölçütü ve birincil kaynak · K Kırmızı takım · L Çözüm notu.
- **Kapatma:** D'si geçmiş "Açık" satırlar J'deki birincil kaynakla kapatılır (önce depo). Yalnız E ve L yazılır (değer, bağlantı, tarih, işaret). Kaynak yoksa E "Açık" kalır, L'ye "çözüm kaynağı bulunamadı: <neden>". B, C, D, H, I, J, K değiştirilmez.
- **Açma:** ilk boş satırdan 5–10 yeni öngörü; tek, ikili, ölçülebilir; eşik ve tarih net; olasılık %5–%95, 5'in katı; kategori başına en fazla 3; gelecek 1–12 haftanın takviminden. Tek hisse fiyat hedefi ya da al/sat öngörüsü yok. Olasılığın dayanağı tutanakta bir cümle, kaynaklı.
- **Kırmızı takım:** `roller/kirmizi_takim.md`; bütün yeni öngörüler ve ARAŞTIR hisseleri için **tek** alt ajan.
- **Skor:** "Skor" B1:B6 ve A9:D14 tutanağa; 20 çözülmüş öngörüden önce "yorumlanmaz". Aday ya da işlem kanıtı değildir.
- Tutanakta tablo: no · öngörü · olasılık · çözüm tarihi · durum (yeni, kapanan, açık ayrı). Yazılamazsa "Öngörü defterine yazılamadı: <neden>" ve satırlar tablo olarak verilir.

## 4. Denetim

Önce KOMITE_PROMPTU bölüm 8 listesi, sonra `brifing_denetle.py --tur kurul`, sonra **Teyit Denetçisi** (`roller/teyit_denetcisi.md`; tek alt ajan, 12 iddia + 1 tuzak). Çelişkiler giderilmeden tutanak gönderilmez. Tuzağın tutanağa girmediği kontrol edilir.

## 5. Çıktı

Önce tek cümlelik sonuç. Tutanak SendUserMessage ile **mutlaka** gönderilir; ayrıca `kurul_YYYY-MM-DD.md` dosyası (ilk satır "GECERLI" etiketi, tüzük C.7) SendUserFile ile. "takvim.json'a eklenecekler" doluysa eklenmiş `takvim.json`; teyitli stopaj değişikliği varsa güncel `stopaj_kurallari.yml` da gönderilir (Başkan commit eder). Sonra arşiv ("Haftalık kurul").
