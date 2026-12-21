# Ön kayıt: Aday tablosu gölge kolları — kapsam simetrisi (KAPSAM) ve IC_STOP'suz çelişki vetosu (ICSTOPSUZ)

**Durum: ONAYLANDI 21.12.2026** — Altuğ yalnız bu satırdaki "TASLAK" kelimesini "ONAYLANDI GG.AA.YYYY" yapıp commit edince geçerli olur. Onaysızken `aday_golge_kol.py` yalnız bilgi üretir, hüküm yazmaz.

Hazırlayan: Claude, 21.12.2026 (paket190). Dayanak: 21.12 bankacılık yükselişi incelemesi. Veri görülmeden yazıldı: kayıtlı 6 karar gününün hiçbirinde d+10 sonucu yok. Ana aday tablosunun (ON_KAYIT_ADAY_TABLOSU) kuralı, ölçümü ve hükmü **değişmez**; bu kayıt yalnız iki gölge kol ekler. Gözlem amaçlıdır, tavsiye değildir; canlı işlem ya da ana kural değişikliği ayrı komite kararı ister.

## Sorun (21.12 tespiti)
1. **Kapsam asimetrisi.** Alarm bileşeni A ve çelişki vetosu C yalnız Pine evrenindeki 32 hissede oluşabiliyor. 18.12'de bu 32 hissenin 18'i C ile elendi; evren dışındaki 68 hisse hiç veto yiyemiyor. Son 6 karar gününde ARAŞTIR listesine 6 kez evren dışı hisse girdi (DOHOL, CCOLA, TKFEN, GUBRF).
2. **Vetonun kaynağı.** 11–18.12 kayıtlarında vetoların tamamı IC_STOP kaynaklı: veto hiç uygulanmasa da, IC_STOP sayılmasa da aynı seçim çıkıyor (6/6 gün). IC_STOP aynı seansta "ADAY AL" kararıyla birlikte gelebiliyor (21.12 ASELS).

## Kollar (her karar günü, ana tablonun günlük kaydından)
- **ANA:** ana tablonun ARAŞTIR listesi (değişmez).
- **KAPSAM:** yalnız Pine evreni (`config/universe.yml`; o günün listesi kayda yazılır), ana kuralla (SPK, SKOR<2, C) ilk 3.
- **ICSTOPSUZ:** C yeniden kurulur; IC_STOP risk sayılmaz (ACIL_CIK, POZ_AZALT, CIK kalır). Diğer kurallar ana ile aynı, ilk 3.
- Sıralama: skor (F+T+A) azalan, RS20 azalan, eşitlikte kod. VETOSUZ (hiç veto yok) yalnız bilgi olarak kaydedilir, ölçülmez.
- Seçim kaydı `data/aday_golge_kol/gunluk/<gün>.json` bir kez yazılır. Ana kayıt VERI_EKSIK ise kol kurulmaz.

## Ölçüm
- Getiri: d+1 açılış → d+10 kapanış, eşit ağırlık, gidiş-dönüş %0,25. Kıyas: aynı pencerede o çeyreğin BIST 100 üyelerinin eşit ağırlıklı getirisi (maliyetsiz; ≥ 30 fiyatlı üye).
- Birincil ölçü (kol başına): D = (kol − kıyas) − (ANA − kıyas), puan. Yalnız kol ve ANA seçimi boş olmayan ve bütün seçilen hisselerin fiyatı tam olan günler. Boş gün ve eksik fiyatlı gün ayrıca sayılır.
- Başlangıç: bu kaydın onay tarihi. Onaydan önceki günler yalnız bilgidir.

## Hüküm
- Kol başına bir kez (`data/aday_golge_kol/resmi_hukum.json`): onaydan sonraki **ilk 60 geçerli günde** Newey-West t (gecikme 9).
- t ≥ 2,24 → KOL_LEHINE; t ≤ −2,24 → ANA_LEHINE; aksi FARK_GOSTERILEMEDI (bu örneklemle fark gösterilemedi). 2,24 = iki kol için Bonferroni (iki yönlü %5/2). Ara bakış yok.
- 24 ay içinde 60 geçerli güne ulaşılamazsa ÖLÇÜLEMEDİ.

## Sınırlar
- Örtüşen 10 seanslık pencereler; NW gecikme 9 bunu kısmen düzeltir. FTA güç simülasyonu (18.12) küçük günlük sepetlerde 1–3 puanlık farklar için gücün düşük olduğunu gösterdi; FARK_GOSTERILEMEDI "fark yok" demek değildir.
- KAPSAM kolu sık sık 1–2 hisse seçer (evrende uygun hisse az); sepet oynaklığı ANA'dan yüksek olabilir.
- Pine evreni sonradan değişirse kayda o günün listesi yazıldığı için geçmiş seçimler değişmez.
- Çoklu test: ADAY_KAPSAM ailesi, deneme 2.

Gözlem amaçlıdır, tavsiye değildir.
