#!/usr/bin/env python3
"""UYGULANABILIRLIK VE KAPASITE (04.12.2026, paket80). SALT OLCUM, KESIF, TAVSIYE DEGILDIR.
Kurallar ON_KAYIT_UYGULANABILIRLIK.md'de. Portfoy kurallarini DEGISTIRMEZ; mevcut secimlerin gercekci islemle ne kadar
korunacagini olcer.

Uc surum (dis degerlendirme: brut / gercekci maliyetli / uygulanabilir):
  brut          : maliyetsiz, ertesi acilista tam dolum
  sabit         : mevcut varsayim (tek yon %0,125)
  uygulanabilir : komisyon + yarim fiyat adimi (spread vekili) + kare kok piyasa etkisi (Y * sigma20 * sqrt(islem / ADV20))
                  + tavan acilista alis / taban acilista satis DOLMAZ (ertesi gune kalir, en fazla 5 gun)
                  + gunluk islem, o hissenin 20 gunluk ortalama hacminin KATILIM payini asamaz (kalani ertesi gune)
Portfoy buyuklukleri: 0,1 / 1 / 5 / 10 / 50 mn TL (TL, sabit; enflasyonla buyutulmez).
Girdi: data/geriye_asamali/asama1/secimler.json (2021-26) ve asama3/secimler.json (2016-21): P6, P3_E30 (oranli "sistem").
Cikti: data/uygulanabilirlik/sonuc.json, sonuc.md
"""
import datetime as dt
import json
import math
import os

import numpy as np
import pandas as pd

CIKTI = "data/uygulanabilirlik"
BUYUKLUK_MN = (0.1, 1.0, 5.0, 10.0, 50.0)
KOMISYON = 0.0004          # tek yon (aracı kurum + borsa payi + BSMV yaklasik)
Y_ETKI = 1.0               # kare kok katsayisi (literatur 0,5-1; muhafazakar ust)
KATILIM = 0.10             # gunluk hacmin en fazla %10'u
LIMIT = 0.10               # gunluk fiyat limiti (pay piyasasi; duyarlilik 0,20)
LIMIT_TOL = 0.005          # acilis limite bu kadar yakinsa kilitli sayilir
MAKS_GECIKME = 5
MODELLER = ("P6", "P3_E30")


def bist_tick(f):
    for esik, t in ((20, 0.01), (50, 0.02), (100, 0.05), (250, 0.10), (500, 0.25), (1000, 0.50), (2500, 1.00)):
        if f < esik:
            return t
    return 2.50


def islem_maliyeti(deger_tl, fiyat, adv_tl, sigma_g, y=Y_ETKI, komisyon=KOMISYON):
    """Tek yon maliyet orani: komisyon + yarim fiyat adimi / fiyat + Y * sigma * sqrt(deger / ADV)."""
    if deger_tl <= 0:
        return 0.0
    yarim = 0.5 * bist_tick(fiyat) / fiyat if fiyat > 0 else 0.0
    etki = y * (sigma_g if np.isfinite(sigma_g) else 0.03) * math.sqrt(deger_tl / adv_tl) if adv_tl and adv_tl > 0 else 0.05
    return komisyon + yarim + etki


def kilitli(acilis, onceki_kapanis, yon, limit=LIMIT, tol=LIMIT_TOL):
    """Acilis tavanda (alis) ya da tabanda (satis) mi? yon: +1 alis, -1 satis."""
    if not (np.isfinite(acilis) and np.isfinite(onceki_kapanis) and onceki_kapanis > 0):
        return False
    r = acilis / onceki_kapanis - 1
    return r >= limit - tol if yon > 0 else r <= -(limit - tol)


def simule(secimler, C, O, V, takvim, gf, bas, son, buyukluk_tl, mod="uygulanabilir", limit=LIMIT, katilim=KATILIM, y=Y_ETKI):
    """Gunluk simulasyon. secimler: [{fiyat_tarihi, secilen, agirlik_hisse_basi}]. V: gunluk TL hacim (mn TL).
    Hedefler kayit gununden sonraki ilk acilista; dolmayan kisim ertesi acilislarda (en fazla MAKS_GECIKME gun)."""
    from portfoy_kiyas import faiz_kontrol
    faiz_kontrol(gf, bas, son)
    hedef_gun = {}
    for k in secimler:
        j = int(takvim.searchsorted(pd.Timestamp(k["fiyat_tarihi"]), side="right"))
        if j < len(takvim):
            hedef_gun[j] = {s: float(k["agirlik_hisse_basi"]) for s in k["secilen"]}
    R = C.pct_change()
    sig = R.rolling(20, min_periods=10).std()
    adv = (V.rolling(20, min_periods=5).mean() * 1e6) if V is not None else None
    nakit, adet = float(buyukluk_tl), {}
    hedef, kalan_gun, nav, maliyet_top, dolmayan, gecikme = None, 0, [], 0.0, 0, 0
    for i in range(bas, son + 1):
        if i in hedef_gun:
            hedef, kalan_gun = hedef_gun[i], MAKS_GECIKME
        if hedef is not None and kalan_gun > 0:
            fiyatlar = {s: (O.iat[i, O.columns.get_loc(s)] if s in O and np.isfinite(O.iat[i, O.columns.get_loc(s)]) else
                            C[s].iloc[:i].dropna().iat[-1] if s in C and len(C[s].iloc[:i].dropna()) else np.nan)
                        for s in set(hedef) | set(adet)}
            deger = nakit + sum(adet[s] * fiyatlar[s] for s in adet if np.isfinite(fiyatlar.get(s, np.nan)))
            tamam = True
            for s in sorted(set(hedef) | set(adet)):
                f = fiyatlar.get(s, np.nan)
                if not np.isfinite(f) or f <= 0:
                    continue
                hedef_adet = hedef.get(s, 0.0) * deger / f
                fark = hedef_adet - adet.get(s, 0.0)
                if abs(fark * f) < 1e-6 * deger:
                    continue
                yon = 1 if fark > 0 else -1
                if mod == "uygulanabilir":
                    pk_ = C[s].iloc[:i].dropna()
                    if len(pk_) and kilitli(f, pk_.iat[-1], yon, limit):
                        tamam, dolmayan = False, dolmayan + 1
                        continue
                    a = adv.iat[i - 1, adv.columns.get_loc(s)] if (adv is not None and s in adv and i > 0) else np.nan
                    if np.isfinite(a) and a > 0 and abs(fark * f) > katilim * a:
                        fark = yon * katilim * a / f
                        tamam = False
                    sg = sig.iat[i - 1, sig.columns.get_loc(s)] if (s in sig and i > 0) else np.nan
                    m = islem_maliyeti(abs(fark * f), f, a if np.isfinite(a) else None, sg, y)
                elif mod == "sabit":
                    from portfoy_kiyas import YON_MALIYET
                    m = YON_MALIYET
                else:
                    m = 0.0
                nakit -= fark * f + abs(fark * f) * m
                maliyet_top += abs(fark * f) * m
                adet[s] = adet.get(s, 0.0) + fark
                if abs(adet[s]) < 1e-12:
                    adet.pop(s)
            kalan_gun = 0 if tamam else kalan_gun - 1
            gecikme += 0 if tamam else 1
        kap = {s: C.iat[i, C.columns.get_loc(s)] if np.isfinite(C.iat[i, C.columns.get_loc(s)]) else C[s].iloc[:i + 1].dropna().iat[-1]
               for s in adet}
        nav.append(nakit + sum(adet[s] * kap[s] for s in adet))
        nakit *= 1 + gf.iat[i]
    s = pd.Series(nav, index=takvim[bas:son + 1]) / buyukluk_tl
    return s, {"maliyet_tl": round(maliyet_top), "dolmayan_emir": dolmayan, "gecikmeli_gun": gecikme}


def main():
    import geriye_asamali as ga
    import geriye_p3 as g
    import portfoy_kiyas as pk
    from geriye_saglamlik import hacim_paneli
    from h_testleri import _cek, panel_kur, sha256
    import sonuc_meta as sm
    sha = sha256("ON_KAYIT_UYGULANABILIRLIK.md")
    xu = _cek("XU030", False)
    takvim = xu.index
    sonuc = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "on_kayit_sha256": sha, "donem": {}, "parametre":
             {"komisyon": KOMISYON, "Y": Y_ETKI, "katilim": KATILIM, "limit": LIMIT, "maks_gecikme": MAKS_GECIKME}}
    for ad, asama in (("2021-2026", 1), ("2016-2021", 3)):
        sec = json.load(open(f"data/geriye_asamali/asama{asama}/secimler.json", encoding="utf-8"))
        tum = sorted({s for r in sec for m in MODELLER for s in (r.get(m) or [])})
        C, O, _, hata = panel_kur(tum, {}, adj=False)
        C, O = C.reindex(takvim), O.reindex(takvim)
        V = hacim_paneli(tum, str(pd.Timestamp(sec[0]["ds"]) - pd.Timedelta(days=60))[:10]).reindex(takvim)
        kararlar = g.faiz_kararlari()
        if asama == 3:
            kararlar = {**ga.evds_gunluk_kararlar(dt.date(2015, 12, 1), dt.date(2020, 9, 30)),
                        **{t: v for t, v in kararlar.items() if t >= "2020-10-01"}}
        gf = pk.gun_faiz(takvim, pk.faiz_serisi(takvim, kararlar))
        ilk = next(r["ds"] for r in sec if not r.get("atlandi"))
        bas = int(takvim.searchsorted(pd.Timestamp(ilk)))
        son = len(takvim) - 1 if asama == 1 else min(len(takvim) - 1, int(takvim.searchsorted(pd.Timestamp("2021-06-30"), side="right")) + 21)
        nak = g.nakit_nav(gf, takvim, bas, son)
        D = {"fiyat_hatasi": len(hata), "hacim_eksik_orani": sm.eksik_orani(V[tum], takvim[bas], takvim[son]), "model": {}}
        for m in MODELLER:
            k = [{"fiyat_tarihi": r["ds"], "secilen": r[m], "agirlik_hisse_basi": r["oran"] / len(r[m])}
                 for r in sec if not r.get("atlandi") and r.get(m)]
            M = {}
            for mod in ("brut", "sabit"):
                nv, ek = simule(k, C, O, V, takvim, gf, bas, son, 1e6, mod=mod)
                M[mod] = {**g.ozet(nv, nak), **ek}
            for b in BUYUKLUK_MN:
                nv, ek = simule(k, C, O, V, takvim, gf, bas, son, b * 1e6, mod="uygulanabilir")
                M[f"uyg_{b:g}mn"] = {**g.ozet(nv, nak), **ek}
            nv, ek = simule(k, C, O, V, takvim, gf, bas, son, 5e6, mod="uygulanabilir", limit=0.20)
            M["uyg_5mn_limit20"] = {**g.ozet(nv, nak), **ek}
            D["model"][m] = M
        sonuc["donem"][ad] = D
    sonuc["meta"] = sm.meta(eksik=None, ek={"research_family": "UYGULANABILIRLIK", "execution_model": "ertesi acilis; tavan/taban dolmaz; %10 katilim",
                                            "transaction_cost_model": "komisyon %0,04 + yarim fiyat adimi + 1,0*sigma*sqrt(q/ADV)"})
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(sonuc, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    L = [f"# Uygulanabilirlik ve kapasite ({sonuc['uretim_utc'][:16]} UTC)", "", f"On kayit `{(sha or '')[:16]}`. Kesif; kurallari degistirmez.", ""]
    for ad, D in sonuc["donem"].items():
        L += [f"## {ad} (fiyat hatasi {D['fiyat_hatasi']}, hacim eksik orani {D['hacim_eksik_orani']})", "",
              "| Model | Surum | Yillik % | Fark nakit (puan) | Maks dusus % | Maliyet (TL) | Dolmayan emir | Gecikmeli gun |", "|---|---|---|---|---|---|---|---|"]
        for m, M in D["model"].items():
            for k, v in M.items():
                L.append(f"| {m} | {k} | {v.get('yillik_pct')} | {v.get('fark_nakit_puan')} | {v.get('maks_dusus_pct')} | "
                         f"{v.get('maliyet_tl', '')} | {v.get('dolmayan_emir', '')} | {v.get('gecikmeli_gun', '')} |")
        L.append("")
    L += ["Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
