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

## Ek (31.12.2026, paket217) — V163.3'ten devredenler ve etiket kaydı

V163.3 canlıya geçmedi (`GECIS_V163_3.md`, 31.12 kararı). V163.4, V163.3'ün düzeltmelerini de taşır ve **önce gölge** olarak kurulur.

| Kod | Değişiklik | Gerekçe |
|---|---|---|
| G6c | Telemetri sayaçları yalnız `barstate.isrealtime` iken artar (16.12'de yazıldı, kurulmadı) | Yeniden kurulumda sahte fark |
| G6d | `risk_tel`'e son sönmenin neden kodu | T4a'daki iki kaybın nedeni kayıtta yok |
| L1 | Grafik etiketlerinin kaydı (aşağıda) | Altuğ, 31.12: ELITE, TP2 ve benzerleri ölçülmüyor |

### L1 — etiket kaydı (yalnız telemetri)
Grafikte görünen ama alarmı olmayan etiketler, bar kapanışında gölge akışına yazılır: `ETK_ELITE`, `ETK_REAL`, `ETK_LIDER`, `ETK_TP1`, `ETK_TP2`, `ETK_RD`, `ETK_TR`, `ETK_EX`.
- **Yalnız gölge akış.** Canlı dosyaya, Telegram'a, karneye, H14'e ve P2'ye girmez; hiçbir alarmın koşulu, bekleme süresi ya da sanal pozisyon değişmez (kural 7).
- Koşul, grafikteki etiketin koşuludur; "son 80 bar" görünürlük sınırı (`_recentMarker`) ve panel ayarları uygulanmaz. Böylece başarısız etiketler de kayda girer.
- P3 etiketi zaten `P3_SKOR_AL` alarmıdır; ayrıca kaydedilmez.
- Mevcut tek `alert()` çağrısı kullanılır; derleme sınırı (80.000 token) ve etiketli barlarda artan çağrı sayısı kurulumda kontrol edilir.

### L1 ölçümü (etiketler birikmeden ayrı ön kayıtla sabitlenir)
| Etiket | Soru | Kıyas |
|---|---|---|
| ELITE, REAL, LIDER | Etiketten sonra **almak** kazandırıyor mu? | XU100 ve aynı gün etiketsiz rastgele hisse; T+5, T+10, T+20; %0,25 maliyet |
| TP1, TP2, TR, RD, EX | Etikette **satmak**, tutmaktan iyi mi? | Aynı hisseyi tutmaya devam etmek; ayrıca satıp nakitte beklemek |

Etiketler geçmişe bakılarak değil, yalnız kurulumdan sonraki kayıtlarla ölçülür. Aynı günün etiketleri tek gözlem kümesi sayılır.

## Durum (31.12.2026, paket218)
L1, G6c, G6d yazıldı; ek olarak G7b (gerçek pozisyonda POZ_AZALT ortak beklemeye takılmaz). PN1 ve G8 sonraya kaldı. Kod: `V163.4_BIST_IRE_FOCUS_ADAY_GOLGE.txt`, kurulum: `GECIS_V163_4.md`, ölçüm: `ON_KAYIT_ETIKET.md`.
