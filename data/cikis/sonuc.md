# Cikis ailesi - IRE kohortu

Uretim 2026-12-24T16:43 UTC | on kayit sha `0529bca3f6bf2195` | ileri baslangic 2026-12-10 | gecen islem gunu 11. Salt olcum, tavsiye degildir.
Karar ani = kopru kabul zamani (bildirimin kullaniciya ulastigi anin vekili; Telegram teslimi ve gorulmesi olculmez).
Deger = nakit getirisi - hisse getirisi - %0,125 (T+10, %); pozitif = cikis ise yaradi. POZ_AZALT x 0,5.

| Alarm | Hukum | Olay / olgun | Seans | Ort T+10 | t (gun kumeli) | G | Plasebo ort | p | Hafta GA95 | Bayrakli |
|---|---|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | **ARA_RAPOR** | 2 / 0 | 0 | None | None | None | None | None | None | 0.0 |
| POZ_AZALT | **ARA_RAPOR** | 0 / 0 | 0 | None | None | None | None | None | None | 0.0 |
| IC_STOP | **ARA_RAPOR** | 30 / 5 | 1 | -0.329 | None | 1 | 5.614 | 0.9648 | None | 0.0 |

Hukum: >= 60 olgun olay ve >= 30 seans ya da 250 islem gunu. Ara rapor hukum degildir; erken durdurma yok.

## Ikincil (hukme girmez)

- ACIL_CIK:  | carpiklik None | kumulatif azami dusus None | en kotu None
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {'NONE': 2} | surum: {}
- POZ_AZALT:  | carpiklik None | kumulatif azami dusus None | en kotu None
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {} | surum: {}
- IC_STOP: d3 0.863 (n 5); d10_iyimser -0.241 (n 5); d10_muhafazakar -0.198 (n 5); d10_cift_yon -0.454 (n 5); d10_stres -0.454 (n 5); d10_cift_yon_stres -0.704 (n 5); seans_ici -0.271 (n 5); d10_xu100 0.414 (n 5); d10_sektor -4.79 (n 4) | carpiklik 1.401 | kumulatif azami dusus -11.68 | en kotu -4.291
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {'NONE': 18, 'RESEARCH': 12} | surum: {'v163.2': {'n': 5, 'ort': -0.329}}

Defter: toplam deneme 222; global esik z 3.51 (aile esigi kural 10'a gore ayrica)

Gozlem amaclidir, tavsiye degildir.
