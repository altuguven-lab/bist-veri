# Görüş kaynak keşfi (RFC 9309 robots kuralıyla yeniden deneme + yeni okuma yolları)

Üretim 2026-12-21T08:14 UTC. Kimlik dürüst; robots izin vermeyen ya da 401/403 dönen yol bırakıldı. Yalnız başlık/bağlantı sayıldı, metin kopyalanmadı. Gözlem amaçlıdır, tavsiye değildir.

## TÜSİAD — ⛔ çalışan yol bulunamadı

| Yol | Adres | robots | HTTP | Biçim | Öğe | İlgili | En yeni | Sonuç |
|---|---|---|---|---|---|---|---|---|
| sayfa | https://tusiad.org/tr/yayinlar | IZINLI (robots.txt erisilemez HTTP 403 (RFC 9309 2.3.1.3: kural yok)) | 403 | - | - | - | - | ERISIM_ENGELI |
| sayfa | https://tusiad.org/tr/basin-bultenleri | IZINLI (robots.txt erisilemez HTTP 403 (RFC 9309 2.3.1.3: kural yok)) | 403 | - | - | - | - | ERISIM_ENGELI |

## Koç Üniv. EAF — ⛔ çalışan yol bulunamadı

| Yol | Adres | robots | HTTP | Biçim | Öğe | İlgili | En yeni | Sonuç |
|---|---|---|---|---|---|---|---|---|
| sayfa | https://eaf.ku.edu.tr/ | IZINLI (robots.txt erisilemez HTTP 404 (RFC 9309 2.3.1.3: kural yok)) | 403 | - | - | - | - | ERISIM_ENGELI |

## IMF - Türkiye — ✅ önerilen yol: **render** https://www.imf.org/en/News (ilgili 1, en yeni -)

| Yol | Adres | robots | HTTP | Biçim | Öğe | İlgili | En yeni | Sonuç |
|---|---|---|---|---|---|---|---|---|
| sayfa | https://www.imf.org/en/Countries/TUR | IZINLI (robots.txt erisilemez HTTP 404 (RFC 9309 2.3.1.3: kural yok)) | 200 | - | - | 6 | - | OK |
| sitemap | https://www.imf.org/sitemap.xml | IZINLI (robots.txt erisilemez HTTP 404 (RFC 9309 2.3.1.3: kural yok)) | 404 | - | - | - | - | OKUNAMADI (404) |
| sayfa | https://www.imf.org/en/News | IZINLI (robots.txt erisilemez HTTP 404 (RFC 9309 2.3.1.3: kural yok)) | 200 | - | - | 1 | - | OK |
| render | https://www.imf.org/en/News | - | 200 | - | 20 | 1 | - | OK |
- örnek (render): - Structured JSON version — https://www.imf.org/en/news/index.json

## EBRD - Türkiye — ✅ önerilen yol: **sitemap** https://www.ebrd.com/sitemap.xml (ilgili 9, en yeni 2026-12-18)

| Yol | Adres | robots | HTTP | Biçim | Öğe | İlgili | En yeni | Sonuç |
|---|---|---|---|---|---|---|---|---|
| sayfa | https://www.ebrd.com/home/what-we-do/where-we-invest/turkiye.html | IZINLI (robots.txt izin veriyor) | 200 | - | - | 3 | - | OK |
| sitemap | https://www.ebrd.com/sitemap.xml | IZINLI (robots.txt izin veriyor) | 200 | sitemapindex | 645 | 9 | 2026-12-18 | OK |
- örnek (sitemap): 2026-10-22 evaluation / women in business programme turkiye.html — https://www.ebrd.com/home/news-and-events/publications/evaluation/women-in-business-programme-turkiye.html
- örnek (sitemap): 2026-11-25 2026 / ebrd usd 250m loan for we sodas greener soda ash in turkiye.html — https://www.ebrd.com/home/news-and-events/news/2026/ebrd-usd-250m-loan-for-we-sodas-greener-soda-ash-in-turkiye.html
- örnek (sitemap): 2026-11-23 2026 / ebrd and isbank expand green and youth finance in turkiye.html — https://www.ebrd.com/home/news-and-events/news/2026/ebrd-and-isbank-expand-green-and-youth-finance-in-turkiye.html

## İSO Türkiye İmalat PMI — ✅ önerilen yol: **rss** https://www.iso.org.tr/rss/anasayfa/ (ilgili 1, en yeni 2026-12-19)

| Yol | Adres | robots | HTTP | Biçim | Öğe | İlgili | En yeni | Sonuç |
|---|---|---|---|---|---|---|---|---|
| sayfa | https://www.iso.org.tr/projeler/turkiye-imalat-pmi/ | IZINLI (robots.txt izin veriyor) | 404 | - | - | - | - | OKUNAMADI (404) |
| sayfa | https://www.iso.org.tr/ | IZINLI (robots.txt izin veriyor) | 200 | - | - | 15 | - | OK |
| rss | https://www.iso.org.tr/rss/anasayfa/ | IZINLI (robots.txt izin veriyor) | 200 | rss | 46 | 1 | 2026-12-19 | OK |
| sitemap | https://www.iso.org.tr/sitemap | IZINLI (robots.txt izin veriyor) | 200 | sitemap | 354 | 22 | 2026-12-19 | OK |
- örnek (rss): 2020-06-01 İSO Türkiye İmalat PMI Mayıs 2020 Raporu ile Türkiye Sektörel PMI Raporu Açıklandı — https://www.iso.org.tr/haberler/diger-haberler/iso-turkiye-imalat-pmi-mayis-2020-raporu-ile-turkiye-sektorel-pmi-raporu-aciklandi/
- örnek (sitemap): 2026-12-15 news / ici released november 2026 turkiye manufacturing pmi and turkiye sector pmi report — https://www.iso.org.tr/news/ici-released-november-2026-turkiye-manufacturing-pmi-and-turkiye-sector-pmi-report/
- örnek (sitemap): 2026-12-11 projeler / iso pmi endeksleri — https://www.iso.org.tr/projeler/iso-pmi-endeksleri/
- örnek (sitemap): 2026-12-09 projects / manufacturing pmi developments worldwide — https://www.iso.org.tr/projects/manufacturing-pmi-developments-worldwide/

## ODMD otomotiv pazarı — ✅ önerilen yol: **sayfa** https://www.odmd.org.tr/ (ilgili 22, en yeni -)

| Yol | Adres | robots | HTTP | Biçim | Öğe | İlgili | En yeni | Sonuç |
|---|---|---|---|---|---|---|---|---|
| sayfa | https://www.odmd.org.tr/ → https://www.odmd.org.tr/web_2837_1/index.aspx | IZINLI (robots.txt erisilemez HTTP 404 (RFC 9309 2.3.1.3: kural yok)) | 200 | - | - | 22 | - | OK |
| sitemap | https://www.odmd.org.tr/sitemap.xml | IZINLI (robots.txt erisilemez HTTP 404 (RFC 9309 2.3.1.3: kural yok)) | 404 | - | - | - | - | OKUNAMADI (404) |

## Türkiye Çelik Üreticileri Derneği — ✅ önerilen yol: **sitemap** https://celik.org.tr/sitemap.xml (ilgili 202, en yeni 2026-12-13)

| Yol | Adres | robots | HTTP | Biçim | Öğe | İlgili | En yeni | Sonuç |
|---|---|---|---|---|---|---|---|---|
| sayfa | https://www.celik.org.tr/ → https://www.celik.org.tr/tr | IZINLI (robots.txt izin veriyor) | 200 | - | - | 11 | - | OK |
| sitemap | https://celik.org.tr/sitemap.xml | IZINLI (robots.txt izin veriyor) | 200 | sitemap | 500 | 202 | 2026-12-13 | OK |
- örnek (sitemap): 2026-12-13 press / basin buelteni agustos 2026 — https://celik.org.tr/en/info-center/press/basin-buelteni-agustos-2026
- örnek (sitemap): 2026-12-13 communiques / basin buelteni agustos 2026 — https://celik.org.tr/fr/centre-dinfo/communiques/basin-buelteni-agustos-2026
- örnek (sitemap): 2026-12-13 comunicati / basin buelteni agustos 2026 — https://celik.org.tr/it/centro-info/comunicati/basin-buelteni-agustos-2026

