# HV1 — TCMB haftalık verileri alarm sistemine katkı sağlar mı? (24.12.2026, paket205)

Keşif çalışması. Geçmiş veri hüküm değildir (ARASTIRMA_CERCEVESI kural 5). Gözlem amaçlıdır, tavsiye değildir.

## Sonuç: KATKI_YOK

Yabancının tahvil ve hisse akımı, döviz mevduatı ve altın hariç rezerv, XU100'ün sonraki 20 işlem günündeki oynaklığını ve azami düşüşünü
fiyatın kendi bilgisinin ötesinde haber vermedi. Alarm filtresi, uyarı ya da Pine girdisi olarak kullanılmaz.

## Neden bu soru

- S1_YABANCI (S1H): haftalık yabancı hisse akımıyla hisse seçimi → KENAR_YOK.
- LIKIDITE (L1): rezerv, M3, yabancı hisse akımı ve fonlama içeren rejim → tarihsel KENAR_YOK, ileri ölçüm sürüyor.
- Sınanmamış olan: tahvil akımı ve döviz mevduatı; hedef olarak getiri değil risk.

## Ölçüt (veri çekilmeden yazıldı; sha256 e24cb55c05917db2…)

- Hafta sonu Cuma t; kullanım t+8 gün veya sonraki ilk seans kapanışı.
- Göstergeler: 4 haftalık toplam/değişim, önceki 156 haftaya göre z (en az 104), ±3 kırpma, + = gerilim.
  D = −DİBS net (TP.MKNETHAR.M8), H = −hisse net (M7), F = +YP mevduat değişimi, parite hariç (TP.HPBITABLO5.1), R = −altın hariç rezerv değişimi (TP.AB.C2), G = ortalama.
- Hedefler: T1 = log oynaklık, T2 = en derin kapanış düşüşü (sonraki 20 gün). Kontroller: geçmiş 20 ve 60 günlük oynaklık, geçmiş 20 günlük getiri. Newey-West gecikme 5.
- KATKI_ADAYI için hepsi: |t| ≥ 2,24 ve doğru işaret; iki yarıda aynı işaret; kaydırma plasebosu p < 0,05; dış örneklem R² kazancı > 0.

## Birincil testler (216 hafta, 30.09.2022'den)

| Test | t | Beklenen işaret | Plasebo p | Dış örneklem R² kazancı | Hüküm |
|---|---|---|---|---|---|
| G → oynaklık | −0,63 | + | 0,63 | −0,018 | KATKI_YOK |
| G → azami düşüş | +0,88 | − | 0,67 | −0,006 | KATKI_YOK |

## Bilgi amaçlı testler (t değerleri)

| Gösterge | Hafta | Oynaklık | Azami düşüş | 20 gün getiri |
|---|---|---|---|---|
| D tahvil akımı | 216 | 1,35 | 0,15 | 0,63 |
| H hisse akımı | 216 | 0,06 | −0,73 | bakılmadı (S1/L1'de sınandı) |
| F döviz mevduatı | 557 | −0,95 | 1,54 | −0,38 |
| R altın hariç rezerv | 773 | −0,83 | 0,30 | bakılmadı (L1'de sınandı) |
| G bileşik | 216 | −0,63 | 0,88 | 0,21 |

Alarm ilişkisi: G ile yukarı yönlü alarmların haftalık ortalama net T+3 getirisi arasında sıra korelasyonu −0,01 (20 hafta, 2707 olay). 20 hafta hüküm vermez.

## Tanı

- Yöntem çalışıyor: geçmiş oynaklık → sonraki oynaklık t = 6,9.
- Güç: %80 güçle yakalanabilecek en küçük etki, G'de 1 standart sapma için yaklaşık %9 oynaklık ya da 0,9 puan düşüş. Daha küçük etki dışlanamaz.
- Yabancı hisse akımının XU100 getirisiyle korelasyonu: aynı hafta 0,33, önceki hafta 0,31, yayından sonraki hafta −0,03. Veri olanı açıklıyor, olacağı söylemiyor.

## Sınırlar

- Yabancı akım serileri EVDS'de 11.09.2020'de başlıyor; bileşik gösterge 2022 sonrasıdır.
- Seriler bugünkü (revize) halleriyle kullanıldı; ilk yayın değerleri arşivde yoktu. paket205 bunu başlatır.
- Takipteki ticari krediler (TP.HPBITABLO6.55) 28.06.2024'te başladığı için banka hisseleriyle ilişki sınanmadı.

## Uygulama

1. Alarm, AKSIYON, Pine ve portföy ağırlığında değişiklik yok.
2. Haftalık yorum bilgi katmanıdır; "neden" sorusuna yardım eder, işlem gerekçesi değildir.
3. İlk yayın arşivi başlar (config/makro_aktivite.yml, yalniz_arsiv).
4. Aynı fikir parametre değiştirilerek yeniden açılmaz (kural 6). 14 deneme deftere işlendi.
