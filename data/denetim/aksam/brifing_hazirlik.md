# Brifing hazırlık (2026-12-04 19:57 TR)

Yalnız depo dosyalarından üretildi. Salt veri, tavsiye değildir.

## Açık maddeler (Teyitsiz listesinin başlangıcı)

- duzenleme takvimi kredili_ozkaynak_esnekligi_bitis: 2026-12-31 - birincil kaynakla teyit edilmedi
- duzenleme takvimi fon_portfoy_siniri_tam_uyum: 2026-12-31 - birincil kaynakla teyit edilmedi

## Çelişkiler ve kararlar

| Konu | A | B | Karar | Durum |
|---|---|---|---|---|
| BRENT onceki kapanis | onceki_kapanis 92.94 (gunluk_seri) | onceki gun son bar 90.64 | Vade/kontrat farki olasi; yuzde tek basina yazilmaz, son bara gore %-3.22 birlikte verilir. | cozuldu |
| AKBNK hedef (Phillip Capital) | 93.95 TL (2026-11-30), 93.7 TL (2026-12-04) | ayni kurum, 7 gun | Tarihler farkliysa revizyon (sonuncusu esas); ayni gunse kaynak farki - kurumun raporuna bakilir. | cozuldu |

## Dosya tazeliği

| Kaynak | Üretim (TR) | Yaş (sa) | İzin (sa) | Durum |
|---|---|---|---|---|
| TCMB yayin akisi | 2026-12-04 19:11 | 0.8 | 8 | GUNCEL |
| TCMB duyuru metinleri | 2026-12-04 19:11 | 0.8 | 8 | GUNCEL |
| TCMB PPK karar gecmisi | 2026-12-04 19:11 | 0.8 | 8 | GUNCEL |
| TCMB EVDS (kur, politika faizi) | 2026-12-04 18:40 | 1.3 | 26 | GUNCEL |
| Kurum taramasi (SPK/Takasbank/TSPB/BIST) | 2026-12-04 18:43 | 1.2 | 26 | GUNCEL |
| KAP PDF ozetleri | 2026-12-04 18:57 | 1.0 | 26 | GUNCEL |
| Arastirma akisi | 2026-12-04 18:51 | 1.1 | 26 | GUNCEL |
| Kurum kumesi | 2026-12-04 18:57 | 1.0 | 26 | GUNCEL |
| TUIK takvimi | 2026-12-04 19:11 | 0.8 | 26 | GUNCEL |
| TUIK bultenleri | 2026-12-04 19:14 | 0.7 | 26 | GUNCEL |
| TCMB faiz tablolari | 2026-12-04 19:14 | 0.7 | 26 | GUNCEL |
| Endeks/kur (Yahoo) | 2026-12-04 18:44 | 1.2 | 18 | GUNCEL |
| BIST resmi | 2026-12-04 19:32 | 0.4 | 26 | GUNCEL |
| TL tahvil | 2026-12-04 18:12 | 1.7 | 26 | GUNCEL |
| Takvim (takvim.json) | 2026-12-01 12:00 | 80.0 | 168 | GUNCEL |
| Kuresel asya | 2026-12-04 18:20 | 1.6 | 26 | GUNCEL |
| Kuresel avrupa | 2026-12-04 12:21 | 7.6 | 26 | GUNCEL |
| Kuresel amerika | 2026-12-04 17:51 | 2.1 | 26 | GUNCEL |

## TCMB duyuruları (son 7 gün)


## Politika faizi

- PPK son karar: {'tarih': '2026-10-22', 'duyuru_no': '2026-45', 'link': 'https://www.tcmb.gov.tr/wps/wcm/connect/tr/tcmb+tr/main+menu/duyurular/basin/2026/duy2026-45', 'politika_faizi': 36.0, 'onceki': 37.0, 'karar': 'indirim', 'ifade': 'politika faizi olan bir hafta vadeli repo ihale faiz oranının yüzde 37’den yüzde 36', 'gecelik_borc_verme': 39.0, 'gecelik_borc_alma': 34.5}
- EVDS (aylık BIS serisi): {'donem': '2026-10', 'deger': 36.0, 'seri': 'TP.BISPOLFAIZ.TUR (aylik, BIS)'}
- TCMB faiz tabloları (2026-12-04 19:14, OK): bir_hafta_repo 2026-10-23 alma None / verme 36.0; gecelik 2026-10-23 alma 34.5 / verme 39.0; gec_likidite_penceresi 2026-10-23 alma 0.0 / verme 42.0 · PPK ile: UYUMLU

## TÜİK bültenleri (2026-12-04 19:14; liste OK, içerik OK)

- [Yurt İçi Üretici Fiyat Endeksi Kasım 2026](https://veriportali.tuik.gov.tr/tr/press/58036) · OK · aylık %1.31, yıllık %28.0
- [Tüketici Fiyat Endeksi Kasım 2026](https://veriportali.tuik.gov.tr/tr/press/58299) · OK · aylık %1.11, yıllık %30.08
- [Kültür Ekonomisi 2025](https://veriportali.tuik.gov.tr/tr/press/58004) · ATLANDI
- [Dönemsel Gayrisafi Yurt İçi Hasıla III. Çeyrek: Temmuz-Eylül 2026](https://veriportali.tuik.gov.tr/tr/press/58214) · METIN_ALINDI
- [İşgücü İstatistikleri Ekim 2026](https://veriportali.tuik.gov.tr/tr/press/57989) · METIN_ALINDI
- [Dış Ticaret İstatistikleri Ekim 2026](https://veriportali.tuik.gov.tr/tr/press/58241) · METIN_ALINDI

## Alarm sayımı (aylık arşiv, eventId tekil)

- 2026-12-03 (onceki_is_gunu): 111 alarm (GUNLUK_OZET hariç: 32) · ACIL_CIK 1, IC_STOP 14, P2_ADAY 1, P3_HACIM_BEKLE 25, P3_RADAR 5, P3_SKOR_AL 1, P4_HAZIRLIK 31, SEKTOR_ROTASYONU 31, TASIMA 2
- 2026-12-04 (bugun): 88 alarm (GUNLUK_OZET hariç: 32) · IC_STOP 1, P3_HACIM_BEKLE 17, P3_RADAR 3, P3_SKOR_AL 1, P4_HAZIRLIK 36, SEKTOR_ROTASYONU 29, TASIMA 1
- Son alarm: 2026-12-04 18:11 TR · tekil kayıt 3042
- Not: Sayim aylik arsiv + latest, eventId tekil. 'karar' giris motorunun durumudur; cikis alarmlarinda celiski sayilmaz.

## Hedef/fiyat oranı tuhaf kayıtlar (hedef olarak yazılmaz)

- DOAS Deniz Yatırım 2026-12-03: hedef 255.0 / kapanış 110.8 = 2.3
- DOAS Gedik Yatırım 2026-12-02: hedef 257.9 / kapanış 110.8 = 2.33
- FROTO Gedik Yatırım 2026-12-02: hedef 166.4 / kapanış 66.8 = 2.49
- ARCLK Gedik Yatırım 2026-12-01: hedef 135.9 / kapanış 60.3 = 2.25
- TSKB İş Yatırım 2026-12-01: hedef 20.0 / kapanış 8.94 = 2.24
- SOKM Garanti BBVA Yatırım 2026-11-30: hedef 90.0 / kapanış 36.2 = 2.49
- LMKDC Garanti BBVA Yatırım 2026-11-30: hedef 56.0 / kapanış 19.89 = 2.82
- EKGYO Garanti BBVA Yatırım 2026-11-30: hedef 42.0 / kapanış 15.35 = 2.74
- RGYAS Garanti BBVA Yatırım 2026-11-30: hedef 398.0 / kapanış 151.8 = 2.62
- ULKER Deniz Yatırım 2026-11-27: hedef 140.0 / kapanış 62.0 = 2.26

## SPK bültenleri (son 7 gün)

- 2026/88: OK · karar türleri {'islem_yasagi': 4, 'tedbir': 4, 'suc_duyurusu': 1, 'idari_para_cezasi': 1, 'tasfiye': 1, 'ilke_karari': 2, 'halka_arz_onayi': 3} · BIST100 geçen []
- 2026/87: OK · karar türleri {'islem_yasagi': 8, 'tedbir': 17, 'suc_duyurusu': 31, 'idari_para_cezasi': 1, 'halka_arz_onayi': 1} · BIST100 geçen []
- 2026/86: OK · karar türleri {'islem_yasagi': 10, 'tedbir': 17, 'suc_duyurusu': 29, 'idari_para_cezasi': 9, 'izin_iptali': 1, 'ilke_karari': 7, 'halka_arz_onayi': 4} · BIST100 geçen []

## Düzenleme takvimi ve SPK süzgeci (spk_suzgec.py)

- 2026-12-31 (27 gün): Kredili islemlerde ozkaynak oraninin esnek uygulanmasi seans sonunda sona erer (yeni karar yoksa) · etki: Uzatilmazsa Ocak basinda teminat tamamlama satislari; kaldiracli alimin yogun oldugu kucuk hisseler · teyit: ikincil
- 2026-12-31 (27 gün): Yatirim fonlarinda portfoy ve yatirim sinirlamalarina tam ve nihai uyum · etki: Fonlarin yogunlastigi hisselerde yil sonuna kadar satis baskisi olasiligi · teyit: ikincil
- SPK yaptırım bölümlerinde geçen (90 gün): ALKLC, ANELE, BIGEN, BTCIM, DSTKF, EDATA, EPLAS, ESEN, EUKYO, GESAN, GRTHO, GUNDG, HKTM, IEYHO, ISVEA, IZFAS, KARCL, KTLEV, KUYAS, MANAS, ODINE, OZATD, PASEU, PEKGY, SELEC, SKYLP, SMRVA, SVGYO, TATEN, TEHOL, TERA, TMPOL, TRHOL, TUKAS, VSNMD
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
