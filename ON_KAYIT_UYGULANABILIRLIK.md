# ÖN KAYIT: Uygulanabilirlik ve kapasite — P6 ve P3 seçimlerinin gerçekçi işlemle korunması (keşif, TASLAK)

**Kayıt tarihi:** Bu satırın ONAYLANDI olarak `main`'e commit edildiği commit'in tarihi. Taslak 04.12.2026.
**Uygulayan betik:** `uygulanabilirlik.py` (iş akışı: "Uygulanabilirlik", yalnız elle)
**Durum:** ONAYLANDI. Onay için bu satır `**ONAYLANDI:** ONAYLANDI` yapılıp `main`'e commit edilir.

Salt ölçüm, keşif. Tavsiye değildir. **Hiçbir portföy kuralını değiştirmez**. Yeni seçim kuralı denemesi değildir; mevcut seçimlerin (`data/geriye_asamali/asama{1,3}/secimler.json`) işlenebilirliğini ölçer. Bu yüzden deneme defterinde 0 deneme olarak kayıtlıdır.

## Soru

Geriye testlerdeki P6 ve P3 "sistem" getirisi, gerçek işlem koşullarında ve farklı portföy büyüklüklerinde ne kadar korunuyor? Model alfa mı, yoksa kapasitesi düşük bir keşif mi?

## Sürümler

| Sürüm | Tanım |
|---|---|
| brüt | Maliyetsiz, ertesi açılışta tam dolum |
| sabit | Bugünkü varsayım: tek yön %0,125 |
| uygulanabilir | Komisyon %0,04 + yarım fiyat adımı/fiyat (spread vekili) + kare kök piyasa etkisi 1,0 × σ₂₀ × √(işlem / ADV₂₀). Açılış tavanda ise alış, tabandaysa satış dolmaz (limit ±%10, tolerans 0,5 puan); en fazla 5 gün ertelenir. Günlük işlem, 20 günlük ortalama hacmin %10'unu aşamaz; kalan ertesi güne kalır. |
| uygulanabilir, limit %20 | Duyarlılık: fiyat limiti ±%20 varsayımıyla (5 mn TL) |

- **Portföy büyüklükleri:** 0,1 / 1 / 5 / 10 / 50 mn TL, sabit TL.
- **Dönemler:** 2021-06 → 2026-11 (Aşama 1 seçimleri) ve 2016-06 → 2021-06 (Aşama 3 seçimleri).

## Yorum kuralı (önceden yazıldı; bağlayıcı değil)

- **Kapasite:** Uygulanabilir sürümün nakde göre farkının sabit sürüm farkının en az yarısı kaldığı en büyük portföy büyüklüğü (her dönem ve model için ayrı).
- **UYGULANABİLİR:** 5 mn TL'de iki dönemde de uygulanabilir fark ≥ sabit farkın %75'i.
- **SINIRLI:** %50–75.
- **KAPASİTESİZ:** < %50.
- Sonuç `config/model_kayit.yaml`'daki `kapasite_mn_tl` alanına elle değil, bu dosyanın sonucuna göre yazılır.

## Bilinen zayıflıklar

- Spread için gerçek alış-satış farkı verisi yok; yarım fiyat adımı alt sınırdır. Gerçek spread, özellikle küçük hisselerde daha geniş olabilir.
- Kare kök katsayısı (1,0) literatürdeki aralığın üst ucudur; kasıtlı olarak muhafazakâr seçildi.
- Günlük veride gün içi sıra bilinmez. Açılışta limitte olup gün içinde limitten çıkan hisse için de emir ertesi güne kalır (muhafazakâr).
- Fiyat limitinin dönem içindeki geçmiş değişiklikleri modellenmez; bu yüzden %20 duyarlılığı raporlanır.
- Yahoo hacim verisinde eksik günler olabilir; eksik oranı raporlanır.
- Seçimler Aşama 1 ve 3 kayıtlarından alınır; o kayıtların bilinen zayıflıkları (TMS 29, sektör haritası, hayatta kalma) aynen geçerlidir.
