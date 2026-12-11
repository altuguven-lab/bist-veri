#!/usr/bin/env python3
"""P2 GETIRI AYRISTIRMASI (07.12.2026, paket85). KESIF / BETIMLEYICI; portfoy kiyasi hukmune GIRMEZ, ON_KAYIT_PORTFOY_KIYAS degismez.

Soru (dis inceleme, 07.12): P2'nin dusen endekse gore iyi gorunmesi hisse seciminden mi, dusuk hisse maruziyetinden ve nakit
faizinden mi geliyor? Plasebo ile gercek ayni maruziyeti mi tasiyor (cikis alarmlari gercek sembole bagli oldugu icin plasebo
pozisyonlari zaman stopuna kadar tutulabilir)?
Olculer (portfoy_kiyas.p2 ile ayni kurallar; yalniz gunluk hisse payi kaydedilir):
  maruziyet          : gunluk hisse degeri / portfoy degeri (kapanis, faizden once); gercek ve plasebo (medyan, %5-%95)
  ESIT_MARUZIYET     : t gunu getirisi = m_(t-1) x XU030 getirisi + (1 - m_(t-1)) x nakit getirisi (gunluk dengeli, maliyetsiz)
  ayristirma (puan)  : P2 - NAKIT = (ESIT_MARUZIYET - NAKIT) [piyasa maruziyeti] + (P2 - ESIT_MARUZIYET) [secim + zamanlama + maliyet]
Plasebo maruziyeti ayri tohumla (ana plasebodan bagimsiz), n = AYR_N.
"""
import numpy as np
import pandas as pd

AYR_N = 200
AYR_TOHUM = 20261207


def esit_maruziyet(xu_close, gf, m, bas, son, yon_maliyet=0.0):
    """TEK HESAP MOTORU (11.12 paket120; kurul P1): esit maruziyetli XU030 (P1e).
    Hisse ve nakit bakiyeleri AYRI tasinir. Her gun once (t-1 kapanisinda) hedef agirliga
    (P2'nin bir onceki gun kapanis maruziyeti m_(t-1)) dengelenir, sonra bakiyeler kendi getirisiyle buyur (agirlik kayar); maliyet = yon_maliyet x |hedef - GERCEKLESEN agirlik| x deger.
    yon_maliyet = 0 iken eski gunluk dengeli formulle aynidir (maliyetsiz)."""
    r = xu_close.pct_change().values
    h, n = 0.0, 1.0
    nav = [1.0]
    for i in range(bas + 1, son + 1):
        top = h + n                                   # (i-1) kapanisi; agirlik onceki gunden bu yana kaymis olabilir
        hedef = m[i - bas - 1]
        top -= yon_maliyet * abs(hedef - (h / top if top else 0.0)) * top
        h, n = hedef * top, (1 - hedef) * top
        h *= 1 + r[i]
        n *= 1 + gf.iat[i - 1]
        nav.append(h + n)
    return np.array(nav)


def ayristir(pk, alarm, C, O, xu, takvim, gf, bas, son, sektor, n=AYR_N):
    """pk: portfoy_kiyas modulu. Donus: {P2a: {...}, P2b: {...}}."""
    out = {}
    nakit = np.cumprod(np.r_[1.0, (1 + gf.iloc[bas:son]).values])
    for ad, sadece in (("P2a", False), ("P2b", True)):
        m = []
        nav, _ = pk.p2(alarm, C, O, takvim, gf, bas, son, sektor, sadece, maruz=m)
        nav = nav.values / nav.iat[0]
        eq = esit_maruziyet(xu["Close"].reindex(takvim), gf, m, bas, son)
        rng = np.random.default_rng(AYR_TOHUM + (1 if sadece else 0))
        evren = list(C.columns)
        pm, ptop = [], []
        for _ in range(n):
            mm = []
            pn, _ = pk.p2(pk.plasebo_alarm(alarm, evren, rng, sadece), C, O, takvim, gf, bas, son, sektor, False, maruz=mm)
            pm.append(float(np.mean(mm)))
            ptop.append((pn.iat[-1] / pn.iat[0] - 1) * 100)
        top = lambda x: round((x[-1] - 1) * 100, 3)    # noqa: E731
        out[ad] = {"gun": son - bas, "maruziyet_ort": round(float(np.mean(m)), 4), "maruziyet_maks": round(float(np.max(m)), 4),
                   "plasebo_maruziyet_medyan": round(float(np.median(pm)), 4),
                   "plasebo_maruziyet_p5_p95": [round(float(np.percentile(pm, 5)), 4), round(float(np.percentile(pm, 95)), 4)],
                   "P2_toplam_pct": top(nav), "ESIT_MARUZIYET_toplam_pct": top(eq), "NAKIT_toplam_pct": top(nakit),
                   "piyasa_maruziyeti_katkisi_puan": round(top(eq) - top(nakit), 3),
                   "secim_zamanlama_maliyet_katkisi_puan": round(top(nav) - top(eq), 3),
                   "plasebo_toplam_medyan_pct": round(float(np.median(ptop)), 3), "plasebo_n": n, "tohum": AYR_TOHUM}
    return out


def md(A, baslik):
    L = [f"## {baslik}", "", "Kesif; hukme girmez. Ayristirma: P2 - NAKIT = piyasa maruziyeti (ESIT_MARUZIYET - NAKIT) + secim/zamanlama/maliyet (P2 - ESIT_MARUZIYET).", "",
         "| Portfoy | Gun | Ort. hisse payi | Plasebo hisse payi (medyan; %5-%95) | P2 % | Esit maruziyetli XU030 % | Nakit % | Piyasa maruziyeti (puan) | Secim+zamanlama+maliyet (puan) |",
         "|---|---|---|---|---|---|---|---|---|"]
    for k, v in (A or {}).items():
        L.append(f"| {k} | {v['gun']} | {v['maruziyet_ort']} | {v['plasebo_maruziyet_medyan']} ({v['plasebo_maruziyet_p5_p95'][0]}-{v['plasebo_maruziyet_p5_p95'][1]}) | "
                 f"{v['P2_toplam_pct']} | {v['ESIT_MARUZIYET_toplam_pct']} | {v['NAKIT_toplam_pct']} | {v['piyasa_maruziyeti_katkisi_puan']} | "
                 f"{v['secim_zamanlama_maliyet_katkisi_puan']} |")
    return L + [""]
