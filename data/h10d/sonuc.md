# H10d–H10e: H10c zamanlama mi, hisse ozelligi mi

Uretim 2026-12-19T13:24 UTC | on kayit `010ff1eacdfd737e` | deneme no 3 | gun 987

Salt olcum, tavsiye degildir. Kurallar ON_KAYIT_H10D.md'de. Asama 1 gecmis veride YENIDEN ANALIZDIR (veri daha once goruldu).

## Asama 1 (h = 10)

| Test | Gun | Ort % | t (NW) | IS ort (n) | OOS ort (n) | Hukum |
|---|---|---|---|---|---|---|
| H10D olay sonrasi − ayni hissenin gecmisi | 839 | 0.4841 | 1.03 | 1.59 (138) | 0.266 (701) | **KENAR_YOK** |
| H10E olay − momentum/oynaklik esleri | 838 | 0.4546 | 1.43 | 0.413 (138) | 0.463 (700) | **KENAR_YOK** |
| H10F H10E − %0,25 maliyet (bilgi) | 838 | 0.2046 | 0.64 | 0.163 (138) | 0.213 (700) | **BILGI** |

**Yorum:** HISSE_OZELLIGI: H10c kenari zamanlamadan gelmiyor; 'rapor gunu al' kurali gecerli sayilmaz

## Asama 2 (ileri donem, baglayici)

- {"baslangic": "2026-12-03", "gun": 2, "gerekli_gun": 60, "H10e": {"n": 2, "ort": null, "t": null, "is_n": 0, "is_ort": null, "oos_n": 2, "oos_ort": 3.208, "yillar": {"2026": 3.208}}, "H10f": {"n": 2, "ort": null, "t": null, "is_n": 0, "is_ort": null, "oos_n": 2, "oos_ort": 2.958, "yillar": {"2026": 2.958}}, "hukum": "BASLATILMADI", "bilgi_hukum": "BEKLIYOR", "not": "Asama 1'de H10d ve H10e ikisi birden en az ZAYIF degil; on kayit geregi Asama 2 baslatilmadi."}

## Kontroller

- Pozitif kontrol (+%3): {'H10D': 'GECTI', 'H10E': 'GECTI'}
- Eslesme ortalama |z| farki: 0.085
- Kapsama: {'olay': 4087, 'h10d': 3995, 'h10e': 3986, 'tavan_suphe': 20} | fiyat hatasi 33
- Yillar: H10D {'2021': 2.269, '2023': 1.585, '2024': -1.189, '2025': 1.794, '2026': 0.277}; H10E {'2021': 1.072, '2023': 0.408, '2024': -0.399, '2025': 1.521, '2026': 0.313}; H10F {'2021': 0.822, '2023': 0.158, '2024': -0.649, '2025': 1.271, '2026': 0.063}
- En buyuk 5 katki (H10E): [{'tarih': '2023-11-20', 'kod': 'SAMAT', 'h10e': 133.16}, {'tarih': '2023-11-17', 'kod': 'SAMAT', 'h10e': 125.73}, {'tarih': '2023-11-16', 'kod': 'SAMAT', 'h10e': 110.78}, {'tarih': '2023-10-04', 'kod': 'MRSHL', 'h10e': 95.65}, {'tarih': '2024-03-29', 'kod': 'KSTUR', 'h10e': 95.26}]
