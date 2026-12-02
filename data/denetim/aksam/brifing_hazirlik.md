# Brifing hazırlık (2026-12-02 20:04 TR)

Yalnız depo dosyalarından üretildi. Salt veri, tavsiye değildir.

## Açık maddeler (Teyitsiz listesinin başlangıcı)

- kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-02 ABD ADP istihdam (Kasim) - birincil kaynakla teyit edilmedi
- kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-03 TUIK TUFE ve Yi-UFE (Kasim) - birincil kaynakla teyit edilmedi
- kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-03 TUIK TUFE (tahmini tarih) - birincil kaynakla teyit edilmedi
- kurum_taramasi/kontrol_edilemeyen: takvim: 2026-12-03 ABD ISM Hizmet PMI (Kasim) - birincil kaynakla teyit edilmedi
- bilanco EKGYO 2026Q3: yasal son tarih 2026-11-09 gecti, KAP arsivinde aciklama yok
- TÜİK takvimi (Actions): durum KESIF (ayristirici kesif asamasinda)

## Çelişkiler ve kararlar

| Konu | A | B | Karar | Durum |
|---|---|---|---|---|
| BRENT onceki kapanis | onceki_kapanis 94.79 (gunluk_seri) | onceki gun son bar 92.49 | Vade/kontrat farki olasi; yuzde tek basina yazilmaz, son bara gore %0.86 birlikte verilir. | cozuldu |

## Dosya tazeliği

| Kaynak | Üretim (TR) | Yaş (sa) | İzin (sa) | Durum |
|---|---|---|---|---|
| TCMB yayin akisi | 2026-12-02 17:27 | 2.6 | 8 | GUNCEL |
| TCMB duyuru metinleri | 2026-12-02 17:27 | 2.6 | 8 | GUNCEL |
| TCMB PPK karar gecmisi | 2026-12-02 17:27 | 2.6 | 8 | GUNCEL |
| TCMB EVDS (kur, politika faizi) | 2026-12-02 16:18 | 3.8 | 26 | GUNCEL |
| Kurum taramasi (SPK/Takasbank/TSPB/BIST) | 2026-12-02 18:43 | 1.4 | 26 | GUNCEL |
| KAP PDF ozetleri | 2026-12-02 18:57 | 1.1 | 26 | GUNCEL |
| Arastirma akisi | 2026-12-02 18:51 | 1.2 | 26 | GUNCEL |
| Kurum kumesi | 2026-12-02 18:43 | 1.4 | 26 | GUNCEL |
| TUIK takvimi | 2026-12-02 17:27 | 2.6 | 26 | GUNCEL |
| Endeks/kur (Yahoo) | 2026-12-02 18:34 | 1.5 | 18 | GUNCEL |
| BIST resmi | 2026-12-02 19:36 | 0.5 | 26 | GUNCEL |
| TL tahvil | 2026-12-02 18:12 | 1.9 | 26 | GUNCEL |
| Takvim (takvim.json) | 2026-12-01 12:00 | 32.1 | 168 | GUNCEL |
| Kuresel asya | 2026-12-02 08:21 | 11.7 | 26 | GUNCEL |
| Kuresel avrupa | 2026-12-02 12:21 | 7.7 | 26 | GUNCEL |
| Kuresel amerika | 2026-12-02 17:51 | 2.2 | 26 | GUNCEL |

## TCMB duyuruları (son 7 gün)

- 2026-11-26 2026-51 [Türk Lirası Likidite Yönetimine İlişkin Basın Duyurusu (2026-51)](https://www.tcmb.gov.tr/wps/wcm/connect/tr/tcmb+tr/main+menu/duyurular/basin/2026/duy2026-51) · ✅ tcmb.gov.tr (depo, Actions okumasi)
- 2026-11-26 2026-52 [Makroihtiyati Çerçeveye İlişkin Basın Duyurusu (2026-52)](https://www.tcmb.gov.tr/wps/wcm/connect/tr/tcmb+tr/main+menu/duyurular/basin/2026/duy2026-52) · ✅ tcmb.gov.tr (depo, Actions okumasi) · oranlar: %86; %90

## Politika faizi

- PPK son karar: {'tarih': '2026-10-22', 'duyuru_no': '2026-45', 'link': 'https://www.tcmb.gov.tr/wps/wcm/connect/tr/tcmb+tr/main+menu/duyurular/basin/2026/duy2026-45', 'politika_faizi': 36.0, 'onceki': 37.0, 'karar': 'indirim', 'ifade': 'politika faizi olan bir hafta vadeli repo ihale faiz oranının yüzde 37’den yüzde 36', 'gecelik_borc_verme': 39.0, 'gecelik_borc_alma': 34.5}
- EVDS (aylık BIS serisi): {'donem': '2026-10', 'deger': 36.0, 'seri': 'TP.BISPOLFAIZ.TUR (aylik, BIS)'}

## Alarm sayımı (aylık arşiv, eventId tekil)

- 2026-12-01 (onceki_is_gunu): 154 alarm (GUNLUK_OZET hariç: 32) · IC_STOP 16, P2_ADAY 11, P3_HACIM_BEKLE 47, P3_RADAR 16, P3_SKOR_AL 13, P4_HAZIRLIK 41, TASIMA 10
- 2026-12-02 (bugun): 124 alarm (GUNLUK_OZET hariç: 32) · IC_STOP 9, P2_ADAY 3, P2_DIP_DONUS 1, P3_HACIM_BEKLE 32, P3_RADAR 14, P3_SKOR_AL 7, P4_HAZIRLIK 31, SEKTOR_ROTASYONU 24, TASIMA 3
- Son alarm: 2026-12-02 18:11 TR · tekil kayıt 2779
- Not: Sayim aylik arsiv + latest, eventId tekil. 'karar' giris motorunun durumudur; cikis alarmlarinda celiski sayilmaz.

## Hedef/fiyat oranı tuhaf kayıtlar (hedef olarak yazılmaz)

- DOAS Gedik Yatırım 2026-12-02: hedef 257.9 / kapanış 115.6 = 2.23
- FROTO Gedik Yatırım 2026-12-02: hedef 166.4 / kapanış 68.85 = 2.42
- SOKM Garanti BBVA Yatırım 2026-11-30: hedef 90.0 / kapanış 36.66 = 2.45
- LMKDC Garanti BBVA Yatırım 2026-11-30: hedef 56.0 / kapanış 20.86 = 2.68
- EKGYO Garanti BBVA Yatırım 2026-11-30: hedef 42.0 / kapanış 15.86 = 2.65
- RGYAS Garanti BBVA Yatırım 2026-11-30: hedef 398.0 / kapanış 155.6 = 2.56

## SPK bültenleri (son 7 gün)

- 2026/87: OK · karar türleri {'islem_yasagi': 8, 'tedbir': 17, 'suc_duyurusu': 31, 'idari_para_cezasi': 1, 'halka_arz_onayi': 1} · BIST100 geçen []
- 2026/86: OK · karar türleri {'islem_yasagi': 10, 'tedbir': 17, 'suc_duyurusu': 29, 'idari_para_cezasi': 9, 'izin_iptali': 1, 'ilke_karari': 7, 'halka_arz_onayi': 4} · BIST100 geçen []
- 2026/85: OK · karar türleri {'islem_yasagi': 7, 'tedbir': 12, 'suc_duyurusu': 17, 'idari_para_cezasi': 3, 'tasfiye': 1, 'ilke_karari': 9, 'halka_arz_onayi': 1} · BIST100 geçen []

## Bilanço (bilanco_uyari.json)

- Kapsama: {'toplam_sembol': 32, 'tarihi_olan': 32, 'kapsama_pct': 100.0, 'celiskili': 0}
- Son tarihi geçmiş, açıklama yok: [('EKGYO', '2026Q3')]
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
