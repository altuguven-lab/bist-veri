# Ön kayıt eki: ON_KAYIT_YAKALAMA — Ek 1 (ölçüm düzeltmeleri)

**Durum: TASLAK 16.12.2026** — Altuğ bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Ek onaylanana kadar `yakalama.py` hüküm yazmaz, yalnız bilgi üretir.

Hazırlayan: Claude, 16.12.2026 (paket159). Dayanak: dış kurul incelemesi 16.12 (f7252776). Veri görülmeden yazıldı: 16.12 itibarıyla olgun olay 0. Gözlem amaçlıdır, tavsiye değildir.

## Değişiklikler

1. **Aynı fiyat kaynağı ve aynı maliyet.** Sistem getirisi (R) de kaydırılmış pencereler gibi BIST resmî günlük arşivinden ve aynı %0,25 gidiş-dönüş maliyetiyle hesaplanır. P2'nin kendi kayıt getirisi (`getiri_pct`, yfinance fiyatı ve çarpımsal maliyet) yalnız bilgi olarak `R_kayit` alanında tutulur. Böylece Z yalnız giriş zamanlamasını taşır; sabit fiyatlı seride Z = 0 olur.
2. **Ortak yayın kaydı.** Aday olayları, aday tablosunun kullandığı yayın kaydıyla (`data/aday_tablosu/yayin_zamani.json`, depoya ilk commit zamanı) ve aynı kuralla süzülür. Ertesi gün açılışından sonra yayımlanan gün (GEC_YAYIN) ve yayın kanıtı olmayan gün ölçüme girmez; ikisi ayrı sayılır.
3. **Gün bloklu plasebo.** Aynı giriş gününün olaylarına aynı kaydırma uygulanır (ortak piyasa hareketi korunur). Önceki sürüm kaydırmayı her olay için bağımsız seçiyordu.
4. **Bağımsız gün koşulu.** Hüküm için olay sayısına ek olarak asgari bağımsız giriş günü: ADAY 20, P2a 15, P2b 15.
5. **Sabit karar kümesi.** Hüküm, giriş tarihine göre **ilk N olay** (ADAY 60, P2a 40, P2b 40) olgunlaşınca yalnız bu olaylarla verilir; ilk çalışmada eşiği aşan bütün olaylar kullanılmaz. Karar kaydına olay listesi (kod|giriş), veri kesimi (en geç olgunluk günü) ve kural sürümü yazılır. Aynı veri farklı toplu güncelleme boyutlarıyla işlense de karar aynı çıkar.

Eşikler (Z ortalaması > 0, gün kümelenmiş t ≥ 2, plasebo p < 0,05), pencere ve tavan tanımı değişmez.
