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

from collections import Counter
import numpy as np
import pandas as pd

ON_KAYIT = "ON_KAYIT_PORTFOY_KIYAS.md"
CIKTI = "data/portfoy_kiyas"
ALARM_CSV = "data/alarm_karne_olaylar.csv"
ASAMA_A_BAS = "2026-07-08"
HEDEF_PENCERE = ("2021-01-01", "2026-07-07")
LAMBDA = 0.94
EWMA_BAS_VAR = 1e-4                  # 04.12 (paket78): gunluk varyans baslangici (yillik ~%15,9), ex-ante sabit
DENGE_ESIK = 0.10
YON_MALIYET = 0.00125            # tek yon %0,125 (gidis-donus %0,25)
GIRIS = {"P1_KALITELI_AL", "P1_AL", "P2_ERKEN_AL", "P2_DIP_DONUS", "P2_DESTEK_DONUS", "P2_ADAY", "P3_SKOR_AL"}
CIKIS = {"IC_STOP", "ACIL_CIK", "STOP_KIRILDI", "POZ_AZALT"}
AL_KARAR = {"AL", "ADAY AL", "ERKEN AL"}
MAKS_POZ, MAKS_SEKTOR, BANKA_HOLDING = 5, 2, 0.40
ZAMAN_STOPU = 10
KISA_ORNEK = 60      # 11.12 paket120: bundan kisa ornekte yilliklandirilmis olculer raporda gosterilmez (bilgi)
MIN_GUN_HUKUM = 120
T_ESIK = 1.65
# 02.12 (paket66): plasebo portfoy. Ayni gun, ayni sayida ve ayni turde giris; sembol evrenden rastgele.
PLASEBO_SIM = 1000
PLASEBO_TOHUM = 20261202
PLASEBO_P = 0.05


def onay_satiri_var(metin):
    """03.12 (paket72): yalniz satir BASINDA "**Durum:** ONAYLANDI" varsa onaylidir (TASLAK satirindaki
    `**Durum:** ONAYLANDI` aciklamasi sayilmaz; is akisindaki grep '^\\*\\*Durum:\\*\\* ONAYLANDI' ile ayni kural)."""
    return any(l.startswith("**Durum:** ONAYLANDI") for l in metin.splitlines())


def kayit_tarihi():
    """On kayitta satir basinda "**Durum:** ONAYLANDI" bulunan ILK commit'in tarihi (baglayici donemin baslangici).
    03.12 (paket72) duzeltmesi: eski surum `git log -S` kullaniyordu; TASLAK satiri da bu metni (ters tirnak icinde)
    icerdigi icin dosyanin olusturuldugu commit'i buluyordu (02.12) ve onay yokken bile tarih donuyordu.
    Bulunamazsa None -> ileri donem hesaplanmaz. fetch-depth: 0 gerekir."""
    try:
        satirlar = subprocess.run(["git", "log", "--reverse", "--format=%H %cs", "--", ON_KAYIT],
                                  capture_output=True, text=True, timeout=30).stdout.split("\n")
        for satir in satirlar:
            if not satir.strip():
                continue
            h, tarih = satir.split()
            icerik = subprocess.run(["git", "show", f"{h}:{ON_KAYIT}"], capture_output=True, text=True, timeout=20).stdout
            if onay_satiri_var(icerik):
                return tarih
        return None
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
    # 04.12 (paket78): bfill KALDIRILDI. Ilk karardan onceki gunler sonradan aciklanan oranla doldurulmaz (gelecek bilgisi);
    # NaN kalir ve faiz_kontrol() o gunleri kullanan simulasyonu durdurur.
    return s.ffill()


def faiz_kontrol(gf, bas, son):
    """04.12 (paket78): simulasyon araliginda bilinmeyen (ilk faiz kararindan onceki) gun varsa hata."""
    d = gf.iloc[bas:son + 1]
    if d.isna().any():
        ilk = d[d.isna()].index[0]
        raise ValueError(f"Nakit faizi bilinmiyor: {ilk.date()} (ilk faiz kararindan once). Baslangici ileri alin ya da karar arsivini genisletin.")


def gun_faiz(takvim, faiz):
    """i gunu kapanisindan i+1'e nakdin getirisi (takvim gunu / 365)."""
    gunler = pd.Series(takvim[1:] - takvim[:-1], index=takvim[:-1]).dt.days.reindex(takvim).fillna(1)
    return faiz / 100 * gunler / 365


def ewma_vol(kapanis):
    r = kapanis.pct_change().fillna(0.0).values
    # 04.12 (paket78): baslangic varyansi artik ilk 20 gunun (gelecekteki) getirilerinden degil, sabit ex-ante degerden (EWMA_BAS_VAR).
    # Takvim 2015-09'da basladigi icin kullanilan donemlerde (2016-06 sonrasi) etkisi 0,94^190 ~ 1e-5 duzeyinde; sonuc degismez.
    var, out = EWMA_BAS_VAR, np.empty(len(r))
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
    faiz_kontrol(gf, bas, son)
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


def p2(alarm, C, O, takvim, gf, bas, son, sektor, sadece_al=False, maruz=None, red=None, tutulan=None, poz_azalt="cik", olaylar=None):
    """Gunluk simulasyon. alarm: sembol, sinyal, taban_gun, zaman_utc, karar sutunlu DataFrame.
    07.12 (paket85): maruz (liste) verilirse her gun kapanista hisse payi (1 - nakit / deger) eklenir; NAV DEGISMEZ.
    09.12 (paket99, Asama 2 P5): red (liste) verilirse kapasite/sinir yuzunden YAPILAMAYAN girisler nedenleriyle eklenir; NAV DEGISMEZ.
    17.12 (paket171; GOLGE, bilgi): poz_azalt = "cik" (mevcut kural: tam cikis) | "koru" (POZ_AZALT yok sayilir) | "yari" (pozisyonun ilk
    POZ_AZALT'ta yarisi satilir, sonrakiler yok sayilir). Diger cikis alarmlari her uc kuralda tam cikistir. olaylar (liste) verilirse
    tutulan pozisyondaki her POZ_AZALT (gun, sembol) eklenir. Varsayilan ("cik") davranis ve NAV degismez."""
    faiz_kontrol(gf, bas, son)
    a = alarm[alarm["sembol"].isin(C.columns)].copy()
    if sadece_al:
        a = a[~a["sinyal"].isin(GIRIS) | a["karar"].fillna("").isin(AL_KARAR)]
    a = a.sort_values("zaman_utc", kind="stable")
    gune = {}
    for sembol, sinyal, g in zip(a["sembol"], a["sinyal"], a["taban_gun"]):
        gune.setdefault(g, []).append((sembol, sinyal))
    nakit, poz, bekleyen_giris, bekleyen_cikis = 1.0, {}, [], {}
    bekleyen_yari = set()
    nav, islem = [], []

    def kapat(s, fiyat, i, neden, sinyal=None, oran=1.0):
        nonlocal nakit
        p = poz[s] if oran < 1.0 else poz.pop(s)
        adet = p["adet"] * oran
        nakit += adet * fiyat * (1 - YON_MALIYET)
        if oran < 1.0:
            p["adet"] -= adet
        islem.append({"sembol": s, "sinyal": p["sinyal"], "giris": str(takvim[p["i"]].date()), "cikis": str(takvim[i].date()),
                      "neden": neden, "getiri_pct": round((fiyat * (1 - YON_MALIYET) / (p["fiyat"] * (1 + YON_MALIYET)) - 1) * 100, 3),
                      "cikis_sinyali": sinyal, "giris_fiyat": round(float(p["fiyat"]), 4), "cikis_fiyat": round(float(fiyat), 4),
                      "oran": oran})

    for i in range(bas, son + 1):
        # 1) acilis: cikislar, sonra girisler
        for s in sorted(bekleyen_cikis):
            if s in poz and np.isfinite(O[s].iat[i]):
                kapat(s, O[s].iat[i], i, "cikis_alarmi", sinyal=bekleyen_cikis[s])
        for s in sorted(bekleyen_yari):                                 # paket171: golge "yari" kurali
            if s in poz and not poz[s].get("yarilandi") and np.isfinite(O[s].iat[i]):
                kapat(s, O[s].iat[i], i, "poz_azalt_yari", sinyal="POZ_AZALT", oran=0.5)
                poz[s]["yarilandi"] = True
        bekleyen_cikis, bekleyen_yari = {}, set()
        deger_acilis = nakit + sum(p["adet"] * (O[s].iat[i] if np.isfinite(O[s].iat[i]) else C[s].iat[i - 1])
                                   for s, p in poz.items())
        for s, sinyal in bekleyen_giris:
            fiyat = O[s].iat[i]
            if s in poz or not np.isfinite(fiyat) or fiyat <= 0:
                if red is not None and s not in poz:
                    red.append("fiyat_yok")
                continue
            if len(poz) >= MAKS_POZ:
                if red is not None:
                    red.append("maks_pozisyon")
                continue
            sek = sektor.get(s, "_" + s)
            if sum(sektor.get(x, "_" + x) == sek for x in poz) >= MAKS_SEKTOR:
                if red is not None:
                    red.append("sektor_siniri")
                continue
            tutar = boyut(sinyal) * deger_acilis
            if sek in ("Banka", "Holding"):
                bh = sum(p["adet"] * O[x].iat[i] for x, p in poz.items() if sektor.get(x) in ("Banka", "Holding")
                         and np.isfinite(O[x].iat[i]))
                if (bh + tutar) / deger_acilis > BANKA_HOLDING + 1e-9:
                    if red is not None:
                        red.append("banka_holding_siniri")
                    continue
            if tutar * (1 + YON_MALIYET) > nakit:
                if red is not None:
                    red.append("nakit_yetersiz")
                continue
            nakit -= tutar * (1 + YON_MALIYET)
            poz[s] = {"adet": tutar / fiyat, "fiyat": fiyat, "i": i, "sinyal": sinyal}
        bekleyen_giris = []
        # 2) kapanis: zaman stopu
        for s in [s for s, p in poz.items() if i - p["i"] + 1 >= ZAMAN_STOPU and np.isfinite(C[s].iat[i])]:
            kapat(s, C[s].iat[i], i, "zaman_stopu")
        # 3) degerleme ve nakit faizi
        for s, p in poz.items():                 # 02.12 (paket70): fiyatsiz gunde giris fiyati yerine son bilinen kapanis
            if np.isfinite(C[s].iat[i]):
                p["son"] = C[s].iat[i]
        deger = nakit + sum(p["adet"] * p.get("son", p["fiyat"]) for s, p in poz.items())
        nav.append(deger)
        if maruz is not None:
            maruz.append(1 - nakit / deger if deger else 0.0)
        if tutulan is not None:                  # 17.12 (paket160): 2x2 deneyi icin kapanista tutulan hisseler; NAV DEGISMEZ
            tutulan.append(sorted(poz))
        nakit *= 1 + gf.iat[i]
        # 4) bugunun alarmlari -> yarinin acilisi
        for sembol, sinyal in gune.get(str(takvim[i].date()), ()):
            if sinyal in CIKIS and sembol in poz:
                if sinyal == "POZ_AZALT":
                    if olaylar is not None:
                        olaylar.append((str(takvim[i].date()), sembol))
                    if poz_azalt == "koru":
                        continue
                    if poz_azalt == "yari":
                        if not poz[sembol].get("yarilandi"):
                            bekleyen_yari.add(sembol)
                        continue
                bekleyen_cikis.setdefault(sembol, sinyal)
            elif sinyal in GIRIS and sembol not in poz and all(sembol != s for s, _ in bekleyen_giris):
                bekleyen_giris.append((sembol, sinyal))
    return pd.Series(nav, index=takvim[bas:son + 1]), pd.DataFrame(islem)


def plasebo_alarm(alarm, evren, rng, sadece_al=False):
    """02.12 (paket66): giris alarmlarinin sembolu evrenden duzgun dagilimli rastgele secilir; gun, saat, tur
    (dolayisiyla boyut) ve karar ayni kalir. Cikis alarmlari gercek sembolleriyle aynen kalir (rastgele portfoyde
    o hisse varsa uygulanir). Boylece plasebo, alarm portfoyuyle ayni yatirim oranini, ayni boyut/sinir/cikis
    kurallarini ve ayni nakit getirisini tasir; fark yalniz hisse secimidir."""
    a = alarm[alarm["sembol"].isin(evren)].copy()
    if sadece_al:
        a = a[~a["sinyal"].isin(GIRIS) | a["karar"].fillna("").isin(AL_KARAR)]
    m = a["sinyal"].isin(GIRIS).values
    if m.any():
        a.loc[m, "sembol"] = rng.choice(np.asarray(evren), size=int(m.sum()))
    return a


def plasebo(alarm, C, O, takvim, gf, bas, son, sektor, gercek_nav, sadece_al=False, n=PLASEBO_SIM, tohum=PLASEBO_TOHUM):
    """Plasebo dagilimi: n simulasyonun toplam getirisi (%). p = plasebo toplam getirisi >= gercek olanlarin orani."""
    rng = np.random.default_rng(tohum)
    evren = list(C.columns)
    top = []
    for _ in range(n):
        nav, _ = p2(plasebo_alarm(alarm, evren, rng, sadece_al), C, O, takvim, gf, bas, son, sektor, False)
        top.append((nav.iat[-1] / nav.iat[0] - 1) * 100)
    top = np.array(top)
    g = (gercek_nav.iat[-1] / gercek_nav.iat[0] - 1) * 100
    return {"n": n, "tohum": tohum, "gercek_toplam_pct": round(float(g), 3),
            "plasebo_medyan_pct": round(float(np.median(top)), 3),
            "plasebo_p5_pct": round(float(np.percentile(top, 5)), 3), "plasebo_p95_pct": round(float(np.percentile(top, 95)), 3),
            "p": round(float((top >= g).mean()), 4)}


def p3(secimler, C, O, takvim, gf, bas, son):
    """02.12 (paket66): P3 faktor portfoyu. secimler: [{"fiyat_tarihi", "secilen", "agirlik_hisse_basi"}] (faktor_portfoy.py
    kaydi; her biri o gun bilinen veriyle). Kayit gununden sonraki ilk islem gunu ACILISINDA hedef agirliklara dengelenir
    (yalniz degisen kisim icin maliyet). Kalan nakit politika faizi kazanir."""
    faiz_kontrol(gf, bas, son)
    hedefler = {}
    for k in secimler:
        j = int(takvim.searchsorted(pd.Timestamp(k["fiyat_tarihi"]), side="right"))
        if j < len(takvim):
            hedefler[j] = {s: float(k["agirlik_hisse_basi"]) for s in k["secilen"]}
    nakit, adet, nav, devir = 1.0, {}, [], 0.0
    son_fiyat = {}     # 02.12 (paket70): fiyati olmayan gun (tatil/kesinti, ör. 09-12.04.2024, 08-14.02.2023) son bilinen kapanisla degerlenir
    for s_ in {s for k in secimler for s in k["secilen"]}:
        if s_ in C:
            onceki = C[s_].iloc[:bas + 1].dropna()
            if len(onceki):
                son_fiyat[s_] = float(onceki.iat[-1])
    for i in range(bas, son + 1):
        if i in hedefler:
            fiy = {s: O[s].iat[i] if s in O and np.isfinite(O[s].iat[i]) else son_fiyat.get(s, np.nan)
                   for s in set(adet) | set(hedefler[i])}
            deger = nakit + sum(a * fiy[s] for s, a in adet.items() if np.isfinite(fiy[s]))
            for s in set(adet) | set(hedefler[i]):
                if not np.isfinite(fiy[s]) or fiy[s] <= 0:
                    continue
                hedef_tutar = hedefler[i].get(s, 0.0) * deger
                fark = hedef_tutar - adet.get(s, 0.0) * fiy[s]
                nakit -= fark + abs(fark) * YON_MALIYET
                devir += abs(fark) / deger
                adet[s] = hedef_tutar / fiy[s]
            adet = {s: a for s, a in adet.items() if a > 0}
        for s in adet:
            if np.isfinite(C[s].iat[i]):
                son_fiyat[s] = float(C[s].iat[i])
        deger = nakit + sum(a * son_fiyat.get(s, 0.0) for s, a in adet.items())
        nav.append(deger)
        nakit *= 1 + gf.iat[i]
    return pd.Series(nav, index=takvim[bas:son + 1]), round(devir, 3)


def p3_plasebo_secim(secimler, evren, sektor, rng):
    """Her kayit icin ayni sayida hisse evrenden rastgele; ayni sektor (en fazla 2) ve Banka+Holding (en fazla 4) siniri."""
    out = []
    for k in secimler:
        n, sec, say, bh = len(k["secilen"]), [], {}, 0
        for s in rng.permutation(evren):
            if len(sec) >= n:
                break
            sk = sektor.get(s, "_" + s)
            if say.get(sk, 0) >= 2 or (sk in ("Banka", "Holding") and bh >= 4):
                continue
            sec.append(s); say[sk] = say.get(sk, 0) + 1; bh += sk in ("Banka", "Holding")
        out.append({**k, "secilen": sec})
    return out


def p3_plasebo(secimler, C, O, takvim, gf, bas, son, sektor, gercek_nav, n=PLASEBO_SIM, tohum=PLASEBO_TOHUM):
    rng = np.random.default_rng(tohum + 3)
    evren = [s for s in C.columns if s != "XU030"]
    top = []
    for _ in range(n):
        nav, _ = p3(p3_plasebo_secim(secimler, evren, sektor, rng), C, O, takvim, gf, bas, son)
        top.append((nav.iat[-1] / nav.iat[0] - 1) * 100)
    top = np.array(top)
    g = (gercek_nav.iat[-1] / gercek_nav.iat[0] - 1) * 100
    return {"n": n, "tohum": tohum + 3, "gercek_toplam_pct": round(float(g), 3),
            "plasebo_medyan_pct": round(float(np.median(top)), 3),
            "plasebo_p5_pct": round(float(np.percentile(top, 5)), 3), "plasebo_p95_pct": round(float(np.percentile(top, 95)), 3),
            "p": round(float((top >= g).mean()), 4)}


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
    if islem is not None and len(islem) and "getiri_pct" not in islem:   # 03.12 (paket71): P3 kayitlari dengeleme listesidir
        out["dengeleme"] = len(islem)
    elif islem is not None and len(islem):
        out.update({"islem": len(islem), "isabet_pct": round((islem["getiri_pct"] > 0).mean() * 100, 1),
                    "ort_islem_pct": round(islem["getiri_pct"].mean(), 3)})
    return out


def nw_t(x, lag=10):
    from h_testleri import newey_west
    return newey_west(list(x), lag)


def ardisik_durum(p2nav, p1nav, pl=None, kol=None):
    """15.12 (paket134): ON_KAYIT_ARDISIK.md grup-ardisik karar (P2 plani: 40/60/80/100/120 gun, alfa 0,05).
    Erken gecis icin kosul 1, 2 ve 4 o bakista saglanmali. Onaysizken bilgi."""
    import ardisik_karar as ak
    n = len(p2nav) - 1
    fark = (p2nav.pct_change() - p1nav.pct_change()).dropna() * 100
    t = (nw_t(fark.values) or {}) if len(fark) > 12 else {}
    z = t.get("t")
    ek = False
    if n >= 20:
        a, b = olcu(p2nav), olcu(p1nav)
        ek = (a["toplam_pct"] > b["toplam_pct"] and a["maks_dusus_pct"] >= b["maks_dusus_pct"] * 1.25
              and bool(pl) and pl.get("p") is not None and pl["p"] < PLASEBO_P)
    # 16.12 (paket152): resmi bakis kaydi kol bazinda (data/ardisik/P2.jsonl, kol=P2a/P2b/...). Atlanan bakis ilk b gunle yeniden kurulur;
    # plasebo onekte hesaplanmadigi icin yeniden kurulan bakista erken gecis verilmez.
    if kol is None:
        return ak.test_karari("P2", z, n, ek_kosul=ek)
    if kol not in ak.P2_KOLLAR:
        # 16.12 (paket157): P5-P8 ON_KAYIT_ARDISIK kapsaminda degil (kendi on kayitlari: ON_KAYIT_TEST_PORTFOYLERI) -> yalniz bilgi, kayit yok
        r = ak.test_karari("P2", z, n, ek_kosul=ek)
        r.update({"onayli": False, "not": "grup-ardisik kapsami disi (yalniz P2a, P2b, P3, P3_E100); bilgi"})
        return r
    gozlem = list(fark.values)

    def _z(o):
        return (nw_t(o) or {}).get("t") if len(o) > 12 else None
    return ak.kayitli_karar("P2", z, n, ek_kosul=ek, kol=kol, gozlem=gozlem, z_fn=_z,
                            ek_fn=lambda o: None, veri_kesimi=str(p2nav.index[-1])[:10],
                            tarihler=[str(d)[:10] for d in fark.index])


def hukum(p2nav, p1nav, pl=None, islem_sayisi=None, kol=None):
    ard = ardisik_durum(p2nav, p1nav, pl, kol)
    if ard.get("onayli") and ard.get("durum") in ("ERKEN_GECTI", "BEYHUDE") and len(p2nav) - 1 < MIN_GUN_HUKUM:
        return {"hukum": "KATKI_VAR (erken)" if ard["durum"] == "ERKEN_GECTI" else "KATKI_YOK (erken, beyhude)",
                "gun": len(p2nav) - 1, "islem": islem_sayisi, "ardisik": ard, "plasebo": pl}
    if len(p2nav) - 1 < MIN_GUN_HUKUM:
        f0 = (p2nav.pct_change() - p1nav.pct_change()).dropna() * 100
        return {"hukum": "BEKLIYOR", "gun": len(p2nav) - 1, "gerekli": MIN_GUN_HUKUM, "bilgi": guc_bilgisi(f0.values), "ardisik": ard}
    a, b = olcu(p2nav), olcu(p1nav)
    fark = (p2nav.pct_change() - p1nav.pct_change()).dropna() * 100
    t = nw_t(fark.values) or {}
    k1 = a["toplam_pct"] > b["toplam_pct"]
    k2 = a["maks_dusus_pct"] >= b["maks_dusus_pct"] * 1.25
    k3 = (t.get("ort") or 0) > 0 and (t.get("t") or 0) > T_ESIK
    k4 = bool(pl) and pl.get("p") is not None and pl["p"] < PLASEBO_P      # 02.12 (paket66): alarm secimi rastgeleden iyi mi
    not_ = "VERI YETERSIZ: 30'dan az islem" if islem_sayisi is not None and islem_sayisi < 30 else None
    if ard.get("onayli"):                                             # 15.12: son bakista ardisik esik (1,75) sabit esigin (1,65) yerine
        k3 = (t.get("ort") or 0) > 0 and (t.get("t") or 0) >= ard.get("esik", T_ESIK)
    return {"not": not_, "islem": islem_sayisi, "ardisik": ard, "hukum": "KATKI_VAR" if (k1 and k2 and k3 and k4) else "KATKI_YOK",
            "kosullar": {"getiri": k1, "dusus": k2, "t": k3, "plasebo": k4}, "gunluk_fark": t, "plasebo": pl,
            "bilgi": guc_bilgisi(fark.values, t)}


AILE_Z = 2.50            # 09.12 (paket99, Asama 2 P1/P2): 8 P2 varyanti icin aile ici Bonferroni esdegeri (tek yonlu %5)
EKONOMIK_FARK_YILLIK = 5.0   # yillik puan; "fark yok" demek icin GA bu bandin icinde kalmali (bilgi tanimi, hukmu degistirmez)


def guc_bilgisi(fark_pct, t=None, rng=None, blok=5, n_boot=2000):
    """09.12 (paket99): BILGI satirlari - hukmu DEGISTIRMEZ (ON_KAYIT_PORTFOY_KIYAS onayli; esik T_ESIK 1,65 kalir).
    - aile esigi z 2,50 ile karsilastirma
    - en kucuk saptanabilir etki (MDE, %80 guc, tek yonlu %5): yillik puan ve yaklasik yillik Sharpe farki
    - haftalik blok bootstrap %95 GA (yillik puan)
    - olcum durumu: GA tamamen +-5 puan bandindaysa FARK_YOK, banddan tasiyorsa ve 0'i iceriyorsa OLCULEMEDI, 0'i dislarsa FARK_VAR."""
    x = np.asarray(fark_pct, float)
    x = x[np.isfinite(x)]
    n = len(x)
    if n < 2 * blok:
        return {"durum": "VERI_YOK", "n": n}
    sd = float(x.std(ddof=1))
    mde = (1.645 + 0.842) * sd / np.sqrt(n) * 252
    rng = rng or np.random.default_rng(20261209)
    k = int(np.ceil(n / blok))
    ort = [np.concatenate([x[j:j + blok] for j in rng.integers(0, n - blok + 1, k)])[:n].mean() * 252 for _ in range(n_boot)]
    ga = [round(float(np.quantile(ort, 0.025)), 2), round(float(np.quantile(ort, 0.975)), 2)]
    if ga[0] > 0 or ga[1] < 0:
        durum = "FARK_VAR"
    elif -EKONOMIK_FARK_YILLIK <= ga[0] and ga[1] <= EKONOMIK_FARK_YILLIK:
        durum = "FARK_YOK"
    else:
        durum = "OLCULEMEDI"
    tt = (t or {}).get("t")
    return {"n_gun": n, "aile_esik_z": AILE_Z, "t": tt, "aile_esigini_gecer": bool(tt is not None and tt > AILE_Z),
            "mde_yillik_puan": round(mde, 2), "mde_yillik_sharpe_yaklasik": round((1.645 + 0.842) * np.sqrt(252 / n), 2),
            "blok_bootstrap_ga95_yillik_puan": ga, "olcum_durumu": durum,
            "not": "Bilgi; hukum ON_KAYIT_PORTFOY_KIYAS kosullariyla verilir. OLCULEMEDI = guc yetersiz, 'fark yok' degildir."}


def calistir(xu, C, O, alarm, kararlar, sektor, bas_tarih, son_tarih=None, plasebo_n=PLASEBO_SIM, secimler=None, ek=None, ayristir=False):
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
    pl, kapasite = {}, {}
    for ad, sadece in (("P2a", False), ("P2b", True)):
        red = []
        navs[ad], islemler[ad] = p2(alarm, C, O, takvim, gf, bas, son, sektor, sadece, red=red)
        kapasite[ad] = {"yapilamayan_giris": len(red), "neden": dict(Counter(red))}
        if plasebo_n:
            pl[ad] = plasebo(alarm, C, O, takvim, gf, bas, son, sektor, navs[ad], sadece, n=plasebo_n)
    # 02.12 (paket66): P3 faktor portfoyu - yalniz donem icinde secim kaydi varsa (gecmis donemde kayit yok)
    # 03.12 (paket72): kayit gunu (bas'tan onceki islem gunu) kapanisindaki secim de donem icindedir: ertesi acilista (bas) dengelenir.
    ilk_kayit = str(takvim[max(bas - 1, 0)].date())
    sec = [k for k in (secimler or []) if ilk_kayit <= k["fiyat_tarihi"] and (son_tarih is None or k["fiyat_tarihi"] <= son_tarih)]
    if sec:
        navs["P3"], devir = p3(sec, C, O, takvim, gf, bas, son)
        islemler["P3"] = pd.DataFrame({"dengeleme": [k["fiyat_tarihi"] for k in sec]})
        if plasebo_n:
            pl["P3"] = p3_plasebo(sec, C, O, takvim, gf, bas, son, sektor, navs["P3"], n=plasebo_n)
    # 03.12 (paket71): IKINCIL olcum P3_E100 (BIST 100 evreni; ayri secim kaydi, ayri fiyat paneli)
    # 03.12 (paket74): ek birden cok olabilir (P3_E100, P5-P8); her biri {"ad", "C", "O", "secimler", "sektor"}
    for e in ([ek] if isinstance(ek, dict) else (ek or [])):
        if not e.get("secimler"):
            continue
        ad = e.get("ad", "P3_E100")
        C1, O1 = e["C"].reindex(takvim), e["O"].reindex(takvim)
        sec1 = [k for k in e["secimler"] if ilk_kayit <= k["fiyat_tarihi"] and (son_tarih is None or k["fiyat_tarihi"] <= son_tarih)]
        if sec1:
            navs[ad], _ = p3(sec1, C1, O1, takvim, gf, bas, son)
            islemler[ad] = pd.DataFrame({"dengeleme": [k["fiyat_tarihi"] for k in sec1]})
            if plasebo_n:
                pl[ad] = p3_plasebo(sec1, C1, O1, takvim, gf, bas, son, e["sektor"], navs[ad], n=plasebo_n)
    ayr = None
    if ayristir:                     # 07.12 (paket85): KESIF; hukme girmez
        try:
            import sys as _s
            import p2_ayristirma
            ayr = p2_ayristirma.ayristir(_s.modules[__name__], alarm, C, O, xu, takvim, gf, bas, son, sektor)
        except Exception as e:
            ayr = {"hata": f"{type(e).__name__}: {str(e)[:160]}"}
    kt_tablo = None
    try:                             # 11.12 (paket113): karar tablosu (bilgi; hukme girmez)
        import sys as _s
        import p2_karar_tablosu
        kt_tablo = p2_karar_tablosu.tablo(_s.modules[__name__], alarm, C, O, xu, takvim, gf, bas, son, sektor)
    except Exception as e:           # noqa: BLE001
        kt_tablo = {"hata": f"{type(e).__name__}: {str(e)[:160]}"}
    iki = None
    try:                             # 17.12 (paket160): 2x2 secim/zamanlama deneyi (ON_KAYIT_2X2)
        import sys as _s
        import p2_2x2
        iki = p2_2x2.tablo(_s.modules[__name__], alarm, C, O, xu, takvim, gf, bas, son, sektor)
    except Exception as e:           # noqa: BLE001
        iki = {"hata": f"{type(e).__name__}: {str(e)[:160]}"}
    pa = None
    try:                             # 17.12 (paket171): POZ_AZALT golge (koru / yari / cik; bilgi, ON_KAYIT_POZ_AZALT TASLAK)
        import sys as _s
        import poz_azalt_golge
        pa = poz_azalt_golge.tablo(_s.modules[__name__], alarm, C, O, takvim, gf, bas, son, sektor)
    except Exception as e:           # noqa: BLE001
        pa = {"hata": f"{type(e).__name__}: {str(e)[:160]}"}
    return {"hedef_vol": round(hedef, 4), "navs": navs, "islemler": islemler, "plasebo": pl, "ayristirma": ayr, "kapasite": kapasite,
            "karar_tablosu": kt_tablo, "iki_iki": iki, "poz_azalt": pa,
            "olcu": {k: olcu(v, islem=islemler.get(k)) for k, v in navs.items()}}


def alarm_kaynagi(alarm, bas, son):
    """paket170: alarm arsivinin parmak izi ve donem dagilimi (ayni sonuc hangi veriyle uretildi?)."""
    import hashlib
    g = alarm["zaman_utc"].astype(str).str[:10]
    p = alarm[(g >= str(bas)) & (g <= str(son))]
    giris = p["sinyal"].isin(GIRIS)
    return {"dosya": ALARM_CSV, "satir": int(len(alarm)),
            "sha256": hashlib.sha256(open(ALARM_CSV, "rb").read()).hexdigest()[:16] if os.path.exists(ALARM_CSV) else None,
            "donem_satir": int(len(p)), "donem_giris": int(giris.sum()), "donem_cikis": int(p["sinyal"].isin(CIKIS).sum()),
            "aylik": {k: int(v) for k, v in p["zaman_utc"].astype(str).str[:7].value_counts().sort_index().items()},
            "git_sha": os.environ.get("GITHUB_SHA")}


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
    secimler = (json.load(open("data/faktor_portfoy/secim_gecmisi.json", encoding="utf-8")).get("kayitlar")
                if os.path.exists("data/faktor_portfoy/secim_gecmisi.json") else [])
    sonuc = {"uretim_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "on_kayit_sha256": sha,
             "git_sha": os.environ.get("GITHUB_SHA"), "kayit_tarihi": kt, "fiyat_hatasi": hata}
    import sonuc_meta as sm      # 04.12 (paket80)
    sonuc["meta"] = sm.meta_guvenli(fiyat_paneller=(C, xu[["Close"]]), aile="PORTFOY_KIYAS", evren="32 hisse + XU030",
                                    eksik=sm.eksik_orani(C))
    A = calistir(xu, C, O, alarm, kararlar, sektor, ASAMA_A_BAS, kt, ayristir=True)
    # 17.12 (paket170; dis degerlendirme): Asama A sonuclarinin hangi alarm arsivi surumunden geldigi ve islem listesi kaydedilir;
    # sonraki surum farklari (ör. 52 -> 60 islem) islem duzeyinde izlenebilsin.
    sonuc["alarm_kaynagi"] = alarm_kaynagi(alarm, ASAMA_A_BAS, kt)
    if A and A.get("islemler"):
        pd.concat([v.assign(portfoy=k) for k, v in A["islemler"].items() if len(v) and "sembol" in v.columns] or [pd.DataFrame()]).to_csv(
            f"{CIKTI}/islemler_asamaA.csv", index=False)
    sonuc["asama_A"] = {"bas": ASAMA_A_BAS, "son": kt, "hedef_vol": A and A["hedef_vol"], "olcu": A and A["olcu"],
                        "plasebo": A and A["plasebo"], "karar_tablosu": A and A.get("karar_tablosu"), "iki_iki": A and A.get("iki_iki"), "poz_azalt": A and A.get("poz_azalt"),
                        "not": "Betimleyici; hukum verilmez (alarm karnesi bu donemi gordu)."}
    B = None
    ek = []
    yol100 = "data/faktor_portfoy/secim_gecmisi_e100.json"
    tp_yollar = {k: f"data/test_portfoyleri/secim_gecmisi_{k}.json" for k in ("P5", "P6", "P7", "P8")}
    if kt and (os.path.exists(yol100) or any(os.path.exists(y) for y in tp_yollar.values())):
        from geriye_p3 import BANKALAR
        from h4_bilanco_surprizi import SEKTOR100
        sem100 = [l.strip().split()[0] for l in open("config/bist100_uyeler.txt", encoding="utf-8")
                  if l.strip() and not l.lstrip().startswith("#")]
        C1, O1, _, h1 = panel_kur(sem100, {}, adj=False)
        sonuc["fiyat_hatasi_e100"] = h1
        if os.path.exists(yol100):       # 03.12 (paket71): ikincil olcum BIST 100
            ek.append({"ad": "P3_E100", "C": C1, "O": O1, "secimler": json.load(open(yol100, encoding="utf-8")).get("kayitlar") or [],
                       "sektor": {x: sektor.get(x, "Banka" if x in BANKALAR else "_" + x) for x in sem100}})
        for k, y in tp_yollar.items():    # 03.12 (paket74): test portfoyleri (ON_KAYIT_TEST_PORTFOYLERI.md)
            if os.path.exists(y):
                ek.append({"ad": k, "C": C1, "O": O1, "secimler": json.load(open(y, encoding="utf-8")).get("kayitlar") or [],
                           "sektor": {x: SEKTOR100.get(x, "_" + x) for x in sem100}})
    if kt:
        B = calistir(xu, C, O, alarm, kararlar, sektor, (pd.Timestamp(kt) + pd.Timedelta(days=1)).date().isoformat(),
                     secimler=secimler, ek=ek, ayristir=True)
    for X in (A, B):                         # 17.12 (paket171b): JSON'a girmeyen ic alanlar; ileri donemde POZ_AZALT hukmu
        pa = (X or {}).get("poz_azalt")
        if pa and "hata" not in pa:
            navs_pa, tum = pa.pop("_navs", None), pa.get("_tum_olaylar")
            if X is B and navs_pa is not None:
                import poz_azalt_golge as _pg
                from arastirma_defteri import durum_onay_tarihi
                pa["hukum"] = _pg.sabitle(_pg.hukum(pa, navs_pa, bool(durum_onay_tarihi("ON_KAYIT_POZ_AZALT.md"))),
                                          f"{CIKTI}/poz_azalt_hukum.json")
            pa.pop("_tum_olaylar", None)
            pa["olay_sayisi_tum"] = len(tum or [])
    if B:
        sonuc["asama_B"] = {"olcu": B["olcu"], "plasebo": B["plasebo"], "kapasite": B.get("kapasite"), "karar_tablosu": B.get("karar_tablosu"),
                            "iki_iki": B.get("iki_iki"), "poz_azalt": B.get("poz_azalt"),
                            "hukum": {k: hukum(B["navs"][k], B["navs"]["P1"], B["plasebo"].get(k), None if k[:2] in ("P3", "P5", "P6", "P7", "P8") else len(B["islemler"][k]), kol=k) for k in ("P2a", "P2b", "P3", "P3_E100", "P5", "P6", "P7", "P8") if k in B["navs"]}}
        pd.DataFrame(B["navs"]).to_csv(f"{CIKTI}/nav.csv")
        pd.concat([v.assign(portfoy=k) for k, v in B["islemler"].items() if len(v)] or [pd.DataFrame()]).to_csv(
            f"{CIKTI}/islemler.csv", index=False)
    else:
        sonuc["asama_B"] = {"hukum": "BASLAMADI", "not": "kayit tarihi yok ya da ileri donemde islem gunu yok",
                            "olgun_seans": 0, "gereken_seans": MIN_GUN_HUKUM, "kayit_tarihi": kt}
        if A:
            pd.DataFrame(A["navs"]).to_csv(f"{CIKTI}/nav.csv")
    json.dump(sonuc, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    kyol = f"{CIKTI}/deneme_kaydi.json"
    kayit = json.load(open(kyol, encoding="utf-8")) if os.path.exists(kyol) else {"denemeler": []}
    kayit["denemeler"].append({"zaman_utc": sonuc["uretim_utc"], "on_kayit_sha256": sha, "git_sha": sonuc["git_sha"],
                               "evren_turu": "ILERI",          # 11.12 paket120: kural 13 kayit duzeyi (Asama B ileri olcum)
                               "asama_B": {k: v.get("hukum") for k, v in (sonuc["asama_B"].get("hukum") or {}).items()}
                               if isinstance(sonuc["asama_B"].get("hukum"), dict) else sonuc["asama_B"].get("hukum")})
    json.dump(kayit, open(kyol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Portfoy kiyasi: XU030 + risk kurali <-> alarm sistemi", "",
         f"Uretim {sonuc['uretim_utc'][:16]} UTC | on kayit `{sha[:16]}` | kayit tarihi {kt}", "",
         "Salt olcum, tavsiye degildir, emir uretmez. Kurallar ON_KAYIT_PORTFOY_KIYAS.md'de.", ""]
    ak_ = sonuc.get("alarm_kaynagi") or {}
    if ak_:
        L += [f"Alarm arsivi (Asama A donemi): {ak_.get('donem_satir')} olay ({ak_.get('donem_giris')} giris, {ak_.get('donem_cikis')} cikis); "
              f"aylik {ak_.get('aylik')}; dosya {ak_.get('satir')} satir, sha256 `{ak_.get('sha256')}`. Asama A islemleri: islemler_asamaA.csv. "
              "Surumler arasi islem farki: p2a_fark.md (elle calisan 'P2a surum farki' is akisi).", ""]
    for ad, X in (("Asama A (gecmis, betimleyici)", A), ("Asama B (ileri, baglayici)", B)):
        L += [f"## {ad}", ""]
        if not X:
            L += ([f"- Ileri donem kayit tarihi {kt}; olgun seans 0/{MIN_GUN_HUKUM} (fiyat verisi henuz ileri gune ulasmadi)", ""]
                  if X is B and kt else ["- (yok)", ""])
            continue
        # 11.12 (paket120; kurul P1): seans ve islem sayisi onde; KISA_ORNEK seanstan az ornekte yilliklandirilmis olculer gosterilmez
        L += ["| Portfoy | Seans | Islem | Toplam % | Maks dusus % | Yillik % | Vol % | CVaR5 % | Getiri/vol | Isabet % |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for k, o in X["olcu"].items():
            kisa = (o.get("gun") or 0) < KISA_ORNEK
            yz = (lambda x: f"(n<{KISA_ORNEK})") if kisa else (lambda x: x)
            L.append(f"| {k} | {o.get('gun')} | {o.get('islem', '-')} | {o.get('toplam_pct')} | {o.get('maks_dusus_pct')} | "
                     f"{yz(o.get('yillik_pct'))} | {yz(o.get('yillik_vol_pct'))} | {yz(o.get('cvar5_pct'))} | {yz(o.get('getiri_vol'))} | "
                     f"{o.get('isabet_pct', '-')} |")
        L.append("")
        for k, v in (X.get("plasebo") or {}).items():
            L.append(f"- Plasebo {k}: gercek %{v['gercek_toplam_pct']} | plasebo medyan %{v['plasebo_medyan_pct']} "
                     f"(%5-%95: {v['plasebo_p5_pct']} / {v['plasebo_p95_pct']}) | p={v['p']} (n={v['n']})")
        L.append("")
        kt_x = X.get("karar_tablosu")
        if kt_x and "hata" not in kt_x:
            import p2_karar_tablosu
            L += p2_karar_tablosu.md(kt_x, gecmis=X is A)
        elif kt_x:
            L += [f"- Karar tablosu hesaplanamadi: {kt_x['hata']}", ""]
        ii = X.get("iki_iki")                   # 17.12 (paket160)
        if ii and "hata" not in ii:
            import p2_2x2
            L += p2_2x2.md(ii, gecmis=X is A)
        elif ii:
            L += [f"- 2x2 tablosu hesaplanamadi: {ii['hata']}", ""]
        pa = X.get("poz_azalt")                 # 17.12 (paket171)
        if pa and "hata" not in pa:
            import poz_azalt_golge
            L += poz_azalt_golge.md(pa, "Asama A, gecmis" if X is A else "Asama B, ileri")
        elif pa:
            L += [f"- POZ_AZALT golge tablosu hesaplanamadi: {pa['hata']}", ""]
    if B:
        L += ["## Hukum (Asama B)", ""] + [f"- {k}: **{v['hukum']}** {json.dumps({x: y for x, y in v.items() if x != 'hukum'}, ensure_ascii=False)}"
                                          for k, v in sonuc["asama_B"]["hukum"].items()]
        # 09.12 (paket99): bilgi satirlari (hukmu degistirmez) - aile esigi, MDE, blok bootstrap GA, olculemedi/fark yok, kapasite
        L += ["", "### Bilgi (hukmu degistirmez; 09.12 paket99)", ""]
        for k, v in sonuc["asama_B"]["hukum"].items():
            bi = v.get("bilgi") or {}
            if bi.get("n_gun"):
                L.append(f"- {k}: olcum {bi['olcum_durumu']} | t {bi.get('t')} (aile esigi z {bi['aile_esik_z']}: {'gecer' if bi['aile_esigini_gecer'] else 'gecmez'}) | "
                         f"MDE yillik {bi['mde_yillik_puan']} puan (~Sharpe {bi['mde_yillik_sharpe_yaklasik']}) | blok bootstrap GA95 {bi['blok_bootstrap_ga95_yillik_puan']} puan")
        for k, v in (sonuc["asama_B"].get("kapasite") or {}).items():
            L.append(f"- {k} kapasite/sinir yuzunden yapilamayan giris: {v['yapilamayan_giris']} {v['neden']}")
    # 07.12 (paket85): P2 getiri ayristirmasi (KESIF; sonuc.json'daki hukum alanlarina girmez, ayri dosya)
    try:
        import p2_ayristirma
        AY = {"uretim_utc": sonuc["uretim_utc"], "not": "Kesif; ON_KAYIT_PORTFOY_KIYAS hukmune girmez.",
              "asama_A": (A or {}).get("ayristirma"), "asama_B": (B or {}).get("ayristirma")}
        json.dump(AY, open(f"{CIKTI}/ayristirma.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
        ML = ["# P2 getiri ayristirmasi (kesif)", ""]
        for ad, k in (("Asama A (gecmis)", "asama_A"), ("Asama B (ileri)", "asama_B")):
            v = AY[k]
            ML += (p2_ayristirma.md(v, ad) if v and "hata" not in v else [f"## {ad}", "", f"- {v.get('hata') if v else '(yok)'}", ""])
        open(f"{CIKTI}/ayristirma.md", "w", encoding="utf-8").write("\n".join(ML + ["Gozlem amaclidir, tavsiye degildir.", ""]))
    except Exception as e:
        print(f"UYARI: ayristirma yazilamadi: {e}")
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
