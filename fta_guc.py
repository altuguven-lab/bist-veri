#!/usr/bin/env python3
"""
FTA SIFIR-ETKI VE GUC SIMULASYONU (18.12.2026, paket182; ON_KAYIT_FTA_EK1 madde 8). SALT BILGI; esik degistirmez, deneme sayisina eklenmez.
Gozlem amaclidir, tavsiye degildir.

Soru: FTA karar kurali (ilk 60 olculen gun; ortalama > 0, NW t >= 2, EK1 plasebosu p < 0,05) gercek veri duzeninde
  (1) GERCEK ETKI SIFIRKEN ne siklikla 'A_EK_DEGER_VAR' der (hedef: en fazla %5),
  (2) A grubuna her gun +delta puan eklendiginde (1, 2, 3 puan) ne siklikla yakalar (guc)?
Veri duzeni: BIST 100 (config/bist100_uyeler.txt) gunluk acilis/kapanis (yfinance, h_testleri.panel_kur; sifir_etki.py ile ayni).
  F = 20 gunluk getiri ust %20 (sifir_etki.aday_matrisleri). Gunluk F+T havuzu: F icinden m hisse (m ve A sayisi dagilimi gercek aday
  kayitlarindan, data/aday_tablosu/gunluk/), A etiketi havuzda rastgele (sifir etki) - ayni sembolun tekrari, ortusen T+10 pencereleri
  ve A'nin seyrek oldugu (A = 0) gunler korunur. Secim ve plasebo fta_kiyas.sec_fark / olasi_farklar ile BIREBIR ayni kod.
Ek cikti: sifir etkide ham gun farkinin ortalamasi (secim asimetrisi: FT grubu havuzun en yuksek RS20'li hissesini alir) ve yalniz
  'ortalama > 0 ve NW t >= 2' kuralinin yanlis pozitif orani (plasebonun neden gerektigini gosterir).
Cikti: data/fta_kiyas/guc.json, guc.md
"""
import datetime as dt
import glob
import json
import os
import sys

import numpy as np

import fta_kiyas as FK

KOK = "data/fta_kiyas"
TOHUM, SIM, PERM, N_GUN, H, RS = 20261218, 300, 500, 60, 10, 20
DELTALAR = (0.0, 1.0, 2.0, 3.0)


def yapi(kok="data/aday_tablosu/gunluk"):
    """Gercek kayitlardan (havuz boyu, A sayisi) ciftleri; yoksa varsayilan."""
    cift = []
    for f in sorted(glob.glob(f"{kok}/*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:                                              # noqa: BLE001
            continue
        if d.get("durum") == "VERI_EKSIK":
            continue
        s = [r for r in d.get("satirlar", []) if FK.uygun(r) and r.get("F") and r.get("T")]
        if s:
            cift.append((len(s), sum(1 for r in s if r.get("A"))))
    return cift or [(5, 1), (5, 1), (3, 0), (5, 0), (3, 1)]


def nw_t(x, lag=H - 1):
    x = np.asarray(x, float)
    n = len(x)
    if n < lag + 5:
        return None
    e = x - x.mean()
    var = (e @ e) / n + sum(2 * (1 - l / (lag + 1)) * (e[l:] @ e[:-l]) / n for l in range(1, lag + 1))
    return float(x.mean() / np.sqrt(var / n)) if var > 0 else None


def yol(R, RSV, F, gecerli, cift, delta, rng, perm=PERM):
    """Bir 60-gunluk yol: (karar, ortalama, t, p, nw_yalniz_gecti)."""
    bas = int(rng.integers(0, max(len(gecerli) - 3 * N_GUN, 1)))
    farklar, tablolar = [], []
    i = bas
    while len(farklar) < N_GUN and i < len(gecerli):
        d = gecerli[i]
        i += 1
        m, a = cift[int(rng.integers(len(cift)))]
        fs = np.flatnonzero(F[d] & np.isfinite(RSV[d]))
        if a == 0 or len(fs) < m or m - a < 1:
            continue                                                   # FTA yok / FT yok gunu (olcume girmez)
        sec = rng.choice(fs, m, replace=False)
        a_kume = set(int(x) for x in rng.choice(sec, a, replace=False))
        havuz = [(int(s), float(RSV[d, s])) for s in sec]
        getiri = {int(s): (None if not np.isfinite(R[d, s]) else float(R[d, s]) - FK.A.MALIYET + (delta if int(s) in a_kume else 0.0))
                  for s in sec}
        fark, _ = FK.sec_fark(havuz, a_kume, getiri)
        if fark is None:
            continue                                                   # EK1 madde 4: fiyat eksik gun dislanir
        # plasebo tablosu: etiket yeniden dagitilir; delta etiketi degil HISSEYI izler (gercek A hissesinin getirisi)
        v = [np.nan if x is None else x for x in FK.olasi_farklar(havuz, a, getiri)]
        farklar.append(fark)
        tablolar.append(np.asarray(v, float))
    if len(farklar) < N_GUN:
        return None
    ort, t = float(np.mean(farklar)), nw_t(farklar)
    M = np.column_stack([v[rng.integers(0, len(v), perm)] for v in tablolar])
    with np.errstate(all="ignore"):
        sim = np.nanmean(M, axis=1)
    sim = sim[np.isfinite(sim)]
    p = float((sim >= ort - 1e-12).mean()) if len(sim) else None
    return FK.karar(ort, t, p), ort, t, p, bool(ort > 0 and (t or 0) >= 2)


def simule(C, O, cift, n_sim=SIM, perm=PERM, tohum=TOHUM, deltalar=DELTALAR):
    from sifir_etki import aday_matrisleri
    R, F = aday_matrisleri(C, O)
    c = C.values.astype(float)
    RSV = np.full(c.shape, np.nan)
    RSV[RS:] = (c[RS:] / c[:-RS] - 1) * 100
    gecerli = [d for d in range(RS, len(C) - H) if F[d].sum() >= 6]
    rng = np.random.default_rng(tohum)
    out = []
    for delta in deltalar:
        sonuc = [y for y in (yol(R, RSV, F, gecerli, cift, delta, rng, perm) for _ in range(n_sim)) if y]
        n = len(sonuc)
        gec = sum(1 for y in sonuc if y[0] == "A_EK_DEGER_VAR")
        oran = gec / n if n else None
        se = (oran * (1 - oran) / n) ** 0.5 if n else None
        out.append({"delta_puan": delta, "yol": n, "gecti": gec, "oran": None if oran is None else round(oran, 4),
                    "oran_%95": None if se is None else [round(max(0, oran - 1.96 * se), 4), round(min(1, oran + 1.96 * se), 4)],
                    "ort_fark_ortalama": round(float(np.mean([y[1] for y in sonuc])), 4) if n else None,
                    "yalniz_nw_kurali_gecti_oran": round(sum(y[4] for y in sonuc) / n, 4) if n else None})
    return out, {"gun": len(C), "hisse": C.shape[1], "gecerli_gun": len(gecerli)}


def md(d):
    L = ["# FTA sifir-etki ve guc simulasyonu (bilgi; esik degistirmez; tavsiye degildir)", "",
         f"Uretim {d['uretim_utc']} UTC | {d.get('veri')} | yol basina {N_GUN} olculen gun | plasebo {d['perm']} tekrar | tohum {TOHUM}", "",
         f"Gunluk yapi (havuz boyu, A sayisi) gercek kayitlardan: {d['yapi']}", "",
         "| Eklenen etki (puan/gun) | Yol | 'A_EK_DEGER_VAR' orani | %95 aralik | Ham fark ort. | Yalniz 'ort>0 ve NW t>=2' orani |",
         "|---|---|---|---|---|---|"]
    for r in d["sonuc"]:
        L.append(f"| {r['delta_puan']} | {r['yol']} | {r['oran']} | {r['oran_%95']} | {r['ort_fark_ortalama']} | {r['yalniz_nw_kurali_gecti_oran']} |")
    L += ["", "Okuma: 0 satiri yanlis pozitif orandir (hedef en fazla %5). 'Ham fark ort.' sifir etkide sifirdan uzaksa secim kurali (FT grubu "
          "havuzun en yuksek RS20'li hissesini alir, FTA grubu A etiketli hisseyi) kendi basina fark uretir; EK1 plasebosu bunu tasir, "
          "yalniz NW t kurali tasimaz. Diger satirlar guctur.",
          "Esikler bu sonuca gore KENDILIGINDEN degismez (ON_KAYIT_FTA_EK1 madde 8); gerekirse tarihli ek ve Altug onayi.", "",
          "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


def main():
    from h_testleri import panel_kur
    sem = [l.strip().split()[0] for l in open("config/bist100_uyeler.txt", encoding="utf-8") if l.strip() and not l.lstrip().startswith("#")]
    C, O, _, hata = panel_kur(sem, {}, adj=True)
    ortak = sorted(set(C.columns) & set(O.columns))
    C, O = C.reindex(columns=ortak), O.reindex(columns=ortak)
    cift = yapi()
    sonuc, bilgi = simule(C, O, cift)
    d = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "perm": PERM, "yapi": cift, "sonuc": sonuc,
         "veri": f"{bilgi['hisse']} hisse, {bilgi['gun']} gun ({str(C.index[0])[:10]} - {str(C.index[-1])[:10]}), gecerli {bilgi['gecerli_gun']}; "
                 f"fiyatsiz {len(hata)}; bugunku BIST 100 listesi gecmise uygulandi",
         "kural_surumu": FK.KURAL_SURUM}
    os.makedirs(KOK, exist_ok=True)
    json.dump(d, open(f"{KOK}/guc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{KOK}/guc.md", "w", encoding="utf-8").write(md(d))
    print(md(d))
    return 0


if __name__ == "__main__":
    sys.exit(main())
