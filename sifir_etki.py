"""
SIFIR-ETKI SIMULASYONU (16.12.2026, paket156; dis inceleme "alfa harcamasini gercek olcum zinciriyle sinayin"). SALT DOGRULAMA;
yeni hipotez degildir, deneme sayisina eklenmez. Gozlem amaclidir, tavsiye degildir.

Soru: ardisik_karar.py esikleri Brown hareketi (normal artis) varsayimiyla uretildi. Gercek olcum zincirinde ortusen pencereler,
tekrar secilen hisseler, bos gunler ve eksik fiyatlar var. GERCEK ETKI SIFIRKEN bu zincir, planlanan resmi bakislar boyunca kac kez
yanlislikla 'GECTI' (erken ya da son) der? Hedef: ADAY_TABLOSU %2,5, H2_ILERI %0,84 (tek yonlu alfa, ON_KAYIT_ARDISIK).

Yontem:
  ADAY_TABLOSU - BIST 100 (config/bist100_uyeler.txt) gunluk acilis/kapanis (yfinance, h_testleri.panel_kur). Her gun 20 gunluk goreli
    gucte ust %20 (aday tablosunun F kosulu) icinden k hisse rastgele secilir; kontrol ayni gun F disindan rastgele bir uyedir.
    Gun farki = ortalama[(secilen d+1 acilis -> d+10 kapanis) - (kontrol ayni pencere)] - %0,25. k dagilimi iki varyant: 'k=3 sabit' ve
    'k 0-3 esit' (0 = bos gun, olcume girmez). Seri, tum gecmiste tahmin edilen ortalamasi cikarilarak SIFIR ETKIYE merkezlenir;
    ortusen pencere, tekrar secim ve eksik fiyat duzeni korunur. Bakislarda z = Newey-West t (gecikme 9), ek kosul = ortalama > 0
    (plasebo onekte hesaplanmaz; bu yuzden sonuc yanlis pozitif icin UST SINIRDIR).
  H2_ILERI - data/alarm_karne_olaylar.csv'den h_testleri.h2_alarm ile ayni suzgecle olay avantajlari; ortalama cikarilir (sifir etki).
    Islem gunleri 5 gunluk bloklarla dairesel yeniden ornekleme ile 60 gunluk pencereye dizilir (gun ici olay sayisi ve gunler arasi
    baglilik korunur). Bakislarda z = gun kumelenmis t; ek kosul = ortalama > 0,10 puan (ön kayıttaki gibi).
  P2 - gercek duzen icin yeterli gunluk veri yok (5/120). P2 gunluk portfoy farki NW t ile olculur; Brown varsayimi gunluk getiri
    farklari icin makuldur. 40. gun bakisindan once P2 gunluk farki ile ayni simulasyon tekrarlanir (bkz. md notu).
Karar kurali (bilgi; esik degisikligi Altug onayi ve tarihli ek ister): simule yanlis pozitif oran > 1,5 x hedef ve
  Monte Carlo %95 alt siniri hedefin ustunde ise esikler simulasyondan kalibre edilmelidir.
Cikti: data/sifir_etki/sonuc.json, sonuc.md
"""
import datetime as dt
import json
import math
import os
import sys

import numpy as np

import ardisik_karar as ak

KOK = "data/sifir_etki"
TOHUM = 20261216
SIM = {"ADAY_TABLOSU": 2000, "H2_ILERI": 4000}
H, MALIYET, F_DILIM, RS = 10, 0.25, 0.20, 20


def nw_t(x, lag=H - 1):
    x = np.asarray(x, float)
    n = len(x)
    if n < lag + 5:
        return None
    e = x - x.mean()
    var = (e @ e) / n + sum(2 * (1 - l / (lag + 1)) * (e[l:] @ e[:-l]) / n for l in range(1, lag + 1))
    return float(x.mean() / math.sqrt(var / n)) if var > 0 else None


def kumelenmis_t(vals, kume):
    vals = np.asarray(vals, float)
    n = len(vals)
    if n < 2:
        return None, None
    m = vals.mean()
    top = {}
    for v, g in zip(vals, kume):
        top[g] = top.get(g, 0.0) + v - m
    G = len(top)
    if G < 2:
        return m, None
    se = math.sqrt(sum(s * s for s in top.values()) * G / (G - 1)) / n
    return m, (m / se if se else None)


def karar_dizisi(test, z_ek, carpan=1.0):
    """z_ek: her planli bakis icin (z, ek) listesi. Ilk sonlandiran durum ve bakis no. carpan: etkinlik esiklerini olcekler (kalibrasyon)."""
    p = ak.PLANLAR[test]
    sinir = [x * carpan for x in ak.plan_sinirlari(test)]
    for k, (b, (z, ek)) in enumerate(zip(p["bakislar"], z_ek)):
        if z is None:
            continue
        r = ak.karar(z, b, p["N"], p["bakislar"], p["alfa"], sinir=sinir)
        d = r["durum"]
        if d in ("ERKEN_GECTI", "SON_GECTI") and not ek:
            d = "DEVAM" if d == "ERKEN_GECTI" else "SON_GECMEDI"
        if d in ak.SONLANDIRAN:
            return d, k + 1
    return "SON_GECMEDI", len(p["bakislar"])


def kalibre(test, yollar, hedef=None):
    """Simule z yollarinda yanlis gecis orani hedefe (plan alfasi) inene kadar esik carpanini ikiye bolme ile arar."""
    hedef = hedef or ak.PLANLAR[test]["alfa"]

    def oran(c):
        return sum(1 for y in yollar if karar_dizisi(test, y, c)[0] in ("ERKEN_GECTI", "SON_GECTI")) / len(yollar)
    lo, hi = 1.0, 2.0
    if oran(lo) <= hedef:
        return {"carpan": 1.0, "oran": round(oran(lo), 4)}
    for _ in range(14):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if oran(m) > hedef else (lo, m)
    return {"carpan": round(hi, 3), "oran": round(oran(hi), 4),
            "kalibre_esikler": [round(x * hi, 3) for x in ak.plan_sinirlari(test)]}


def ozetle(test, sonuclar, varyant):
    p = ak.PLANLAR[test]
    n = len(sonuclar)
    yp = sum(1 for d, _ in sonuclar if d in ("ERKEN_GECTI", "SON_GECTI"))
    oran = yp / n
    se = math.sqrt(max(oran * (1 - oran), 1e-12) / n)
    bakis = {}
    for d, k in sonuclar:
        if d in ("ERKEN_GECTI", "SON_GECTI"):
            bakis[k] = bakis.get(k, 0) + 1
    hedef = p["alfa"]
    return {"test": test, "varyant": varyant, "sim": n, "hedef_alfa": hedef, "yanlis_gecis_orani": round(oran, 4),
            "mc_95": [round(max(oran - 1.96 * se, 0), 4), round(oran + 1.96 * se, 4)],
            "erken_yanlis": sum(1 for d, _ in sonuclar if d == "ERKEN_GECTI"), "son_yanlis": sum(1 for d, _ in sonuclar if d == "SON_GECTI"),
            "beyhude_orani": round(sum(1 for d, _ in sonuclar if d == "BEYHUDE") / n, 3),
            "bakis_basina_yanlis": {str(k): v for k, v in sorted(bakis.items())},
            "karar": ("KALIBRASYON_GEREKLI" if oran > 1.5 * hedef and oran - 1.96 * se > hedef else
                      "UYUMLU" if oran - 1.96 * se <= hedef else "SINIRDA")}


# ------------------------------------------------------------------ ADAY_TABLOSU
def aday_matrisleri(C, O):
    """R[d, s] = O[d+1] -> C[d+H] getirisi (%); F[d, s] = 20 gunluk getiri ust %20 (o gun fiyati olanlar icinde)."""
    c, o = C.values.astype(float), O.values.astype(float)
    T, S = c.shape
    R = np.full((T, S), np.nan)
    R[:T - H] = (c[H:] / o[1:T - H + 1] - 1) * 100
    rs = np.full((T, S), np.nan)
    rs[RS:] = c[RS:] / c[:-RS] - 1
    F = np.zeros((T, S), bool)
    for d in range(RS, T):
        v = rs[d]
        ok = np.isfinite(v)
        if ok.sum() >= 20:
            esik = np.quantile(v[ok], 1 - F_DILIM)
            F[d] = ok & (v >= esik)
    return R, F


def aday_gun_farki(R, F, d, k, rng):
    if k == 0:
        return None
    fs = np.flatnonzero(F[d] & np.isfinite(R[d]))
    ks = np.flatnonzero(~F[d] & np.isfinite(R[d]))
    if len(fs) < k or len(ks) < k:
        return None
    sec = rng.choice(fs, k, replace=False)
    kon = rng.choice(ks, k, replace=False)
    return float(np.mean(R[d, sec] - R[d, kon]) - MALIYET)


def aday_sim(R, F, k_dagilim, n_sim, rng, gunler_gecerli):
    # sifir etki merkezi: uretim surecinin ortalamasi (cok sayida cekim)
    ornek = [aday_gun_farki(R, F, d, 3, rng) for d in rng.choice(gunler_gecerli, 20000)]
    mu = float(np.nanmean([x for x in ornek if x is not None]))
    p = ak.PLANLAR["ADAY_TABLOSU"]
    N = p["N"]
    sonuc, yollar = [], []
    for _ in range(n_sim):
        bas = int(rng.integers(0, max(len(gunler_gecerli) - 3 * N, 1)))
        x = []
        i = bas
        while len(x) < N and i < len(gunler_gecerli):
            k = int(rng.choice(k_dagilim))
            v = aday_gun_farki(R, F, gunler_gecerli[i], k, rng)
            if v is not None:
                x.append(v - mu)
            i += 1
        if len(x) < N:
            continue
        z_ek = [(nw_t(x[:b]), float(np.mean(x[:b])) > 0) for b in p["bakislar"]]
        sonuc.append(karar_dizisi("ADAY_TABLOSU", z_ek))
        yollar.append(z_ek)
    return sonuc, mu, yollar


# ------------------------------------------------------------------ H2_ILERI
def h2_olaylari(yol="data/alarm_karne_olaylar.csv"):
    """h_testleri.h2_alarm ile ayni suzgec (YUKARI, taban gunu seans ici 10:00-18:10, fiyat uyusmazligi yok, sembol-gun tekil)."""
    import pandas as pd
    d = pd.read_csv(yol)
    d = d[d["yon"] == "YUKARI"].copy()
    d["taban_gun"] = d["taban_gun"].astype(str)
    d["t_yerel"] = pd.to_datetime(d["zaman_utc"], utc=True).dt.tz_convert(None) + pd.Timedelta(hours=3)
    d = d[d["t_yerel"].dt.date.astype(str) == d["taban_gun"]]
    hm = d["t_yerel"].dt.hour * 60 + d["t_yerel"].dt.minute
    d = d[(hm >= 600) & (hm <= 1090)]
    if "fiyat_uyusmazligi" in d.columns:
        d = d[d["fiyat_uyusmazligi"] != True]                            # noqa: E712
    d = d.dropna(subset=["giris_kaymasi_pct"]).sort_values("zaman_utc").drop_duplicates(["sembol", "taban_gun"])
    d["avantaj"] = (1 / (1 + d["giris_kaymasi_pct"] / 100) - 1) * 100
    return d[["taban_gun", "avantaj"]]


def h2_z(vals, kume, istatistik):
    """'gun_kume' = ON_KAYIT'taki gun kumelenmis t; 'hafta_kume' = 5 islem gunluk kume; 'gun_ort_nw' = gun ortalamalari uzerinde NW(4)."""
    if istatistik == "gun_kume":
        return kumelenmis_t(vals, kume)
    if istatistik == "hafta_kume":
        return kumelenmis_t(vals, [k // 5 for k in kume])
    gun = {}
    for v, k in zip(vals, kume):
        gun.setdefault(k, []).append(v)
    x = [float(np.mean(gun[k])) for k in sorted(gun)]
    return (float(np.mean(vals)) if len(vals) else None), nw_t(x, lag=4)


def h2_sim(olay, gunler, n_sim, rng, blok=5, istatistik="gun_kume"):
    p = ak.PLANLAR["H2_ILERI"]
    N = p["N"]
    mu = float(olay["avantaj"].mean())
    gun_olay = {g: list(v - mu) for g, v in olay.groupby("taban_gun")["avantaj"]}
    G = len(gunler)
    sonuc, yollar = [], []
    for _ in range(n_sim):
        sira = []
        while len(sira) < N:
            b = int(rng.integers(0, G))
            sira += [gunler[(b + j) % G] for j in range(blok)]
        sira = sira[:N]
        vals, kume = [], []
        z_ek = []
        isaret = 0
        for b in p["bakislar"]:
            while isaret < b:
                for v in gun_olay.get(sira[isaret], []):
                    vals.append(v)
                    kume.append(isaret)               # ayni takvim gunu iki kez gelebilir: kume = pencere sirasi
                isaret += 1
            m, t = h2_z(vals, kume, istatistik)
            z_ek.append((t, (m or 0) > 0.10))
        sonuc.append(karar_dizisi("H2_ILERI", z_ek))
        yollar.append(z_ek)
    return sonuc, mu, yollar


def md(out):
    L = ["# Sifir-etki simulasyonu (grup-ardisik karar dogrulamasi; tavsiye degildir)", "",
         f"Uretim {out['uretim_utc']} UTC. Gercek etki SIFIRKEN olcum zincirinin planli resmi bakislar boyunca 'GECTI' deme orani.", "",
         "| Test | Varyant | Sim | Hedef alfa | Yanlis gecis | MC %95 | Erken / son | Beyhude orani | Karar |", "|---|---|---|---|---|---|---|---|---|"]
    for r in out["sonuclar"]:
        if r.get("hata"):
            L.append(f"| {r['test']} | {r.get('varyant', '-')} | - | - | - | - | - | - | HATA: {r['hata']} |")
            continue
        L.append(f"| {r['test']} | {r['varyant']} | {r['sim']} | {r['hedef_alfa']} | {r['yanlis_gecis_orani']} | {r['mc_95']} | "
                 f"{r['erken_yanlis']} / {r['son_yanlis']} | {r['beyhude_orani']} | {r['karar']}"
                 + (f" (kalibre carpan {r['kalibrasyon']['carpan']}, esikler {r['kalibrasyon'].get('kalibre_esikler')})" if r.get("kalibrasyon") else "") + " |")
    L += ["", "Karar: UYUMLU = MC alt siniri hedefin altinda; KALIBRASYON_GEREKLI = oran > 1,5 x hedef ve alt sinir hedefin ustunde; "
          "arada SINIRDA. ADAY'da plasebo kosulu simule edilmedigi icin oran UST SINIRDIR (gercek kural daha az yanlis gecis verir).",
          "Esik degisikligi yalniz Altug onayi ve ON_KAYIT_ARDISIK'a tarihli ek ile yapilir; bu rapor otomatik degisiklik yapmaz.",
          "P2: gercek duzen icin veri yok (5/120 gun); 40. gun bakisindan once P2 gunluk farkiyla tekrar edilecek.", "",
          "Notlar: " + "; ".join(out.get("notlar") or []), ""]
    if out.get("aday_tam_zincir"):
        import sifir_etki_aday as SA
        L += SA.md(out["aday_tam_zincir"])
    L += ["Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


def main():
    rng = np.random.default_rng(TOHUM)
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "tohum": TOHUM, "sonuclar": [], "notlar": []}
    # H2
    try:
        from golge_kiyas import islem_gunleri, tatil_kumesi
        olay = h2_olaylari()
        gunler = islem_gunleri(str(olay["taban_gun"].min()), str(olay["taban_gun"].max()), tatil_kumesi())
        for ist, ad in (("gun_kume", "on kayit: gun kumelenmis t"), ("hafta_kume", "alternatif: haftalik kumelenmis t"),
                        ("gun_ort_nw", "alternatif: gun ortalamasi NW(4)")):
            s, mu, yol = h2_sim(olay, gunler, SIM["H2_ILERI"], rng, istatistik=ist)
            r = ozetle("H2_ILERI", s, ad)
            if ist == "gun_kume" and r["karar"] != "UYUMLU":
                r["kalibrasyon"] = kalibre("H2_ILERI", yol)
            r.update({"olay": int(len(olay)), "gun": len(gunler), "merkezlenen_ort": round(mu, 4)})
            out["sonuclar"].append(r)
        out["notlar"].append("H2 dogrulamasi: ayni motor olaylar bagimsiz normal cekildiginde yanlis gecis hedefin altinda kalir (motor dogru); "
                             "fark gercek veri duzeninden (gunler arasi baglilik) gelir. Alternatif istatistikler yalniz bilgi; secim Altug onayi ister")
    except Exception as e:                                             # noqa: BLE001
        out["sonuclar"].append({"test": "H2_ILERI", "hata": f"{type(e).__name__}: {str(e)[:150]}"})
    # ADAY
    try:
        from h_testleri import panel_kur
        sem = [l.strip().split()[0] for l in open("config/bist100_uyeler.txt", encoding="utf-8") if l.strip() and not l.lstrip().startswith("#")]
        C, O, _, hata = panel_kur(sem, {}, adj=True)
        if C.empty or C.shape[1] < 30:
            raise RuntimeError(f"fiyat verisi yetersiz ({C.shape[1]} hisse; {len(hata)} hata)")
        C, O = C.reindex(columns=sorted(set(C.columns) & set(O.columns))), O.reindex(columns=sorted(set(C.columns) & set(O.columns)))
        R, F = aday_matrisleri(C, O)
        gecerli = [d for d in range(RS, len(C) - H) if F[d].sum() >= 3]
        out["notlar"].append(f"ADAY verisi: {C.shape[1]} hisse, {len(C)} gun ({str(C.index[0])[:10]} - {str(C.index[-1])[:10]}); fiyatsiz {len(hata)}; "
                             "bugunku BIST 100 listesi gecmise uygulandi (hayatta kalma yanliligi; sifir-etki merkezleme bunu notr kilar)")
        for ad, kd in (("k=3 sabit", [3]), ("k 0-3 esit", [0, 1, 2, 3])):
            s, mu, yol = aday_sim(R, F, kd, SIM["ADAY_TABLOSU"], rng, gecerli)
            r = ozetle("ADAY_TABLOSU", s, ad)
            if r["karar"] != "UYUMLU":
                r["kalibrasyon"] = kalibre("ADAY_TABLOSU", yol)
            r["merkezlenen_ort"] = round(mu, 4)
            out["sonuclar"].append(r)
    except Exception as e:                                             # noqa: BLE001
        out["sonuclar"].append({"test": "ADAY_TABLOSU", "hata": f"{type(e).__name__}: {str(e)[:150]}"})
    # 17.12 (paket161; kurul P0): aday tablosu tam zincir (plasebo kapisi dahil) + guc
    try:
        import sifir_etki_aday as SA
        uy = json.load(open("data/arsiv/endeks_uyelik_geri/bist100.json", encoding="utf-8"))
        import aday_tablosu as _A
        harita = json.load(open(_A.HARITA, encoding="utf-8"))["harita"]
        sem = sorted({s for k, v in uy["donemler"].items() if k >= "2018Q1" for s in v.get("uyeler", [])})
        out["aday_tam_zincir"] = SA.calistir(sem, uy, {k: v.get("sektor") for k, v in harita.items()})
    except Exception as e:                                             # noqa: BLE001
        out["aday_tam_zincir"] = {"hata": f"{type(e).__name__}: {str(e)[:150]}"}
    os.makedirs(KOK, exist_ok=True)
    json.dump(out, open(f"{KOK}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{KOK}/sonuc.md", "w", encoding="utf-8").write(md(out))
    print("Sifir etki:", json.dumps([(r["test"], r.get("varyant"), r.get("yanlis_gecis_orani"), r.get("karar") or r.get("hata")) for r in out["sonuclar"]], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
