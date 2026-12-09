"""ADAY SINYAL AILESI (09.12.2026, paket97) - ON_KAYIT_ADAY_SINYALLER.md'yi uygular. SALT OLCUM, TAVSIYE DEGILDIR.

Literatur incelemesi (Asama 1, 09.12) ve Altug'un 09.12 karari: yeni sinyal adaylari P2 hukmune birakilmaz,
ARASTIRMA_CERCEVESI kural 7 degisikligi (09.12 taslak) ile on kayitli olarak simdi test edilir.

Aile (birincil testler, tek yonlu, aile ici Bonferroni N=4 -> z >= 2,24):
  A1  Kisa vadeli ters donus : her 10 seansta evrende son 20 seansin en kotu %20'si alinir, 10 seans tutulur.
  A2  Buyukluk (yalniz ileri): tarihsel olcum yapilmaz (gecmise donuk piyasa degeri yok, BIST100 listesi bugunun).
  A3  Olagandisi hacim       : hacim >= 2 x 50 gunluk ortalama ve |getiri| <= 1 x 20 gunluk sigma; ertesi acilis, 10 seans.
  A4  Oynakliga gore stop    : A1 pozisyonlarina 2 x ATR14 (kapanistan kapanisa) stop; stoplanan para donem sonuna kadar
                               nakitte (faiz 0 varsayilir; stopa karsi muhafazakar).
Donemler: TASARIM 2016-07-01..2018-12-31 (literaturle ortusur; yalniz bilgi), DIS_ORNEKLEM 2019-01-01..2026-11-30
(literatur yayimindan sonra; TARIHSEL hukmun dayanagi). Ileri donem hukmu ayri (on kayit).
Maliyet: gidis-donus %0,25 her donemde stratejiye. Kiyas: esit agirlikli evren (ayni pencere, al-tut) ve nakit (bilgi).
Bilinen yanlilik: evren (config/universe.yml) BUGUNUN 32 buyuk hissesidir -> hayatta kalma yanliligi. Ters donusu yukari
yanli gosterir (batan kaybedenler orneklemde yok). Bu yuzden tarihsel hukum canli kullanim icin yetmez (on kayit).
Cikti: data/aday_sinyaller/sonuc.json, sonuc.md
"""
import datetime as dt
import json
import math
import os
import sys

import numpy as np
import pandas as pd

ON_KAYIT = "ON_KAYIT_ADAY_SINYALLER.md"
CIKTI = "data/aday_sinyaller"
MALIYET = 0.0025
K = 10                    # tutma suresi (seans) = kural 3
GERI = 20                 # A1 siralama penceresi
KANTIL = 0.20
HACIM_KAT, HACIM_GUN, SIGMA_GUN = 2.0, 50, 20
ATR_GUN, ATR_KAT = 14, 2.0
Z_AILE = 2.24             # norm.isf(0.05/4)
PLASEBO_N, TOHUM = 500, 97
DONEMLER = {"TASARIM": ("2016-07-01", "2018-12-31"), "DIS_ORNEKLEM": ("2019-01-01", "2026-11-30")}


# ------------------------------------------------------------------ istatistik
def t_basit(x):
    x = np.asarray([v for v in x if v is not None and np.isfinite(v)], dtype=float)
    if len(x) < 8:
        return {"n": int(len(x)), "ort": round(float(x.mean()), 5) if len(x) else None, "t": None}
    sd = x.std(ddof=1)
    return {"n": int(len(x)), "ort": round(float(x.mean()), 5), "t": round(float(x.mean() / (sd / math.sqrt(len(x)))), 2) if sd > 0 else None}


def cvar(x, q=0.05):
    x = np.sort(np.asarray(x, dtype=float))
    k = max(1, int(math.floor(len(x) * q)))
    return float(x[:k].mean())


def blok_bootstrap_fark(a, b, fonk, blok=4, n=2000, tohum=TOHUM):
    """Eslestirilmis iki dizi (ayni donemler): fonk(a)-fonk(b) icin blok bootstrap %95 araligi."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    m = len(a)
    if m < 2 * blok:
        return None
    r = np.random.default_rng(tohum)
    out = []
    for _ in range(n):
        idx = np.concatenate([np.arange(s, min(s + blok, m)) for s in r.integers(0, m, size=math.ceil(m / blok))])[:m]
        out.append(fonk(a[idx]) - fonk(b[idx]))
    return [round(float(np.percentile(out, 2.5)), 5), round(float(np.percentile(out, 97.5)), 5)]


def hukum(t, ort, plasebo_gecti=True):
    if t is None or ort is None:
        return "VERI_YETERSIZ"
    if t <= -Z_AILE:
        return "TERS"
    if ort > 0 and t >= Z_AILE and plasebo_gecti:
        return "TARIHSEL_TEYIT"
    if ort > 0 and t >= 1.65:
        return "ZAYIF"
    return "KENAR_YOK"


# ------------------------------------------------------------------ A1 + A4
def donem_baslari(idx, bas, son, k=K, geri=GERI):
    """Sinyal gunleri (kapanis): bas..son arasinda her k seansta bir; giris t+1 acilis, cikis t+1+k acilis."""
    i0 = max(geri, int(idx.searchsorted(pd.Timestamp(bas))))
    i1 = int(idx.searchsorted(pd.Timestamp(son), side="right")) - 1
    return list(range(i0, i1 - k, k))


def a1_donemleri(C, O, bas, son, kantil=KANTIL, stop=False, tohum=None, secim="kaybeden"):
    """Her donem: strateji getirisi (net), evren getirisi, fark. secim: kaybeden | orta | rastgele."""
    idx = C.index
    r = np.random.default_rng(tohum) if tohum is not None else None
    sonuc = []
    for t in donem_baslari(idx, bas, son):
        gecmis = C.iloc[t] / C.iloc[t - GERI] - 1
        giris, cikis = O.iloc[t + 1], O.iloc[t + 1 + K]
        gecerli = gecmis.dropna().index.intersection(giris.dropna().index).intersection(cikis.dropna().index)
        if len(gecerli) < 10:
            continue
        g = gecmis[gecerli].sort_values()
        n = max(1, int(round(len(g) * kantil)))
        if secim == "kaybeden":
            sec = list(g.index[:n])
        elif secim == "orta":
            m = len(g) // 2
            sec = list(g.index[m - n // 2: m - n // 2 + n])
        else:
            sec = list(r.choice(list(gecerli), size=n, replace=False))
        ret = {}
        for s in sec:
            e = giris[s]
            x = cikis[s] / e - 1
            if stop:
                x = stoplu_getiri(C[s], O[s], t, e)
            ret[s] = x
        strat = float(np.mean(list(ret.values()))) - MALIYET
        evren = float((cikis[gecerli] / giris[gecerli] - 1).mean())
        sonuc.append({"tarih": idx[t].strftime("%Y-%m-%d"), "strateji": strat, "evren": evren, "fark": strat - evren,
                      "secilen": sec})
    return sonuc


def atr_kk(c, t, gun=ATR_GUN):
    d = c.iloc[t - gun: t + 1].diff().abs().dropna()
    return float(d.mean()) if len(d) else float("nan")


def stoplu_getiri(c, o, t, giris):
    """t: sinyal gunu; giris t+1 acilis. Kapanis stop seviyesinin altina inerse ertesi acilista cikilir, kalan nakit (0)."""
    seviye = giris - ATR_KAT * atr_kk(c, t)
    for j in range(t + 1, t + 1 + K):
        if j + 1 >= len(o):
            break
        if c.iloc[j] < seviye:
            return o.iloc[j + 1] / giris - 1
    return o.iloc[t + 1 + K] / giris - 1


# ------------------------------------------------------------------ A3
def a3_olaylari(C, O, V, bas, son):
    idx = C.index
    i0 = max(HACIM_GUN, int(idx.searchsorted(pd.Timestamp(bas))))
    i1 = int(idx.searchsorted(pd.Timestamp(son), side="right")) - 1 - (K + 1)
    r = C.pct_change()
    ort_hacim = V.rolling(HACIM_GUN).mean().shift(1)
    sigma = r.rolling(SIGMA_GUN).std().shift(1)
    evren_ret = {}
    olay, son_olay = [], {}
    for t in range(i0, i1):
        for s in C.columns.intersection(V.columns):
            v, oh, rr, sg = V[s].iloc[t], ort_hacim[s].iloc[t], r[s].iloc[t], sigma[s].iloc[t]
            if not all(np.isfinite([v, oh, rr, sg])) or oh <= 0:
                continue
            if v >= HACIM_KAT * oh and abs(rr) <= sg and t - son_olay.get(s, -10 ** 6) >= K:
                e, x = O[s].iloc[t + 1], O[s].iloc[t + 1 + K]
                if not (np.isfinite(e) and np.isfinite(x)) or e <= 0:
                    continue
                if t not in evren_ret:
                    g, c = O.iloc[t + 1], O.iloc[t + 1 + K]
                    ok = g.dropna().index.intersection(c.dropna().index)
                    evren_ret[t] = float((c[ok] / g[ok] - 1).mean())
                olay.append({"tarih": idx[t].strftime("%Y-%m-%d"), "sembol": s, "fark": (x / e - 1) - MALIYET - evren_ret[t]})
                son_olay[s] = t
    return olay


def gun_kumeli(olaylar):
    """Ayni gun olaylari tek gozlem (gun ortalamasi); t gunler uzerinden."""
    gun = {}
    for o in olaylar:
        gun.setdefault(o["tarih"], []).append(o["fark"])
    return t_basit([float(np.mean(v)) for v in gun.values()]) | {"olay": len(olaylar), "gun": len(gun)}


def a3_plasebo(C, O, olaylar, n=PLASEBO_N, tohum=TOHUM):
    """Her olay icin ayni sembolde +/-60 seans icinde rastgele (olay olmayan) gun; n tekrar -> gun kumeli ortalama dagilimi."""
    idx = C.index
    pozisyon = {d: i for i, d in enumerate(idx.strftime("%Y-%m-%d"))}
    olay_gunleri = {(o["sembol"], pozisyon[o["tarih"]]) for o in olaylar}
    r = np.random.default_rng(tohum)
    ortalar = []
    for _ in range(n):
        sahte = []
        for o in olaylar:
            t0 = pozisyon[o["tarih"]]
            for _d in range(10):
                t = int(t0 + r.integers(-60, 61))
                if 1 <= t < len(idx) - K - 1 and (o["sembol"], t) not in olay_gunleri:
                    e, x = O[o["sembol"]].iloc[t + 1], O[o["sembol"]].iloc[t + 1 + K]
                    g, c = O.iloc[t + 1], O.iloc[t + 1 + K]
                    ok = g.dropna().index.intersection(c.dropna().index)
                    if np.isfinite(e) and np.isfinite(x) and e > 0 and len(ok):
                        sahte.append({"tarih": idx[t].strftime("%Y-%m-%d"), "fark": (x / e - 1) - MALIYET - float((c[ok] / g[ok] - 1).mean())})
                    break
        k = gun_kumeli(sahte)
        if k.get("ort") is not None:
            ortalar.append(k["ort"])
    return ortalar


# ------------------------------------------------------------------ calistirma
def a1_degerlendir(C, O, bas, son):
    d = a1_donemleri(C, O, bas, son)
    fark = [x["fark"] for x in d]
    s = t_basit(fark)
    plasebo = []
    for i in range(min(PLASEBO_N, 200)):
        p = a1_donemleri(C, O, bas, son, secim="rastgele", tohum=TOHUM + i)
        if p:
            plasebo.append(float(np.mean([x["fark"] for x in p])))
    esik = float(np.percentile(plasebo, 95)) if plasebo else None
    orta = t_basit([x["fark"] for x in a1_donemleri(C, O, bas, son, secim="orta")])
    gecti = esik is not None and s["ort"] is not None and s["ort"] > esik
    return {"birincil": s, "plasebo_p95": round(esik, 5) if esik is not None else None, "plasebo_gecti": gecti,
            "eslestirilmis_kontrol_orta_kantil": orta, "hukum": hukum(s["t"], s["ort"], gecti), "donem_sayisi": len(d),
            "strateji_ort": round(float(np.mean([x["strateji"] for x in d])), 5) if d else None,
            "evren_ort": round(float(np.mean([x["evren"] for x in d])), 5) if d else None}, d


def a4_degerlendir(C, O, bas, son, a1_donem):
    s = a1_donemleri(C, O, bas, son, stop=True)
    stoplu = {x["tarih"]: x["strateji"] for x in s}
    ciftler = [(stoplu[x["tarih"]], x["strateji"]) for x in a1_donem if x["tarih"] in stoplu]
    if len(ciftler) < 8:
        return {"hukum": "VERI_YETERSIZ", "n": len(ciftler)}
    a, b = np.array([c[0] for c in ciftler]), np.array([c[1] for c in ciftler])
    ort = t_basit(a - b)
    cv_a, cv_b = cvar(a), cvar(b)
    ara = blok_bootstrap_fark(a, b, cvar)
    # birincil: kuyruk (CVaR %5) iyilesmesi, araligi 0'i dislamali; ortalama fark anlamli negatif olmamali
    if ara is None:
        h = "VERI_YETERSIZ"
    elif ort["t"] is not None and ort["t"] <= -Z_AILE:
        h = "TERS"
    elif ara[0] > 0:
        h = "TARIHSEL_TEYIT"
    elif cv_a > cv_b:
        h = "ZAYIF"
    else:
        h = "KENAR_YOK"
    return {"ortalama_fark": ort, "cvar5_stoplu": round(cv_a, 5), "cvar5_stopsuz": round(cv_b, 5),
            "cvar5_fark_bootstrap_95": ara, "hukum": h, "n": len(ciftler)}


def veri():
    import yfinance as yf
    from h_testleri import evren_oku, panel_kur
    semboller, fallback = evren_oku()
    C, O, bol, hata = panel_kur(semboller, fallback, adj=False)
    V = {}
    for s in C.columns:
        try:
            df = yf.Ticker(s + ".IS").history(start="2015-09-01", interval="1d", auto_adjust=False)
            df.index = pd.to_datetime(df.index).tz_localize(None).normalize()
            v = df["Volume"].astype(float)
            for g, _c in bol.get(s, []):                     # bolunme gunu hacmi olay sayilmasin
                v.loc[v.index == pd.Timestamp(g)] = np.nan
            V[s] = v
        except Exception as e:
            hata[s] = f"hacim: {str(e)[:80]}"
    # 09.12 duzeltme: hacmi cekilemeyen sembol (09.12 calismasinda TAVHL) KeyError veriyordu; sutun NaN olur, A3'e girmez
    V = pd.DataFrame(V).reindex(index=C.index, columns=C.columns)
    return C, O, V, hata


def toplam_deneme():
    try:
        import arastirma_defteri as ad
        return ad.toplam_deneme()
    except Exception:
        return None


def nakit_10_seans(bas, son):
    """Bilgi: donemdeki ortalama 10 seanslik nakit getirisi (EVDS TP.APIFON4 aylik; anahtar yoksa None)."""
    try:
        from geriye_p3 import fonlama_aylik
        f = fonlama_aylik(bas=dt.date.fromisoformat(bas))
    except Exception:
        f = None
    if not f:
        return None
    b, e = dt.date.fromisoformat(bas), dt.date.fromisoformat(son)
    oranlar = [v for (y, m), v in f.items() if b <= dt.date(y, m, 1) <= e]
    return round(float(np.mean([(1 + r / 100) ** (K / 252) - 1 for r in oranlar])), 5) if oranlar else None


def calistir(C, O, V):
    out = {}
    for ad, (bas, son) in DONEMLER.items():
        a1, a1d = a1_degerlendir(C, O, bas, son)
        a3o = a3_olaylari(C, O, V, bas, son)
        a3 = gun_kumeli(a3o)
        pl = a3_plasebo(C, O, a3o) if a3o else []
        p95 = float(np.percentile(pl, 95)) if pl else None
        a3g = p95 is not None and a3.get("ort") is not None and a3["ort"] > p95
        out[ad] = {"A1": a1, "A3": {"birincil": a3, "plasebo_p95": round(p95, 5) if p95 is not None else None,
                                     "plasebo_gecti": a3g, "hukum": hukum(a3.get("t"), a3.get("ort"), a3g)},
                   "A4": a4_degerlendir(C, O, bas, son, a1d),
                   "A2": {"hukum": "TARIHSEL_OLCUM_YOK", "not": "gecmise donuk piyasa degeri ve BIST100 uyeligi yok; yalniz ileri"},
                   "nakit_10_seans_ort": nakit_10_seans(bas, son)}
    return out


def md(s):
    L = ["# Aday sinyal ailesi (A1-A4) - tarihsel olcum", "",
         f"Uretim {s['uretim_utc'][:16]} UTC · on kayit SHA-256 `{(s.get('on_kayit_sha256') or '-')[:16]}` · aile esigi z {Z_AILE} "
         f"(N=4) · defterdeki toplam deneme {s.get('toplam_deneme')} · global esik z {s.get('global_esik')}", "",
         "Salt olcum, tavsiye degildir. TARIHSEL_TEYIT canli kullanim izni degildir; golge izleme + ileri hukum gerekir "
         "(ON_KAYIT_ADAY_SINYALLER.md). Evren bugunun 32 hissesi: hayatta kalma yanliligi A1'i yukari yanli gosterir.", "",
         "| Donem | Test | Birincil (ort, t, n) | Plasebo / kontrol | Hukum |", "|---|---|---|---|---|"]
    for ad, d in s["donemler"].items():
        a1 = d["A1"]
        b = a1["birincil"]
        L.append(f"| {ad} | A1 ters donus (10 seans fark, net) | {b['ort']}, {b['t']}, {b['n']} | p95 {a1['plasebo_p95']}; orta kantil {a1['eslestirilmis_kontrol_orta_kantil'].get('ort')} | **{a1['hukum']}** |")
        a3 = d["A3"]
        b = a3["birincil"]
        L.append(f"| {ad} | A3 olagandisi hacim (gun kumeli) | {b.get('ort')}, {b.get('t')}, {b.get('gun')} gun / {b.get('olay')} olay | p95 {a3['plasebo_p95']} | **{a3['hukum']}** |")
        a4 = d["A4"]
        L.append(f"| {ad} | A4 ATR stop (A1 uzerine) | ort fark {(a4.get('ortalama_fark') or {}).get('ort')}, t {(a4.get('ortalama_fark') or {}).get('t')} | CVaR5 {a4.get('cvar5_stoplu')} vs {a4.get('cvar5_stopsuz')}, aralik {a4.get('cvar5_fark_bootstrap_95')} | **{a4.get('hukum')}** |")
        L.append(f"| {ad} | A2 buyukluk | - | - | {d['A2']['hukum']} |")
        L.append(f"| {ad} | Bilgi: A1 strateji / evren / nakit (10 seans ort.) | {a1.get('strateji_ort')} / {a1.get('evren_ort')} / {d.get('nakit_10_seans_ort')} | - | - |")
    L += ["", "Hukum yalniz DIS_ORNEKLEM satirindan okunur; TASARIM satiri literaturle ortusen donemdir (bilgi)."]
    return "\n".join(L) + "\n"


def main():
    from h_testleri import sha256
    # Tarihsel test BIR KEZ yapilir (ayni on kayitla tekrar kosmak coklu test olur). Ayni sha ile sonuc varsa durur.
    try:
        eski = json.load(open(os.path.join(CIKTI, "sonuc.json"), encoding="utf-8"))
        # 09.12 (paket98): sha kosulu kaldirildi. On kayda ileri donem oncesi "Degisiklik" eklenince sha degisiyor ve
        # tarihsel test yeniden kosulabilirdi. Tarihsel sonuc bir kez yazilir, bir daha hesaplanmaz.
        if eski.get("donemler"):
            print("Tarihsel olcum zaten yapildi (data/aday_sinyaller/sonuc.json); tekrar kosulmaz.")
            return 0
    except (OSError, ValueError):
        pass
    if "**Durum:** ONAYLANDI" not in open(ON_KAYIT, encoding="utf-8").read():
        print(f"{ON_KAYIT} onayli degil (TASLAK); calismiyor.")
        return 0
    C, O, V, hata = veri()
    n = toplam_deneme()
    from statistics import NormalDist
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "on_kayit_sha256": sha256(ON_KAYIT),
         "toplam_deneme": n, "global_esik": round(NormalDist().inv_cdf(1 - 0.05 / (n + 4)), 2) if n else None,
         "veri_hatasi": hata, "sembol": list(C.columns), "donemler": calistir(C, O, V)}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(s, open(os.path.join(CIKTI, "sonuc.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    open(os.path.join(CIKTI, "sonuc.md"), "w", encoding="utf-8").write(md(s))
    print(md(s))


if __name__ == "__main__":
    sys.exit(main())
