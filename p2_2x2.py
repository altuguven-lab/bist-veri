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

paket170 (17.12; dis degerlendirme 17.12, BILGI - on kayitli hukmu degistirmez):
  A' (kontrol kolu): A ile ayni (w XU030 + nakit) ama C'nin dengelendigi GUNLERIN AYNISINDA w'ya dengelenir. C - A' farki, C - A'dan
     dengeleme sikligi ve maruziyet kaymasi etkisini ayirir (kalan fark hisse secimi + fiyat zamanlamasi).
  Iki olcek yan yana: gunluk farklarin toplami (karsitlarin NW t'si bununla) ve bilesik portfoy getirisi farki (toplam % farki).
  Kalan bilinen fark: D (P2a motoru) acilista islem yapar; A, A', B, C kapanistan kapanisa hesaplanir.
"""
import numpy as np
import pandas as pd

W = 0.226
NW_LAG = 10


def _r(seri, i):
    a, b = seri.iat[i - 1], seri.iat[i]
    return float(b / a - 1) if np.isfinite(a) and np.isfinite(b) and a > 0 else 0.0


def sabit_pasif(xu_close, gf, bas, son, w=W, yon=0.0, dengele_gunleri=None):
    """A: w XU030 + (1-w) nakit; ayin ilk islem gununde (onceki kapanista) w'ya dengeleme.
    paket170: dengele_gunleri (gun indeksleri kumesi) verilirse yalniz o gunlerde dengelenir (A' kontrol kolu)."""
    takvim = xu_close.index
    h, n = w, 1 - w
    nav = [1.0]
    for i in range(bas + 1, son + 1):
        if (i in dengele_gunleri) if dengele_gunleri is not None else (takvim[i].month != takvim[i - 1].month):
            top = h + n
            top -= yon * abs(w * top - h)
            h, n = w * top, (1 - w) * top
        h *= 1 + _r(xu_close, i)
        n *= 1 + gf.iat[i - 1]
        nav.append(h + n)
    return np.array(nav)


def sabit_secim(C, xu_close, gf, tutulan, bas, son, w=W, yon=0.0, gunler_out=None):
    """C: hisse dilimi P2a'nin onceki kapanista tuttugu sepette esit agirlik (bossa XU030). Donus: (nav, xu_dolgu_gun, dengeleme_sayisi).
    paket170: gunler_out (kume) verilirse dengeleme gun indeksleri eklenir (A' icin)."""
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
            if gunler_out is not None:
                gunler_out.add(i)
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
    cgun = set()
    Cn, dolgu, deng = sabit_secim(C, xc, gf, tut, bas, son, w, yon, gunler_out=cgun)
    Ap = sabit_pasif(xc, gf, bas, son, w, yon, dengele_gunleri=cgun)            # paket170: A' (C ile ayni dengeleme gunleri)
    r = {k: np.diff(v) / v[:-1] for k, v in (("A", A), ("B", B), ("C", Cn), ("D", D), ("Ap", Ap))}
    kar = {"B-A zamanlama": r["B"] - r["A"], "C-A secim (sabit pay)": r["C"] - r["A"], "D-B secim (dinamik pay)": r["D"] - r["B"],
           "D-B-C+A etkilesim": r["D"] - r["B"] - r["C"] + r["A"]}
    tops = {"A": _top(A), "B": _top(B), "C": _top(Cn), "D": _top(D)}
    bil = {"B-A zamanlama": tops["B"] - tops["A"], "C-A secim (sabit pay)": tops["C"] - tops["A"],
           "D-B secim (dinamik pay)": tops["D"] - tops["B"], "D-B-C+A etkilesim": tops["D"] - tops["B"] - tops["C"] + tops["A"]}
    # 17.12 (paket161): C - A maliyetsiz (dengeleme maliyetinin payi ayrilir; bilgi)
    A0 = sabit_pasif(xc, gf, bas, son, w, 0.0)
    C0, _, _ = sabit_secim(C, xc, gf, tut, bas, son, w, 0.0)
    ca0 = np.diff(C0) / C0[:-1] - np.diff(A0) / A0[:-1]
    cap = r["C"] - r["Ap"]
    return {"seans": son - bas, "w": w, "ort_dinamik_pay": round(float(np.mean(maruz)), 4) if maruz else None,
            "toplam_pct": tops,
            "karsit": {k: {"toplam_fark_puan": round(float(np.sum(v)) * 100, 3), "nw_t": nw_t(v), "bilesik_fark_puan": round(bil[k], 3)}
                       for k, v in kar.items()},
            "C_xu030_dolgu_gun": dolgu, "C_dengeleme": deng,
            "C_A_maliyetsiz": {"toplam_fark_puan": round(float(np.sum(ca0)) * 100, 3), "nw_t": nw_t(ca0),
                               "C_maliyetsiz_toplam_pct": _top(C0), "A_maliyetsiz_toplam_pct": _top(A0)},
            "A_ayni_gun": {"Ap_toplam_pct": _top(Ap), "dengeleme": len(cgun), "C_Ap_toplam_fark_puan": round(float(np.sum(cap)) * 100, 3),
                           "C_Ap_nw_t": nw_t(cap), "C_Ap_bilesik_fark_puan": round(_top(Cn) - _top(Ap), 3),
                           "A_Ap_bilesik_fark_puan": round(_top(A) - _top(Ap), 3)}}


def md(t, gecmis=False):
    L = [f"### 2x2 secim ve zamanlama ({'Asama A, gecmis; kesif - hukum yok' if gecmis else 'Asama B, ileri; ON_KAYIT_2X2'})", "",
         f"Seans {t['seans']}, sabit pay w = {t['w']}, P2a ortalama dinamik pay {t['ort_dinamik_pay']}. "
         f"C'de P2a bos oldugu icin XU030'da beklenen gun: {t['C_xu030_dolgu_gun']}; C dengeleme: {t['C_dengeleme']}.", "",
         "| | Sabit pay | Dinamik pay |", "|---|---|---|",
         f"| Pasif XU030 | A %{t['toplam_pct']['A']} | B (P1e) %{t['toplam_pct']['B']} |",
         f"| Sistemin hisseleri | C %{t['toplam_pct']['C']} | D (P2a) %{t['toplam_pct']['D']} |", "",
         "| Karsit | Gunluk farklarin toplami (puan) | NW t | Bilesik getiri farki (puan) |", "|---|---|---|---|"]
    L += [f"| {k} | {v['toplam_fark_puan']} | {v['nw_t']} | {v.get('bilesik_fark_puan', '-')} |" for k, v in t["karsit"].items()]
    ap = t.get("A_ayni_gun")
    if ap:
        L += [f"| (bilgi) C-A' (A, C ile ayni gunlerde dengelenir) | {ap['C_Ap_toplam_fark_puan']} | {ap['C_Ap_nw_t']} | {ap['C_Ap_bilesik_fark_puan']} |"]
    m0 = t.get("C_A_maliyetsiz")
    if m0:
        L += [f"| (bilgi) C-A maliyetsiz | {m0['toplam_fark_puan']} | {m0['nw_t']} | - |",
              "", f"Maliyetsiz: C %{m0['C_maliyetsiz_toplam_pct']}, A %{m0['A_maliyetsiz_toplam_pct']}. "
              "C-A ile maliyetsiz C-A arasindaki fark, C'nin sepet degisimlerindeki dengeleme maliyetidir."]
    if ap:
        L += ["", f"A' kontrol kolu: %{ap['Ap_toplam_pct']} ({ap['dengeleme']} dengeleme; A ayda bir). A - A' bilesik {ap['A_Ap_bilesik_fark_puan']} puan = "
              "yalniz dengeleme sikligi ve maruziyet kaymasinin etkisi. C-A' farki bu etkiden arindirilmis secim farkidir (bilgi; hukum C-A ile)."]
    L += ["", "Olcekler: 'gunluk farklarin toplami' karsitlarin NW t testinin olcegidir; 'bilesik getiri farki' iki kolun donem sonu toplam "
          "getirilerinin farkidir. Ikisi bilesiklesme nedeniyle ayrisabilir. D (P2a) acilista, diger kollar kapanistan kapanisa hesaplanir.",
          f"w kaynagi: ON_KAYIT_2X2 (onay 17.12.2026), P2a'nin Asama A ortalama hisse payi; alarm arsivi kurtarilmadan onceki surumle "
          f"(12.12.2026 alarm karnesi, Ekim 97 olay) hesaplandi. Bu tablonun doneminde P2a ortalama payi {t['ort_dinamik_pay']}; on kayit geregi w degismez.",
          "", "Ana karsitlar C-A (secim) ve B-A (zamanlama); hukum yalniz Asama B'de, 120. seansta (ON_KAYIT_2X2). Gozlem amaclidir.", ""]
    return L
