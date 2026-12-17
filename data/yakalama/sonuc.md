# Yakalama orani ve getiri ayristirmasi (bilgi katmani; tavsiye degildir)

Uretim 2026-12-17T22:15 UTC | on kayit: TASLAK (onaysiz; yalniz bilgi)

R = P (piyasa, BIST 100 esit agirlik) + S (secim: ayni hissenin yakin pencerelerdeki ortalamasi - piyasa) + Z (zamanlama: secilen giris aninin yakin girislere ustunlugu). Yakalama = R / pencere icindeki en iyi tek alis-satis. Birim: olay basina %, maliyet sonrasi.

Olay, kaydirilmis 20 pencerenin hepsi (giris -10..+10 islem gunu) fiyatlanabildiginde olgunlasir; oncesinde 'bekleyen' sayilir. Pencere bittikten 5 islem gunu sonra hala fiyatlanamayan olay kalici olarak 'olculemez' sayilir ve ilk N kumesine girmez.

| Grup | Olay (gun) / bekleyen / olculemez | R | P | S | Z | Z gun-t | Z plasebo p | Yakalama medyan | Tavan ort. | Hukum |
|---|---|---|---|---|---|---|---|---|---|---|
| ADAY | 0 / 15 / 0 | - | - | - | - | - | - | - | - | VERI_YOK |
| P2a | 0 / 3 / 0 | - | - | - | - | - | - | - | - | VERI_YOK |
| P2b | 0 / 2 / 0 | - | - | - | - | - | - | - | - | VERI_YOK |

Kural surumu: YAKALAMA + EK1 (16.12.2026, 17.12 eki): ayni fiyat kaynagi/maliyet, ortak yayin kaydi, gun bloklu plasebo, ilk N olay; kalici kimlik, OLCULEMEZ kurali (bekleme 5 islem gunu). Aday gunleri: gec yayin 0, yayin kaniti yok 0 (ikisi de olcume girmez).
Hukum yalniz on kayit ve EK1 onayliyken; giris tarihine gore ilk N olay olgunlasinca ve asgari bagimsiz giris gunu saglaninca yazilir (ADAY 60 olay / 20 gun, P2a ve P2b 40 olay / 15 gun). Plasebo giris gunu bloklu. Az olayla ortalamalar cok oynaktir; yorumlanmaz.

Gozlem amaclidir, tavsiye degildir.
