"""
PORTFOY KIYASI: XU030 + risk kurali <-> alarm sistemi - SALT OLCUM, TAVSIYE DEGILDIR. Emir uretmez.
Kurallar: ON_KAYIT_PORTFOY_KIYAS.md (bu betikten ONCE main'e commit edilmis olmali; commit tarihi Asama B baslangici).
Girdi : yfinance (XU030 + config/universe.yml), data/alarm_karne_olaylar.csv, data/tcmb_ppk.json
Cikti : data/portfoy_kiyas/sonuc.json, sonuc.md, nav.csv, islemler.csv, deneme_kaydi.json
"""
import datetime
import json
import os
import subprocess

import numpy as np
import pandas as pd

ON_KAYIT = "ON_KAYIT_PORTFOY_KIYAS.md"
CIKTI = "data/portfoy_kiyas"
ALARM_CSV = "data/alarm_karne_olaylar.csv"
ASAMA_A_BAS = "2026-07-08"
HEDEF_PENCERE = ("2021-01-01", "2026-07-07")
LAMBDA = 0.94
DENGE_ESIK = 0.10
YON_MALIYET = 0.00125            # tek yon %0,125 (gidis-donus %0,25)
GIRIS = {"P1_KALITELI_AL", "P1_AL", "P2_ERKEN_AL", "P2_DIP_DONUS", "P2_DESTEK_DONUS", "P2_ADAY", "P3_SKOR_AL"}
CIKIS = {"IC_STOP", "ACIL_CIK", "STOP_KIRILDI", "POZ_AZALT"}
AL_KARAR = {"AL", "ADAY AL", "ERKEN AL"}
MAKS_POZ, MAKS_SEKTOR, BANKA_HOLDING = 5, 2, 0.40
ZAMAN_STOPU = 10
MIN_GUN_HUKUM = 120
T_ESIK = 1.65


def kayit_tarihi():
    """Ön kayıtta "**Durum:** ONAYLANDI" satırının ilk eklendiği commit'in tarihi (bağlayıcı dönemin başlangıcı).
    Bulunamazsa None -> ileri dönem hesaplanmaz. fetch-depth: 0 gerekir."""
    try:
        c = subprocess.run(["git", "log", "-S", "**Durum:** ONAYLANDI", "--reverse", "--format=%cs", "--", ON_KAYIT],
                           capture_output=True, text=True, timeout=20).stdout.split()
        return c[0] if c else None
    except Exception:
        return None


def boyut(sinyal):
    return 0.05 if sinyal.startswith("P2_") else 0.10


def faiz_serisi(takvim, kararlar):
    """Her islem gunu icin yillik politika faizi (%): karar, karar tarihinden SONRAKI gun yururluge girer."""
    s = pd.Series(np.nan, index=takvim)
    for t, k in sorted(kararlar.items()):
        if k.get("politika_faizi") is not None:
            s[s.index > pd.Timestamp(t)] = float(k["politika_faizi"])
    return s.ffill().bfill()


def gun_faiz(takvim, faiz):
    """i gunu kapanisindan i+1'e nakdin getirisi (takvim gunu / 365)."""
    gunler = pd.Series(takvim[1:] - takvim[:-1], index=takvim[:-1]).dt.days.reindex(takvim).fillna(1)
    return faiz / 100 * gunler / 365


def ewma_vol(kapanis):
    r = kapanis.pct_change().fillna(0.0).values
    var, out = r[1:21].var() if len(r) > 21 else 1e-4, np.empty(len(r))
    for i, x in enumerate(r):
        var = LAMBDA * var + (1 - LAMBDA) * x * x
        out[i] = np.sqrt(var * 252)
    return pd.Series(out, index=kapanis.index)


def p0(xu, bas, son):
    c = xu["Close"].iloc[bas:son + 1]
    nav = c / c.iloc[0]
    nav.iloc[:] = nav.values * (1 - YON_MALIYET)
    return nav


def p1(xu, bas, son, gf, hedef):
    c = xu["Close"]
    sig = ewma_vol(c)
    nav, w, deger = [], 0.0, 1.0
    for i in range(bas, son + 1):
        if i > bas:
            r = c.iat[i] / c.iat[i - 1] - 1
            deger *= 1 + w * r + (1 - w) * gf.iat[i - 1]
        hedef_w = min(1.0, hedef / sig.iat[i]) if sig.iat[i] > 0 else 1.0
        if i == bas or abs(hedef_w - w) > DENGE_ESIK:
            deger *= 1 - YON_MALIYET * abs(hedef_w - w)
            w = hedef_w
        nav.append(deger)
    return pd.Series(nav, index=c.index[bas:son + 1])


def p2(alarm, C, O, takvim, gf, bas, son, sektor, sadece_al=False):
    """Gunluk simulasyon. alarm: sembol, sinyal, taban_gun, zaman_utc, karar sutunlu DataFrame."""
    a = alarm[alarm["sembol"].isin(C.columns)].copy()
    if sadece_al:
        a = a[~a["sinyal"].isin(GIRIS) | a["karar"].fillna("").isin(AL_KARAR)]
    a = a.sort_values("zaman_utc")
    gune = {g: df for g, df in a.groupby("taban_gun")}
    nakit, poz, bekleyen_giris, bekleyen_cikis = 1.0, {}, [], set()
    nav, islem = [], []

    def kapat(s, fiyat, i, neden):
        nonlocal nakit
        p = poz.pop(s)
        nakit += p["adet"] * fiyat * (1 - YON_MALIYET)
        islem.append({"sembol": s, "sinyal": p["sinyal"], "giris": str(takvim[p["i"]].date()), "cikis": str(takvim[i].date()),
                      "neden": neden, "getiri_pct": round((fiyat * (1 - YON_MALIYET) / (p["fiyat"] * (1 + YON_MALIYET)) - 1) * 100, 3)})

    for i in range(bas, son + 1):
        # 1) acilis: cikislar, sonra girisler
        for s in sorted(bekleyen_cikis):
            if s in poz and np.isfinite(O[s].iat[i]):
                kapat(s, O[s].iat[i], i, "cikis_alarmi")
        bekleyen_cikis = set()
        deger_acilis = nakit + sum(p["adet"] * (O[s].iat[i] if np.isfinite(O[s].iat[i]) else C[s].iat[i - 1])
                                   for s, p in poz.items())
        for s, sinyal in bekleyen_giris:
            fiyat = O[s].iat[i]
            if s in poz or not np.isfinite(fiyat) or fiyat <= 0 or len(poz) >= MAKS_POZ:
                continue
            sek = sektor.get(s, "_" + s)
            if sum(sektor.get(x, "_" + x) == sek for x in poz) >= MAKS_SEKTOR:
                continue
            tutar = boyut(sinyal) * deger_acilis
            if sek in ("Banka", "Holding"):
                bh = sum(p["adet"] * O[x].iat[i] for x, p in poz.items() if sektor.get(x) in ("Banka", "Holding")
                         and np.isfinite(O[x].iat[i]))
                if (bh + tutar) / deger_acilis > BANKA_HOLDING + 1e-9:
                    continue
            if tutar * (1 + YON_MALIYET) > nakit:
                continue
            nakit -= tutar * (1 + YON_MALIYET)
            poz[s] = {"adet": tutar / fiyat, "fiyat": fiyat, "i": i, "sinyal": sinyal}
        bekleyen_giris = []
        # 2) kapanis: zaman stopu
        for s in [s for s, p in poz.items() if i - p["i"] + 1 >= ZAMAN_STOPU and np.isfinite(C[s].iat[i])]:
            kapat(s, C[s].iat[i], i, "zaman_stopu")
        # 3) degerleme ve nakit faizi
        deger = nakit + sum(p["adet"] * (C[s].iat[i] if np.isfinite(C[s].iat[i]) else p["fiyat"]) for s, p in poz.items())
        nav.append(deger)
        nakit *= 1 + gf.iat[i]
        # 4) bugunun alarmlari -> yarinin acilisi
        for _, r in gune.get(str(takvim[i].date()), pd.DataFrame()).iterrows():
            if r["sinyal"] in CIKIS and r["sembol"] in poz:
                bekleyen_cikis.add(r["sembol"])
            elif r["sinyal"] in GIRIS and r["sembol"] not in poz and all(r["sembol"] != s for s, _ in bekleyen_giris):
                bekleyen_giris.append((r["sembol"], r["sinyal"]))
    return pd.Series(nav, index=takvim[bas:son + 1]), pd.DataFrame(islem)


def olcu(nav, kat=None, islem=None):
    r = nav.pct_change().dropna()
    if len(r) < 5:
        return {"gun": len(r)}
    dd = (nav / nav.cummax() - 1).min()
    q = r.quantile(0.05)
    out = {"gun": len(r), "toplam_pct": round((nav.iat[-1] / nav.iat[0] - 1) * 100, 2),
           "yillik_pct": round(((nav.iat[-1] / nav.iat[0]) ** (252 / len(r)) - 1) * 100, 2),
           "yillik_vol_pct": round(r.std() * np.sqrt(252) * 100, 2), "maks_dusus_pct": round(dd * 100, 2),
           "cvar5_pct": round(r[r <= q].mean() * 100, 3),
           "getiri_vol": round(r.mean() / r.std() * np.sqrt(252), 2) if r.std() > 0 else None,
           "aylik_pct": {str(k)[:7]: round(v * 100, 2) for k, v in (nav.resample("ME").last().pct_change().dropna()).items()}}
    if islem is not None and len(islem):
        out.update({"islem": len(islem), "isabet_pct": round((islem["getiri_pct"] > 0).mean() * 100, 1),
                    "ort_islem_pct": round(islem["getiri_pct"].mean(), 3)})
    return out


def nw_t(x, lag=10):
    from h_testleri import newey_west
    return newey_west(list(x), lag)


def hukum(p2nav, p1nav):
    if len(p2nav) - 1 < MIN_GUN_HUKUM:
        return {"hukum": "BEKLIYOR", "gun": len(p2nav) - 1, "gerekli": MIN_GUN_HUKUM}
    a, b = olcu(p2nav), olcu(p1nav)
    fark = (p2nav.pct_change() - p1nav.pct_change()).dropna() * 100
    t = nw_t(fark.values) or {}
    k1 = a["toplam_pct"] > b["toplam_pct"]
    k2 = a["maks_dusus_pct"] >= b["maks_dusus_pct"] * 1.25
    k3 = (t.get("ort") or 0) > 0 and (t.get("t") or 0) > T_ESIK
    return {"hukum": "KATKI_VAR" if (k1 and k2 and k3) else "KATKI_YOK", "kosullar": {"getiri": k1, "dusus": k2, "t": k3},
            "gunluk_fark": t}


def calistir(xu, C, O, alarm, kararlar, sektor, bas_tarih, son_tarih=None):
    takvim = xu.index
    C, O = C.reindex(takvim), O.reindex(takvim)
    gf = gun_faiz(takvim, faiz_serisi(takvim, kararlar))
    sig = ewma_vol(xu["Close"])
    pen = sig[(sig.index >= HEDEF_PENCERE[0]) & (sig.index <= HEDEF_PENCERE[1])]
    hedef = float(pen.median()) if len(pen) else float(sig.median())
    bas = int(takvim.searchsorted(pd.Timestamp(bas_tarih)))
    son = len(takvim) - 1 if son_tarih is None else int(takvim.searchsorted(pd.Timestamp(son_tarih), side="right")) - 1
    if bas >= son:
        return None
    navs = {"P0": p0(xu, bas, son), "P1": p1(xu, bas, son, gf, hedef)}
    islemler = {}
    for ad, sadece in (("P2a", False), ("P2b", True)):
        navs[ad], islemler[ad] = p2(alarm, C, O, takvim, gf, bas, son, sektor, sadece)
    return {"hedef_vol": round(hedef, 4), "navs": navs, "islemler": islemler,
            "olcu": {k: olcu(v, islem=islemler.get(k)) for k, v in navs.items()}}


def main():
    from alarm_karne import SEKTOR
    from h_testleri import _cek, evren_oku, panel_kur, sha256
    os.makedirs(CIKTI, exist_ok=True)
    sha = sha256(ON_KAYIT)
    if not sha:
        raise SystemExit(f"{ON_KAYIT} yok")
    xu = _cek("XU030", False)
    semboller, fallback = evren_oku()
    C, O, _, hata = panel_kur(semboller, fallback, adj=False)
    alarm = pd.read_csv(ALARM_CSV, dtype=str)
    kararlar = json.load(open("data/tcmb_ppk.json", encoding="utf-8"))["kararlar"]
    sektor = dict(SEKTOR)
    kt = kayit_tarihi()
    sonuc = {"uretim_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "on_kayit_sha256": sha,
             "git_sha": os.environ.get("GITHUB_SHA"), "kayit_tarihi": kt, "fiyat_hatasi": hata}
    A = calistir(xu, C, O, alarm, kararlar, sektor, ASAMA_A_BAS, kt)
    sonuc["asama_A"] = {"bas": ASAMA_A_BAS, "son": kt, "hedef_vol": A and A["hedef_vol"], "olcu": A and A["olcu"],
                        "not": "Betimleyici; hukum verilmez (alarm karnesi bu donemi gordu)."}
    B = None
    if kt:
        B = calistir(xu, C, O, alarm, kararlar, sektor, (pd.Timestamp(kt) + pd.Timedelta(days=1)).date().isoformat())
    if B:
        sonuc["asama_B"] = {"olcu": B["olcu"], "hukum": {k: hukum(B["navs"][k], B["navs"]["P1"]) for k in ("P2a", "P2b")}}
        pd.DataFrame(B["navs"]).to_csv(f"{CIKTI}/nav.csv")
        pd.concat([v.assign(portfoy=k) for k, v in B["islemler"].items() if len(v)] or [pd.DataFrame()]).to_csv(
            f"{CIKTI}/islemler.csv", index=False)
    else:
        sonuc["asama_B"] = {"hukum": "BASLAMADI", "not": "kayit tarihi yok ya da ileri donemde islem gunu yok"}
        if A:
            pd.DataFrame(A["navs"]).to_csv(f"{CIKTI}/nav.csv")
    json.dump(sonuc, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    kyol = f"{CIKTI}/deneme_kaydi.json"
    kayit = json.load(open(kyol, encoding="utf-8")) if os.path.exists(kyol) else {"denemeler": []}
    kayit["denemeler"].append({"zaman_utc": sonuc["uretim_utc"], "on_kayit_sha256": sha, "git_sha": sonuc["git_sha"],
                               "asama_B": {k: v.get("hukum") for k, v in (sonuc["asama_B"].get("hukum") or {}).items()}
                               if isinstance(sonuc["asama_B"].get("hukum"), dict) else sonuc["asama_B"].get("hukum")})
    json.dump(kayit, open(kyol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Portfoy kiyasi: XU030 + risk kurali <-> alarm sistemi", "",
         f"Uretim {sonuc['uretim_utc'][:16]} UTC | on kayit `{sha[:16]}` | kayit tarihi {kt}", "",
         "Salt olcum, tavsiye degildir, emir uretmez. Kurallar ON_KAYIT_PORTFOY_KIYAS.md'de.", ""]
    for ad, X in (("Asama A (gecmis, betimleyici)", A), ("Asama B (ileri, baglayici)", B)):
        L += [f"## {ad}", ""]
        if not X:
            L += ["- (yok)", ""]
            continue
        L += ["| Portfoy | Gun | Toplam % | Yillik % | Vol % | Maks dusus % | CVaR5 % | Getiri/vol | Islem | Isabet % |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for k, o in X["olcu"].items():
            L.append(f"| {k} | {o.get('gun')} | {o.get('toplam_pct')} | {o.get('yillik_pct')} | {o.get('yillik_vol_pct')} | "
                     f"{o.get('maks_dusus_pct')} | {o.get('cvar5_pct')} | {o.get('getiri_vol')} | {o.get('islem', '-')} | {o.get('isabet_pct', '-')} |")
        L.append("")
    if B:
        L += ["## Hukum (Asama B)", ""] + [f"- {k}: **{v['hukum']}** {json.dumps({x: y for x, y in v.items() if x != 'hukum'}, ensure_ascii=False)}"
                                          for k, v in sonuc["asama_B"]["hukum"].items()]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
