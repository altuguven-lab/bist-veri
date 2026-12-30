# Yatirilabilir stratejik referans (salt olcum; tavsiye degildir)

Uretim 2026-12-30T22:17 UTC. Hisse araci: **ZPX30** (Ziraat Portfoy BIST 30 Endeksi Hisse Senedi Yogun BYF; veri ZPX30.IS). Likidite araci: **ZTLRK** (Ziraat Portfoy BIST TLREFK Endeksi Katilim (TL) BYF; veri ZTLRK.IS).

Referans portfoy: w = 0.226 hisse araci + 0.774 likidite araci, ayin ilk islem gunu dengeleme, tek yon maliyet %0.125. **w, 2x2 deneyinin payidir; stratejik agirlik degildir** (vade, likidite ihtiyaci ve kabul edilebilir dusus ile ayrica belirlenecek).

| Donem | Seans | Hisse araci % | XU030 % | XU030 farki (ortak seans) | Likidite brut % | Likidite net (senaryo) % | Model nakit % | Likidite net - model nakit | Referans brut % | Referans net (senaryo) % |
|---|---|---|---|---|---|---|---|---|---|---|
| Ileri (gunluk kayit) (2026-12-18 - 2026-12-30) | 7 | 5.068 | 4.798 | 0.27 (2026-12-30 kapanisina kadar) | 1.266 | 1.044 | 0.692 | 0.352 | 2.125 | 1.953 |
| Portfoy kiyasi ileri donemi (bilgi) | - | olculemez: Yahoo bu BYF'ler icin gecmis fiyat vermiyor | | | | | | | | |

XU030 kaynagi: borsaistanbul.com (data/bist_resmi_gecmis.json). Bu sutun portfoy kiyasindaki XU030'a gore farktir; BYF'nin kendi resmi takip endeksi (fiyat ya da getiri endeksi) teyit edilmedi, bu yuzden fonun takip hatasi diye okunmaz.

Stopaj: hisse araci %0 (◐ hisse senedi yogun fon - bireyselde %0 kabul edildi; Resmi Gazete ile teyit edilmedi); likidite araci %17.5 (✖ teyit edilmedi: borsa yatirim fonu (hisse yogun olmayan) icin bireysel stopaj orani; para piyasasi fonu varsayimi (%17,5) senaryo olarak kullanildi. Net satiri bu varsayima baglidir.). Net satirlari bu varsayimlara baglidir; vergi danismanligi degildir.
Model nakit: portfoy kiyasinin nakit serisi (TCMB politika faizi, takvim gunu / 365). Likidite araci ile farki, model nakdin gercekte erisilebilir olup olmadigini gosterir. Gunluk kayit: gunluk.csv (yalniz ekleme).
Veri ozeti: {"hisse": {"satir": 1, "ilk": "2026-12-30", "son": "2026-12-30"}, "likidite": {"satir": 1, "ilk": "2026-12-30", "son": "2026-12-30"}, "xu030": {"satir": 29, "ilk": "2026-11-20", "son": "2026-12-30"}, "kayit_tarihi": "2026-12-03", "veri_bas": "2026-12-03", "ortak": 1, "doldurulan": {"hisse": 0, "likidite": 0}}

Gozlem amaclidir, tavsiye degildir.
