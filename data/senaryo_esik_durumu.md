# Senaryo erken uyari esikleri

Uretim: 2026-12-31T01:44:54 UTC. Esikler: `config/senaryo_esikleri.yml` (10.12.2026, kurum gorunumleri v3).
Salt olcum; esik asimi islem karari degildir, senaryo kartina not icin isarettir. Olasilik verilmez.

**Ozet:** 2 tetik, 0 yakin (esige <%2).
- TETIK (kirmizi): Tahvil soku - DOLAR_ENDEKSI 106.984 (esik 105)
- TETIK (sari): Turkiye ozel - yabanci_dibs_net_mn_usd 5.0 (esik 4)

| Senaryo | Gosterge | Kosul | Son deger (tarih) | Seviye | Durum | Gerekce |
|---|---|---|---|---|---|---|
| Petrol soku | BRENT | >= 95 | - [endeks serisi yok] (-) | sari | veri yok | Morgan Stanley 1C27 Brent tahmini 95 $ (09.12.2026) |
| Petrol soku | BRENT | >= 100 | - [endeks serisi yok] (-) | kirmizi | veri yok | v2 esigi korundu |
| Tahvil soku | ABD_10Y | >= 5.5 | 5.056 (2026-12-29) | sari | normal | v2 esigi; Invesco: %5-5,5 tasinabilir |
| Tahvil soku | ABD_10Y | >= 6.0 | 5.056 (2026-12-29) | kirmizi | normal | Invesco: %6 izlenecek seviye; ING risk senaryosu |
| Tahvil soku | DOLAR_ENDEKSI | >= 105 | 106.984 (2026-12-29) | kirmizi | TETIK | Morgan Stanley DXY 105 hedefi; 09.12'de 104,63 - yakin izle |
| Baz: yumusak inis | DOLAR_ENDEKSI | <= 97 | 106.984 (2026-12-29) | sari | normal | ING DXY 97 yolu (GOP icin destekleyici; olumsuz isaret degil) |
| Yapay zeka cokusu | VIX | >= 30 | 16.84 (2026-12-29) | kirmizi | normal | v2 esigi korundu |
| Yapay zeka cokusu | SP500_VADELI | <= 6650 | - [endeks serisi yok] (-) | kirmizi | veri yok | S&P Ekim 2026 zirvesi ~7.819'dan -%15 (vadeli kontrat uzerinden yaklasik) |
| Baz: yumusak inis | ONS_ALTIN | <= 3500 | - [endeks serisi yok] (-) | sari | veri yok | Kurum altin yollarinin bozulmasi (UBS 2027 sonu 5.000, ING 2027 ort. ~4.200) |
| Baz: yumusak inis | ONS_ALTIN | >= 4500 | - [endeks serisi yok] (-) | sari | veri yok | ING 4C27 ortalamasina (4.500 $) yaklasma |
| Turkiye ozel | tufe_beklenti_gelecek_yil_sonu_pct | >= 25 | 24.11 (2026-12) | sari | normal | PKA gelecek yil sonu TUFE beklentisi >%25 = ING 2027 yolundan sapma (Kasim 2026: %23,57) |
| Turkiye ozel | yabanci_dibs_net_mn_usd | 4 hafta ust uste < 0 | 5 [son 4 hafta: -1185, -635, -235, -16] (18-12-2026) | sari | TETIK | Yabanci DIBS net akimi 4 hafta ust uste negatif |

Gozlem amaclidir, tavsiye degildir.
