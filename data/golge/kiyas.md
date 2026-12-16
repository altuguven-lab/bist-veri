# V163.2 - V163.3 golge kiyasi

Teknik tutarlilik; getiri ya da hukum degildir. Olcutler: GECIS_V163_3.md.
Kapsam: iki surumun da GUNLUK_OZET gonderdigi (sembol, seans) ciftleri.

- Golge ilk gun 2026-12-15, son ortak seans 2026-12-16
- Kurulum listesi 32 sembol (config/golge_kurulum.yml); kurulmayan: -
- Test amacli manuel pozisyon (golge, T6 bu sembollerde yorumlanmaz): ASTOR (2026-12-11), TRMET (2026-12-11), TRALT (2026-12-11)
- Bilinen olaylar: PGSUS 2026-12-10,2026-12-11: TradingView'da PGSUS golge alarmi durmustu (son kayit 09.12 15:10 UTC GUNLUK_OZET); Altug 11.12 ~15:55 TSI yeniden baslatti
- Ilk tam seanstan son tamamlanmis seans 2026-12-16 gunune: {'ikisi_var': 64, 'canli_eksik': 0, 'golge_eksik': 0, 'ikisi_eksik': 0, 'ikisi_eksik_aciklanmamis': 0, 'golge_eksik_aciklanmamis': 0}; sembol basina en az 2 ortak tam seans (T1)
- Bar: canli 215, golge 219, ortak 156; ayni sinyal seti orani 0.846 (T6, bilgi)
- Ek alan eksik: {'bar_kapanis_utc': 0, 'stop0': 0, 'rejim0': 0, 'pozsebep0': 0, 'risk_tel': 0} (T3)
- Risk telemetrisi: ACIL ham 1 / gonderilen 1 / gonderilmeden sonen 0; POZ ham 1 / 0 / 27; seans sonunda bekleyen ACIL 0, POZ 1; gercek pozisyonda kayip 1, bekleyen 0 (T4a); telemetrisiz seans 0
- Teslim farki (T4b): eksik 0 (Pine gonderdi, arsivde yok), fazla 0 (arsivde Pine sayisindan fazla tekil olay)
- Teyitli risk baslangicindan (bar kapanisi) alarm barina medyan: 0.0 dk (1 olay)
- Bar kapanisi -> kopru kabul medyan 19.0 sn (265 kayit) (T5a)
- Kopru -> GitHub kalici yazim medyan 53.5 sn; eslesen 265 / beklenen 265 (T5b)

| Sembol | ilk tam seans | ikisi var | canli eksik | golge eksik (aciklanmamis) | ikisi eksik (aciklanmamis) |
|---|---|---|---|---|---|
| AEFES | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| AKBNK | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| ALARK | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| ASELS | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| ASTOR | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| BIMAS | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| EKGYO | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| ENJSA | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| ENKAI | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| EREGL | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| FROTO | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| GARAN | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| HALKB | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| ISCTR | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| KCHOL | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| MGROS | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| OTKAR | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| PETKM | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| PGSUS | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| SAHOL | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| SISE | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| TAVHL | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| TCELL | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| THYAO | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| TOASO | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| TRALT | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| TRMET | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| TTKOM | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| TUPRS | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| ULKER | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| VAKBN | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |
| YKBNK | 2026-12-15 | 2 | 0 | 0 (0) | 0 (0) |

| Risk alarmi (bilgi) | canli | golge | yalniz golge | yalniz canli |
|---|---|---|---|---|
| ACIL_CIK | 0 | 1 | 1 | 0 |
| POZ_AZALT | 0 | 0 | 0 | 0 |

## Gercek pozisyon kaybi / bekleyen - olay bazinda (1)

| Sembol | Seans | Olay | Ilk teyitli bar (UTC) | Bekleyen/kayip goruldugu bar (onceki kayit) | Poz kaynagi | Ayni seans ACIL gonderildi | Tasinan | Yeniden kurulum | Test poz | Neden |
|---|---|---|---|---|---|---|---|---|---|---|
| TRALT | 2026-12-15 | POZ_AZALT - KAYIP | POZ_AZALT 2026-12-15T08:15:00Z | 2026-12-15T08:15:00Z (2026-12-15T07:30:00Z); kayip 2026-12-15T13:30:00Z (2026-12-15T08:15:00Z) | MANUAL (manuel_poz 1) | evet (ayni bar) | hayir | - | evet | KAYITTA_YOK (Pine nedeni yazmiyor) |

Olay bazli tablo bilgidir; T4a olcutunu degistirmez. Neden alani Pine'a gecisle birlikte eklenecek telemetriyle dolar (GECIS notu 16.12).

'Yalniz canli/golge' kosul farkini da icerir (HTF duzeltmesi, mandal); kayip olcusu degildir. Kayip T4a/T4b'dir.
