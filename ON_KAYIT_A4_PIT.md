# Ön kayıt: A4'ün nokta-zaman yeniden ölçümü (A4_PIT)

**Durum: ONAYLANDI 11.12.2026** — Altuğ "TASLAK 11.12.2026" ifadesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Betik (`a4_pit.py`) onaysız çalışmaz.

Hazırlayan: Claude, 11.12.2026 (paket121). Dayanak: Kurul 11.12 değerlendirmesi (P1) ve kural 13. Gözlem amaçlıdır, tavsiye değildir.

## Soru
A4 (A1'in kaybeden %20 pozisyonlarına 2 × ATR14 stop) tarihsel ölçümde sabit 32 hissede kuyruk kaybını iyileştirdi (TARIHSEL_TEYIT). Bu iyileşme, **o tarihteki gerçek BIST 100 üyeleri** ve **gerçekte yapılabilecek stop çıkışı** kullanıldığında da kalıyor mu?

## Değişen ve değişmeyen
| | A4 (09.12) | A4_PIT (bu kayıt) |
|---|---|---|
| Evren | Bugünden seçilmiş 32 hisse | Sinyal gününün çeyreğindeki gerçek BIST 100 üyeleri (`data/arsiv/endeks_uyelik_geri/bist100.json`), fiyatı olanlar |
| Stop çıkışı | Ertesi açılış | Ertesi açılış; **o gün taban kilidi varsa** (açılış ve gün içi en yüksek, önceki kapanışa göre ≤ −%9,5) satılamaz sayılır, ilk kilitsiz günün açılışına kayar |
| Dönem, sıralama, giriş/çıkış, ATR, maliyet (%0,25), nakit (faiz 0) | — | **Aynı** |
| Hüküm ölçütü | CVaR %5 farkı, haftalık blok bootstrap %95; ortalama fark t eşiği −2,24 | **Aynı** |

Fiyat: Yahoo, temettü/bölünme düzeltmeli (açılış, en yüksek, kapanış). Fiyatı bulunamayan eski üyeler ilgili dönemde dışarıda bırakılır; endeksten çıkış getirisi varsayılmaz (kural 13). Oran ve liste sonuçla yazılır.

## Hüküm
- **TARIHSEL_TEYIT:** CVaR farkının (stoplu − stopsuz) bootstrap alt sınırı > 0 ve ortalama fark t > −2,24
- **TERS:** ortalama fark t ≤ −2,24 · **ZAYIF:** CVaR iyileşiyor ama aralık 0'ı içeriyor · **KENAR_YOK:** diğer
- Bilgi satırı: aynı evrende kilit kuralı olmadan (A4'ün çıkışı). Hükme girmez; farkın evrenden mi çıkış uygulanabilirliğinden mi geldiğini gösterir.

## Sonucun kullanımı
- A4'ün mevcut ileri ölçümü kendi ön kaydıyla sürer; bu kayıt onu değiştirmez.
- A4_PIT TARIHSEL_TEYIT almazsa A4 bir risk kuralı olarak canlıya **aday gösterilmez** (kural 13: PIT dışı olumlu sonuç tek başına karar dayanağı olamaz).
- **1 yeni deneme** (A4_PIT). Tarihsel ölçüm **bir kez** yapılır. Bu sonuç A4'ün ileri ölçümünü görmeden yazılmıştır (ileri dönem 0/25).

## Bilinen sınırlar
- ATR kapanıştan kapanışa (A4 ile aynı); gün içi stop yok.
- Kilit kuralı yaklaşık: taban fiyatı BIST adım ve marj kurallarına göre küsuratlı olabilir; −%9,5 eşiği bunu kapsamak için seçildi.
- 2019–2026 dönemi A4'ün tarihsel dönemiyle aynıdır; bu bir dış örneklem değil, **evren ve uygulanabilirlik duyarlılığıdır**.
