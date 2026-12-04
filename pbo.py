#!/usr/bin/env python3
"""ASIRI UYUM OLASILIGI (PBO, CSCV) + DSR + RISK OLCULERI + YURUYEN SECIM - 04.12.2026, paket79.
SALT OLCUM, META-ANALIZ (yeni kural uretmez), TAVSIYE DEGILDIR.

Girdi: data/geriye_asamali/asama{1,2,3}/nav.csv (asama 3: 2016-06..2021-06, asama 1-2: 2021-06..2026-11; 2016-21 icin EVDS
duzeltmeli 04.12 calismasi). Ayni kural adlari iki donemde birlestirilir -> ~125 aylik getiri, nakde gore fazla getiri.
- PBO (Bailey, Borwein, Lopez de Prado, Zhu 2017, CSCV): 16 blok, C(16,8)=12.870 bolunme. Orneklem icinde en iyi Sharpe'li
  kuralin orneklem disinda medyanin altinda kalma olasiligi. Esikler (dis degerlendirme onerisi): <0,10 guclu; 0,10-0,25
  izlenebilir; 0,25-0,50 zayif; >=0,50 canli kullanim disi.
- DSR (Bailey ve Lopez de Prado 2014): deneme sayisi arastirma defterinden (alt sinir) ve iki duyarlilik degeriyle.
- Risk: yillik getiri, vol, maks dusus, en uzun su alti (ay), aylik ES %5 (en kotu %5 ayin ortalamasi), en iyi 3 ay haric.
- Yuruyen secim (walk-forward): her yil basinda son 36 ayin en iyi Sharpe'li kurali secilir, 12 ay tutulur (parametre yok).
Cikti: data/pbo/sonuc.json, sonuc.md
"""
import itertools
import json
import math
import os

import numpy as np
import pandas as pd

CIKTI = "data/pbo"
S_BLOK = 16
ADAYLAR = ["P6_tam", "P5_tam", "P3_E30_tam", "P6_sistem", "P5_sistem", "P3_E30_sistem", "F1", "F2", "F3",
           "Evren_esit", "XU030", "Oran_kurali_XU030"]
ESIK = ((0.10, "GUCLU"), (0.25, "IZLENEBILIR"), (0.50, "ZAYIF"), (1.01, "CANLI_DISI"))


# ------------------------------------------------------------------ saf fonksiyonlar (testli)
def sharpe(x):
    x = np.asarray(x, dtype=float)
    s = x.std(ddof=1)
    return float(x.mean() / s) if s > 0 else 0.0


def cscv(M, S=S_BLOK):
    """M: T x N (satir zaman, sutun kural) fazla getiri. Donus: pbo, logitler, (IS SR, OOS SR) ciftleri, OOS kayip olasiligi."""
    M = np.asarray(M, dtype=float)
    T, N = M.shape
    L = T // S
    M = M[:L * S]
    bloklar = [np.arange(i * L, (i + 1) * L) for i in range(S)]
    logit, ciftler, kayip = [], [], 0
    for c in itertools.combinations(range(S), S // 2):
        IS = np.concatenate([bloklar[i] for i in c])
        OOS = np.concatenate([bloklar[i] for i in range(S) if i not in c])
        sr_is = np.array([sharpe(M[IS, j]) for j in range(N)])
        sr_oos = np.array([sharpe(M[OOS, j]) for j in range(N)])
        n = int(np.argmax(sr_is))
        sira = (sr_oos < sr_oos[n]).sum() + 0.5 * ((sr_oos == sr_oos[n]).sum() - 1) + 1     # 1..N
        w = sira / (N + 1)
        logit.append(math.log(w / (1 - w)))
        ciftler.append((sr_is[n], sr_oos[n]))
        kayip += sr_oos[n] < 0
    logit = np.array(logit)
    return {"pbo": round(float((logit <= 0).mean()), 4), "bolunme": len(logit), "blok_ay": L,
            "logit_medyan": round(float(np.median(logit)), 3), "oos_kayip_olasiligi": round(kayip / len(logit), 4),
            "is_oos_egim": round(float(np.polyfit([a for a, _ in ciftler], [b for _, b in ciftler], 1)[0]), 3),
            "is_sr_ort": round(float(np.mean([a for a, _ in ciftler])), 3), "oos_sr_ort": round(float(np.mean([b for _, b in ciftler])), 3)}


def pbo_sinif(p):
    return next(ad for e, ad in ESIK if p < e)


def risk(aylik_getiri, aylik_nakit):
    r = pd.Series(aylik_getiri, dtype=float) / 100
    nav = (1 + r).cumprod()
    tepe = nav.cummax()
    su_alti, en_uzun = 0, 0
    for v, t in zip(nav, tepe):
        su_alti = su_alti + 1 if v < t else 0
        en_uzun = max(en_uzun, su_alti)
    q = r.quantile(0.05)
    fz = (pd.Series(aylik_getiri) - pd.Series(aylik_nakit)).values
    ilk3 = np.sort(fz)[:-3] if len(fz) > 3 else fz
    yil = len(r) / 12
    return {"yillik_pct": round(100 * (nav.iat[-1] ** (1 / yil) - 1), 2), "vol_pct": round(100 * r.std(ddof=1) * math.sqrt(12), 2),
            "maks_dusus_pct": round(100 * float((nav / tepe - 1).min()), 2), "en_uzun_su_alti_ay": int(en_uzun),
            "es5_aylik_pct": round(100 * float(r[r <= q].mean()), 2), "ort_fazla_aylik": round(float(fz.mean()), 3),
            "en_iyi_3_ay_haric_ort_fazla": round(float(ilk3.mean()), 3)}


def yuruyen_secim(F, pencere=36, tutma=12, gecis_maliyeti=0.0):
    """F: aylik fazla getiri DataFrame (%). Her `tutma` ayda bir, son `pencere` ayin en iyi Sharpe'li kurali.
    04.12 (paket80): secilen kural degisince o ayin getirisinden `gecis_maliyeti` puan dusulur (tum portfoy devri)."""
    out, secimler, onceki = [], [], None
    for i in range(pencere, len(F), tutma):
        gec = F.iloc[i - pencere:i]
        k = max(F.columns, key=lambda c: sharpe(gec[c].values))
        dilim = F.iloc[i:i + tutma][k].copy()
        if onceki is not None and k != onceki and len(dilim):
            dilim.iloc[0] -= gecis_maliyeti
        out.append(dilim)
        secimler.append({"bas": str(F.index[i]), "secilen": k, "degisti": onceki is not None and k != onceki})
        onceki = k
    s = pd.concat(out) if out else pd.Series(dtype=float)
    return s, secimler


def yuruyen_kiyas(F, gecis_maliyeti=0.5):
    """Yuruyen secimi uc kiyasla karsilastirir: esit agirlik, onceden secilmis sabit kurallar, nakit (0) ve XU030.
    Tek yon %0,25 ile tum portfoy devri ~0,5 puan."""
    from h_testleri import newey_west
    ys, sec = yuruyen_secim(F, gecis_maliyeti=gecis_maliyeti)
    if not len(ys):
        return {}
    idx = ys.index
    kiyas = {"esit_agirlik": F.loc[idx].mean(axis=1)}
    for c in ("P3_E30_sistem", "P6_sistem", "XU030"):
        if c in F:
            kiyas[c] = F.loc[idx, c]
    out = {"ay": len(ys), "gecis_sayisi": sum(x["degisti"] for x in sec), "gecis_maliyeti_puan": gecis_maliyeti,
           "yuruyen": {"ort": round(float(ys.mean()), 3), "sharpe_yillik": round(sharpe(ys.values) * math.sqrt(12), 2)},
           "nakit": {"ort": 0.0}, "secimler": sec, "kiyas": {}}
    for k, v in kiyas.items():
        f = (ys - v).dropna()
        nw = newey_west(list(f.values), 3)
        out["kiyas"][k] = {"ort": round(float(v.mean()), 3), "sharpe_yillik": round(sharpe(v.values) * math.sqrt(12), 2),
                           "fark_ort": round(float(f.mean()), 3), "fark_t": nw.get("t")}
    return out


# ------------------------------------------------------------------ veri
def aylik(nav):
    m = nav.resample("ME").last()
    return m.pct_change().dropna() * 100


def birlesik_panel(kok="."):
    oku = lambda a: pd.read_csv(f"{kok}/data/geriye_asamali/asama{a}/nav.csv", index_col=0, parse_dates=True)  # noqa: E731
    n1, n2, n3 = oku(1), oku(2), oku(3)
    ad3 = {"F1": "F1_tam", "F2": "F2_tam", "F3": "F3_tam"}
    sut = {}
    for k in ADAYLAR + ["Nakit"]:
        a3 = n3.get(ad3.get(k, k))
        a12 = n1.get(k) if k in n1 else n2.get(k)
        if a3 is None or a12 is None:
            continue
        r3, r12 = aylik(a3.dropna()), aylik(a12.dropna())
        sut[k] = pd.concat([r3[r3.index <= "2021-06-30"], r12[r12.index > "2021-06-30"]])
    R = pd.DataFrame(sut).dropna()
    son = n1.index[-1]
    if son != son + pd.offsets.MonthEnd(0):          # yarim kalan son ay (orn. 03.12) cikarilir
        R = R[R.index < son + pd.offsets.MonthEnd(0)]
    return R


def main():
    from geriye_saglamlik import dsr
    import arastirma_defteri as ad
    R = birlesik_panel()
    F = R[[c for c in ADAYLAR if c in R]].sub(R["Nakit"], axis=0)
    sen = ad.senaryolar()
    n_defter = sen["alt"]
    sonuc = {"donem": [str(R.index[0].date()), str(R.index[-1].date())], "ay": len(R), "kurallar": list(F.columns),
             "deneme_defter": n_defter, "deneme_senaryolari": sen, "cscv": cscv(F.values)}
    sonuc["cscv"]["sinif"] = pbo_sinif(sonuc["cscv"]["pbo"])
    # alt donemler ayri ayri (rejim kosullu)
    for ad_, a, b in (("2016-2021", "2016-01-01", "2021-06-30"), ("2021-2026", "2021-07-01", "2026-12-31")):
        Fd = F.loc[a:b]
        sonuc[f"cscv_{ad_}"] = {**cscv(Fd.values, S=8), "sinif": None}
        sonuc[f"cscv_{ad_}"]["sinif"] = pbo_sinif(sonuc[f"cscv_{ad_}"]["pbo"])
        sonuc[f"siralama_{ad_}"] = sorted(((c, round(sharpe(Fd[c].values) * math.sqrt(12), 2)) for c in F.columns), key=lambda x: -x[1])
    sonuc["kural"] = {}
    for c in F.columns:
        sonuc["kural"][c] = {**risk(R[c].values, R["Nakit"].values),
                             "dsr": {f"{k}@{n}": (dsr(F[c].values, n) or {}).get("dsr") for k, n in sen.items()}}
    sonuc["kural"]["Nakit"] = risk(R["Nakit"].values, R["Nakit"].values)
    sonuc["yuruyen_secim"] = yuruyen_kiyas(F)
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(sonuc, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    c = sonuc["cscv"]
    L = ["# Asiri uyum olasiligi (PBO) ve on yillik risk tablosu", "",
         f"{sonuc['donem'][0]} -> {sonuc['donem'][1]}, {sonuc['ay']} ay, {len(F.columns)} kural, nakde gore fazla getiri. "
         f"Arastirma defteri: {n_defter} deneme (alt sinir). Meta-analiz; yeni kural uretmez.", "",
         f"**PBO (16 blok, {c['bolunme']} bolunme): {c['pbo']} -> {c['sinif']}.** Orneklem icinde en iyinin orneklem disinda zarar olasiligi "
         f"{c['oos_kayip_olasiligi']}; IS->OOS egim {c['is_oos_egim']} (IS SR ort {c['is_sr_ort']}, OOS {c['oos_sr_ort']}).", ""]
    for ad_ in ("2016-2021", "2021-2026"):
        x = sonuc[f"cscv_{ad_}"]
        L.append(f"- {ad_}: PBO {x['pbo']} ({x['sinif']}); Sharpe sirasi: " + ", ".join(f"{k} {v}" for k, v in sonuc[f'siralama_{ad_}'][:5]))
    L += ["", f"Deneme senaryolari: alt {sen['alt']}, merkez {sen['merkez']}, ust {sen['ust']}.", "",
          "| Kural | Yillik % | Vol % | Maks dusus % | En uzun su alti (ay) | ES %5 aylik % | Ort fazla aylik | En iyi 3 ay haric | DSR alt / merkez / ust |",
          "|---|---|---|---|---|---|---|---|---|"]
    for k, v in sonuc["kural"].items():
        d = v.get("dsr") or {}
        L.append(f"| {k} | {v['yillik_pct']} | {v['vol_pct']} | {v['maks_dusus_pct']} | {v['en_uzun_su_alti_ay']} | {v['es5_aylik_pct']} | "
                 f"{v['ort_fazla_aylik']} | {v['en_iyi_3_ay_haric_ort_fazla']} | {' / '.join(str(x) for x in d.values())} |")
    y = sonuc["yuruyen_secim"]
    if y:
        L += ["", f"## Yuruyen secim (36 ay pencere, 12 ay tutma, kural degisiminde {y['gecis_maliyeti_puan']} puan maliyet)", "",
              f"{y['ay']} ay, {y['gecis_sayisi']} gecis. Yuruyen: ort fazla aylik {y['yuruyen']['ort']}, yillik Sharpe {y['yuruyen']['sharpe_yillik']}. "
              "Secimler: " + ", ".join(f"{s_['bas'][:7]} {s_['secilen']}" for s_ in y["secimler"]), "",
              "| Kiyas | Ort fazla aylik | Yillik Sharpe | Yuruyen - kiyas (ort) | NW t |", "|---|---|---|---|---|"]
        for k, v in y["kiyas"].items():
            L.append(f"| {k} | {v['ort']} | {v['sharpe_yillik']} | {v['fark_ort']} | {v['fark_t']} |")
        L.append("| Nakit | 0 | - | " + str(y["yuruyen"]["ort"]) + " | - |")
    L += ["", "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
