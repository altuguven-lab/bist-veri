# Schumpeter gözlem katmanı (SALT ÖLÇÜM)

Önkayıt sürümü 2 · önkayıt tarihi 2026-10-11 · α=0.0125 · min olay 30
Pine'a dokunmaz, alarm üretmez. Tavsiye değildir.

## H1 — Yığılma (sektör içi yayılma)

| Sektör | Breadth şimdi | 5g önce | Sektör RS5 % | Durum | VİOP yeni long/short |
|---|---|---|---|---|---|
| BANKACILIK | 0.5 | 0.17 | -0.68 | NORMAL | 1/1 (6 üye) |
| HAVACILIK | 1.0 | 0.67 | 5.37 | GUCLU-YAYILMIS | 3/0 (3 üye) |
| SINAI | 0.33 | 0.33 | -1.44 | NORMAL | 1/0 (3 üye) |
| ENERJI | 0.0 | 0.75 | -4.07 | DAGILIYOR | 1/1 (4 üye) |
| OTOMOTIV | 0.33 | 0.0 | 0.32 | NORMAL | 1/1 (2 üye) |

Olay çalışması (yayılma başlangıcı sonrası sektörün XU100'e göreli getirisi − koşulsuz ortalama):

| Test | n | Olay ort % | Taban % | Fark % | t | p | Verdikt |
|---|---|---|---|---|---|---|---|
| H1 t5_kesif | 86 | -0.326 | 0.139 | -0.443 | -1.29 | 0.1977 | KESIFSEL (verdikt yok) |
| H1 t5_teyit | 13 | 1.219 | 0.139 | 1.088 | 0.86 | 0.3878 | ORNEK YETERSIZ |
| H1 t10_kesif | 87 | 0.277 | 0.263 | 0.058 | 0.11 | 0.9152 | KESIFSEL (verdikt yok) |
| H1 t10_teyit | 11 | 1.26 | 0.263 | 0.985 | 0.52 | 0.6041 | ORNEK YETERSIZ |

## H2 — Yenilik yoğunluğu (KAP)

Defter: 184 Özel Durum kaydı, bunun 17'i yenilik türü · ilk kayıt 2026-08-25
Son 20 gün sektör sayacı: {'BANKACILIK': 1, 'ILETISIM': 1, 'OTOMOTIV': 1, 'SINAI': 1}
Eşik üstü (>= 2): -

- H2 t10: n=0, fark=None%, t=None, p=None → **ORNEK YETERSIZ**
- H2 t20: n=0, fark=None%, t=None, p=None → **ORNEK YETERSIZ**

Son yenilik olayları:
- 2026-10-21 SISE (SINAI): Mısır'daki İkinci Düzcam Hattı Yatırım Projesinin Tamamlanması
- 2026-11-09 ENJSA (ENERJI): Enerji Depolama Tesisi Ön Lisansının İptaline İlişkin Hukuki Süreç
- 2026-11-10 EREGL (SINAI): Alacahan Altın Projesi, Maden Kaynak Tahmini Güncellemesi (UMREK Uyumlu)
- 2026-11-17 VAKBN (BANKACILIK): Dünya Bankası (IBRD) Kaynaklı İkiz Dönüşüm (TransformIndustry) Projesi Kapsamında Finansman Anlaşması İmzalanması
- 2026-11-23 ISCTR (BANKACILIK): Avrupa İmar ve Kalkınma Bankası ile İmzalanan Kredi Sözleşmeleri Hk.
- 2026-12-09 TTKOM (ILETISIM): 26 Ekim 2026 Tarihli Kulüp Kredisi Anlaşması / İki Yeni Banka Eklenmesi
- 2026-12-09 TOASO (OTOMOTIV): Stellantis Grubu ile Koç Topluluğu arasındaki Çerçeve Sözleşmenin Tadil Edilmesi
- 2026-12-10 SISE (SINAI): Toplu İş Sözleşmesi Görüşmeleri Hakkında

---
H3 (rant erimesi) ve H4 (kredi dalgası) bu sürümde yok.
Keşifsel (önkayıt öncesi) sonuçlar verdikt taşımaz; yalnız teyit olayları değerlendirilir.
