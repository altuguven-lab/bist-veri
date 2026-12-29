# V163.2 - V163.3 golge kiyasi

Teknik tutarlilik; getiri ya da hukum degildir. Olcutler: GECIS_V163_3.md.
Kapsam: iki surumun da GUNLUK_OZET gonderdigi (sembol, seans) ciftleri.

- Golge ilk gun 2026-12-25, son ortak seans 2026-12-29
- Kurulum listesi 32 sembol (config/golge_kurulum.yml); kurulmayan: -
- Test amacli manuel pozisyon (golge, T6 bu sembollerde yorumlanmaz): ASTOR (2026-12-11), TRMET (2026-12-11), TRALT (2026-12-11)
- Bilinen olaylar: PGSUS 2026-12-10,2026-12-11: TradingView'da PGSUS golge alarmi durmustu (son kayit 09.12 15:10 UTC GUNLUK_OZET); Altug 11.12 ~15:55 TSI yeniden baslatti
- Ilk tam seanstan son tamamlanmis seans 2026-12-29 gunune: {'ikisi_var': 59, 'canli_eksik': 0, 'golge_eksik': 2, 'ikisi_eksik': 17, 'ikisi_eksik_aciklanmamis': 17, 'golge_eksik_aciklanmamis': 2}; sembol basina en az 0 ortak tam seans (T1)
- Bar: canli 185, golge 188, ortak 135; ayni sinyal seti orani 0.896 (T6, bilgi)
- Ek alan eksik: {'bar_kapanis_utc': 0, 'stop0': 0, 'rejim0': 0, 'pozsebep0': 0, 'risk_tel': 0} (T3)
- Risk telemetrisi: ACIL ham 0 / gonderilen 0 / gonderilmeden sonen 0; POZ ham 1 / 1 / 17; seans sonunda bekleyen ACIL 0, POZ 0; gercek pozisyonda kayip 0, bekleyen 0 (T4a); telemetrisiz seans 0
- Teslim farki (T4b): eksik 0 (Pine gonderdi, arsivde yok), fazla 0 (arsivde Pine sayisindan fazla tekil olay); alarmin yeniden kuruldugu seanslarda ayrica 1 fark (telemetri tarihsel barlari da sayar; T4b disi, TRMET 2026-12-28 POZ_AZALT (manuel_poz 0 -> 1))
- Teyitli risk baslangicindan (bar kapanisi) alarm barina medyan: 0.0 dk (2 olay)
- Bar kapanisi -> kopru kabul medyan 10.0 sn (233 kayit) (T5a)
- Kopru -> GitHub kalici yazim medyan 107.5 sn; eslesen 233 / beklenen 233 (T5b)

| Sembol | ilk tam seans | ikisi var | canli eksik | golge eksik (aciklanmamis) | ikisi eksik (aciklanmamis) |
|---|---|---|---|---|---|
| AEFES | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |
| AKBNK | 2026-12-25 | 0 | 0 | 2 (2) | 1 (1) |
| ALARK | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |
| ASELS | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| ASTOR | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| BIMAS | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |
| EKGYO | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| ENJSA | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| ENKAI | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| EREGL | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| FROTO | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| GARAN | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |
| HALKB | 2026-12-29 | 1 | 0 | 0 (0) | 0 (0) |
| ISCTR | 2026-12-29 | 1 | 0 | 0 (0) | 0 (0) |
| KCHOL | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |
| MGROS | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| OTKAR | 2026-12-29 | 1 | 0 | 0 (0) | 0 (0) |
| PETKM | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| PGSUS | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |
| SAHOL | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |
| SISE | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |
| TAVHL | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| TCELL | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| THYAO | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| TOASO | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| TRALT | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |
| TRMET | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| TTKOM | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| TUPRS | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |
| ULKER | 2026-12-25 | 2 | 0 | 0 (0) | 1 (1) |
| VAKBN | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |
| YKBNK | 2026-12-28 | 2 | 0 | 0 (0) | 0 (0) |

| Risk alarmi (bilgi) | canli | golge | yalniz golge | yalniz canli |
|---|---|---|---|---|
| ACIL_CIK | 0 | 0 | 0 | 0 |
| POZ_AZALT | 0 | 2 | 2 | 0 |

## Gercek pozisyon kaybi / bekleyen - olay bazinda (0)

- Yok.

'Yalniz canli/golge' kosul farkini da icerir (HTF duzeltmesi, mandal); kayip olcusu degildir. Kayip T4a/T4b'dir.
