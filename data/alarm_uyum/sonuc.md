# Canlı alarm uyum kontrolü (v163.2)

Dönem 2026-11-11 – 2026-12-31, 5631 alarm. Üretim 2027-01-02T13:29 UTC. Getiri ölçmez; Pine'a dokunmaz.

| Kontrol | Uyumlu | Uyumsuz | Ölçülemedi | Uyum % |
|---|---|---|---|---|
| Fiyat, barın kapanışıyla aynı | 3603 | 0 | 1176 | 100.0 |
| Göreli hacim yeniden hesapla aynı | 3438 | 39 | 1302 | 98.9 |
| P3_SKOR_AL kurallarına uyuyor | 165 | 0 | 4 | 100.0 |
| IC_STOP'ta stop gerçekten görülmüş | 450 | 0 | 10 | 100.0 |
| 3 barlık bekleme korunuyor | 3151 | 18 | 0 | 99.4 |
| Her sembol, her seans 1 günlük özet | 1116 | 36 | 0 | 96.9 |
| Mesaj alanları kuralla tutarlı | 4132 | 0 | 0 | 100.0 |

Kaçan P3_SKOR_AL taraması: ölçülebilen bütün kuralların sağlandığı 194 barın 143'inde alarm geldi, 51'inde gelmedi. Gelmeyenler hata sayılmaz: skorun yükselişi ve ACIL_CIK soğuması mesajda yok.

P3_SKOR_AL'da göreli hacmi Yahoo'dan yeniden hesaplayınca eşiğin altında kalan: 2 (Yahoo'nun hacim vermediği 09:45 barları hariç).

## Çalışma durumu

- Alarmın arka planda yeniden hesaplanması (sayaç düşüşü): en az 70 kez, 31 sembolde.
- Aynı barda farklı içerikli ikinci mesaj: 3 bar (KCHOL).
- Seans içinde 2 saatten uzun sessizlik: 2026-12-25 14:00–18:00; 2026-12-28 09:45–14:15.

Sınır: skor, KGS ve karar motoru Python'a taşınmadı; bu değerler mesajdan okunur ve doğrulanmaz. Uyumsuz kayıtlar: uyumsuz.csv.

Gözlem amaçlıdır, tavsiye değildir.
