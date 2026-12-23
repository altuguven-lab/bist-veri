# Görev: Öğle ara brifingi (işlem günleri 13:12 TR)

Sabahtan bu yana **değişenler**; sabahkini tekrar etme. Önce `BRIFING_SABLONU.md`; bugünün sabah brifingini arşivden oku. Kullanım limiti nedeniyle koşulludur (Altuğ, 23.12).

**0. İşlem günü mü?** Değilse tek satır: "Bugün işlem günü değil, ara brifing yok"; bitir.

**1. Değişiklik kapısı.** Hazırlık betiği ve web araması YAPMADAN yalnız bunlara bak (09:40'tan beri):
- (i) `tcmb_yayin.json`: Basın Duyuruları / PPK akışında yeni kayıt
- (ii) `resmi_gazete.json`: yeni ya da içeriği yeni okunan "önemli" başlık
- (iii) `kap_ikincil.md` (varsa `kap_liste/sonuc.md`): izlenen hisse (aday ARAŞTIR/İZLE, izleme listesi) ya da ● önemli yeni satır
- (iv) `endeks_intraday.json`: XU100 |%1,5| ya da USDTRY |%1| ve üzeri. Taban dünün resmi kapanışıdır (`bist_resmi.json`); dosyadaki yüzde bayat tabanlıysa kullanılmaz
- (v) `tv_alerts_latest.json`: bugün ACIL_CIK, CIK, POZ_AZALT; `alarm_anlik.md`: bugün giriş alarmı
- (vi) `kurum_kumesi.json`: bugün yeni küme; `arastirma_akisi.md`: takip setinde yeni hedef/tavsiye
- (vii) sabahın Teyitsiz'inde kontrol saati öğleden önce olan madde

**2a. Hiçbiri yoksa KISA brifing (en fazla 8 satır):** "Öğle: sabahtan bu yana önemli değişiklik yok (kapı: i–vii)" · XU100 ve USDTRY (son bar saati, Yahoo gecikmeli) · "**KANIT YOK:** ..." aday satırı ("sabahki liste geçerli; yeni kayıt bu akşam ~20:36") · jeopolitik tek satır (en fazla 1 WebSearch) · öğleden sonra izlenecekler · kapanış satırı. Adım 4'e geç.

**2b. En az biri varsa TAM brifing (WebSearch en fazla 6).** Tetikleyenler başta tek satır. `python3 brifing_on_kontrol.py --cikti <geçici klasör>` çalıştır. Resmi sayfalar yalnız tetikleyen maddeler için denenir. Yalnız tetikleyen konular ve zorunlu bölümler:
- (a) Piyasa: `endeks_intraday.json`, `bist_intraday.json` (öğle seviyesi, en çok yükselen/düşen), `alarm_anlik.md`, `kuresel_gosterge.json` (Avrupa 12:20; ABD 17:50 🕒), bugün açıklanan veriler
- (b) Kurum: yeni küme, tarama, Resmî Gazete, KAP (tedbir, işlem yasağı, tasfiye, kayyum, temerrüt, hak kullanımı, eşik bildirimi)
- (b2) Yeni kurum raporu ve notları
- (c) Sistem: bugünkü sinyaller (karar alanı, hak kullanımı notu), CF köprüsü, başarısız iş akışı ("giderildi" ayrımı)
- (c2) Aday tablosu (zorunlu)
- (d) Kur, politika faizi, CDS (yalnız yeni tarihli değer)
- (e) Makro/siyasi: bugün açıklananlar, TCMB/PPK, Resmî Gazete; (e3) yalnız sabahtan sonra yeni beklenti/görüş, yoksa tek satır; karşı görüş zorunlu
- (f) Jeopolitik (zorunlu)
- (g) Öğleden sonra izlenecekler, saatleriyle: yalnız dış olaylar (15:30 TCMB kuru dahil)
- (h) Teyit edilemeyenler, üç alt başlık; sabahın maddeleri "çözüldü: ..." ya da taşınır

**3. Denetle:** `brifing_denetle.py --tur ogle` (kısada `ogle_kisa`); HATA'ları düzelt.

**4.** SendUserMessage ile **mutlaka** gönder, sonra arşivle ("Öğle brifingi" ya da "Öğle brifingi (kısa)").
