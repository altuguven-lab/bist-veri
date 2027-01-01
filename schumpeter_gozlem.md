# Schumpeter gözlem katmanı (SALT ÖLÇÜM)

Önkayıt sürümü 2 · önkayıt tarihi 2026-10-11 · α=0.0125 · min olay 30
Pine'a dokunmaz, alarm üretmez. Tavsiye değildir.

## H1 — Yığılma (sektör içi yayılma)

| Sektör | Breadth şimdi | 5g önce | Sektör RS5 % | Durum | VİOP yeni long/short |
|---|---|---|---|---|---|
| BANKACILIK | 0.17 | 0.67 | -1.38 | DAGILIYOR | 3/1 (6 üye) |
| HAVACILIK | 0.0 | 0.33 | -3.96 | NORMAL | 2/0 (3 üye) |
| SINAI | 0.67 | 0.33 | -0.48 | YAYILIYOR | 3/0 (3 üye) |
| ENERJI | 1.0 | 0.25 | 3.74 | YAYILIYOR | 2/0 (4 üye) |
| OTOMOTIV | 0.0 | 0.0 | -1.93 | NORMAL | 1/0 (2 üye) |

Olay çalışması (yayılma başlangıcı sonrası sektörün XU100'e göreli getirisi − koşulsuz ortalama):

| Test | n | Olay ort % | Taban % | Fark % | t | p | Verdikt |
|---|---|---|---|---|---|---|---|
| H1 t5_kesif | 86 | -0.326 | 0.113 | -0.417 | -1.21 | 0.2262 | KESIFSEL (verdikt yok) |
| H1 t5_teyit | 17 | 0.699 | 0.113 | 0.577 | 0.54 | 0.5901 | ORNEK YETERSIZ |
| H1 t10_kesif | 87 | 0.277 | 0.215 | 0.103 | 0.19 | 0.8494 | KESIFSEL (verdikt yok) |
| H1 t10_teyit | 14 | 0.801 | 0.215 | 0.655 | 0.42 | 0.6756 | ORNEK YETERSIZ |

## H2 — Yenilik yoğunluğu (KAP)

Defter: 191 Özel Durum kaydı, bunun 18'i yenilik türü · ilk kayıt 2026-08-25
Son 20 gün sektör sayacı: {'BANKACILIK': 1}
Eşik üstü (>= 2): -

- H2 t10: n=0, fark=None%, t=None, p=None → **ORNEK YETERSIZ**
- H2 t20: n=0, fark=None%, t=None, p=None → **ORNEK YETERSIZ**

Son yenilik olayları:
- 2026-11-09 ENJSA (ENERJI): Enerji Depolama Tesisi Ön Lisansının İptaline İlişkin Hukuki Süreç
- 2026-11-10 EREGL (SINAI): Alacahan Altın Projesi, Maden Kaynak Tahmini Güncellemesi (UMREK Uyumlu)
- 2026-11-17 VAKBN (BANKACILIK): Dünya Bankası (IBRD) Kaynaklı İkiz Dönüşüm (TransformIndustry) Projesi Kapsamında Finansman Anlaşması İmzalanması
- 2026-11-23 ISCTR (BANKACILIK): Avrupa İmar ve Kalkınma Bankası ile İmzalanan Kredi Sözleşmeleri Hk.
- 2026-12-09 TTKOM (ILETISIM): 26 Ekim 2026 Tarihli Kulüp Kredisi Anlaşması / İki Yeni Banka Eklenmesi
- 2026-12-09 TOASO (OTOMOTIV): Stellantis Grubu ile Koç Topluluğu arasındaki Çerçeve Sözleşmenin Tadil Edilmesi
- 2026-12-10 SISE (SINAI): Toplu İş Sözleşmesi Görüşmeleri Hakkında
- 2026-12-16 YKBNK (BANKACILIK): Toplu İş Sözleşmesi görüşmelerine başlanması

---
H3 (rant erimesi) ve H4 (kredi dalgası) bu sürümde yok.
Keşifsel (önkayıt öncesi) sonuçlar verdikt taşımaz; yalnız teyit olayları değerlendirilir.
