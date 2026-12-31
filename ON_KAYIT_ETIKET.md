# Ön kayıt: Grafik etiketlerinin değeri (ETIKET)

**Durum: ONAYLANDI 31.12.2026** — Altuğ'un 31.12 "hazırla" talimatı üzerine, hiçbir etiket kaydı oluşmadan yazıldı; bu dosyayı ve çerçevedeki Ek 31.12-E'yi `main`'e yüklemesiyle yürürlüğe girer.

Hazırlayan: Claude, 31.12.2026 (paket218). Gözlem amaçlıdır, tavsiye değildir.

## Soru
Altuğ, 31.12: "Bizi kârlılığa götürecek, sinyal kalitesini artıracak benzer etiketleri de takip etmemiz gerekir mi?"
- **E1 (alım):** ELITE, REAL ya da LIDER etiketinden sonra alınan hisse, listenin ortalamasını maliyet sonrası geçiyor mu?
- **E2 (satış):** TP2 etiketinden sonra hisse, listenin gerisinde kalıyor mu? Yani TP2'de satmak tutmaktan iyi mi?

## Ekonomik gerekçe (kural 2)
E1: güçlü talebin sürdüğü hisselerde fiyat haberlere yavaş uyum sağlayabilir. E2: hızlı yükselişten sonra kâr satışı kısa süreli geri dönüş yaratabilir. Karşı görüş: iki etiket de fiyat yükseldikten sonra çıkar; piyasa geneli yükselirken iyi görünür ve ek bilgi taşımaz.

## Daha önce görülenler
- 28–31.12.2026 grafiklerinde ELITE (ASELS) ve TP1/TP2 etiketleri görüldü; fikir oradan doğdu. O günlerde BIST 100 hisselerinin %98'i yükselmişti. **Bu günler ölçüme girmez.**
- Yakın göstergeler: skoru 70 ve üstü alarmlar 5 gün sonra endeksin %0,74 gerisinde (30 alarm). Giriş alarmlarında kanıtlanmış kenar yok.

## Veri
- `data/golge/arsiv/tvgolge_*.json`, `schemaVersion = v163.4-golge`, `sinyal = ETK_…`.
- Her sembolün ilk **tam** seansından itibaren; en erken 04.01.2027.
- Olay: aynı etiket grubunda bir hisse için günde bir (ilk etiket). Aynı hissede önceki olayın 10 seansı dolmadan gelen olay sayılmaz.

## Ölçü
- Giriş: etiketten sonraki seansın **açılışı**. Çıkış: girişten 10 seans sonra **kapanış**.
- Fark: hisse getirisi − aynı penceredeki 32 hisselik listenin (o hisse hariç) eşit ağırlıklı getirisi.
- E1 = fark − %0,25. E2 = −fark − %0,25.
- Günlük ortalamalar üzerinden Newey-West t (gecikme 9).
- Plasebo: aynı günlerde etiketsiz rastgele hisse, 1.000 tekrar.

## Hüküm — tek bakış
Her soru kendi 60. olayı **ve** 40. farklı günü dolduğunda, son olayın 10 seansı tamamlanınca bir kez hesaplanır. 31.12.2027'ye kadar dolmazsa VERI_YETERSIZ. İki soru olduğu için eşik |t| ≥ 2,24 (Bonferroni).

| Hüküm | Koşul |
|---|---|
| **DEGERLI** | ortalama > 0, t ≥ 2,24 **ve** plasebo p < 0,025 **ve** en iyi 3 gün hariç ortalama > 0 |
| **TERS** | t ≤ −2,24 |
| **KENAR_YOK** | diğer |

## Bilgi satırları (hükme girmez)
Etiketler tek tek; T+5 ve T+20; XU100'e göre fark; TR, RD, EX ve TP1; satıp nakitte beklemek. Aylık yalnız **sayım** raporlanır; ara getiri hesaplanmaz.

## Sonucun kullanımı
- DEGERLI: canlı kural değildir (kural 11). Yalnız canlı bildirime eklenmesi ayrıca konuşulur.
- Diğer hükümler: etiket kaydı bir sonraki sürümde kaldırılır; eşik ya da süre değiştirilerek yeniden açılmaz (kural 6).

## Bilinen sınırlar
- 32 hisse; aynı gün etiketleri birbirine bağlıdır. Etiketler skordan türediği için bilinen skor zayıflığını taşıyabilir.
- Fiyatlar temettü düzeltmesizdir. Köprüde kaybolan etiket görülmez; T4b yalnız risk alarmlarının teslimini ölçer.
