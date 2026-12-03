#!/usr/bin/env python3
"""SAGLAMLIK CALISMASI: P5/P6 ustunlugu hayatta kalma, buyukluk, likidite ve coklu test ayiklaninca duruyor mu?
03.12.2026, paket76. SALT OLCUM, KESIF, TAVSIYE DEGILDIR. Kurallar ON_KAYIT_SAGLAMLIK.md'de. P5/P6 kurallarini DEGISTIRMEZ.

Hepsi %100 hisse surumleriyle (yalniz SECIM olculur), aylik, nokta-zaman veriyle:
  A  Nokta-zaman evren  : her ay sonu o gunun BIST 100 uyeleri (data/endeks_uyelik/donemsel.json) -> hayatta kalma yanliligi
  B  Buyukluk eslestirme: plasebo her secilen hisse icin AYNI buyukluk beslisinden rastgele secer
  C  3 faktor regresyonu: P6 - evren ort. = a + b*(piyasa) + s*SMB + h*HML (nokta-zaman evrende, aylik, NW t)
  D  Likidite           : evrenin hacimce ust %50 ve ust %25'i icinde ayni kural
  E  Temettu dahil      : temettu duzeltmeli fiyatla (yfinance auto_adjust) ayni secimler
  F  Saglamlik          : 5 / 15 hisse, uc ayda bir dengeleme, en iyi 3 ay cikarilinca, blok bootstrap guven araligi
  G  Coklu test         : sisirilmis getiri/risk orani (Deflated Sharpe Ratio), deneme sayisi ON_KAYIT'ta sabit
Cikti: data/geriye_saglamlik/sonuc.json, sonuc.md
"""
import datetime as dt
import json
import math
import os

import numpy as np
import pandas as pd

import geriye_p3 as g
import portfoy_kiyas as pk
import test_portfoyleri as tp

ON_KAYIT = "ON_KAYIT_SAGLAMLIK.md"
CIKTI = "data/geriye_saglamlik"
DENEME_SAYISI = 40          # ON_KAYIT_SAGLAMLIK.md: bugune kadarki secim/zamanlama denemelerinin muhafazakar sayisi
BLOK = 3                    # ay, blok bootstrap
BOOT = 2000


def uyeler_tarihte(uyelik, d):
    anah = sorted(k for k in uyelik if not k.startswith("ONCESI") and k <= str(d))
    return list((uyelik[anah[-1]] if anah else {}).get("XU100", []))


def hacim_paneli(semboller, bas):
    import yfinance as yf
    V, C = {}, {}
    for i in range(0, len(semboller), 40):
        grup = [s + ".IS" for s in semboller[i:i + 40]]
        df = yf.download(grup, start=bas, progress=False, auto_adjust=False, group_by="ticker", threads=True)
        for s in semboller[i:i + 40]:
            try:
                x = df[s + ".IS"] if len(grup) > 1 else df
                V[s], C[s] = x["Volume"], x["Close"]
            except Exception:
                continue
    V, C = pd.DataFrame(V), pd.DataFrame(C)
    for X in (V, C):
        X.index = pd.to_datetime(X.index).tz_localize(None).normalize()
    return (V * C / 1e6)            # mn TL


def ols_nw(y, X, lag=2):
    X = np.column_stack([np.ones(len(y)), X])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ b
    n = len(y)
    XtX_inv = np.linalg.inv(X.T @ X)
    S = (X * e[:, None]).T @ (X * e[:, None]) / n
    for l in range(1, lag + 1):
        w = 1 - l / (lag + 1)
        G = (X[l:] * e[l:, None]).T @ (X[:-l] * e[:-l, None]) / n
        S += w * (G + G.T)
    V = n * XtX_inv @ S @ XtX_inv
    se = np.sqrt(np.diag(V))
    return [round(float(v), 4) for v in b], [round(float(v), 2) for v in b / se]


def dsr(r, n_deneme):
    """Bailey & Lopez de Prado (2014) Deflated Sharpe Ratio. r: aylik fazla getiri serisi."""
    from statistics import NormalDist
    N = NormalDist()
    r = np.asarray(r, dtype=float)
    T = len(r)
    if T < 12 or r.std(ddof=1) == 0:
        return None
    sr = r.mean() / r.std(ddof=1)
    sk = float(((r - r.mean()) ** 3).mean() / r.std(ddof=0) ** 3)
    ku = float(((r - r.mean()) ** 4).mean() / r.std(ddof=0) ** 4)
    v = 1.0 / T                                   # bos hipotezde deneme SR varyansi yaklasimi
    gam = 0.5772156649
    sr0 = math.sqrt(v) * ((1 - gam) * N.inv_cdf(1 - 1 / n_deneme) + gam * N.inv_cdf(1 - 1 / (n_deneme * math.e)))
    z = (sr - sr0) * math.sqrt(T - 1) / math.sqrt(max(1e-12, 1 - sk * sr + (ku - 1) / 4 * sr ** 2))
    return {"aylik_sr": round(sr, 3), "yillik_sr": round(sr * math.sqrt(12), 2), "sr0_esik": round(sr0, 3),
            "dsr": round(N.cdf(z), 3), "deneme": n_deneme, "ay": T}


def blok_bootstrap(r, blok=BLOK, n=BOOT, tohum=20261203):
    rng = np.random.default_rng(tohum)
    r = np.asarray(r, dtype=float)
    T = len(r)
    ort = []
    for _ in range(n):
        idx = np.concatenate([np.arange(s, s + blok) % T for s in rng.integers(0, T, size=math.ceil(T / blok))])[:T]
        ort.append(r[idx].mean())
    return [round(float(np.percentile(ort, q)), 3) for q in (2.5, 50, 97.5)]


def duz_plasebo(secimler, uygun_map, sek, C, O, takvim, gf, bas, son, gercek_nav, n, tohum=20261205):
    """Her ay YALNIZ o ayin uygun evreninden, ayni sayida, ayni sektor ve Banka+Holding sinirlariyla rastgele secim."""
    rng = np.random.default_rng(tohum)
    top = []
    for _ in range(n):
        sim = []
        for k in secimler:
            u_ = uygun_map[k["fiyat_tarihi"]]
            rast = pd.Series(rng.random(len(u_)), index=u_)
            sim.append({**k, "secilen": tp.sec(rast, sek, n=len(k["secilen"]))})
        nav, _ = pk.p3(sim, C, O, takvim, gf, bas, son)
        top.append((nav.iat[-1] / nav.iat[0] - 1) * 100)
    top = np.array(top)
    gtop = (gercek_nav.iat[-1] / gercek_nav.iat[0] - 1) * 100
    return {"n": n, "gercek_toplam_pct": round(float(gtop), 2), "plasebo_medyan_pct": round(float(np.median(top)), 2),
            "plasebo_p5_pct": round(float(np.percentile(top, 5)), 2), "plasebo_p95_pct": round(float(np.percentile(top, 95)), 2),
            "p": round(float((top >= gtop).mean()), 4)}


def esles_plasebo(secimler, buyukluk, uygun_ay, C, O, takvim, gf, bas, son, gercek_nav, n, tohum=20261204):
    """B: her secilen hisse yerine ayni ayda ayni buyukluk beslisinden (uygun evren) rastgele hisse."""
    rng = np.random.default_rng(tohum)
    top = []
    for _ in range(n):
        sim = []
        for k in secimler:
            d = k["fiyat_tarihi"]
            mc = pd.Series({s: buyukluk[d].get(s) for s in uygun_ay[d]}).dropna()
            dilim = pd.qcut(mc.rank(method="first"), 5, labels=False)
            yeni = []
            for s in k["secilen"]:
                if s not in dilim:
                    continue
                aday = [x for x in dilim.index[dilim == dilim[s]] if x not in yeni]
                yeni.append(rng.choice(aday))
            sim.append({**k, "secilen": yeni})
        nav, _ = pk.p3(sim, C, O, takvim, gf, bas, son)
        top.append((nav.iat[-1] / nav.iat[0] - 1) * 100)
    top = np.array(top)
    gtop = (gercek_nav.iat[-1] / gercek_nav.iat[0] - 1) * 100
    return {"n": n, "gercek_toplam_pct": round(float(gtop), 2), "plasebo_medyan_pct": round(float(np.median(top)), 2),
            "plasebo_p5_pct": round(float(np.percentile(top, 5)), 2), "plasebo_p95_pct": round(float(np.percentile(top, 95)), 2),
            "p": round(float((top >= gtop).mean()), 4)}


def aylik(nav):
    m = nav.resample("ME").last()
    return (m.pct_change().dropna() * 100)


def main():
    from h_testleri import _cek, panel_kur, sha256
    sha = sha256(ON_KAYIT)
    n_pl = int(os.environ.get("PLASEBO_N", pk.PLASEBO_SIM))
    kapt = g.kap_tarihleri()
    _tl, _onbellek = g.temel_listeler, {}

    def _onbellekli(s_, k_):            # ayni sembol her ay yeniden okunmasin
        if s_ not in _onbellek:
            _onbellek[s_] = _tl(s_, k_)
        return _onbellek[s_]
    g.temel_listeler = _onbellekli
    uyelik = json.load(open("data/endeks_uyelik/donemsel.json", encoding="utf-8"))["uyelik"]
    xu = _cek("XU030", False)
    takvim = xu.index
    gf = pk.gun_faiz(takvim, pk.faiz_serisi(takvim, g.faiz_kararlari()))
    import yfinance as yf
    u = yf.download("USDTRY=X", start="2020-06-01", progress=False, auto_adjust=False)["Close"]
    usd = u.iloc[:, 0] if hasattr(u, "columns") else u
    usd.index = pd.to_datetime(usd.index).tz_localize(None).normalize()
    ay_sonlari = [x for x in pd.Series(takvim, index=takvim).groupby(takvim.to_period("M")).max() if x >= pd.Timestamp(g.BAS)]
    ay_sonlari = ay_sonlari[:-1] if ay_sonlari and ay_sonlari[-1] == takvim[-1] else ay_sonlari
    tum = sorted({s for x in ay_sonlari for s in uyeler_tarihte(uyelik, x.date())} | set(tp.liste("config/bist100_uyeler.txt")))
    C, O, _, hata = panel_kur(tum, {}, adj=False)
    Ct, Ot, _, _ = panel_kur(tum, {}, adj=True)                   # E: temettu dahil
    C, O, Ct, Ot = (x.reindex(takvim) for x in (C, O, Ct, Ot))
    hacim = hacim_paneli(tum, "2021-01-01").reindex(takvim)
    sek = tp.sektor100()
    temel_b = {s: g.temel_listeler(s, kapt) for s in tum}
    kapsama = {"evren_tum": len(tum), "fiyat_var": int(C.notna().any().sum()), "temel_var": sum(1 for v in temel_b.values() if v),
               "fiyat_hatasi": len(hata)}

    varyant = {k: [] for k in ("P6_sabit", "P6", "P5", "P6_N5", "P6_N15", "P6_lik50", "P6_lik25")}
    buyukluk, uygun_ay, uygun_sabit, faktor = {}, {}, {}, []
    uygun_lik = {"P6_lik50": {}, "P6_lik25": {}}
    for gun in ay_sonlari:
        d = gun.date()
        uu = usd.loc[:gun].dropna()
        kur = float(uu.iat[-1]) if len(uu) else None
        ev_pit = [s for s in uyeler_tarihte(uyelik, d) if s in C.columns]
        ev_sabit = [s for s in tp.liste("config/bist100_uyeler.txt") if s in C.columns]
        fiyat = {s: float(C[s].loc[:gun].dropna().iat[-1]) for s in set(ev_pit) | set(ev_sabit) if len(C[s].loc[:gun].dropna())}
        T = tp.temel_tablo(sorted(fiyat), d, fiyat, kur, kapt)
        ds = str(d)
        for ad, ev in (("PIT", ev_pit), ("SABIT", ev_sabit)):
            uygun, _ = tp.uygun_evren(ev, T, hacim=None, d=d)
            if len(uygun) < 30:
                continue
            df, K, Dg = tp.kalite_deger(T, uygun)
            s6 = pd.concat([K, Dg, tp.yuzdelik(df["S"])], axis=1).mean(axis=1, skipna=False)
            kayit = lambda sec_: {"fiyat_tarihi": ds, "secilen": sec_, "agirlik_hisse_basi": 1.0 / max(1, len(sec_))}
            if ad == "SABIT":
                uygun_sabit[ds] = uygun
                varyant["P6_sabit"].append(kayit(tp.sec(s6, sek)))
                continue
            uygun_ay[ds] = uygun
            buyukluk[ds] = {s: fiyat[s] * temel_b[s]["adet"] for s in uygun if temel_b.get(s)}
            varyant["P6"].append(kayit(tp.sec(s6, sek)))
            varyant["P5"].append(kayit(tp.sec(df["S"], sek)))
            varyant["P6_N5"].append(kayit(tp.sec(s6, sek, n=5)))
            varyant["P6_N15"].append(kayit(tp.sec(s6, sek, n=15)))
            h20 = hacim.loc[:gun].tail(20).mean()
            hr = h20.reindex(uygun).rank(pct=True)
            for ad2, esik in (("P6_lik50", 0.5), ("P6_lik25", 0.75)):
                varyant[ad2].append(kayit(tp.sec(s6.where(hr >= esik), sek)))
                uygun_lik[ad2][ds] = [x for x in uygun if (hr.get(x) or 0) >= esik]   # plasebo da ayni likit alt kumeden
            # C: faktorler (bir sonraki ay getirisi; esit agirlik)
            sonraki = [x for x in ay_sonlari if x > gun]
            if sonraki:
                g2 = sonraki[0]
                ret = (C.loc[g2, uygun] / C.loc[gun, uygun] - 1) * 100
                mc = pd.Series(buyukluk[ds]).reindex(uygun)
                bm = pd.Series({s: (T[s].get("oz_tl") or np.nan) for s in uygun}) / mc
                kucuk, buyuk = mc <= mc.quantile(1 / 3), mc >= mc.quantile(2 / 3)
                yuk, dus = bm >= bm.quantile(2 / 3), bm <= bm.quantile(1 / 3)
                faktor.append({"ay": str(g2.date())[:7], "piyasa": float(ret.mean()),
                               "SMB": float(ret[kucuk].mean() - ret[buyuk].mean()),
                               "HML": float(ret[yuk].mean() - ret[dus].mean())})
    bas = int(takvim.searchsorted(pd.Timestamp(varyant["P6"][0]["fiyat_tarihi"])))
    son = len(takvim) - 1
    navs = {k: pk.p3(v, C, O, takvim, gf, bas, son)[0] for k, v in varyant.items() if v}
    navs["P6_temettu"] = pk.p3(varyant["P6"], Ct, Ot, takvim, gf, bas, son)[0]
    ceyrek = [k for k in varyant["P6"] if k["fiyat_tarihi"][5:7] in ("03", "06", "09", "12")]
    navs["P6_ceyreklik"] = pk.p3(ceyrek, C, O, takvim, gf, bas, son)[0]
    # evren esit agirlikli (PIT, aylik): plasebo medyani yerine dogrudan kiyas
    ew = [{"fiyat_tarihi": d, "secilen": u_, "agirlik_hisse_basi": 1.0 / len(u_)} for d, u_ in uygun_ay.items()]
    navs["Evren_esit"] = pk.p3(ew, C, O, takvim, gf, bas, son)[0]
    navs["XU030"] = pk.p0(xu, bas, son)
    navs["Nakit"] = g.nakit_nav(gf, takvim, bas, son)
    nak = navs["Nakit"]
    olcu = {k: g.ozet(v, nak) for k, v in navs.items()}

    sonuc = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "on_kayit_sha256": sha, "git_sha": os.environ.get("GITHUB_SHA"),
             "bas": varyant["P6"][0]["fiyat_tarihi"], "son": str(takvim[son].date()), "ay": len(varyant["P6"]),
             "kapsama": kapsama, "olcu": olcu, "plasebo": {}, "alt_donem": {}}
    if n_pl:
        for k in ("P6", "P5", "P6_lik50", "P6_lik25", "P6_sabit"):
            um = uygun_sabit if k == "P6_sabit" else (uygun_lik[k] if k in uygun_lik else uygun_ay)
            sonuc["plasebo"][k + "_tek_duze"] = duz_plasebo(varyant[k], um, sek, C, O, takvim, gf, bas, son, navs[k], n_pl)
        sonuc["plasebo"]["P6_buyukluk_eslesmeli"] = esles_plasebo(varyant["P6"], buyukluk, uygun_ay, C, O, takvim, gf, bas, son, navs["P6"], n_pl)
        sonuc["plasebo"]["P5_buyukluk_eslesmeli"] = esles_plasebo(varyant["P5"], buyukluk, uygun_ay, C, O, takvim, gf, bas, son, navs["P5"], n_pl)
    for a, b, ad in g.ALT_DONEMLER:
        sonuc["alt_donem"][ad] = {k: g.ozet(v.loc[a:b] / v.loc[a:b].iat[0], nak.loc[a:b] / nak.loc[a:b].iat[0])
                                  for k, v in navs.items() if len(v.loc[a:b]) > 20}
    # C: regresyon, F: bootstrap ve en iyi 3 ay, G: DSR
    F = pd.DataFrame(faktor).set_index("ay")
    ozel = {}
    for k in ("P6", "P5", "P6_lik25"):
        fz = (aylik(navs[k]) - aylik(navs["Evren_esit"])).dropna()
        fz.index = fz.index.strftime("%Y-%m")
        X = F.reindex(fz.index).dropna()
        y = fz.reindex(X.index).values
        b, t = ols_nw(y, X[["piyasa", "SMB", "HML"]].values) if len(X) > 12 else (None, None)
        en_iyi3 = float(np.sort(fz.values)[:-3].mean()) if len(fz) > 6 else None
        ozel[k] = {"ay": len(fz), "ort_fazla_aylik_pct": round(float(fz.mean()), 3),
                   "regresyon": {"katsayi[alfa,piyasa,SMB,HML]": b, "t": t},
                   "bootstrap_ort_2.5_50_97.5": blok_bootstrap(fz.values),
                   "en_iyi_3_ay_cikinca_ort": None if en_iyi3 is None else round(en_iyi3, 3),
                   "dsr": dsr(fz.values, DENEME_SAYISI)}
    sonuc["ozel"] = ozel
    sonuc["yorum"] = yorum(sonuc)
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(sonuc, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    json.dump(varyant, open(f"{CIKTI}/secimler.json", "w", encoding="utf-8"), ensure_ascii=False)
    pd.DataFrame(navs).to_csv(f"{CIKTI}/nav.csv")
    pd.DataFrame(faktor).to_csv(f"{CIKTI}/faktorler.csv", index=False)
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write(md(sonuc))
    print(md(sonuc))


def yorum(s):
    """ON_KAYIT_SAGLAMLIK.md 'Yorum kurallari' (onceden yazildi; baglayici degil, gercek para kararina bilgi verir)."""
    pl, oz = s.get("plasebo", {}), s.get("ozel", {}).get("P6", {})
    p_pit = (pl.get("P6_tek_duze") or {}).get("p")
    p_es = (pl.get("P6_buyukluk_eslesmeli") or {}).get("p")
    p_lik = (pl.get("P6_lik50_tek_duze") or {}).get("p")
    t_alfa = ((oz.get("regresyon") or {}).get("t") or [None])[0]
    d = (oz.get("dsr") or {}).get("dsr")
    kos = {"pit_plasebo_p<0.05": p_pit is not None and p_pit < 0.05,
           "buyukluk_eslesmeli_p<0.05": p_es is not None and p_es < 0.05,
           "alfa_t>2": t_alfa is not None and t_alfa > 2.0,
           "likit_yari_p<0.10": p_lik is not None and p_lik < 0.10,
           "dsr>0.95": d is not None and d > 0.95}
    n = sum(kos.values())
    return {"kosullar": kos, "sonuc": "SAGLAM" if n == 5 else ("KISMEN" if n >= 3 else "ZAYIF")}


def md(s):
    L = [f"# Saglamlik calismasi: P5 / P6 ({s['uretim_utc'][:16]} UTC)", "",
         f"On kayit `{(s['on_kayit_sha256'] or '')[:16]}`. Kesif, baglayici degil; kurallari degistirmez. {s['bas']} -> {s['son']}, {s['ay']} ay.",
         f"Kapsama: {s['kapsama']}", "", f"## Yorum: **{s['yorum']['sonuc']}** {s['yorum']['kosullar']}", "",
         "## %100 hisse surumleri (yalniz secim)", "",
         "| Portfoy | Toplam % | Yillik % | Vol % | Maks dusus % | Negatif 12 ay % |", "|---|---|---|---|---|---|"]
    for k, o in s["olcu"].items():
        L.append(f"| {k} | {o.get('toplam_pct')} | {o.get('yillik_pct')} | {o.get('yillik_vol_pct')} | {o.get('maks_dusus_pct')} | {o.get('negatif_12ay_pay_pct')} |")
    L += ["", "## Plasebolar", ""]
    for k, v in s["plasebo"].items():
        L.append(f"- {k}: gercek %{v['gercek_toplam_pct']} | medyan %{v['plasebo_medyan_pct']} (%5-%95 {v['plasebo_p5_pct']}/{v['plasebo_p95_pct']}) | p={v['p']}")
    L += ["", "## Evren ortalamasina gore aylik fazla getiri", ""]
    for k, v in s["ozel"].items():
        L.append(f"- {k}: {json.dumps(v, ensure_ascii=False)}")
    L += ["", "## Alt donemler (yillik %)", ""]
    for ad, d_ in s["alt_donem"].items():
        L.append(f"- {ad}: " + "; ".join(f"{k} {v.get('yillik_pct')}" for k, v in d_.items()))
    L += ["", "Gozlem amaclidir, tavsiye degildir.", ""]
    return "\n".join(L)


if __name__ == "__main__":
    main()
