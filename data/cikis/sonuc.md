# Cikis ailesi - IRE kohortu

Uretim 2026-12-30T22:46 UTC | on kayit sha `0529bca3f6bf2195` | ileri baslangic 2026-12-10 | gecen islem gunu 15. Salt olcum, tavsiye degildir.
Karar ani = kopru kabul zamani (bildirimin kullaniciya ulastigi anin vekili; Telegram teslimi ve gorulmesi olculmez).
Deger = nakit getirisi - hisse getirisi - %0,125 (T+10, %); pozitif = cikis ise yaradi. POZ_AZALT x 0,5.

| Alarm | Hukum | Olay / olgun | Seans | Ort T+10 | t (gun kumeli) | G | Plasebo ort | p | Hafta GA95 | Bayrakli |
|---|---|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | **ARA_RAPOR** | 2 / 0 | 0 | None | None | None | None | None | None | 0.0 |
| POZ_AZALT | **ARA_RAPOR** | 0 / 0 | 0 | None | None | None | None | None | None | 0.0 |
| IC_STOP | **ARA_RAPOR** | 42 / 16 | 5 | -0.159 | -0.32 | 5 | 3.875 | 0.9757 | [-0.1684, -0.1465] | 0.0 |

Hukum: >= 60 olgun olay ve >= 30 seans ya da 250 islem gunu. Ara rapor hukum degildir; erken durdurma yok.

## Ikincil (hukme girmez)

- ACIL_CIK:  | carpiklik None | kumulatif azami dusus None | en kotu None
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {'NONE': 2} | surum: {}
- POZ_AZALT:  | carpiklik None | kumulatif azami dusus None | en kotu None
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {} | surum: {}
- IC_STOP: d3 0.237 (n 16); d10_iyimser -0.131 (n 16); d10_muhafazakar -0.152 (n 16); d10_cift_yon -0.284 (n 16); d10_stres -0.284 (n 16); d10_cift_yon_stres -0.534 (n 16); d10_ertesi_acilis 0.04 (n 15); seans_ici 0.138 (n 16); d10_xu100 2.109 (n 16); d10_sektor -1.238 (n 13) | carpiklik 0.583 | kumulatif azami dusus -19.004 | en kotu -8.659
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {'NONE': 23, 'RESEARCH': 19} | surum: {'v163.2': {'n': 16, 'ort': -0.159}}

Defter: toplam deneme 394; global esik z 3.66 (aile esigi kural 10'a gore ayrica)

Gozlem amaclidir, tavsiye degildir.
