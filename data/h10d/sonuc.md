# H10d–H10e: H10c zamanlama mi, hisse ozelligi mi

Uretim 2026-12-26T14:18 UTC | on kayit `010ff1eacdfd737e` | deneme no 4 | gun 992

Salt olcum, tavsiye degildir. Kurallar ON_KAYIT_H10D.md'de. Asama 1 gecmis veride YENIDEN ANALIZDIR (veri daha once goruldu).

## Asama 1 (h = 10)

| Test | Gun | Ort % | t (NW) | IS ort (n) | OOS ort (n) | Hukum |
|---|---|---|---|---|---|---|
| H10D olay sonrasi − ayni hissenin gecmisi | 844 | 0.4563 | 0.97 | 1.586 (138) | 0.236 (706) | **KENAR_YOK** |
| H10E olay − momentum/oynaklik esleri | 843 | 0.4032 | 1.26 | 0.357 (138) | 0.412 (705) | **KENAR_YOK** |
| H10F H10E − %0,25 maliyet (bilgi) | 843 | 0.1532 | 0.48 | 0.107 (138) | 0.162 (705) | **BILGI** |

**Yorum:** HISSE_OZELLIGI: H10c kenari zamanlamadan gelmiyor; 'rapor gunu al' kurali gecerli sayilmaz

## Asama 2 (ileri donem, baglayici)

- {"baslangic": "2026-12-03", "gun": 7, "gerekli_gun": 60, "H10e": {"n": 7, "ort": null, "t": null, "is_n": 0, "is_ort": null, "oos_n": 7, "oos_ort": -2.032, "yillar": {"2026": -2.032}}, "H10f": {"n": 7, "ort": null, "t": null, "is_n": 0, "is_ort": null, "oos_n": 7, "oos_ort": -2.282, "yillar": {"2026": -2.282}}, "hukum": "BASLATILMADI", "bilgi_hukum": "BEKLIYOR", "not": "Asama 1'de H10d ve H10e ikisi birden en az ZAYIF degil; on kayit geregi Asama 2 baslatilmadi."}

## Kontroller

- Pozitif kontrol (+%3): {'H10D': 'GECTI', 'H10E': 'GECTI'}
- Eslesme ortalama |z| farki: 0.085
- Kapsama: {'olay': 4103, 'h10d': 4011, 'h10e': 4002, 'tavan_suphe': 20} | fiyat hatasi 34
- Yillar: H10D {'2021': 2.269, '2023': 1.581, '2024': -1.189, '2025': 1.829, '2026': 0.15}; H10E {'2021': 1.072, '2023': 0.352, '2024': -0.416, '2025': 1.546, '2026': 0.156}; H10F {'2021': 0.822, '2023': 0.102, '2024': -0.666, '2025': 1.296, '2026': -0.094}
- En buyuk 5 katki (H10E): [{'tarih': '2023-11-20', 'kod': 'SAMAT', 'h10e': 133.16}, {'tarih': '2023-11-17', 'kod': 'SAMAT', 'h10e': 125.73}, {'tarih': '2023-11-16', 'kod': 'SAMAT', 'h10e': 110.78}, {'tarih': '2023-10-04', 'kod': 'MRSHL', 'h10e': 95.65}, {'tarih': '2024-03-29', 'kod': 'KSTUR', 'h10e': 95.26}]
