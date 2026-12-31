# V163.4 gölge sürümü (31.12.2026, paket218)

Canlı sürüm **V163.2**'dir ve değişmez. V163.4 yalnız gölgede çalışır. V163.3'ün yerini alır.

## Değişiklikler (V163.3 → V163.4)
| Kod | Değişiklik | Alarm davranışına etkisi |
|---|---|---|
| L1 | Sekiz grafik etiketi bar kapanışında gölge akışına yazılır (`ETK_…`) | Yok; yalnız kayıt |
| G7b | Gerçek (MANUAL) pozisyonda POZ_AZALT ortak bekleme süresine takılmaz | Yalnız "Portföyde Pozisyon Var" açık grafikte; daha önce kaybolan azaltma alarmı gider |
| G6d | `risk_tel` sonuna `poz_neden` (C / D / P / -) | Yok; telemetri |
| G6c | Telemetri yalnız gerçek zamanlı barda sayılır (16.12'de yazılmıştı) | Yok; telemetri |

`V163_4_PLAN.md`'deki PN1 (WTI/Brent) ve G8 (gönderim sayacı) bu sürümde **yoktur**. PN1 skoru değiştirebilir, G8 köprü değişikliği ister; ikisi sonraya kalır.

**Derleme (31.12):** İlk sürüm TradingView'de 80.086 token verdi (sınır 80.000). paket219 yalnız görsel parçaları çıkardı: panelde hep "BAĞLI DEĞİL" yazan PORTFOY ve RADAR/FOCUS satırları ile NORMAL/DEBUG modunda görünen üç etiket. Skor, karar ve alarmlar aynı.

## Kurulum (Altuğ; seans dışında, ilk işlem gününden önce)
1. TradingView → Pine Editor → yeni gösterge. `V163.4_BIST_IRE_FOCUS_ADAY_GOLGE.txt` içeriğinin tamamını yapıştırıp kaydedin, grafiğe ekleyin.
2. **Derleme hatası çıkarsa durun**, V163.3 gölge alarmlarını silmeyin; hata metnini Claude'a iletin.
3. Listedeki 32 sembolün her birinde (15 dk grafik): V163.3 **gölge** alarmını silin, V163.4 için "Herhangi bir alert() fonksiyon çağrısı" koşuluyla yeni alarm kurun. Süre ve webhook ayarı eski gölge alarmıyla aynı olsun. **Canlı V163.2 alarmlarına dokunmayın.**
4. ASTOR, TRMET ve TRALT'ta "Portföyde Pozisyon Var" kutusu V163.4 göstergesinde de açık olsun (test amaçlı; gerçek pozisyon değildir).
5. AKBNK'yı atlamayın.

## Kabul ölçütleri
`GECIS_V163_3.md`'deki T1–T6 aynen geçerlidir ve **V163.4'ün ilk kaydıyla baştan sayılır**. 8 tam seans dolunca değerlendirilir. `ETK_` kayıtları T6 kıyasına girmez. T4b için: G7b nedeniyle test sembollerinde canlıdan fazla POZ_AZALT beklenir.

Canlıya geçilirse etiket kayıtları canlı sürüme **taşınmaz**; `ON_KAYIT_ETIKET.md` hükmüne kadar yalnız gölgede kalır.
