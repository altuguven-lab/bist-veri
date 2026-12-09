# Brifing hazırlık (2026-12-09 05:11 TR)

Yalnız depo dosyalarından üretildi. Salt veri, tavsiye değildir.

## Açık maddeler (Teyitsiz listesinin başlangıcı)

- kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-10 TCMB PPK faiz karari - birincil kaynakla teyit edilmedi
- TÜİK takvimi (Actions): durum KESIF (ayristirici kesif asamasinda)

## Çelişkiler ve kararlar

| Konu | A | B | Karar | Durum |
|---|---|---|---|---|

## Dosya tazeliği

| Kaynak | Üretim (TR) | Yaş (sa) | İzin (sa) | Durum |
|---|---|---|---|---|
| TCMB yayin akisi | 2026-12-09 03:52 | 1.3 | 8 | GUNCEL |
| TCMB duyuru metinleri | 2026-12-09 03:52 | 1.3 | 8 | GUNCEL |
| TCMB PPK karar gecmisi | 2026-12-09 03:52 | 1.3 | 8 | GUNCEL |
| TCMB EVDS (kur, politika faizi) | 2026-12-09 03:07 | 2.1 | 26 | GUNCEL |
| Kurum taramasi (SPK/Takasbank/TSPB/BIST) | 2026-12-09 03:45 | 1.4 | 26 | GUNCEL |
| KAP PDF ozetleri | 2026-12-08 21:03 | 8.1 | 26 | GUNCEL |
| Arastirma akisi | 2026-12-09 04:29 | 0.7 | 26 | GUNCEL |
| Kurum kumesi | 2026-12-09 03:45 | 1.4 | 26 | GUNCEL |
| TUIK takvimi | 2026-12-09 03:52 | 1.3 | 26 | GUNCEL |
| TUIK bultenleri | 2026-12-09 03:55 | 1.3 | 26 | GUNCEL |
| TCMB faiz tablolari | 2026-12-09 03:56 | 1.3 | 26 | GUNCEL |
| Endeks/kur (Yahoo) | 2026-12-08 22:22 | 6.8 | 18 | GUNCEL |
| BIST resmi | 2026-12-09 04:21 | 0.8 | 26 | GUNCEL |
| TL tahvil | 2026-12-08 18:12 | 11.0 | 26 | GUNCEL |
| Takvim (takvim.json) | 2026-12-01 12:00 | 185.2 | 216 | GUNCEL |
| Kuresel asya | 2026-12-08 22:01 | 7.2 | 26 | GUNCEL |
| Kuresel avrupa | 2026-12-08 23:22 | 5.8 | 26 | GUNCEL |
| Kuresel amerika | 2026-12-09 03:16 | 1.9 | 26 | GUNCEL |

## TCMB duyuruları (son 7 gün)


## Politika faizi

- PPK son karar: {'tarih': '2026-10-22', 'duyuru_no': '2026-45', 'link': 'https://www.tcmb.gov.tr/wps/wcm/connect/tr/tcmb+tr/main+menu/duyurular/basin/2026/duy2026-45', 'politika_faizi': 36.0, 'onceki': 37.0, 'karar': 'indirim', 'ifade': 'politika faizi olan bir hafta vadeli repo ihale faiz oranının yüzde 37’den yüzde 36', 'gecelik_borc_verme': 39.0, 'gecelik_borc_alma': 34.5}
- EVDS (aylık BIS serisi): {'donem': '2026-10', 'deger': 36.0, 'seri': 'TP.BISPOLFAIZ.TUR (aylik, BIS)'}
- TCMB faiz tabloları (2026-12-09 03:56, OK): bir_hafta_repo 2026-10-23 alma None / verme 36.0; gecelik 2026-10-23 alma 34.5 / verme 39.0; gec_likidite_penceresi 2026-10-23 alma 0.0 / verme 42.0 · PPK ile: UYUMLU

## TÜİK bültenleri (2026-12-09 03:55; liste HATA, içerik OK)

- Veri durumu: ESKI_VERI · son başarılı liste: 2026-12-08T22:41:48.109762+00:00 · son başarısız deneme: 2026-12-09T00:55:29.388687+00:00
- [Sağlık Harcamaları İstatistikleri 2025](https://veriportali.tuik.gov.tr/tr/press/58148) · ATLANDI
- [Türkiye Spor Kültürü Araştırması 2025](https://veriportali.tuik.gov.tr/tr/press/62068) · ATLANDI
- [Finansal Yatırım Araçlarının Reel Getiri Oranları Kasım 2026](https://veriportali.tuik.gov.tr/tr/press/58226) · ATLANDI
- [Eğitim Harcamaları İstatistikleri 2025](https://veriportali.tuik.gov.tr/tr/press/58306) · ATLANDI
- [Yurt İçi Üretici Fiyat Endeksi Kasım 2026](https://veriportali.tuik.gov.tr/tr/press/58036) · OK · aylık %1.31, yıllık %28.0
- [Tüketici Fiyat Endeksi Kasım 2026](https://veriportali.tuik.gov.tr/tr/press/58299) · OK · aylık %1.11, yıllık %30.08

## Alarm sayımı (aylık arşiv, eventId tekil)

- 2026-12-08 (onceki_is_gunu): 86 alarm (GUNLUK_OZET hariç: 32)
  - AKSİYON (karne KALİTELİ): - · İZLE (karne ADAY): -
  - BİLGİ (işlem sinyali sayılmaz): IC_STOP 1, P3_HACIM_BEKLE 11, P3_RADAR 1, P4_HAZIRLIK 24, SEKTOR_ROTASYONU 49
  - SPK süzgecindeki sembollerde alarm (BİLGİ): ASTOR P3_HACIM_BEKLE 2, ASTOR P4_HAZIRLIK 2, ASTOR SEKTOR_ROTASYONU 1, TRALT IC_STOP 1, TRALT P3_HACIM_BEKLE 1, TRALT P4_HAZIRLIK 1, TRALT SEKTOR_ROTASYONU 1
- 2026-12-09 (bugun): 0 alarm (GUNLUK_OZET hariç: 0)
  - AKSİYON (karne KALİTELİ): - · İZLE (karne ADAY): -
  - BİLGİ (işlem sinyali sayılmaz): -
- Son alarm: 2026-12-08 18:11 TR · tekil kayıt 3260
- Not: Sayim aylik arsiv + latest, eventId tekil. 'karar' giris motorunun durumudur; cikis alarmlarinda celiski sayilmaz.
- Etiket kuralı (alarm_etiket.py): karne KALİTELİ → AKSİYON (giriş türünde ayrıca portföy kıyası KATKI_VAR; yoksa İZLE), ADAY → İZLE, diğerleri BİLGİ; SPK süzgecindeki sembolde her tür BİLGİ.

## Hedef/fiyat oranı tuhaf kayıtlar (hedef olarak yazılmaz)

- DOAS Deniz Yatırım 2026-12-03: hedef 255.0 / kapanış 107.1 = 2.38
- DOAS Gedik Yatırım 2026-12-02: hedef 257.9 / kapanış 107.1 = 2.41
- FROTO Gedik Yatırım 2026-12-02: hedef 166.4 / kapanış 63.9 = 2.6

## SPK bültenleri (son 7 gün)

- 2026/89: OK · karar türleri {'ilke_karari': 5, 'halka_arz_onayi': 2} · BIST100 geçen []
- 2026/88: OK · karar türleri {'islem_yasagi': 4, 'tedbir': 4, 'suc_duyurusu': 1, 'idari_para_cezasi': 1, 'tasfiye': 1, 'ilke_karari': 2, 'halka_arz_onayi': 3} · BIST100 geçen []

## Düzenleme takvimi ve SPK süzgeci (spk_suzgec.py)

- 2026-12-31 (22 gün): Kredili islemlerde ozkaynak oraninin esnek uygulanmasi seans sonunda sona erer (yeni karar yoksa) · etki: Uzatilmazsa Ocak basinda teminat tamamlama satislari; kaldiracli alimin yogun oldugu kucuk hisseler · teyit: birincil
- 2027-01-31 (53 gün): Yatirim fonlarinda portfoy ve yatirim sinirlamalarina nihai ve tam uyum (kademeli uyum yok) · etki: Fonlarin yogunlastigi hisselerde Ocak sonuna kadar satis baskisi olasiligi · teyit: birincil
- SPK yaptırım bölümlerinde geçen (90 gün ya da tedbir süresi): ALKLC, ANELE, BARMA, BAYRK, BIGEN, BTCIM, DERHL, DESPC, DSTKF, EDATA, EPLAS, ESEN, EUKYO, GESAN, GOZDE, GRTHO, GSDDE, GUNDG, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD
- Gerçek para süzgecinde hariç (manipülasyon/bilgi suistimali gerekçeli ya da suç duyurusu): ALKLC, ANELE, BARMA, BAYRK, BIGEN, BTCIM, DERHL, DESPC, DSTKF, EDATA, EPLAS, ESEN, EUKYO, GESAN, GOZDE, GRTHO, GSDDE, GUNDG, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KONYA, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SELEC, SKBNK, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRALT, TRHOL, TUKAS, VSNMD
- Pay satış bilgi formu (14 gün): -
- Son seçimlerde uyarı: -

## Bilanço (bilanco_uyari.json)

- Kapsama: {'toplam_sembol': 32, 'tarihi_olan': 32, 'kapsama_pct': 100.0, 'celiskili': 0}
- Son tarihi geçmiş, açıklama yok: []
- Bekleyen: 0 kayıt

## İleri tarihli teyitsiz takvim maddeleri (haftalık bakım; bugünün açığı değil)

- (yok)

## Çelişki kuralları

- Celiski ancak iki deger AYNI tarihe/ana ve AYNI tanima aitse yazilir (ayni gun kapanisi, ayni seri, ayni kontrat).
- Arama motoru ozeti (snippet) tek basina celiski kaynagi olamaz; sayfanin kendi tarihi gorulmeden kullanilmaz.
- Oncelik: depodaki birincil kayit (kurumun kendi sayfasindan Actions ile okunmus) > TCMB EVDS > haber sitesi.
- Politika faizi icin esas data/tcmb_ppk.json (PPK duyuru metni). EVDS TP.BISPOLFAIZ.TUR aylik BIS serisidir; farki celiski degil tanim farkidir.
- Kapanista borsaistanbul.com (bist_resmi), kurda TCMB gosterge kuru esastir; Yahoo gecikmeli akistir ve yalniz gun ici seyir icin kullanilir.
- endeks_intraday.json'da degisim_guvenilir=false olan gostergenin degisim yuzdesi tek basina yazilmaz; uyari ve son bara gore degisim birlikte verilir.
- Tanim/zaman farkindan dogan fark 'cozuldu' diye yazilir ve Teyitsiz'e girmez.

Gözlem amaçlıdır, tavsiye değildir.
