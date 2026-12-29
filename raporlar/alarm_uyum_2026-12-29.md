# Canlı alarm uyum kontrolü, ilk çalıştırma (29.12.2026, paket206)

Soru: Canlı V163.2 alarmları kendi yazılı kurallarına ve bağımsız fiyat verisine uyuyor mu? Dönem 11.11–28.12.2026, 4.979 alarm. Getiri ölçülmedi; Pine kodu değişmedi.

## Sonuç
Yeniden hesaplanabilen kurallar canlıda yazıldığı gibi çalışıyor. Güncel sayılar: `data/alarm_uyum/sonuc.md`.

## Bulgular
1. **Kesinti.** 25.12 14:00 barından 28.12 14:15 barına kadar hiçbir sembolden canlı alarm gelmedi; 25.12'de günlük özet de yok. Aynı günün akşamı köprü öz testi repoya ulaştı ve gölge alarmlar da aynı saatte sustu; bu, sorunun TradingView tarafında olduğunu düşündürür (çıkarım, doğrulanmadı). `kopru_sessizlik_kontrol.py` 48 saat eşiğiyle çalıştığı için yakalamadı.
2. **Arka planda yeniden hesaplama.** `v112n` kümülatif sayaçtır, düşemez; en az 64 kez düştü (31 sembol). Alarmın geçmişi farklı noktadan yeniden hesaplanınca iç durum (gölge pozisyon, bekleme süresi) değişir. Yeniden başlamayı gösteren bir alan mesajda yoktur; sayı alt sınırdır.
3. **KCHOL'da çift kopya izi.** 10.12, 17.12 ve 24.12'de aynı bar için farklı içerikli iki mesaj geldi. Kod bar başına tek mesaj gönderir.
4. **Bekleme kuralı sapması 18.** 4'ünde arada sayaç düşüşü var, 5'i KCHOL; 9'unun nedeni belirsiz.
5. **Eksik günlük özet 36.** 32'si 25.12 kesintisi; TRALT 13, 16, 17.11 ve TOASO 12.11.
6. **Göreli hacim sapması 35.** Nedeni gösterilemedi; Yahoo ile TradingView hacim farkı olabilir.

## Sınırlar
- Skor, KGS ve karar motoru Python'a taşınmadı. Bu değerler mesajdan okunur, doğruluğu ölçülmez.
- HTF ve rejim mesajda bir bar gecikmelidir; P3_SKOR_AL'da bu iki kural kesin denetlenemez (gecikmeli değerle 10 alarmda HTF, 9 alarmda rejim eşik altında görünür).
- Kaçan alarm taraması yalnız başka bir alarmın geldiği barlara bakabilir.
- Yahoo 18:00 barını ve 09:45 hacmini vermez.

## İlk çalıştırmadan sonra yapılan değişiklikler
Toleranslar değişmedi. 18:00 barı eksene eklendi (P3_SKOR_AL 118/1 → 119/0; bekleme 2.757/40 → 2.845/18). Yeniden başlama, çift kopya ve sessiz dilim ölçümleri sapmaların nedeni araştırılırken eklendi; sessizlik eşiği (8 bar), olağan azami 7 bar görülerek seçildi.

Gözlem amaçlıdır, tavsiye değildir.
