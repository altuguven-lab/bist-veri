# Likidite rejimi x P1 (L1)

Uretim 2026-12-23T11:45 UTC | on kayit sha `60d425463c9af8c9`. Salt olcum, tavsiye degildir.

## Tarihsel 2016-07-01 .. 2026-11-30: **KENAR_YOK**

| | Yillik getiri % | Sharpe (nakit ustu) | Azami dusus % | CVaR5 gunluk % |
|---|---|---|---|---|
| P1 | 27.7 | 0.159 | -28.29 | -3.215 |
| L1 | 27.15 | 0.138 | -26.13 | -3.172 |

**Not (EK1):** Bu ilk sonuc, Fed net likidite bileseninde hatali birimle (WTREGEN milyon yerine milyar) uretildi. Degistirilmedi; duzeltilmis kosu asagida.

- Fark L1−P1: {'d_sharpe': -0.021, 'd_azami_dusus_puan': 2.16, 'd_cvar5_puan': 0.043}
- Kontrol (fiyat trendi, ayni SIKI orani) farki: {'d_sharpe': -0.053, 'd_azami_dusus_puan': 2.8, 'd_cvar5_puan': 0.107}
- Plasebo p (dairesel kaydirma, 1000): 0.5145 | SIKI gun: 193 | SIKI hafta orani: 0.112
- Gunluk fark, yillik %, blok bootstrap %95 GA: [-2.6, 1.68]
- Rejim basina 20 g XU030 nakit ustu (bilgi): {'GEVSEK': {'hafta': 88, 'ort_20g_fazla_pct': 0.35}, 'NOTR': {'hafta': 445, 'ort_20g_fazla_pct': 0.71}, 'SIKI': {'hafta': 51, 'ort_20g_fazla_pct': 0.23}}

## Tarihsel_ek1 2016-07-01 .. 2026-11-30: **KENAR_YOK**

| | Yillik getiri % | Sharpe (nakit ustu) | Azami dusus % | CVaR5 gunluk % |
|---|---|---|---|---|
| P1 | 27.7 | 0.159 | -28.29 | -3.215 |
| L1 | 26.76 | 0.124 | -28.39 | -3.181 |

- Ayni gunun verisi, eski hatali birim: {'L1': {'yillik_getiri_pct': np.float64(27.15), 'sharpe_nakit_ustu': 0.138, 'azami_dusus_pct': -26.13, 'cvar5_gunluk_pct': -3.172, 'gun': 2590}, 'fark': {'d_sharpe': -0.021, 'd_azami_dusus_puan': 2.16, 'd_cvar5_puan': 0.043}, 'plasebo_p': 0.5165, 'siki_gun': 193, 'hukum': 'KENAR_YOK'}
- Rejimi degisen hafta: 82 / 769
- Ileri donemde hatali birimle kaydedilen haftalar: [{'hafta': '2026-12-04', 'kayitli': 'SIKI', 'duzeltilmis': 'SIKI', 'duzeltilmis_z': -1.08}, {'hafta': '2026-12-11', 'kayitli': 'SIKI', 'duzeltilmis': 'SIKI', 'duzeltilmis_z': -0.78}, {'hafta': '2026-12-18', 'kayitli': 'SIKI', 'duzeltilmis': 'SIKI', 'duzeltilmis_z': -0.82}]
- Fed net likidite tek basina (bilgi): {'GEVSEK': {'hafta': 127, 'ort_20g_fazla_pct': -0.02}, 'NOTR': {'hafta': 257, 'ort_20g_fazla_pct': 0.24}, 'SIKI': {'hafta': 202, 'ort_20g_fazla_pct': 1.41}}

- Fark L1−P1: {'d_sharpe': -0.035, 'd_azami_dusus_puan': -0.1, 'd_cvar5_puan': 0.034}
- Kontrol (fiyat trendi, ayni SIKI orani) farki: {'d_sharpe': -0.016, 'd_azami_dusus_puan': 4.03, 'd_cvar5_puan': 0.12}
- Plasebo p (dairesel kaydirma, 1000): 0.5944 | SIKI gun: 247 | SIKI hafta orani: 0.129
- Gunluk fark, yillik %, blok bootstrap %95 GA: [-3.14, 1.48]
- Rejim basina 20 g XU030 nakit ustu (bilgi): {'GEVSEK': {'hafta': 94, 'ort_20g_fazla_pct': 1.18}, 'NOTR': {'hafta': 428, 'ort_20g_fazla_pct': 0.59}, 'SIKI': {'hafta': 64, 'ort_20g_fazla_pct': -0.29}}

## Ileri: BEKLIYOR

Ileri baslangic 2026-12-10; 8 islem gunu, 9 SIKI gun (hukum: >= 120 gun ve >= 10 SIKI gun; en gec 250 gun).

## Tekil bilesenler (bilgi, hukum vermez)

- TR_FONLAMA_MALIYETI: {'GEVSEK': {'hafta': 192, 'ort_20g_fazla_pct': -0.59}, 'NOTR': {'hafta': 262, 'ort_20g_fazla_pct': 1.17}, 'SIKI': {'hafta': 130, 'ort_20g_fazla_pct': 1.27}}
- TR_SISTEM_LIKIDITESI: {'GEVSEK': {'hafta': 302, 'ort_20g_fazla_pct': 0.6}, 'NOTR': {'hafta': 125, 'ort_20g_fazla_pct': 0.41}, 'SIKI': {'hafta': 157, 'ort_20g_fazla_pct': 0.8}}
- TR_M3: {'GEVSEK': {'hafta': 171, 'ort_20g_fazla_pct': 2.71}, 'NOTR': {'hafta': 228, 'ort_20g_fazla_pct': 0.08}, 'SIKI': {'hafta': 185, 'ort_20g_fazla_pct': -0.67}}
- TR_YABANCI_HISSE: {'GEVSEK': {'hafta': 71, 'ort_20g_fazla_pct': 0.81}, 'NOTR': {'hafta': 94, 'ort_20g_fazla_pct': -0.68}, 'SIKI': {'hafta': 48, 'ort_20g_fazla_pct': -0.41}}
- TR_REZERV: {'GEVSEK': {'hafta': 215, 'ort_20g_fazla_pct': -0.18}, 'NOTR': {'hafta': 188, 'ort_20g_fazla_pct': 1.2}, 'SIKI': {'hafta': 181, 'ort_20g_fazla_pct': 0.95}}
- KU_FED_NET_LIKIDITE: {'GEVSEK': {'hafta': 170, 'ort_20g_fazla_pct': 1.07}, 'NOTR': {'hafta': 264, 'ort_20g_fazla_pct': 0.34}, 'SIKI': {'hafta': 150, 'ort_20g_fazla_pct': 0.59}}
- KU_DOLAR: {'GEVSEK': {'hafta': 188, 'ort_20g_fazla_pct': 0.98}, 'NOTR': {'hafta': 225, 'ort_20g_fazla_pct': 0.04}, 'SIKI': {'hafta': 171, 'ort_20g_fazla_pct': 0.97}}
- KU_ABD10Y: {'GEVSEK': {'hafta': 167, 'ort_20g_fazla_pct': -0.19}, 'NOTR': {'hafta': 229, 'ort_20g_fazla_pct': 0.47}, 'SIKI': {'hafta': 188, 'ort_20g_fazla_pct': 1.5}}

Defter bilgisi: defter toplam deneme 158; global esik z 3.42

Gozlem amaclidir, tavsiye degildir.
