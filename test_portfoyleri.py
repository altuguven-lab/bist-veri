#!/usr/bin/env python3
"""TEST PORTFOYLERI P5-P8 - 03.12.2026, paket74. SALT OLCUM, emir uretmez, TAVSIYE DEGILDIR.
Kurallar ON_KAYIT_TEST_PORTFOYLERI.md'de. Yalniz o on kayit ONAYLANDI ise kayit yazar.

Ayda bir (faktor_portfoy.py ile ayni calismada, ayin 1-7. gunleri) o gun bilinen veriyle secim yapar ve
data/test_portfoyleri/secim_gecmisi_<P>.json dosyasina EKLER (sonradan degistirilmez).

Ortak:
- Evren: config/bist100_uyeler.txt. Uygunluk: kapsam_disi ve fon_krizi_baglantili listelerinde olmayan; son 20 islem gunu
  ortalama islem hacmi >= 50 mn TL (gunluk arsiv); ozkaynak > 0; yasal son tarihi gecmis aciklanmamis bilancosu yok.
- Sektor (h4_bilanco_surprizi.SEKTOR100, 19 grup): ayni sektorde en fazla 2; Banka + Holding en fazla 4. 10 hisse, esit agirlik.
- Hisse orani: P3 ile AYNI (o ayin faktor_portfoy hisse orani). Boylece portfoyler arasindaki fark yalniz SECIMDIR.
Portfoyler:
- P5 Bilanco ivmesi: S = (YTD net kar - bir yil onceki ayni YTD) / bir yil onceki ayni donem ozkaynagi (H6 F5 tanimi).
- P6 Kalite + deger + ivme: ort(K, D, yuzdelik(S)); K ve D faktor_portfoy/geriye_p3 tanimlari.
- P7 Kurum gorusu: ort(yuzdelik(30 gunluk ortalama hedef degisimi), yuzdelik(30 gunluk ileri HBK degisimi),
  yuzdelik(ortalama hedefe potansiyel)); en az 3 analist (Yahoo konsensus gunluk goruntuleri, data/konsensus/).
- P8 Kurul secimi: data/test_portfoyleri/kurul/<YYYY-MM>.json (haftalik kurulun gerekceli 10 hissesi; Altug commit eder).
  Uygun olmayan ya da sinir asan hisse ATILIR, yerine hisse konmaz (kayda gecer). Dosya yoksa o ay P8 nakittir.
"""
import datetime as dt
import glob
import gzip
import json
import os

import numpy as np
import pandas as pd

ON_KAYIT = "ON_KAYIT_TEST_PORTFOYLERI.md"
CIKTI = "data/test_portfoyleri"
PORTFOYLER = ("P5", "P6", "P7", "P8")
N_HISSE, MAKS_SEKTOR, MAKS_BANKA_HOLDING = 10, 2, 4
MIN_HACIM_MN = 50.0
HACIM_GUN = 20
KONSENSUS_MIN = 3
REVIZYON_GUN = 30


def oku(yol):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except Exception:
        return None


def liste(yol):
    try:
        return [l.strip().split()[0] for l in open(yol, encoding="utf-8") if l.strip() and not l.lstrip().startswith("#")]
    except Exception:
        return []


def onayli():
    try:
        return any(l.startswith("**Durum:** ONAYLANDI") for l in open(ON_KAYIT, encoding="utf-8").read().splitlines())
    except Exception:
        return False


def sektor100():
    from h4_bilanco_surprizi import SEKTOR100
    return dict(SEKTOR100)


def yuzdelik(s):
    s = pd.Series(s, dtype=float)
    return s.rank(pct=True).where(s.notna())


# ------------------------------------------------------------------ uygunluk
def hacim_ortalama(semboller, gun=HACIM_GUN):
    """Son `gun` gunluk arsiv dosyasindan ortalama islem hacmi (mn TL = kapanis x adet)."""
    out = {s: [] for s in semboller}
    for yol in sorted(glob.glob("data/arsiv/gunluk/*/*/*.json.gz"))[-gun:]:
        try:
            v = json.load(gzip.open(yol, "rt", encoding="utf-8")).get("veri") or {}
        except Exception:
            continue
        for s in semboller:
            r = v.get(s)
            if isinstance(r, list) and len(r) > 4 and r[3] and r[4]:
                out[s].append(r[3] * r[4] / 1e6)
    return {s: (float(np.mean(x)) if x else None) for s, x in out.items()}


def uygun_evren(ev, T, hacim=None, d=None, kd=None):
    """(uygun liste, {sembol: neden}). hacim None ise (geriye donuk test) hacim sarti uygulanmaz.
    04.12 (paket81): kd verilirse kapsam disi/fon krizi listeleri yerine o kume kullanilir (manipulasyon duyarliligi);
    None (varsayilan) -> canli davranis degismez."""
    if kd is None:
        kd = set(liste("config/kapsam_disi.txt")) | set(liste("config/fon_krizi_baglantili.txt"))
    bu = oku("data/denetim/bilanco_uyari.json") or {}
    gec = {x.get("sembol") for x in bu.get("son_tarihi_gecmis_eksik") or []} if d is None else set()
    uygun, neden = [], {}
    for s in ev:
        if s in kd:
            neden[s] = "kapsam disi / fon krizi listesi"
        elif s not in T:
            neden[s] = "temel veri yok"
        elif hacim is not None and (hacim.get(s) is None or hacim[s] < MIN_HACIM_MN):
            neden[s] = f"hacim < {MIN_HACIM_MN:.0f} mn TL ({hacim.get(s)})"
        elif s in gec:
            neden[s] = "bilanco yasal son tarihi gecti, aciklanmadi"
        elif (T[s].get("oz_tl") or 0) <= 0:
            neden[s] = "ozkaynak <= 0"
        else:
            uygun.append(s)
    return uygun, neden


# ------------------------------------------------------------------ olculer
def ivme_pit(sembol, d, kapt):
    """H6 F5: S = (YTD_p - YTD_{p-1y}) / OZ_{p-1y}, d gununde bilinen son donem p (KAP tarihi; yoksa donem sonu + gecikme)."""
    from h4_bilanco_surprizi import GECIKME
    from temel_carpan_gozlem import seri
    import geriye_p3 as _g          # 03.12 (paket77): ham_yol (TEMEL_DIZIN) ve EK_GECIKME_GUN; canlida ikisi de etkisiz
    try:
        ham = json.load(open(_g.ham_yol(sembol), encoding="utf-8"))
    except Exception:
        return None, None
    kar, oz = seri(ham, "TRY", "3Z"), seri(ham, "TRY", "2O")
    best = None
    for (y, p) in sorted(kar):
        k = kapt.get((sembol, f"{y}/{p:02d}"))
        bil = dt.date.fromisoformat(k) if k else \
            (pd.Timestamp(year=y, month=p, day=1) + pd.offsets.MonthEnd(0) + pd.Timedelta(days=GECIKME[p])).date()
        bil = bil + dt.timedelta(days=_g.EK_GECIKME_GUN)
        if bil <= d:
            best = (y, p)
    if not best:
        return None, None
    y, p = best
    k0, o0 = kar.get((y - 1, p)), oz.get((y - 1, p))
    S = (kar[(y, p)] - k0) / o0 if (k0 is not None and o0 and o0 > 0) else None
    return S, oz.get((y, p))


def temel_tablo(ev, d, fiyat, kur, kapt):
    from geriye_p3 import olcu_pit, temel_listeler
    T = {}
    for s in ev:
        b = temel_listeler(s, kapt)
        f = fiyat.get(s)
        if not b or not f or not kur:
            continue
        m = olcu_pit(b, d, f, kur)
        if not m:
            continue
        S, oz_tl = ivme_pit(s, d, kapt)
        m["S"], m["oz_tl"] = S, oz_tl
        T[s] = m
    return T


def kalite_deger(T, uygun):
    df = pd.DataFrame({s: {"roe": T[s]["ek_olculer"]["roe_usd"], "nfk": T[s]["ek_olculer"]["norm_fk_usd"],
                           "pdr": T[s]["ek_olculer"]["pddd_roe"], "S": T[s]["S"],
                           "bayrak": (int(T[s]["kalite_kar_usd"]) + int(T[s]["kalite_ozkaynak_usd"])) / 2} for s in uygun}).T
    df = df.apply(pd.to_numeric, errors="coerce")
    K = pd.concat([yuzdelik(df["roe"]), df["bayrak"]], axis=1).mean(axis=1, skipna=False).where(df["roe"].notna())
    D = pd.concat([yuzdelik(1 / df["nfk"].where(df["nfk"] > 0)), yuzdelik(1 / df["pdr"].where(df["pdr"] > 0))], axis=1).mean(axis=1)
    return df, K, D


def konsensus_skor(uygun, d):
    """P7: Yahoo konsensus gunluk goruntuleri. d'ye en yakin onceki goruntu ile REVIZYON_GUN once en yakin goruntu."""
    gor = {}
    for yol in glob.glob("data/konsensus/*.json"):
        for t, v in (oku(yol) or {}).items():
            gor[t] = v
    tarih = sorted(t for t in gor if t <= str(d))
    if not tarih:
        return pd.Series(dtype=float), {"durum": "konsensus yok"}
    t1 = tarih[-1]
    hedef0 = str(dt.date.fromisoformat(t1) - dt.timedelta(days=REVIZYON_GUN))
    onceki = [t for t in tarih if t <= hedef0]
    if not onceki:
        return pd.Series(dtype=float), {"durum": f"{REVIZYON_GUN} gun onceki goruntu yok (ilk {tarih[0]})"}
    t0 = onceki[-1]
    rows = {}
    for s in uygun:
        a, b = gor[t1].get(s) or {}, gor[t0].get(s) or {}
        if (a.get("numberOfAnalystOpinions") or 0) < KONSENSUS_MIN or not a.get("targetMeanPrice") or not a.get("currentPrice"):
            continue
        rows[s] = {"hedef_deg": (a["targetMeanPrice"] / b["targetMeanPrice"] - 1) if b.get("targetMeanPrice") else np.nan,
                   "hbk_deg": (a["forwardEps"] / b["forwardEps"] - 1) if (a.get("forwardEps") and b.get("forwardEps") and b["forwardEps"] > 0) else np.nan,
                   "potansiyel": a["targetMeanPrice"] / a["currentPrice"] - 1}
    if not rows:
        return pd.Series(dtype=float), {"durum": "kapsama yok"}
    df = pd.DataFrame(rows).T
    sk = pd.concat([yuzdelik(df["hedef_deg"]), yuzdelik(df["hbk_deg"]), yuzdelik(df["potansiyel"])], axis=1).mean(axis=1)
    return sk, {"durum": "OK", "goruntu": t1, "onceki": t0, "kapsama": len(df)}


def sec(skor, sektor, n=N_HISSE):
    secilen, say, bh = [], {}, 0
    for s, v in skor.dropna().sort_values(ascending=False).items():
        if len(secilen) >= n:
            break
        sk = sektor.get(s, "_" + s)
        if say.get(sk, 0) >= MAKS_SEKTOR or (sk in ("Banka", "Holding") and bh >= MAKS_BANKA_HOLDING):
            continue
        secilen.append(s)
        say[sk] = say.get(sk, 0) + 1
        bh += sk in ("Banka", "Holding")
    return secilen


def kurul_secimi(ay, uygun, sektor):
    k = oku(f"{CIKTI}/kurul/{ay}.json")
    if not k:
        return None, {"durum": f"kurul dosyasi yok ({CIKTI}/kurul/{ay}.json); P8 bu ay nakit"}
    secilen, atilan, say, bh = [], [], {}, 0
    for x in (k.get("secilen") or [])[:N_HISSE]:
        s = x.get("sembol") if isinstance(x, dict) else x
        sk = sektor.get(s, "_" + s)
        if s not in uygun:
            atilan.append({"sembol": s, "neden": "uygun evrende degil"})
        elif say.get(sk, 0) >= MAKS_SEKTOR or (sk in ("Banka", "Holding") and bh >= MAKS_BANKA_HOLDING):
            atilan.append({"sembol": s, "neden": "sektor/banka-holding siniri"})
        else:
            secilen.append(s)
            say[sk] = say.get(sk, 0) + 1
            bh += sk in ("Banka", "Holding")
    return secilen, {"durum": "OK", "olusturma_utc": k.get("olusturma_utc"), "atilan": atilan}


# ------------------------------------------------------------------ ana
def calistir(P, hisse_orani, fiyat_tarihi, kur, simdi=None):
    """faktor_portfoy.main icinden cagrilir. P: fiyat paneli (BIST 100 dahil), hisse_orani: P3'un o ayki orani."""
    simdi = simdi or dt.datetime.now(dt.timezone.utc)
    from geriye_p3 import kap_tarihleri
    ev = liste("config/bist100_uyeler.txt")
    d = P.index[-1].date()
    fiyat = {s: float(P[s].dropna().iat[-1]) for s in ev if s in P and len(P[s].dropna())}
    kapt = kap_tarihleri()
    T = temel_tablo(ev, d, fiyat, kur, kapt)
    hacim = hacim_ortalama(ev)
    uygun, neden = uygun_evren(ev, T, hacim)
    sektor = sektor100()
    df, K, D = kalite_deger(T, uygun)
    Sr = yuzdelik(df["S"])
    skorlar = {"P5": df["S"], "P6": pd.concat([K, D, Sr], axis=1).mean(axis=1, skipna=False)}
    ks, kbilgi = konsensus_skor(uygun, d)
    skorlar["P7"] = ks
    secimler = {k: sec(v, sektor) for k, v in skorlar.items()}
    p8, p8bilgi = kurul_secimi(fiyat_tarihi[:7], uygun, sektor)
    secimler["P8"] = p8
    ozet = {"uretim_utc": simdi.isoformat(), "fiyat_tarihi": fiyat_tarihi, "hisse_orani": hisse_orani,
            "uygun_sayisi": len(uygun), "uygun": uygun, "uygun_degil": neden, "konsensus": kbilgi, "kurul": p8bilgi,
            "secimler": secimler,
            "skorlar": {k: {s: round(float(x), 4) for s, x in v.dropna().sort_values(ascending=False).head(20).items()}
                        for k, v in skorlar.items()}}
    import sonuc_meta as sm      # 04.12 (paket80)
    ozet["meta"] = sm.meta_guvenli(fiyat_paneller=(P,), aile="PORTFOY", evren="BIST 100 (guncel liste) + uygunluk filtresi")
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(ozet, open(f"{CIKTI}/secim.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"tarih": fiyat_tarihi, "uygun": uygun, "uygun_degil": neden, "sektor": {s: sektor.get(s) for s in uygun}},
              open(f"{CIKTI}/uygun_evren.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    yazilan = []
    if onayli():
        for k in PORTFOYLER:
            sec_k = secimler.get(k)
            if sec_k is None:          # P8 dosya yok, P7 veri yok: kayit yazilmaz (o ay nakit sayilir)
                continue
            yol = f"{CIKTI}/secim_gecmisi_{k}.json"
            g = oku(yol) or {"not": f"{k}: her kayit o gun bilinen veriyle; sonradan degistirilmez.", "kayitlar": []}
            if any(x["fiyat_tarihi"][:7] == fiyat_tarihi[:7] for x in g["kayitlar"]):
                continue
            g["kayitlar"].append({"uretim_utc": simdi.isoformat(), "fiyat_tarihi": fiyat_tarihi, "secilen": sec_k,
                                  "agirlik_hisse_basi": round(hisse_orani / N_HISSE, 4), "hisse_orani": hisse_orani,
                                  "iz": sm.kisa(ozet["meta"])})
            json.dump(g, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            yazilan.append(k)
    ozet["kayit_yazilan"] = yazilan
    json.dump(ozet, open(f"{CIKTI}/secim.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = [f"# Test portfoyleri P5-P8 - {fiyat_tarihi}", "", "Salt olcum, tavsiye degildir; emir uretmez.", "",
         f"- Hisse orani (P3 ile ayni): %{hisse_orani * 100:.1f} | uygun evren {len(uygun)}/{len(ev)} | on kayit onayli: {onayli()} | yazilan kayit: {yazilan}",
         f"- Konsensus: {kbilgi}", f"- Kurul: {p8bilgi}", ""]
    ad = {"P5": "Bilanco ivmesi", "P6": "Kalite + deger + ivme", "P7": "Kurum gorusu", "P8": "Kurul secimi"}
    for k in PORTFOYLER:
        L.append(f"- **{k} {ad[k]}:** {', '.join(secimler.get(k) or []) or '(secim yok)'}")
    L += ["", "Uygun olmayanlar: " + "; ".join(f"{s} ({n})" for s, n in sorted(neden.items())), "", "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/secim.md", "w", encoding="utf-8").write("\n".join(L))
    return ozet
