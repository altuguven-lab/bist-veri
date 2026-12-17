#!/usr/bin/env python3
"""
2x2 SECIM VE ZAMANLAMA DENEYI (17.12.2026, paket160; dis kurul onerisi 16.12). On kayit: ON_KAYIT_2X2.md.
Gozlem amaclidir, tavsiye degildir.

                     Sabit hisse payi (w)        Dinamik hisse payi (P2a'nin gunluk payi)
  Pasif (XU030)      A: w XU030 + (1-w) nakit     B: P1e (mevcut motor, p2_ayristirma.esit_maruziyet)
  Sistemin hisseleri C: w P2a'nin tuttugu sepet    D: P2a
  w = 0,226 (P2a'nin Asama A ortalama hisse payi; on kayitta sabit). Ayni takvim, ayni nakit faizi, ayni tek yon maliyet (YON_MALIYET).
  A: hisse payi ayin ilk islem gunu w'ya dengelenir (arada kayar); maliyet = tek yon x islem goren tutar.
  C: hisse dilimi P2a'nin bir onceki kapanista tuttugu hisselere ESIT agirlikla yatirilir; P2a hic hisse tutmuyorsa dilim XU030'da
     bekler (pay sabit kalsin diye). Sepet degistiginde (giren/cikan hisse) ve ayin ilk islem gunu dilim yeniden kurulur ve pay w'ya
     doner; maliyet = tek yon x islem goren tutar. Getiriler kapanistan kapanisa (C fiyatlari, duzeltilmemis).
Karsitlar (gunluk getiri farklari; toplam ve NW t, gecikme 10):
  B - A zamanlama (pasif sepette dinamik pay) | C - A secim (sabit payda) | D - B secim (dinamik payda) | D - B - C + A etkilesim.
"""
import numpy as np
import pandas as pd

W = 0.226
NW_LAG = 10


def _r(seri, i):
    a, b = seri.iat[i - 1], seri.iat[i]
    return float(b / a - 1) if np.isfinite(a) and np.isfinite(b) and a > 0 else 0.0


def sabit_pasif(xu_close, gf, bas, son, w=W, yon=0.0):
    """A: w XU030 + (1-w) nakit; ayin ilk islem gununde (onceki kapanista) w'ya dengeleme."""
    takvim = xu_close.index
    h, n = w, 1 - w
    nav = [1.0]
    for i in range(bas + 1, son + 1):
        if takvim[i].month != takvim[i - 1].month:
            top = h + n
            top -= yon * abs(w * top - h)
            h, n = w * top, (1 - w) * top
        h *= 1 + _r(xu_close, i)
        n *= 1 + gf.iat[i - 1]
        nav.append(h + n)
    return np.array(nav)


def sabit_secim(C, xu_close, gf, tutulan, bas, son, w=W, yon=0.0):
    """C: hisse dilimi P2a'nin onceki kapanista tuttugu sepette esit agirlik (bossa XU030). Donus: (nav, xu_dolgu_gun, dengeleme_sayisi)."""
    takvim = xu_close.index
    dilim = {}                      # varlik -> deger ("_XU" = XU030 dolgusu)
    n = 1.0 - w
    hedef0 = tuple(tutulan[0]) if tutulan and tutulan[0] else ("_XU",)
    dilim = {a: w / len(hedef0) for a in hedef0}
    onceki = hedef0
    nav, dolgu, dengeleme = [1.0], 0, 0
    for i in range(bas + 1, son + 1):
        t = tutulan[i - bas - 1]
        hedef = tuple(t) if t else ("_XU",)
        if hedef != onceki or takvim[i].month != takvim[i - 1].month:
            top = sum(dilim.values()) + n
            hedef_deger = {a: w * top / len(hedef) for a in hedef}
            islem = sum(abs(hedef_deger.get(a, 0.0) - dilim.get(a, 0.0)) for a in set(hedef_deger) | set(dilim))
            top -= yon * islem
            dilim = {a: w * top / len(hedef) for a in hedef}
            n = (1 - w) * top
            onceki = hedef
            dengeleme += 1
        if hedef == ("_XU",):
            dolgu += 1
        for a in dilim:
            dilim[a] *= 1 + (_r(xu_close, i) if a == "_XU" else _r(C[a], i))
        n *= 1 + gf.iat[i - 1]
        nav.append(sum(dilim.values()) + n)
    return np.array(nav), dolgu, dengeleme


def nw_t(x, lag=NW_LAG):
    x = np.asarray(x, float)
    n = len(x)
    if n < lag + 5:
        return None
    e = x - x.mean()
    v = (e @ e) / n + sum(2 * (1 - l / (lag + 1)) * (e[l:] @ e[:-l]) / n for l in range(1, lag + 1))
    return round(float(x.mean() / np.sqrt(v / n)), 2) if v > 0 else None


def _top(nav):
    return round(float(nav[-1] / nav[0] - 1) * 100, 3)


def tablo(pk, alarm, C, O, xu, takvim, gf, bas, son, sektor, w=W):
    import p2_ayristirma
    yon = pk.YON_MALIYET
    maruz, tut = [], []
    navD, _ = pk.p2(alarm, C, O, takvim, gf, bas, son, sektor, False, maruz=maruz, tutulan=tut)
    D = navD.values / navD.iat[0]
    xc = xu["Close"].reindex(takvim)
    A = sabit_pasif(xc, gf, bas, son, w, yon)
    B = p2_ayristirma.esit_maruziyet(xc, gf, list(maruz), bas, son, yon)
    Cn, dolgu, deng = sabit_secim(C, xc, gf, tut, bas, son, w, yon)
    r = {k: np.diff(v) / v[:-1] for k, v in (("A", A), ("B", B), ("C", Cn), ("D", D))}
    kar = {"B-A zamanlama": r["B"] - r["A"], "C-A secim (sabit pay)": r["C"] - r["A"], "D-B secim (dinamik pay)": r["D"] - r["B"],
           "D-B-C+A etkilesim": r["D"] - r["B"] - r["C"] + r["A"]}
    tops = {"A": _top(A), "B": _top(B), "C": _top(Cn), "D": _top(D)}
    # 17.12 (paket161): C - A maliyetsiz (dengeleme maliyetinin payi ayrilir; bilgi)
    A0 = sabit_pasif(xc, gf, bas, son, w, 0.0)
    C0, _, _ = sabit_secim(C, xc, gf, tut, bas, son, w, 0.0)
    ca0 = np.diff(C0) / C0[:-1] - np.diff(A0) / A0[:-1]
    return {"seans": son - bas, "w": w, "ort_dinamik_pay": round(float(np.mean(maruz)), 4) if maruz else None,
            "toplam_pct": tops,
            "karsit": {k: {"toplam_fark_puan": round(float(np.sum(v)) * 100, 3), "nw_t": nw_t(v)} for k, v in kar.items()},
            "C_xu030_dolgu_gun": dolgu, "C_dengeleme": deng,
            "C_A_maliyetsiz": {"toplam_fark_puan": round(float(np.sum(ca0)) * 100, 3), "nw_t": nw_t(ca0),
                               "C_maliyetsiz_toplam_pct": _top(C0), "A_maliyetsiz_toplam_pct": _top(A0)}}


def md(t, gecmis=False):
    L = [f"### 2x2 secim ve zamanlama ({'Asama A, gecmis; kesif - hukum yok' if gecmis else 'Asama B, ileri; ON_KAYIT_2X2'})", "",
         f"Seans {t['seans']}, sabit pay w = {t['w']}, P2a ortalama dinamik pay {t['ort_dinamik_pay']}. "
         f"C'de P2a bos oldugu icin XU030'da beklenen gun: {t['C_xu030_dolgu_gun']}; C dengeleme: {t['C_dengeleme']}.", "",
         "| | Sabit pay | Dinamik pay |", "|---|---|---|",
         f"| Pasif XU030 | A %{t['toplam_pct']['A']} | B (P1e) %{t['toplam_pct']['B']} |",
         f"| Sistemin hisseleri | C %{t['toplam_pct']['C']} | D (P2a) %{t['toplam_pct']['D']} |", "",
         "| Karsit | Toplam fark (puan, gunluk farklarin toplami) | NW t |", "|---|---|---|"]
    L += [f"| {k} | {v['toplam_fark_puan']} | {v['nw_t']} |" for k, v in t["karsit"].items()]
    m0 = t.get("C_A_maliyetsiz")
    if m0:
        L += [f"| (bilgi) C-A maliyetsiz | {m0['toplam_fark_puan']} | {m0['nw_t']} |",
              "", f"Maliyetsiz: C %{m0['C_maliyetsiz_toplam_pct']}, A %{m0['A_maliyetsiz_toplam_pct']}. "
              "C-A ile maliyetsiz C-A arasindaki fark, C'nin sepet degisimlerindeki dengeleme maliyetidir."]
    L += ["", "Ana karsitlar C-A (secim) ve B-A (zamanlama); hukum yalniz Asama B'de, 120. seansta (ON_KAYIT_2X2). Gozlem amaclidir.", ""]
    return L
