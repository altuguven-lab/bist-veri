# Asamali geriye test - Asama 2 (2026-12-03T12:54 UTC)

On kayit `05dc78fd48b5a8d0`. Kesif, baglayici degil; portfoy kurallarini degistirmez. 2021-06-30 -> 2026-12-03. Reel faiz: fonlama (TP.APIFON4). Fiyat hatasi: 3.

## Yorum: {"F1": {"kosullar": {"duz_p<0.05": true, "buyukluk_eslesmeli_p<0.05": true, "ucte_bir_fark_t>2": true, "dsr>0.95": false}, "sonuc": "ZAYIF_ADAY"}, "F2": {"kosullar": {"duz_p<0.05": false, "buyukluk_eslesmeli_p<0.05": false, "ucte_bir_fark_t>2": false, "dsr>0.95": false}, "sonuc": "YOK"}, "F3": {"kosullar": {"duz_p<0.05": false, "buyukluk_eslesmeli_p<0.05": false, "ucte_bir_fark_t>2": true, "dsr>0.95": false}, "sonuc": "YOK"}}

| Portfoy | Toplam % | Yillik % | Fark nakit (puan) | Vol % | Maks dusus % | Negatif 12 ay % | Nakitten kotu 12 ay % |
|---|---|---|---|---|---|---|---|
| Evren_esit | 419.8 | 35.96 | -0.63 | 28.32 | -39.55 | 16.4 | 54.5 |
| Oran_kurali_XU030 | 743.29 | 48.8 | 12.21 | 14.35 | -12.06 | 0.0 | 45.5 |
| XU030 | 845.21 | 51.99 | 15.4 | 30.02 | -22.63 | 5.5 | 50.9 |
| Nakit | 433.46 | 36.62 | 0.03 | 1.66 | 0.0 | 0.0 | 0.0 |
| P6_tam | 783.31 | 50.09 | 13.5 | 30.62 | -32.57 | 16.4 | 52.7 |
| F1 | 926.6 | 54.35 | 17.76 | 32.37 | -40.76 | 18.2 | 54.5 |
| F2 | 385.37 | 34.24 | -2.35 | 32.64 | -53.79 | 14.5 | 56.4 |
| F3 | 355.91 | 32.68 | -3.91 | 29.44 | -40.65 | 27.3 | 54.5 |

## XU030 kiyasi (gunluk fark, NW)

- F1-XU030: {"n": 1352, "ort": 0.009, "t": 0.32}
- F2-XU030: {"n": 1352, "ort": -0.0462, "t": -1.23}
- F3-XU030: {"n": 1352, "ort": -0.0547, "t": -1.69}

## Ozel

- F1: {"ay": 66, "ort_fazla_aylik_pct": 1.235, "regresyon": {"katsayi[alfa,piyasa,SMB,HML]": [0.3332, 0.1168, 0.1085, 0.5301], "t": [0.82, 4.0, 1.85, 6.59]}, "bootstrap_ort_2.5_50_97.5": [0.379, 1.253, 2.181], "dsr": {"aylik_sr": 0.322, "yillik_sr": 1.12, "sr0_esik": 0.275, "dsr": 0.65, "deneme": 45, "ay": 66}, "ucte_bir_fark": {"n": 65, "ort": 1.4072, "t": 3.04}}
- F2: {"ay": 66, "ort_fazla_aylik_pct": 0.1, "regresyon": {"katsayi[alfa,piyasa,SMB,HML]": [-0.3531, 0.0927, 0.0874, 0.2216], "t": [-0.55, 1.0, 0.53, 1.39]}, "bootstrap_ort_2.5_50_97.5": [-1.117, 0.105, 1.307], "dsr": {"aylik_sr": 0.02, "yillik_sr": 0.07, "sr0_esik": 0.275, "dsr": 0.019, "deneme": 45, "ay": 66}, "ucte_bir_fark": {"n": 65, "ort": 0.1833, "t": 0.32}}
- F3: {"ay": 66, "ort_fazla_aylik_pct": -0.205, "regresyon": {"katsayi[alfa,piyasa,SMB,HML]": [-0.1362, -0.0654, 0.1036, 0.1947], "t": [-0.32, -1.36, 1.64, 1.91]}, "bootstrap_ort_2.5_50_97.5": [-1.051, -0.194, 0.647], "dsr": {"aylik_sr": -0.064, "yillik_sr": -0.22, "sr0_esik": 0.275, "dsr": 0.003, "deneme": 45, "ay": 66}, "ucte_bir_fark": {"n": 65, "ort": 1.5105, "t": 3.55}}

## Plasebolar

- F1_duz: gercek %926.6 | medyan %339.7 (%5-%95 175.31/617.47) | p=0.004
- F1_eslesmeli: gercek %926.6 | medyan %289.57 (%5-%95 139.18/515.52) | p=0.0
- F2_duz: gercek %385.37 | medyan %339.7 (%5-%95 175.31/617.47) | p=0.386
- F2_eslesmeli: gercek %385.37 | medyan %252.66 (%5-%95 118.03/470.23) | p=0.131
- F3_duz: gercek %355.91 | medyan %339.7 (%5-%95 175.31/617.47) | p=0.449
- F3_eslesmeli: gercek %355.91 | medyan %322.9 (%5-%95 163.53/600.44) | p=0.406

## Alt donemler (yillik % / fark nakit)

- negatif reel faiz donemi: Evren_esit 91.38 (73.16); Oran_kurali_XU030 45.59 (27.37); XU030 98.35 (80.13); Nakit 18.25 (0.03); P6_tam 124.33 (106.11); F1 149.78 (131.56); F2 97.5 (79.28); F3 94.08 (75.86)
- sikilasma donemi: Evren_esit 0.33 (-54.0); Oran_kurali_XU030 50.57 (-3.76); XU030 19.91 (-34.42); Nakit 54.42 (0.09); P6_tam 5.67 (-48.66); F1 1.52 (-52.81); F2 -4.3 (-58.63); F3 -4.91 (-59.24)

Gozlem amaclidir, tavsiye degildir.
