# Senaryo erken uyari esikleri

Uretim: 2026-12-10T08:42:37 UTC. Esikler: `config/senaryo_esikleri.yml` (10.12.2026, kurum gorunumleri v3).
Salt olcum; esik asimi islem karari degildir, senaryo kartina not icin isarettir. Olasilik verilmez.

**Ozet:** 0 tetik, 1 yakin (esige <%2).
- YAKIN: Tahvil soku - DOLAR_ENDEKSI 104.919 (esik 105)

| Senaryo | Gosterge | Kosul | Son deger (tarih) | Seviye | Durum | Gerekce |
|---|---|---|---|---|---|---|
| Petrol soku | BRENT | >= 95 | 87.53 (2026-12-09) | sari | normal | Morgan Stanley 1C27 Brent tahmini 95 $ (09.12.2026) |
| Petrol soku | BRENT | >= 100 | 87.53 (2026-12-09) | kirmizi | normal | v2 esigi korundu |
| Tahvil soku | ABD_10Y | >= 5.5 | 4.937 (2026-12-09) | sari | normal | v2 esigi; Invesco: %5-5,5 tasinabilir |
| Tahvil soku | ABD_10Y | >= 6.0 | 4.937 (2026-12-09) | kirmizi | normal | Invesco: %6 izlenecek seviye; ING risk senaryosu |
| Tahvil soku | DOLAR_ENDEKSI | >= 105 | 104.919 (2026-12-09) | kirmizi | YAKIN | Morgan Stanley DXY 105 hedefi; 09.12'de 104,63 - yakin izle |
| Baz: yumusak inis | DOLAR_ENDEKSI | <= 97 | 104.919 (2026-12-09) | sari | normal | ING DXY 97 yolu (GOP icin destekleyici; olumsuz isaret degil) |
| Yapay zeka cokusu | VIX | >= 30 | 21.7 (2026-12-09) | kirmizi | normal | v2 esigi korundu |
| Yapay zeka cokusu | SP500_VADELI | <= 6650 | 7210.75 (2026-12-09) | kirmizi | normal | S&P Ekim 2026 zirvesi ~7.819'dan -%15 (vadeli kontrat uzerinden yaklasik) |
| Baz: yumusak inis | ONS_ALTIN | <= 3500 | 3787.1 (2026-12-09) | sari | normal | Kurum altin yollarinin bozulmasi (UBS 2027 sonu 5.000, ING 2027 ort. ~4.200) |
| Baz: yumusak inis | ONS_ALTIN | >= 4500 | 3787.1 (2026-12-09) | sari | normal | ING 4C27 ortalamasina (4.500 $) yaklasma |
| Turkiye ozel | tufe_beklenti_gelecek_yil_sonu_pct | >= 25 | 23.57 (2026-11) | sari | normal | PKA gelecek yil sonu TUFE beklentisi >%25 = ING 2027 yolundan sapma (Kasim 2026: %23,57) |
| Turkiye ozel | yabanci_dibs_net_mn_usd | 4 hafta ust uste < 0 | 2 [son 4 hafta: 37, 98, -464, -1185] (27-11-2026) | sari | normal | Yabanci DIBS net akimi 4 hafta ust uste negatif |

Gozlem amaclidir, tavsiye degildir.
