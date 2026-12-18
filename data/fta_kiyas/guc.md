# FTA sifir-etki ve guc simulasyonu (bilgi; esik degistirmez; tavsiye degildir)

Uretim 2026-12-18T14:29 UTC | 100 hisse, 2875 gun (2015-09-01 - 2026-12-18), gecerli 2845; fiyatsiz 0; bugunku BIST 100 listesi gecmise uygulandi | yol basina 60 olculen gun | plasebo 500 tekrar | tohum 20261218

Gunluk yapi (havuz boyu, A sayisi) gercek kayitlardan: [(5, 1), (5, 1), (5, 1), (3, 0), (5, 0), (3, 1)]

| Eklenen etki (puan/gun) | Yol | 'A_EK_DEGER_VAR' orani | %95 aralik | Ham fark ort. | Yalniz 'ort>0 ve NW t>=2' orani |
|---|---|---|---|---|---|
| 0.0 | 300 | 0.0267 | [0.0084, 0.0449] | -0.1911 | 0.0533 |
| 1.0 | 300 | 0.08 | [0.0493, 0.1107] | 0.7194 | 0.0967 |
| 2.0 | 300 | 0.1833 | [0.1395, 0.2271] | 1.6506 | 0.2567 |
| 3.0 | 300 | 0.3967 | [0.3413, 0.452] | 2.8221 | 0.45 |

Okuma: 0 satiri yanlis pozitif orandir (hedef en fazla %5). 'Ham fark ort.' sifir etkide sifirdan uzaksa secim kurali (FT grubu havuzun en yuksek RS20'li hissesini alir, FTA grubu A etiketli hisseyi) kendi basina fark uretir; EK1 plasebosu bunu tasir, yalniz NW t kurali tasimaz. Diger satirlar guctur.
Esikler bu sonuca gore KENDILIGINDEN degismez (ON_KAYIT_FTA_EK1 madde 8); gerekirse tarihli ek ve Altug onayi.

Gozlem amaclidir, tavsiye degildir.
