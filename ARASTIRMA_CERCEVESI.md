# Araştırma çerçevesi (01.12.2026)

> Bu belge Altuğ'un kuralıdır. Claude öneriyi yazar; `main`'e birleştirildiği an geçerli olur. Değişiklik = bu dosyada commit.
> Salt araştırma düzenidir, yatırım tavsiyesi değildir.

## Neden

18.08–01.12 arasında 13 alarm türü ve 20'den fazla ön kayıtlı test üretildi. Depodaki hükümlerin büyük çoğunluğu KENAR_YOK (49), seçim tarafında GEÇTİ alan tek test H10c ve onun plasebosu gerçekten iyi çıktı. Giriş alarmlarının hiçbiri kenar göstermedi; bazıları anlamlı biçimde negatif (P3_HACIM_BEKLE T+3 −%0,64, t −2,88; alarm fiyatından −%1,40, t −6,56). Emeğin çoğu altyapıya ve doğrulamaya gitti; kâr-zarar ölçülmedi (pozisyon kaydı 94 gün bayat).

Sorun çalışmanın azlığı değil, sorulan sorudur: "Hangi teknik kalıp 3 gün sonra XU100'ü geçer?" sorusu, makronun sürüklediği 32 büyük hissede ve %36 nakit faizinin olduğu bir ortamda yanlış sorudur.

## Ana soru

**Politika faizi getirisinin üzerine, XU030 al-tut'tan daha küçük düşüşle getiri sağlayan, tekrarlanabilir ve uygulanabilir bir kural var mı?**

- Kıyas her zaman iki çizgidir: **nakit** (TCMB politika faizi) ve **P1** (XU030 + oynaklık hedefi + nakit; `ON_KAYIT_PORTFOY_KIYAS.md`).
- Bir kural ancak ikisini de maliyet sonrası ve ileri dönemde geçerse "katkı var" sayılır.

## Kurallar

1. **Tek seferde en fazla iki açık soru.** Her soru ön kayıtla açılır, hükümle kapanır. Yeni soru, açık sorulardan biri kapanmadan açılmaz. (02.12 eki) Bu kuraldan önce açılmış ve takvimi işleyen ölçümler (H14, H16, H17) bu sayıya girmez; kendi ön kayıtlarıyla kapanır. Yeni soru yalnız bu belgedeki iki yuvadan biri boşalınca açılır.
   **(09.12 değişikliği — ONAYLANDI 09.12.2026)** P2 hüküm verene kadar üçüncü bir yuva açılır ve yalnız literatüre dayalı aday sinyal ailesine (`ON_KAYIT_ADAY_SINYALLER.md`) ayrılır. Aile tek soru sayılır; içindeki testler aile içi çoklu test düzeltmesiyle değerlendirilir. P2 hükmünden sonra yuva sayısı yeniden ikiye iner; açık kalan soru o tarihte hangi yuvadaysa orada kapanır.
   **(ONAYLANDI 09.12.2026)** P2 hüküm verene kadar dördüncü bir yuva açılır ve yalnız "Sıradaki aday sorular" 1. maddesine (makro/likidite rejimi P1'i iyileştirir mi?; `ON_KAYIT_LIKIDITE.md`) ayrılır. Gerekçe: Altuğ'un 09.12 kararı (likidite izleme ve ÇIKIŞ ailesi birlikte açılsın). İkinci yuva H10D'nin kapanmasıyla (08.12) boşaldığı için ÇIKIŞ ailesi bu değişikliğe gerek olmadan oraya girer. Likidite ölçümü kural 7'deki 09.12 istisnasının (c) ve (d) şartlarıyla gölge izlenir. P2 hükmünden sonra yuva sayısı ikiye iner; açık soru bulunduğu yuvada kapanır.
2. **Ekonomik gerekçe zorunlu.** Ön kayıtta "bu kenar neden var ve neden hemen arbitrajla kapanmaz?" sorusu bir paragrafla cevaplanır. Cevapsız kalıp taraması yapılmaz.
3. **Ufuk en az 10 işlem günü**, maliyet dahil (gidiş-dönüş %0,25), nakit getirisi kıyasın içinde.
4. **Kontrol zorunlu:** plasebo (zaman kaydırma) ve eşleştirilmiş kontrol (benzer momentum/oynaklık). Plasebo gerçek sonuca yakınsa hüküm GEÇTİ olamaz.
5. **Geçmiş veri keşiftir, ileri dönem hükümdür.** Daha önce görülmüş veride çıkan her sonuç ileri dönemde (ön kayıtta yazılı süre) doğrulanmadan kullanılmaz.
6. **Öldürme kuralı:** İleri dönemde KENAR_YOK alan fikir kapatılır; aynı fikrin parametre değiştirilmiş hali yeni soru sayılmaz, açılmaz.
7. **Dondurma:** Portföy kıyası (P2) hüküm verene kadar yeni alarm türü, yeni Pine sinyali ve yeni brifing altyapısı eklenmez. Hata düzeltmeleri ve veri bakımı serbesttir.
   **(09.12 değişikliği — ONAYLANDI 09.12.2026)** İstisna: yayımlanmış literatürde ekonomik gerekçesi olan aday sinyaller P2'yi beklemeden ön kayıtla test edilebilir. Koşullar:
   - (a) Ön kayıt ve kural 2–4 (gerekçe, en az 10 seans ufuk, maliyet, plasebo ve kontrol) eksiksiz.
   - (b) Tarihsel test yalnız literatür bulgusunun **dışındaki** dönemde yapılır ve en fazla TARIHSEL_TEYIT verir (kural 5 korunur: geçmiş veri hüküm değildir).
   - (c) TARIHSEL_TEYIT alan aday yalnız **gölge** izlenir: Python'da hesaplanır, brifingde "aday (gölge)" etiketiyle görünür; Telegram'a gitmez, AKSIYON etiketi almaz, Pine'a canlı sinyal olarak girmez.
   - (d) Canlı kullanım (bildirim, AKSIYON adayı, Pine'da canlı sinyal) yalnız ileri dönem GEÇTİ hükmüyle ve P2 ile birlikte değerlendirilir.
   - (e) Her hükmün yanında defterin toplam deneme sayısına göre düzeltilmiş eşik bilgi olarak yazılır.
8. **Giriş alarmları "yalnız bilgi" statüsündedir.** İşlem kararı için kullanılmaları portföy kıyasının KATKI_VAR hükmüne bağlıdır.
9. **Gerçek sonuç ölçülür (02.12 eki: elle giriş yok).** Kaynak, TradeMaster'dan aylık indirilen hesap ekstresidir (CSV ya da PDF; Altuğ indirir, otomatik aracı kurum girişi yapılmaz). Gerçekleşen işlemler ve aylık getiri bir betikle çıkarılır, nakit (politika faizi) ve P1 ile karşılaştırılır. `data/portfoy.json` ekstreden üretilir, elle doldurulmaz. Ekstre hesap numarası ve kişisel bilgi içerdiği için herkese açık depoya ham hâliyle konmaz; yalnız işlem tarihi, sembol, yön, adet, fiyat ve tutar çıkarılır.

### Ek kurallar (04.12, paket79 — dış değerlendirme sonrası komite önerisi; bu dosyanın commit'iyle yürürlüğe girer)

10. **Deneme defteri zorunlu.** Geçmiş veride değerlendirilen her kural ve varyant bir denemedir; `data/*/deneme_kaydi.json` ya da `config/arastirma_aileleri.yaml` ile `arastirma_defteri.py`'ye girer. Her `ON_KAYIT_*.md` bir aileye bağlı olmalıdır (CI kontrol eder). Deflated Sharpe'ta deneme sayısı defterin toplamıdır (alt sınır; 04.12'de 129); ayrıca iki katı ile duyarlılık raporlanır.
11. **Canlı karar standardı.** Bir kural ancak şunların **hepsini** sağlarsa gerçek para için işlem adayı olur:
    - ileri dönem hükmü GEÇTİ (kural 5);
    - veri sözleşmesi GEÇTİ, nokta-zaman evren ve temel veri;
    - tek yön %0,25 maliyetle nakitten iyi;
    - kural kurulurken görülmemiş en az bir dönemde teyit;
    - ait olduğu ailede PBO < 0,25;
    - defter sayısıyla DSR > 0,95;
    - stres: maliyet 2 kat, en iyi 3 ay hariç ve en kötü rejimde kabul edilebilir;
    - Altuğ'un belirlediği azami düşüş ve pozisyon sınırlarına uyum.
12. **Yaşam döngüsü ve yöntem.**
    - Aşamalar: Fikir → Ön kayıt → Keşif → İç doğrulama → Bağımsız doğrulama → Gölge portföy (ileri kayıt) → Küçük sermaye → Kademeli büyütme → Emeklilik. Her modelin aşaması `MODEL_KARTLARI.md`'de tutulur. Bir aşama atlanmaz.
    - İleri getiri pencereleri çakışan olay çalışmalarında (H tipi, ör. 20 günlük ufuk) arındırılmış (purged) bölme ve ambargo zorunludur. Aylık, çakışmasız portföy getirilerinde gerekmez; orada PBO/CSCV kullanılır.
    - Her sonuç meta verisi (`sonuc_meta.py`: veri tarihi, sağlayıcı, düzeltme, kaynak özeti, commit) taşır.
13. **Nokta-zaman evren varsayılandır.** **(ONAYLANDI 11.12.2026 — Altuğ "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince yürürlüğe girer)**
    - Geçmiş veride yapılan her yeni test, her tarihte o tarihteki gerçek endeks üyeleriyle yapılır (`data/arsiv/endeks_uyelik_geri/bist100.json`). Bugünkü listeyle (`config/bist100_uyeler.txt`) ya da bugünden seçilmiş sabit bir sembol listesiyle yapılan geçmiş test yalnız duyarlılık amacıyla, ön kayıtta gerekçesi yazılarak yapılabilir.
    - Bugünkü liste ya da sabit evrenle alınmış olumlu bir tarihsel sonuç (bugün: H2 ZAYIF, A4 risk adayı), nokta-zaman evrenle tekrarlanmadan karar dayanağı yapılmaz. Tekrar yeni deneme sayılır.
    - Fiyatı bulunamayan eski üyelerin oranı ve bunlar için yapılan varsayım (dışlama ya da son işlem getirisi) sonuçla birlikte yazılır.
    - İleri dönem ölçümleri (her gün o günün listesiyle seçim) tanım gereği nokta-zamandır.
    - Denetim: `pit_envanter.py` (haftalık) yürürlük tarihinden sonra açılan ve nokta-zaman dışı evren kullanan deneme klasörlerini `KURAL13` olarak işaretler.

## Açık sorular

| # | Soru | Ön kayıt | Hüküm ne zaman |
|---|---|---|---|
| 1 | Alarm sistemi (P2) ve faktör portföyü (P3) portföy düzeyinde P1'i ve kendi plasebosunu geçiyor mu? | `ON_KAYIT_PORTFOY_KIYAS.md` | Onaydan ≥ 120 işlem günü sonra |
| 2 | ~~H10c'nin kenarı zamanlama mı, hisse özelliği mi?~~ KAPANDI 08.12 (KENAR_YOK). Yuva: ÇIKIŞ ailesi (onaylanınca) | `ON_KAYIT_CIKIS.md` | Ön kayıtta |
| 3 | Literatüre dayalı aday sinyaller (A4, A2 ileri) | `ON_KAYIT_ADAY_SINYALLER.md` | 25 dönem |
| 4 | (09.12b, onaylanınca) Likidite rejimi P1'i iyileştirir mi? | `ON_KAYIT_LIKIDITE.md` | ≥ 120 işlem günü ve ≥ 10 SIKI gün |

**Ek 11.12-Y (ONAYLANDI; `ON_KAYIT_ADAY_TABLOSU.md` onayıyla yürürlüğe girer):** Yuva 5 — **Günlük aday tablosu (gölge ölçüm)**. Yalnız ileri dönem; sinyal, alarm, Telegram, AKSIYON ve Pine üretmez; mevcut katmanları birleştirip ölçer. Kural 1'in yuva sınırına bu ek ile bir istisna yapılır; yuva 5 kapanınca (hüküm ya da kural 6) yeniden açılmaz, sıradaki soru mevcut kurala göre bekler.

**Ek 11.12-B (ONAYLANDI, İSTEĞE BAĞLI; Altuğ ayrıca "Ek 11.12-B ONAYLANDI" yazarsa yürürlüğe girer):** Kural 7'ye istisna — ADAY_TABLOSU'nun ARAŞTIR / İZLE satırları brifinge **"aday tablosu (gölge, ölçümde; işlem önerisi değildir)"** başlığıyla girebilir. Onaylanmazsa tablo yalnız depoda (`data/aday_tablosu/sonuc.md`) durur ve hüküm GEÇTİ olana kadar brifinge girmez.

**Ek 24.12 (ONAYLANDI 24.12.2026; bu dosyanın ve `ON_KAYIT_FED_DOLAR.md`'nin commit'iyle yürürlüğe girer):** Yuva 6 — **Fed net likiditesi + dolar → Nasdaq-100 sonraki 3 ay (FD1)**. Yalnız ölçüm; sinyal, alarm, Telegram, AKSIYON, Pine ve portföy ağırlığı üretmez, brifinge girmez. Kural 1'in yuva sınırına bu ek ile istisna yapılır. Aşama A (2003–2014) teyit etmezse yuva hemen kapanır ve yeniden açılmaz.

**Ek 30.12 (ONAYLANDI 30.12.2026; bu dosyanın ve `ON_KAYIT_DIP_SWING.md`'nin commit'iyle yürürlüğe girer):** Yuva 7 — **Aşırı satımdan al, aşırı alımda sat (DIP_SWING)**. Tarihsel, bir kez; sinyal, alarm, Telegram, AKSIYON, Pine ve portföy ağırlığı üretmez, brifinge girmez. Kural 1'in yuva sınırına bu ek ile istisna yapılır. Hüküm TARIHSEL_TEYIT değilse yuva hemen kapanır ve yeniden açılmaz.

**Ek 30.12-T (ONAYLANDI 30.12.2026; bu dosyanın ve `ON_KAYIT_TREND_BILANCO.md`'nin commit'iyle yürürlüğe girer):** Yuva 8 — **Trendi yukarı ve bilançosu güçlü hisseyi al, trend bozulana kadar tut (TREND_BILANCO)**. Tarihsel, bir kez; sinyal, alarm, AKSIYON, Pine ve portföy ağırlığı üretmez, brifinge girmez. Yuva 7 (DIP_SWING) KENAR_YOK hükmüyle 30.12'de kapandı. Kural 1'in yuva sınırına bu ek ile istisna yapılır. Hüküm TARIHSEL_TEYIT değilse yuva hemen kapanır ve yeniden açılmaz.

**Ek 31.12 (ONAYLANDI 31.12.2026; bu dosyanın commit'iyle yürürlüğe girer):** Yuva 8 (TREND_BILANCO) 30.12'de KENAR_YOK hükmüyle kapandı ve yeniden açılmaz. Kural 12'nin meta verisi şartı denetlenir hâle gelir: 31.12.2026'dan sonra eklenen ve deneme kaydı yazan her betik `sonuc_meta.py` kullanır; kullanmazsa CI testi kırmızı olur (`tests/test_paket215.py`; önceki betikler adıyla istisnadır). Bilanço tarihi duyarlılığı (`ON_KAYIT_TARIH_DUYARLILIK.md`) yeni soru değildir, yuva açmaz ve hüküm değiştirmez.

**Ek 31.12-E (ONAYLANDI 31.12.2026; bu dosyanın ve `ON_KAYIT_ETIKET.md`'nin commit'iyle yürürlüğe girer):** Yuva 9 — **Grafik etiketlerinin değeri (ETIKET)**: ELITE/REAL/LIDER'de almak, TP2'de satmak. Yalnız ileri dönem, yalnız gölge akış, tek bakış. Alarm, Telegram, AKSIYON ve portföy ağırlığı üretmez, brifinge girmez. V163.4 gölge kodundaki etiket kaydı telemetridir (kural 7). Kural 1'in yuva sınırına bu ek ile istisna yapılır.

## Sıradaki aday sorular (sırayla; açık soru kapanınca biri açılır)

0. **(04.12, paket80; sıranın başına) Satış/çıkış ailesi — portföy modellerinde tez bozulması ve risk çıkışı.**
   - **Kapsam:** Aylık dengeleme arasında pozisyondan çıkış.
     - Tez bozulması: yeni bilanço kötüleşmesi, kâr beklentisi düşüşü, KAP risk olayı.
     - Zaman stopu: 20/40 gün.
     - Göreli güç kaybı: hisse/XU100.
   - **Ölçüler (kural başına):** Erken satış oranı, kaçırılan getiri, düşüşten korunma, tekrar giriş süresi, maliyet, portföy azami düşüşüne katkı. Tavan/taban dolmama ve gerçekçi maliyetle (`uygulanabilirlik.py`) ölçülür.
   - **Önceki bulgu:** Alarm girişlerinde sabit %5 stop gerçekçi uygulamada pahalı çıktı (R3c STOP_PAHALI). Bu yüzden ön kayıtta yalnız tez/zaman/göreli güç çıkışları yer alır; fiyat stopları ancak R3c'den farklı bir ekonomik gerekçeyle girer.

1. **Makro rejim filtresi P1'i iyileştirir mi?** Gerekçe: bu evrende hareketi makro sürüklüyor. Aday göstergeler: ağırlıklı fonlama maliyeti − politika faizi farkı, TL tahvil 2 yıllık faizin 20 günlük değişimi, kurdaki sıçrama, yabancı haftalık hisse akımı. Soru, P1'in nakit/XU030 ağırlığını iyileştirip iyileştirmediğidir; hisse seçimi değil.
2. **Analist hedef revizyon genişliği** (`data/analist_hedef/revizyon.md`; ilk 21 günlük karşılaştırma Aralık sonunda). Gerekçe: revizyonlar yavaş yayılır, birden çok kurumun aynı yöndeki revizyonu bilgi taşır.
3. **Bilanço sonrası fiyat kayması** (H4 ZAYIF çıkmıştı). Yalnız yeni ve ekonomik gerekçeli bir tasarımla (sürpriz ölçüsü, 20 günlük ufuk) açılabilir.

## Mimari kararlar (04.12, paket80)

- **Tek yayıncı (publisher) mimarisi:** Şimdilik ertelendi; 30 günlük izleme var.
  - Açılış ölçütü: 30 gün içinde bir push çakışması ya da `wf_denetim.py` kesin çakışması olursa geçiş başlar.
  - Yeni iş akışları için kural: tek klasöre ve yalnız kendi çıktılarına yazar, ortak dosyaya yazan iş aynı concurrency grubunda olur.
  - **(11.12 durum notu)** Açılış ölçütü 10.12'de tetiklendi: `wf_denetim.py` 1 kesin çakışma (`data/arsiv/bist_duyuru`, iki iş akışı). Çakışma paket110'da yazıcıları alt klasörlere ayırıp ortak gruba alarak giderildi; bugün kesin çakışma 0. Kural gereği tek yayıncıya geçişin başlayıp başlamayacağı Altuğ'un kararıdır.
  - **(11.12 karar — Altuğ: aşamalı geçiş)** 1) Denetimin "olası çakışma" bulduğu 28 çift giderildi: geniş `git add data/<klasör>` satırları yalnız betiğin yazdığı dosyalara daraltıldı (12 iş akışı); gerçekten aynı dosyayı yazan iki iş akışı (`data/endeks_kap/liste.json`) aynı gruba alındı; denetimin glob ve döngü okuması düzeltildi. Sonuç: kesin 0, olası 0. 2) Yeni iş akışları commit için ortak `yayinla.sh` adımını dar yollarla kullanır. 3) **Tam geçiş tetikleyicisi:** gerçek bir push reddi (5 denemede başarısız) ya da yeni bir kesin çakışma.
- **Sonuç meta verisi zorunlu:** Canlı ileri kayıtlarda (P3, P5–P8, portföy kıyası, H10d) ve yeni araştırmalarda zorunlu. Hükmü verilmiş eski H testleri yeniden çalıştırılmadıkça değiştirilmez.

## Sadeleştirme (02.12 durumu)

Tek brifing düzenine geçildi (paket65, 01.12): sabah brifingi akşam denetimini ve bilanço görevini içeriyor; akşam denetiminin mekanik kısmı `aksam_denetim.py` ile Actions'ta. Öğle brifingi için karar Altuğ'da.
