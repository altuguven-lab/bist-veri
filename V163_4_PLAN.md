# V163.4 planı (TASLAK, 09.12.2026, paket101)

V163.3 gölge dönemi (GECIS_V163_3.md) bitmeden Pine'a dokunulmaz. Aşağıdakiler V163.3 kararından sonra tek seferde V163.4'e girer. Hepsi hata düzeltmesi ya da telemetridir; sinyal mantığı değişmez (kural 7).

| Kod | Değişiklik | Gerekçe | Kabul ölçütü |
|---|---|---|---|
| PN1 | `_brentRawBase` sembolü `NYMEX:CL1!` (WTI) → `TVC:UKOIL` (Brent); ya da değişken adı `_wtiRawBase` | Aşama 2 PN1: etiket Brent, okunan seri WTI | Gölge kıyasında makro bileşen farkı raporlanır; sinyal seti farkı T6'da bilgi |
| G8 | `GUNLUK_OZET` yüküne `gonderilen_bugun` (o gün bu sembolde `alert()` çağrısı sayısı, GUNLUK_OZET dahil) | Aşama 2 PN4/V4: hat tek; kaybı yalnız tazelik görüyor. Sayaç ile alıcı taraf sembol-gün bazında **tam kayıp sayısı** çıkarır | `gunluk_ozet_kapsama.py`: alınan kayıt sayısı = `gonderilen_bugun` (eventId tekilleştirmesiyle); fark > 0 ise Issue |

G8 taslak Pine (yalnız telemetri):

```
var int _gonBugun = 0
if ta.change(time("D")) != 0
    _gonBugun := 0
// alert() çağrısından hemen önce:  _gonBugun += 1  ve yüke  ', "gonderilen_bugun": "' + str.tostring(_gonBugun) + '"'
```

Alıcı tarafta (`cloudflare_kopru.js` alan kopyalama listesi ve `gunluk_ozet_kapsama.py`) alan V163.4 kurulumuyla birlikte eklenir.

## Not (10.12.2026, paket110; dış inceleme)
- G8 sayacı **birim** sorunu: bir `alert()` çağrısı birden fazla `eventId`/sinyal satırı taşıyabilir. `gonderilen_bugun` webhook **çağrısını** sayarsa, GitHub tarafındaki `signals` satır sayısıyla kıyas yanlış "kayıp" üretir. Çözüm: iki sayacı ayrı tut (`cagri_bugun`, `olay_bugun` = gönderilen olay/satır adedi) ve köprü uzlaştırmasını yalnız aynı birimle yap.
- Kabul kaydı için risk olayının gerçekten tetiklendiği bir örnek gerekir: (a) önceki seansta bekleyen POZ olayının sonraki seansta sönmesi, (b) gerçek pozisyonda ACIL_CIK'ın cooldown sırasında gönderilmesi; sayaçlar olay bazında uzlaştırılır. Sembol başına 8 tam seans koşulu sürer.
