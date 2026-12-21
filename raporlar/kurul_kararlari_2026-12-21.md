# Bekleyen kurul kararları — 21.12.2026 (paket189)

Altuğ 21.12.2026 11:53: "Sırayla hepsini yapalım, sana bıraktım." Kararları Claude verdi, dayanağı aşağıda. Geçerlilik Altuğ'un commit'iyle başlar. Gözlem amaçlıdır, tavsiye değildir.

| No | Konu | Karar | Dayanak |
|---|---|---|---|
| Pine | ON_KAYIT_PINE_POLITIKA | **ONAYLANDI 21.12.2026** | Veri görülmeden (aktif gün 0). Başlangıç = onay tarihi; 120 aktif günde tek hüküm, 24 ayda ölçülemezse ÖLÇÜLEMEDİ. Eşik ve tasarım değişmedi. |
| Y4 | ON_KAYIT_YAKALAMA_EK1 | **ONAYLANDI 21.12.2026** | Ana ön kayıt 16.12'de onaylıydı; ek olmadan hüküm yazılamıyordu. Olgun olay 0 (ADAY 18, P2a 7, P2b 4 bekliyor), yani veri görülmeden. Kapatmak yerine onay: ek yalnız ölçüm hatalarını düzeltiyor, eşikleri değiştirmiyor. |
| Kurul-4 | takvim.json bakımı | **İşlendi** (13 olay) | Kurulun listesi depo verisiyle tek tek teyit edildi (`tuik_takvim.json`, `tcmb_yayin.json`). ABD haftalık işsizlik başvurusu eklenmedi: `kurallar` bölümünde zaten var. Eklenen: BIST 100 2027Q1 değişikliğinin ilk işlem günü (02.01). |
| K3 | CDS veri kaynağı | **(d) ◐ haber kuralı sürer; (a) denendi, yol yok** | TCMB EVDS'de CDS serisi yok (21.12, kategori 30/40 tarandı). TradingView'de Türkiye CDS sembolü bulunamadı (yalnız TVC:TR05Y tahvil faizi). Ücretsiz birincil kaynak yok; birincil değer yalnız TCMB PPK özetlerinde geçtiği gün (son: 284 bp, 09.12). Eskalasyon eşiği (+25/+50 bp) ◐ veriyle işletilmez, brifingde "ölçülemedi" yazılır. Ücretli API ayrı karar ister. |
| K1 | portfoy.json (son güncelleme 26.08) | **AÇIK — Altuğ'un verisi gerekiyor** | Gerçek pozisyonları Claude bilemez; uydurma ya da "pozisyon yok" beyanı yazılmaz. Altuğ TradeMaster'daki güncel pozisyon ve nakdi verince `islem_gunlugu.json`'a olay + NAKIT_MUTABAKAT olarak girilir. O zamana kadar komite bayat kayda dayanarak ihlal hükmü vermez (kurul 19.12 K1). |
