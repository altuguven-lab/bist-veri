# Cikis ailesi - IRE kohortu

Uretim 2026-12-29T00:50 UTC | on kayit sha `0529bca3f6bf2195` | ileri baslangic 2026-12-10 | gecen islem gunu 13. Salt olcum, tavsiye degildir.
Karar ani = kopru kabul zamani (bildirimin kullaniciya ulastigi anin vekili; Telegram teslimi ve gorulmesi olculmez).
Deger = nakit getirisi - hisse getirisi - %0,125 (T+10, %); pozitif = cikis ise yaradi. POZ_AZALT x 0,5.

| Alarm | Hukum | Olay / olgun | Seans | Ort T+10 | t (gun kumeli) | G | Plasebo ort | p | Hafta GA95 | Bayrakli |
|---|---|---|---|---|---|---|---|---|---|---|
| ACIL_CIK | **ARA_RAPOR** | 2 / 0 | 0 | None | None | None | None | None | None | 0.0 |
| POZ_AZALT | **ARA_RAPOR** | 0 / 0 | 0 | None | None | None | None | None | None | 0.0 |
| IC_STOP | **ARA_RAPOR** | 34 / 10 | 3 | 0.396 | 0.5 | 3 | 4.486 | 0.9279 | [-0.1684, 5.4734] | 0.0 |

Hukum: >= 60 olgun olay ve >= 30 seans ya da 250 islem gunu. Ara rapor hukum degildir; erken durdurma yok.

## Ikincil (hukme girmez)

- ACIL_CIK:  | carpiklik None | kumulatif azami dusus None | en kotu None
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {'NONE': 2} | surum: {}
- POZ_AZALT:  | carpiklik None | kumulatif azami dusus None | en kotu None
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {} | surum: {}
- IC_STOP: d3 0.243 (n 10); d10_iyimser 0.42 (n 10); d10_muhafazakar 0.394 (n 10); d10_cift_yon 0.271 (n 10); d10_stres 0.271 (n 10); d10_cift_yon_stres 0.021 (n 10); d10_ertesi_acilis 0.569 (n 9); seans_ici -0.398 (n 10); d10_xu100 1.357 (n 10); d10_sektor -2.492 (n 9) | carpiklik 0.846 | kumulatif azami dusus -19.004 | en kotu -4.82
  - G kohortu: {'olay': 0, 'ort_d10': None, 'isaret': None, 'etiket_sarti_10_olay': False} | poz_kaynak: {'NONE': 21, 'RESEARCH': 13} | surum: {'v163.2': {'n': 10, 'ort': 0.396}}

Defter: toplam deneme 222; global esik z 3.51 (aile esigi kural 10'a gore ayrica)

Gozlem amaclidir, tavsiye degildir.
