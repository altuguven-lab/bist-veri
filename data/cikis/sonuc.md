# Cikis ailesi - IRE kohortu

Uretim 2027-01-02T07:43 UTC | on kayit sha `0529bca3f6bf2195` | ileri baslangic 2026-12-10 | gecen islem gunu 16. Salt olcum, tavsiye degildir.
Karar ani = kopru kabul zamani (bildirimin kullaniciya ulastigi anin vekili; Telegram teslimi ve gorulmesi olculmez).
Deger = nakit getirisi - hisse getirisi - %0,125 (T+10, %); pozitif = cikis ise yaradi. POZ_AZALT x 0,5.

| Alarm | Hukum | Olay / olgun | Seans | Ort T+10 | t (gun kumeli) | G | Plasebo ort | p | Hafta GA95 | Bayrakli |
|---|---|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | **ARA_RAPOR** | 2 / 0 | 0 | None | None | None | None | None | None | 0.0 |
| POZ_AZALT | **ARA_RAPOR** | 0 / 0 | 0 | None | None | None | None | None | None | 0.0 |
| IC_STOP | **ARA_RAPOR** | 48 / 17 | 6 | -1.308 | -1.25 | 6 | 3.757 | 0.9941 | [-2.5906, -0.1684] | 0.0 |

Hukum: >= 60 olgun olay ve >= 30 seans ya da 250 islem gunu. Ara rapor hukum degildir; erken durdurma yok.

## Ikincil (hukme girmez)

- ACIL_CIK:  | carpiklik None | kumulatif azami dusus None | en kotu None
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {'NONE': 2} | surum: {}
- POZ_AZALT:  | carpiklik None | kumulatif azami dusus None | en kotu None
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {} | surum: {}
- IC_STOP: d3 0.379 (n 17); d10_iyimser -1.279 (n 17); d10_muhafazakar -1.334 (n 17); d10_cift_yon -1.433 (n 17); d10_stres -1.433 (n 17); d10_cift_yon_stres -1.683 (n 17); d10_ertesi_acilis -0.557 (n 15); seans_ici 0.116 (n 17); d10_xu100 1.389 (n 17); d10_sektor -1.939 (n 14) | carpiklik 0.791 | kumulatif azami dusus -32.275 | en kotu -8.659
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {'NONE': 26, 'RESEARCH': 22} | surum: {'v163.2': {'n': 17, 'ort': -1.308}}

Defter: toplam deneme 394; global esik z 3.66 (aile esigi kural 10'a gore ayrica)

Gozlem amaclidir, tavsiye degildir.
