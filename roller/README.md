# Roller ve ajan bütçesi (23.12.2026, paket201)

İlke: ajan sayısı değil **görev ayrılığı**. Kuralla yakalanabilen hata ajana değil betiğe verilir; betik dikkat kaybetmez ve kullanım limitinden yemez.

| Rol | Tür | Ne zaman | Ek kullanım |
|---|---|---|---|
| Sabah brifingi, Öğle, Kurul, Gölge defter | zamanlanmış görev | mevcut | — |
| MP2 günlük haber kararı (paket202) | gölge defter görevinin ek adımı | işlem günü ~21:13 | yeni ajan yok; ≤3 arama |
| **Gölge defter bekçisi** | zamanlanmış görev | işlem günü 08:23 | normal günde tek kısa okuma |
| **Teyit Denetçisi** | kurulda alt ajan | haftada 1 | 1 ajan |
| **Kırmızı Takım** | kurulda TEK alt ajan | haftada 1 | önceki 5–10 ajan yerine 1 |
| **Kod İnceleyici** | paket teslim adımı | her paket | küçük |
| Brifing denetimi (`brifing_denetle.py`) | betik | her brifing ve kurul | yok (betik) |

Kurallar:
1. Hiçbir rol push etmez, emir vermez, anahtar görmez, başka ajan açmaz.
2. Denetçi, işi üretenin gerekçesini görmez.
3. Denetçi düzeltmez; bulgu yazar. Üreten düzeltir ya da gerekçesiyle reddeder.
4. **Denetçi de sınanır:** her kurulda iddia listesine bilinen bir yanlış karıştırılır (`teyit_denetcisi.md`). Yakalayamadığı hafta "sorun yok" sonucu geçersizdir.
5. Deneme 4 hafta (22.01.2027). Kurulda yazılır: gerçek hata, yanlış alarm, yakalanan/kaçan tuzak. Değer üretmeyen rol kapatılır.
6. Aynı modelin ayrı oturumu gerçek bağımsızlık değildir; Altuğ'un panel teyidinin yerine geçmez.

Dış esin (kod kopyalanmadı, yalnız yöntem): pedrohcgs/claude-code-my-workflow (MIT) — denetçiyi tuzakla sınama ve taslağı görmeyen iddia denetçisi (Chain-of-Verification, Dhuliawala vd. 2023); dshakes/compass (MIT) — ucuz işi ucuz katmana verme.
