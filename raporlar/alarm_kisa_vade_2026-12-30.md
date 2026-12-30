# Giriş alarmlarıyla kısa vadeli al-sat: gün içi ve 1–10 gün (keşif, 30.12.2026, paket211)

**Soru (Altuğ, 30.12):** Alarmlar gün içi ve birkaç günlük alım satımda yönü ne kadar doğru gösteriyor; kârlı bir işlem yapısı kurulabilir mi?
**Sonuç:** Hayır. Denenen 158 bileşimin hiçbirinde, giriş alarmlarıyla maliyeti aşan ve iki dönemde de tutan bir yapı bulunmadı. Bu bir keşiftir, ileri dönem hükmü değildir (çerçeve kural 3 ve 5).

## Ölçüt (hesaptan önce yazıldı)
- **Gün içi:** 15 dk alarmlar, 11.08–29.12.2026 (91 gün). Hisse, tür ve gün için ilk alarm. Giriş alarmdan sonraki ilk 15 dk barın açılışı; çıkış +30 dk, +1 saat, +2 saat, gün kapanışı. Fark, aynı penceredeki eşit ağırlıklı arşiv ortalamasına göredir. t: günlük ortalamalar üzerinden.
- **Birkaç gün:** `data/alarm_karne_olaylar.csv`, 08.07–28.12.2026. Giriş alarm günü kapanışı; çıkış T+1, 3, 5, 10 kapanışı. Fark XU100'e göredir. t: günlük ortalamalarda Newey-West.
- Maliyet gidiş-dönüş %0,25. Aranan: |t| ≥ 3 ve keşif (≤ 31.10) ile sınama (≥ 01.11) döneminde aynı işaret.
- Hedef/stop ve model tek ayarla, önceden yazıldı. Aynı barda ikisi de görülürse stop sayılır.

## Gün içi (kapanışa kadar; maliyet öncesi, piyasaya göre %)
| Alarm | n | Fark | t | Doğru yön % | Keşif | Sınama |
|---|---|---|---|---|---|---|
| P4_HAZIRLIK | 888 | +0,07 | 0,9 | 51 | +0,08 | +0,07 |
| P3_HACIM_BEKLE | 492 | +0,08 | 1,5 | 51 | — | +0,08 |
| P3_RADAR | 347 | +0,02 | 0,0 | 49 | −0,03 | +0,06 |
| P3_SKOR_AL | 345 | −0,08 | −1,2 | 45 | −0,09 | −0,08 |
| P2_ADAY | 176 | +0,14 | 0,8 | 55 | +0,08 | +0,17 |
| P2_DIP_DONUS | 27 | +0,06 | 0,6 | 48 | +0,17 | −0,10 |

- Hisse-gün başına ilk alış alarmı (1.285): fark +0,06; hissenin kendi getirisi maliyet sonrası −0,39.
- Saat, karar, skor, KGS, göreli hacim, gün içi hareket ve endeks yönü süzgeçleri: en iyisi +0,19 (13–15 arası, t 1,0), maliyetin altında.
- Hedef/stop +1/−1 ve +2/−1: giriş alarmlarında en iyisi +0,03 brüt.
- Model (keşifte eğitim, sınamada en iyi %20): net −0,29 (kapanış), −0,25 (1 saat).
- Alarmsız kalıplar (ilk 30 dakikanın ve günün liderleri): etki yok.
- Güç: günlük sepetin standart sapması %0,49; %0,25'lik fark t = 3 için yaklaşık 35 gün ister, elde 91 gün var.

## Birkaç gün (XU100'e göre %, maliyet öncesi)
| Alarm | n | T+1 | T+3 | T+5 | T+10 | t (T+5) | Sektöre göre T+5 |
|---|---|---|---|---|---|---|---|
| P4_HAZIRLIK | 908 | −0,10 | −0,17 | −0,30 | −0,51 | −0,8 | −0,08 |
| P3_HACIM_BEKLE | 496 | −0,14 | −0,26 | −0,57 | −1,12 | −3,6 | +0,24 |
| P3_SKOR_AL | 428 | −0,09 | −0,38 | −0,26 | +0,49 | −0,9 | −0,31 |
| P3_RADAR | 364 | −0,17 | −0,21 | −0,15 | +0,23 | −0,2 | +0,03 |
| P2_ADAY | 189 | −0,10 | −0,06 | −0,16 | −0,29 | −0,9 | −0,45 |
| P2_DIP_DONUS | 35 | −0,16 | +0,81 | +1,02 | +2,71 | 0,2 | +0,32 |

- Hisse-gün başına ilk alış alarmı (1.400): T+3 −0,14 (doğru yön %46), T+5 −0,14 (%47), T+10 +0,08 (%50).
- Hissenin kendi getirisi T+5'te maliyet sonrası −1,28; aynı sürede nakit yaklaşık +0,75. Dönemde XU100 %16,4 düştü (11.08–29.12); ham kaybın çoğu piyasadandır.
- Süzgeçler: karar, skor, KGS, hacim ve giriş kayması; en iyisi T+5'te +0,23 (skoru en düşük %20, t 0,5), maliyetin altında.
- Hedef/stop (5 gün): +3/−2 net −0,55; +6/−3 net −0,81.
- Model: T+3 net −0,67; T+5 net −0,31.
- P3_HACIM_BEKLE'nin geriliği tek dönemde (Kasım–Aralık) ölçüldü ve sektöre göre kayboluyor; sektör etkisi olabilir, sinyal olarak kullanılmaz.
- P2_DIP_DONUS: 35 olay; olay az ve iki dönem çelişiyor (T+5: keşif +1,57, sınama −0,32).

## Çıkış alarmları (bilgi; + işareti "satış doğruydu")
- ACIL_CIK: ilk bir saat +0,56 (36 olay, t 2,5), kapanışa kadar +0,13. Sonraki günlerde tersine döner: T+3 −1,45, T+5 −1,38 (49 olay).
- POZ_AZALT: T+1 −0,96, T+3 −1,93 (39 olay). IC_STOP: T+5 +0,54, T+10 +0,86 (t 2,8), sektöre göre T+5 −0,38.
- Bunlar CIKIS ve POZ_AZALT ön kayıtlarında ileri dönemde ölçülüyor; bu rapor onların yerine geçmez.

## Sınırlar
Yahoo fiyatları; emir defteri ve alış-satış farkı yok. Tek piyasa dönemi (düşüş ağırlıklı). 158 deneme deftere işlendi.

## Karar
Fikir kapatıldı (kural 6): aynı alarmlarla kısa vadeli al-sat, parametre değiştirilerek yeniden açılmaz. Süren ileri ölçümler (H14, H16, CIKIS, POZ_AZALT, P2) etkilenmez. Giriş alarmları "yalnız bilgi" statüsünde kalır (kural 8).

Betikler: `arastirma/alarm_gun_ici.py`, `arastirma/alarm_birkac_gun.py`. Gözlem amaçlıdır, tavsiye değildir.
