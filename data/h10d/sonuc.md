# H10d–H10e: H10c zamanlama mi, hisse ozelligi mi

Uretim 2026-12-12T23:14 UTC | on kayit `010ff1eacdfd737e` | deneme no 2 | gun 982

Salt olcum, tavsiye degildir. Kurallar ON_KAYIT_H10D.md'de. Asama 1 gecmis veride YENIDEN ANALIZDIR (veri daha once goruldu).

## Asama 1 (h = 10)

| Test | Gun | Ort % | t (NW) | IS ort (n) | OOS ort (n) | Hukum |
|---|---|---|---|---|---|---|
| H10D olay sonrasi − ayni hissenin gecmisi | 834 | 0.4651 | 0.99 | 1.59 (138) | 0.242 (696) | **KENAR_YOK** |
| H10E olay − momentum/oynaklik esleri | 833 | 0.4457 | 1.39 | 0.413 (138) | 0.452 (695) | **KENAR_YOK** |
| H10F H10E − %0,25 maliyet (bilgi) | 833 | 0.1957 | 0.61 | 0.163 (138) | 0.202 (695) | **BILGI** |

**Yorum:** HISSE_OZELLIGI: H10c kenari zamanlamadan gelmiyor; 'rapor gunu al' kurali gecerli sayilmaz

## Asama 2 (ileri donem, baglayici)

- {"baslangic": "2026-12-03", "gun": 0, "gerekli_gun": 60, "H10e": {"n": 0, "ort": null, "t": null, "is_n": 0, "is_ort": null, "oos_n": 0, "oos_ort": null, "yillar": {}}, "H10f": {"n": 0, "ort": null, "t": null, "is_n": 0, "is_ort": null, "oos_n": 0, "oos_ort": null, "yillar": {}}, "hukum": "BASLATILMADI", "bilgi_hukum": "BEKLIYOR", "not": "Asama 1'de H10d ve H10e ikisi birden en az ZAYIF degil; on kayit geregi Asama 2 baslatilmadi."}

## Kontroller

- Pozitif kontrol (+%3): {'H10D': 'GECTI', 'H10E': 'GECTI'}
- Eslesme ortalama |z| farki: 0.086
- Kapsama: {'olay': 4062, 'h10d': 3970, 'h10e': 3961, 'tavan_suphe': 20} | fiyat hatasi 33
- Yillar: H10D {'2021': 2.269, '2023': 1.585, '2024': -1.189, '2025': 1.794, '2026': 0.201}; H10E {'2021': 1.072, '2023': 0.408, '2024': -0.399, '2025': 1.521, '2026': 0.277}; H10F {'2021': 0.822, '2023': 0.158, '2024': -0.649, '2025': 1.271, '2026': 0.027}
- En buyuk 5 katki (H10E): [{'tarih': '2023-11-20', 'kod': 'SAMAT', 'h10e': 133.16}, {'tarih': '2023-11-17', 'kod': 'SAMAT', 'h10e': 125.73}, {'tarih': '2023-11-16', 'kod': 'SAMAT', 'h10e': 110.78}, {'tarih': '2023-10-04', 'kod': 'MRSHL', 'h10e': 95.65}, {'tarih': '2024-03-29', 'kod': 'KSTUR', 'h10e': 95.26}]
