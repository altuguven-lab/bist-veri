# Resmi sektor haritasi ve on kayitli harita (SEKTOR100) karsilastirmasi

Kaynak: Borsa Istanbul endeks agirlik dosyasi, veri tarihi 30/09/2026 (2026-11-04.csv.gz). 592 pay.

Sayim: {'uyumlu': 87, 'resmi_farkli': 5, 'resmi_kayit_yok': 1, 'resmi_alt_sektor_yok': 5, 'holding_yapisi': 3}

- uyumlu: harita grubu resmi alt sektorle ayni (Otomotiv/Dayanikli/Savunma resmi siniflamada 'Metal Esya Makina' altindadir)
- holding_yapisi: BIST payi Holding ve Yatirim'da siniflar, harita faaliyet alanini kullanmis (gelenek farki)
- resmi_farkli: resmi alt sektor baska (harita hatasi adayi)
- resmi_alt_sektor_yok / resmi_kayit_yok: dosyada alt sektor uyeligi yok

| Pay | Harita (SEKTOR100) | Resmi endeks | Resmi sektor | Sinif |
|---|---|---|---|---|
| ASTOR | Enerji | XMESY | Metal Esya Makina | resmi_farkli |
| KONTR | Enerji | None | None | resmi_kayit_yok |
| TRENJ | Enerji | XMADN | Madencilik | resmi_farkli |
| YEOTK | Enerji | XUHIZ | Hizmetler (alt sektor yok) | resmi_alt_sektor_yok |
| RGYAS | GYO | XUHIZ | Hizmetler (alt sektor yok) | resmi_alt_sektor_yok |
| TABGD | Gida | XTRZM | Turizm | resmi_farkli |
| KORDS | Kimya | XTEKS | Tekstil Deri | resmi_farkli |
| SISE | Kimya | XHOLD | Holding ve Yatirim | holding_yapisi |
| ALTNY | Madencilik | XUTEK | Teknoloji (alt sektor yok) | resmi_alt_sektor_yok |
| DOAS | Otomotiv | XTTIC | Toptan Ticaret | resmi_farkli |
| ECILC | Saglik | XHOLD | Holding ve Yatirim | holding_yapisi |
| MPARK | Saglik | XUHIZ | Hizmetler (alt sektor yok) | resmi_alt_sektor_yok |
| ASELS | Savunma | XUTEK | Teknoloji (alt sektor yok) | resmi_alt_sektor_yok |
| TAVHL | Ulastirma | XHOLD | Holding ve Yatirim | holding_yapisi |

SEKTOR100 on kayitlidir; P5-P8 sektor sinirlari onu kullanmaya devam eder. Yeni calismalar bu resmi haritayi kullanir.
Gozlem amaclidir, tavsiye degildir.
