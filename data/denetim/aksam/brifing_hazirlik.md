# Brifing hazırlık (2026-12-07 19:57 TR)

Yalnız depo dosyalarından üretildi. Salt veri, tavsiye değildir.

## Açık maddeler (Teyitsiz listesinin başlangıcı)

- duzenleme takvimi kredili_ozkaynak_esnekligi_bitis: 2026-12-31 - birincil kaynakla teyit edilmedi
- duzenleme takvimi fon_portfoy_siniri_tam_uyum: 2026-12-31 - birincil kaynakla teyit edilmedi
- Bayat dosya: Endeks/kur (Yahoo) (son uretim 2026-12-04 18:44)

## Çelişkiler ve kararlar

| Konu | A | B | Karar | Durum |
|---|---|---|---|---|
| BRENT onceki kapanis | onceki_kapanis 92.94 (gunluk_seri) | onceki gun son bar 90.64 | Vade/kontrat farki olasi; yuzde tek basina yazilmaz, son bara gore %-3.22 birlikte verilir. | cozuldu |
| AKBNK hedef (Phillip Capital) | 93.95 TL (2026-11-30), 93.7 TL (2026-12-04) | ayni kurum, 7 gun | Tarihler farkliysa revizyon (sonuncusu esas); ayni gunse kaynak farki - kurumun raporuna bakilir. | cozuldu |

## Dosya tazeliği

| Kaynak | Üretim (TR) | Yaş (sa) | İzin (sa) | Durum |
|---|---|---|---|---|
| TCMB yayin akisi | 2026-12-07 17:22 | 2.6 | 8 | GUNCEL |
| TCMB duyuru metinleri | 2026-12-07 17:22 | 2.6 | 8 | GUNCEL |
| TCMB PPK karar gecmisi | 2026-12-07 17:22 | 2.6 | 8 | GUNCEL |
| TCMB EVDS (kur, politika faizi) | 2026-12-07 16:18 | 3.7 | 26 | GUNCEL |
| Kurum taramasi (SPK/Takasbank/TSPB/BIST) | 2026-12-05 05:54 | 62.1 | 74 | GUNCEL |
| KAP PDF ozetleri | 2026-12-07 18:57 | 1.0 | 26 | GUNCEL |
| Arastirma akisi | 2026-12-07 18:53 | 1.1 | 26 | GUNCEL |
| Kurum kumesi | 2026-12-07 13:09 | 6.8 | 26 | GUNCEL |
| TUIK takvimi | 2026-12-07 17:22 | 2.6 | 26 | GUNCEL |
| TUIK bultenleri | 2026-12-07 17:24 | 2.6 | 26 | GUNCEL |
| TCMB faiz tablolari | 2026-12-07 17:24 | 2.5 | 26 | GUNCEL |
| Endeks/kur (Yahoo) | 2026-12-04 18:44 | 73.2 | 66 | BAYAT |
| BIST resmi | 2026-12-07 19:31 | 0.4 | 26 | GUNCEL |
| TL tahvil | 2026-12-07 18:12 | 1.7 | 26 | GUNCEL |
| Takvim (takvim.json) | 2026-12-01 12:00 | 152.0 | 216 | GUNCEL |
| Kuresel asya | 2026-12-07 08:21 | 11.6 | 26 | GUNCEL |
| Kuresel avrupa | 2026-12-07 12:21 | 7.6 | 26 | GUNCEL |
| Kuresel amerika | 2026-12-07 17:51 | 2.1 | 26 | GUNCEL |

## TCMB duyuruları (son 7 gün)


## Politika faizi

- PPK son karar: {'tarih': '2026-10-22', 'duyuru_no': '2026-45', 'link': 'https://www.tcmb.gov.tr/wps/wcm/connect/tr/tcmb+tr/main+menu/duyurular/basin/2026/duy2026-45', 'politika_faizi': 36.0, 'onceki': 37.0, 'karar': 'indirim', 'ifade': 'politika faizi olan bir hafta vadeli repo ihale faiz oranının yüzde 37’den yüzde 36', 'gecelik_borc_verme': 39.0, 'gecelik_borc_alma': 34.5}
- EVDS (aylık BIS serisi): {'donem': '2026-10', 'deger': 36.0, 'seri': 'TP.BISPOLFAIZ.TUR (aylik, BIS)'}
- TCMB faiz tabloları (2026-12-07 17:24, OK): bir_hafta_repo 2026-10-23 alma None / verme 36.0; gecelik 2026-10-23 alma 34.5 / verme 39.0; gec_likidite_penceresi 2026-10-23 alma 0.0 / verme 42.0 · PPK ile: UYUMLU

## TÜİK bültenleri (2026-12-07 17:24; liste HATA, içerik LISTE_YOK)

- Veri durumu: VERI_YOK · son başarılı liste: -

## Alarm sayımı (aylık arşiv, eventId tekil)

- 2026-12-04 (onceki_is_gunu): 88 alarm (GUNLUK_OZET hariç: 32)
  - AKSİYON (karne KALİTELİ): - · İZLE (karne ADAY): -
  - BİLGİ (işlem sinyali sayılmaz): IC_STOP 1, P3_HACIM_BEKLE 17, P3_RADAR 3, P3_SKOR_AL 1, P4_HAZIRLIK 36, SEKTOR_ROTASYONU 29, TASIMA 1
  - SPK süzgecindeki sembollerde alarm (BİLGİ): ASTOR P3_HACIM_BEKLE 1, ASTOR P3_RADAR 1, ASTOR P4_HAZIRLIK 2, ASTOR SEKTOR_ROTASYONU 1, TRALT SEKTOR_ROTASYONU 2
- 2026-12-07 (bugun): 68 alarm (GUNLUK_OZET hariç: 32)
  - AKSİYON (karne KALİTELİ): - · İZLE (karne ADAY): -
  - BİLGİ (işlem sinyali sayılmaz): IC_STOP 5, P2_ADAY 2, P3_HACIM_BEKLE 10, P3_RADAR 1, P4_HAZIRLIK 10, SEKTOR_ROTASYONU 39, TASIMA 1
  - SPK süzgecindeki sembollerde alarm (BİLGİ): TRALT IC_STOP 2
- Son alarm: 2026-12-07 18:11 TR · tekil kayıt 3142
- Not: Sayim aylik arsiv + latest, eventId tekil. 'karar' giris motorunun durumudur; cikis alarmlarinda celiski sayilmaz.
- Etiket kuralı (alarm_etiket.py): karne KALİTELİ → AKSİYON (giriş türünde ayrıca portföy kıyası KATKI_VAR; yoksa İZLE), ADAY → İZLE, diğerleri BİLGİ; SPK süzgecindeki sembolde her tür BİLGİ.

## Hedef/fiyat oranı tuhaf kayıtlar (hedef olarak yazılmaz)

- DOAS Deniz Yatırım 2026-12-03: hedef 255.0 / kapanış 108.4 = 2.35
- DOAS Gedik Yatırım 2026-12-02: hedef 257.9 / kapanış 108.4 = 2.38
- FROTO Gedik Yatırım 2026-12-02: hedef 166.4 / kapanış 65.0 = 2.56
- ARCLK Gedik Yatırım 2026-12-01: hedef 135.9 / kapanış 58.55 = 2.32
- TSKB İş Yatırım 2026-12-01: hedef 20.0 / kapanış 8.68 = 2.3
- MGROS Garanti BBVA Yatırım 2026-11-30: hedef 856.1 / kapanış 388.25 = 2.21
- SOKM Garanti BBVA Yatırım 2026-11-30: hedef 90.0 / kapanış 35.48 = 2.54
- LMKDC Garanti BBVA Yatırım 2026-11-30: hedef 56.0 / kapanış 19.53 = 2.87
- EKGYO Garanti BBVA Yatırım 2026-11-30: hedef 42.0 / kapanış 15.08 = 2.79
- RGYAS Garanti BBVA Yatırım 2026-11-30: hedef 398.0 / kapanış 148.0 = 2.69

## SPK bültenleri (son 7 gün)

- 2026/88: OK · karar türleri {'islem_yasagi': 4, 'tedbir': 4, 'suc_duyurusu': 1, 'idari_para_cezasi': 1, 'tasfiye': 1, 'ilke_karari': 2, 'halka_arz_onayi': 3} · BIST100 geçen []
- 2026/87: OK · karar türleri {'islem_yasagi': 8, 'tedbir': 17, 'suc_duyurusu': 31, 'idari_para_cezasi': 1, 'halka_arz_onayi': 1} · BIST100 geçen []

## Düzenleme takvimi ve SPK süzgeci (spk_suzgec.py)

- 2026-12-31 (26 gün): Kredili islemlerde ozkaynak oraninin esnek uygulanmasi seans sonunda sona erer (yeni karar yoksa) · etki: Uzatilmazsa Ocak basinda teminat tamamlama satislari; kaldiracli alimin yogun oldugu kucuk hisseler · teyit: ikincil
- 2026-12-31 (26 gün): Yatirim fonlarinda portfoy ve yatirim sinirlamalarina tam ve nihai uyum · etki: Fonlarin yogunlastigi hisselerde yil sonuna kadar satis baskisi olasiligi · teyit: ikincil
- SPK yaptırım bölümlerinde geçen (90 gün ya da tedbir süresi): ALKLC, ANELE, BIGEN, BTCIM, DSTKF, EDATA, EPLAS, ESEN, EUKYO, GESAN, GRTHO, GUNDG, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SELEC, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRHOL, TUKAS, VSNMD
- Gerçek para süzgecinde hariç (manipülasyon/bilgi suistimali gerekçeli ya da suç duyurusu): ALKLC, ANELE, BIGEN, BTCIM, DSTKF, EDATA, EPLAS, ESEN, EUKYO, GESAN, GRTHO, GUNDG, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SELEC, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRHOL, TUKAS, VSNMD
- Pay satış bilgi formu (14 gün): -
- Son seçimlerde uyarı: -

## Bilanço (bilanco_uyari.json)

- Kapsama: {'toplam_sembol': 32, 'tarihi_olan': 32, 'kapsama_pct': 100.0, 'celiskili': 0}
- Son tarihi geçmiş, açıklama yok: []
- Bekleyen: 0 kayıt

## İleri tarihli teyitsiz takvim maddeleri (haftalık bakım; bugünün açığı değil)

- takvim: 2026-12-10 TCMB PPK faiz karari - birincil kaynakla teyit edilmedi

## Çelişki kuralları

- Celiski ancak iki deger AYNI tarihe/ana ve AYNI tanima aitse yazilir (ayni gun kapanisi, ayni seri, ayni kontrat).
- Arama motoru ozeti (snippet) tek basina celiski kaynagi olamaz; sayfanin kendi tarihi gorulmeden kullanilmaz.
- Oncelik: depodaki birincil kayit (kurumun kendi sayfasindan Actions ile okunmus) > TCMB EVDS > haber sitesi.
- Politika faizi icin esas data/tcmb_ppk.json (PPK duyuru metni). EVDS TP.BISPOLFAIZ.TUR aylik BIS serisidir; farki celiski degil tanim farkidir.
- Kapanista borsaistanbul.com (bist_resmi), kurda TCMB gosterge kuru esastir; Yahoo gecikmeli akistir ve yalniz gun ici seyir icin kullanilir.
- endeks_intraday.json'da degisim_guvenilir=false olan gostergenin degisim yuzdesi tek basina yazilmaz; uyari ve son bara gore degisim birlikte verilir.
- Tanim/zaman farkindan dogan fark 'cozuldu' diye yazilir ve Teyitsiz'e girmez.

Gözlem amaçlıdır, tavsiye değildir.
