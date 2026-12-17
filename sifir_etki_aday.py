"""
ADAY TABLOSU - TAM ZINCIR SIFIR-ETKI VE GUC SIMULASYONU (17.12.2026, paket161; dis kurul P0 16.12). SALT DOGRULAMA; deneme sayisina
eklenmez. Gozlem amaclidir, tavsiye degildir.

Kurulun istedigi: kalibrasyonda kullanilmamis simulasyonlarda uye evreni, o gun bilinen veri, tekrar eden semboller, eslesmis kontrol,
PLASEBO kapisi ve butun resmi bakislar birlikte; yanlis gecisin yaninda maliyet sonrasi anlamli bir etkiyi yakalama gucu.

Zincir (aday_tablosu.py ile ayni kurallar, gecmise uygulanabilen kismi):
  Evren: o ceyregin BIST 100 uyeleri (data/arsiv/endeks_uyelik_geri/bist100.json); fiyat/hacim yfinance (2018+).
  Secim: o gun bilinen 20 gunluk getiride uyeler icinde ust %20 (F kosulu) icinden k hisse; k dagilimi {0,1,2,3} esit (0 = bos gun).
  Kontrol: ayni sektorde (config harita) 20 gunluk ortalama TL hacmi en yakin uye (aday_tablosu.eslesmis gibi).
  Fark: (secilen - kontrol) d+1 acilis -> d+10 kapanis, x100, - MALIYET; gun degeri = adaylarin ortalamasi.
  Sifir etki: secim farki kendi surec ortalamasiyla merkezlenir; plasebo (havuzdan rastgele ayni sayida hisse, ayni kontrol kurali) kendi
    ortalamasiyla merkezlenir. Guc: merkezlenmis secim farkina delta (puan) eklenir; plasebo degismez.
  Karar: her resmi bakista z = Newey-West t (gecikme 9), ek kosul = ortalama > 0 VE plasebo p < 0,05 (plasebo 400 tekrar; gercek
    kuralda 1000), esikler ardisik_karar plani (onayli ekler dahil). Tohum 20261217 (kalibrasyon tohumundan farkli).
Gecmise uygulanamayan kisimlar (rapora yazilir): T (temel kume), A (canli alarm), risk/celiski vetosu, SPK haric listesi, yayin saati
  (zamaninda varsayilir). Hayatta kalma: ceyrek uyeligi tarihsel; fiyati bulunamayan eski uyeler disarida kalir (sayisi raporlanir).
"""
import json
import math

import numpy as np

import ardisik_karar as ak

TOHUM = 20261217
H, RS, F_DILIM, MALIYET = 10, 20, 0.20, 0.25
YOL, PL_HAVUZ, PL_TEKRAR = 1000, 400, 400
DELTA = [0.0, 0.5, 1.0, 1.5, 2.0]
K_DAGILIM = [0, 1, 2, 3]
BAS = "2018-01-01"


def veri_indir(semboller):
    import pandas as pd
    import yfinance as yf
    O, C, V, hata = {}, {}, {}, []
    for k in semboller:
        try:
            df = yf.Ticker(k + ".IS").history(start=BAS, interval="1d", auto_adjust=True)
            df = df[df["Close"] > 0].dropna(subset=["Close"])
            if len(df) < 60:
                raise ValueError("az veri")
            df.index = pd.to_datetime(df.index).tz_localize(None).normalize()
            O[k], C[k], V[k] = df["Open"], df["Close"], df["Volume"]
        except Exception:                                             # noqa: BLE001
            hata.append(k)
    return pd.DataFrame(O).sort_index(), pd.DataFrame(C).sort_index(), pd.DataFrame(V).sort_index(), hata


def ceyrek(ts):
    return f"{ts.year}Q{(ts.month - 1) // 3 + 1}"


def matrisler(O, C, V, uyelik, sektor):
    """R (d+1 acilis -> d+10 kapanis), uye maskesi, F maskesi, kontrol indeksi, Fk (fark, %)."""
    T, S = C.shape
    o, c, v = O.values.astype(float), C.values.astype(float), V.values.astype(float)
    cols = list(C.columns)
    R = np.full((T, S), np.nan)
    R[:T - H] = c[H:] / o[1:T - H + 1] - 1
    uye = np.zeros((T, S), bool)
    don = uyelik.get("donemler", {})
    for d, ts in enumerate(C.index):
        u = set((don.get(ceyrek(ts)) or {}).get("uyeler", []))
        uye[d] = [s in u for s in cols]
    gecerli = uye & np.isfinite(R) & np.isfinite(c)
    rs = np.full((T, S), np.nan)
    rs[RS:] = c[RS:] / c[:-RS] - 1
    tl = np.nan_to_num(c * v)
    adv = np.full((T, S), np.nan)
    cs = np.cumsum(np.vstack([np.zeros(S), tl]), axis=0)
    adv[19:] = (cs[20:] - cs[:-20]) / 20
    F = np.zeros((T, S), bool)
    for d in range(RS, T):
        m = gecerli[d] & np.isfinite(rs[d])
        if m.sum() >= 20:
            F[d] = m & (rs[d] >= np.quantile(rs[d][m], 1 - F_DILIM))
    sek = np.array([sektor.get(s, "_" + s) for s in cols])
    Fk = np.full((T, S), np.nan)
    # 17.12 (paket162): takvim zamanli olcum icin pozisyon gunluk goreli getirileri (d+1 acilis->kapanis, sonra kapanis->kapanis), %
    gun_r = np.full((T, S), np.nan)
    gun_r[1:] = c[1:] / c[:-1] - 1
    ac_r = c / o - 1
    REL = np.full((T, S, H), np.nan, dtype=np.float32)
    for d in range(RS, T - H):
        m = gecerli[d] & np.isfinite(adv[d]) & (adv[d] > 0)
        idx = np.flatnonzero(m)
        if len(idx) < 20:
            continue
        la = np.log(adv[d, idx])
        for j, s in enumerate(idx):
            ayni = (sek[idx] == sek[s])
            ayni[j] = False
            aday = np.flatnonzero(ayni) if ayni.any() else np.flatnonzero(np.arange(len(idx)) != j)
            kj = aday[np.argmin(np.abs(la[aday] - la[j]))]
            Fk[d, s] = (R[d, s] - R[d, idx[kj]]) * 100 - MALIYET
            k_ = idx[kj]
            gr = np.r_[ac_r[d + 1, s] - ac_r[d + 1, k_], gun_r[d + 2:d + H + 1, s] - gun_r[d + 2:d + H + 1, k_]] * 100
            gr[0] -= MALIYET / 2
            gr[-1] -= MALIYET / 2
            REL[d, s] = np.nan_to_num(gr)
    return {"Fk": Fk, "F": F & np.isfinite(Fk), "havuz": gecerli & np.isfinite(Fk), "REL": REL}


def plasebo_havuzu(M, gunler, rng):
    """Her gun ve k icin PL_HAVUZ rastgele havuz secimi ortalamasi (bir kez uretilir)."""
    out = {}
    for d in gunler:
        h = np.flatnonzero(M["havuz"][d])
        out[d] = {k: np.array([np.mean(M["Fk"][d, rng.choice(h, k, replace=False)]) for _ in range(PL_HAVUZ)]) for k in (1, 2, 3)}
    return out


def nw_t(x, lag=H - 1):
    x = np.asarray(x, float)
    n = len(x)
    if n < lag + 5:
        return None
    e = x - x.mean()
    var = (e @ e) / n + sum(2 * (1 - l / (lag + 1)) * (e[l:] @ e[:-l]) / n for l in range(1, lag + 1))
    return float(x.mean() / math.sqrt(var / n)) if var > 0 else None


def simule(M, gunler, PL, mu_F, mu_H, delta, n_yol, rng, karar_fn):
    p = ak.PLANLAR["ADAY_TABLOSU"]
    N = p["N"]
    sonuc = []
    for _ in range(n_yol):
        i = int(rng.integers(0, len(gunler) - 3 * N))
        x, pl = [], []
        while len(x) < N and i < len(gunler):
            d = gunler[i]
            k = int(rng.choice(K_DAGILIM))
            f = np.flatnonzero(M["F"][d])
            if k and len(f) >= k:
                x.append(float(np.mean(M["Fk"][d, rng.choice(f, k, replace=False)])) - mu_F + delta)
                pl.append(PL[d][k][rng.permutation(PL_HAVUZ)[:PL_TEKRAR]] - mu_H)
            i += 1
        if len(x) < N:
            continue
        PLm = np.array(pl).T                                  # tekrar x gun
        z_ek = []
        for b in p["bakislar"]:
            xb = x[:b]
            ort = float(np.mean(xb))
            pp = float((PLm[:, :b].mean(axis=1) >= ort).mean())
            z_ek.append((nw_t(xb), ort > 0 and pp < 0.05))
        sonuc.append(karar_fn("ADAY_TABLOSU", z_ek))
    return sonuc


def calistir(semboller, uyelik, sektor, n_yol=YOL):
    import sifir_etki as S
    rng = np.random.default_rng(TOHUM)
    O, C, V, hata = veri_indir(semboller)
    O, V = O.reindex(C.index), V.reindex(C.index)
    M = matrisler(O, C, V, uyelik, sektor)
    gunler = [d for d in range(RS, len(C) - H) if M["F"][d].sum() >= 3 and M["havuz"][d].sum() >= 20]
    mu_F = float(np.nanmean(np.where(M["F"], M["Fk"], np.nan)[gunler]))
    mu_H = float(np.nanmean(np.where(M["havuz"], M["Fk"], np.nan)[gunler]))
    PL = plasebo_havuzu(M, gunler, rng)
    out = {"hisse": C.shape[1], "fiyatsiz": len(hata), "gun": len(gunler), "donem": [str(C.index[0])[:10], str(C.index[-1])[:10]],
           "mu_F": round(mu_F, 4), "mu_havuz": round(mu_H, 4), "esikler": ak.plan_sinirlari("ADAY_TABLOSU"),
           "carpan": ak.PLANLAR["ADAY_TABLOSU"].get("carpan"), "sonuc": []}
    for dl in DELTA:
        s = simule(M, gunler, PL, mu_F, mu_H, dl, n_yol, rng, S.karar_dizisi)
        g = sum(1 for d_, _ in s if d_ in ("ERKEN_GECTI", "SON_GECTI")) / len(s)
        se = math.sqrt(max(g * (1 - g), 1e-12) / len(s))
        out["sonuc"].append({"delta_puan": dl, "yol": len(s), "gecis_orani": round(g, 4), "mc_95": [round(max(g - 1.96 * se, 0), 4), round(g + 1.96 * se, 4)],
                             "erken": sum(1 for d_, _ in s if d_ == "ERKEN_GECTI"), "beyhude": round(sum(1 for d_, _ in s if d_ == "BEYHUDE") / len(s), 3)})
    # 17.12 (paket162): takvim zamanli olcum izgarasi (Ek 3 adayi). Merkezleme: pozisyon-gun basina surec ortalamasi.
    F_ = M["F"][gunler]
    H_ = M["havuz"][gunler]
    rel = M["REL"][gunler]
    muF_gun = float(rel[F_].mean())
    muH_gun = float(rel[H_].mean())
    try:
        out["takvim"] = {"mu_F_gun": round(muF_gun, 5), "mu_havuz_gun": round(muH_gun, 5), "lag": TK_LAG,
                         "izgara": takvim_sim(M, gunler, muF_gun, muH_gun, rng)}
    except Exception as e:                                             # noqa: BLE001
        out["takvim"] = {"hata": f"{type(e).__name__}: {str(e)[:150]}"}
    sifir = out["sonuc"][0]
    hedef = ak.PLANLAR["ADAY_TABLOSU"]["alfa"]
    out["karar"] = "UYUMLU" if sifir["mc_95"][0] <= hedef else ("KALIBRASYON_GEREKLI" if sifir["gecis_orani"] > 1.5 * hedef else "SINIRDA")
    return out


def md(r):
    if r.get("hata"):
        return [f"## Aday tablosu tam zincir: HATA {r['hata']}", ""]
    L = ["## Aday tablosu - tam zincir (plasebo kapisi dahil) sifir etki ve guc", "",
         f"Veri: {r['hisse']} hisse (fiyatsiz {r['fiyatsiz']}), {r['gun']} gun, {r['donem'][0]} - {r['donem'][1]}. Esik carpani {r['carpan']}; "
         f"esikler {r['esikler']}. Surec ortalamalari (merkezleme): secim {r['mu_F']}, havuz {r['mu_havuz']} puan.", "",
         "| Gercek etki (puan / 10 gun / aday) | Yol | GECTI orani | MC %95 | Erken | Beyhude |", "|---|---|---|---|---|---|"]
    L += [f"| {s['delta_puan']} | {s['yol']} | {s['gecis_orani']} | {s['mc_95']} | {s['erken']} | {s['beyhude']} |" for s in r["sonuc"]]
    tk = r.get("takvim") or {}
    if tk.get("izgara"):
        anah = [f"N{N}_{b}" for N in TK_N for b in ("beyhude", "beyhudesiz")]
        L += ["", "### Takvim zamanli olcum (Ek 3 adayi): GECTI orani; N = aktif gun, satir = gercek etki (puan / 10 gun / aday)", "",
              "| Etki | " + " | ".join(anah) + " |", "|---|" + "---|" * len(anah)]
        L += [f"| {dl} | " + " | ".join(str(v.get(a)) for a in anah) + " |" for dl, v in tk["izgara"].items()]
        L += ["", f"Merkezleme (pozisyon-gun basina): secim {tk['mu_F_gun']}, havuz {tk['mu_havuz_gun']}. NW gecikme {tk['lag']}. "
              "Ilk satir yanlis gecis (hedef <= 0,025), digerleri guc."]
    elif tk.get("hata"):
        L += ["", f"Takvim zamanli olcum: HATA {tk['hata']}"]
    L += ["", f"Sifir etkide karar: **{r['karar']}** (hedef %2,5). Ilk satir yanlis gecis, digerleri guctur.",
          "Gecmise uygulanamayan: T (temel), A (canli alarm), risk/celiski vetosu, SPK listesi, yayin saati (zamaninda varsayildi).", ""]
    return L


# ---------------------------------------------------------------------------------------------------------------------------
# 17.12.2026 (paket162): TAKVIM ZAMANLI PORTFOY OLCUMU (Ek 3 adayi). Her takvim gunu, o gun elde tutulan butun aday pozisyonlarinin
# (giris d+1 acilis, cikis d+10 kapanis) gunluk goreli getirisinin (aday - eslesmis kontrol) esit agirlikli ortalamasi = tek gunluk seri.
# Pencereler ortusmez; istatistik gunluk serinin NW t'si (gecikme 5). Birim "aktif gun" (en az bir pozisyonun tutuldugu gun).
# Izgara: N in {60, 120, 180, 250} aktif gun; bakislar N x {1/3, 1/2, 2/3, 5/6, 1}; alfa 0,025 (OBF); beyhudelik ACIK ve KAPALI.
TK_N = [60, 120, 180, 250]
TK_ORAN = [1 / 3, 1 / 2, 2 / 3, 5 / 6, 1.0]
TK_LAG = 5


def takvim_havuzu(M, gunler, rng):
    """Plasebo: her gun ve k icin PL_HAVUZ rastgele havuz secimi; pozisyon gunluk goreli getiri TOPLAMI (PL_HAVUZ x H)."""
    out = {}
    for d in gunler:
        h = np.flatnonzero(M["havuz"][d])
        out[d] = {k: np.array([M["REL"][d, rng.choice(h, k, replace=False)].sum(axis=0) for _ in range(PL_HAVUZ)]) for k in (1, 2, 3)}
    return out


def takvim_yolu(M, gunler, PLT, muF, muH, delta, rng, N_maks):
    """Bir yol: (gercek gunluk seri [aktif gunler], plasebo gunluk seri matris [tekrar x aktif gun])."""
    i = int(rng.integers(0, len(gunler) - 4 * N_maks))
    T = 4 * N_maks + H + 2
    top, say = np.zeros(T), np.zeros(T)
    pl = np.zeros((PL_TEKRAR, T))
    j = 0
    while j < T - H - 1 and i + j < len(gunler):
        d = gunler[i + j]
        k = int(rng.choice(K_DAGILIM))
        f = np.flatnonzero(M["F"][d])
        if k and len(f) >= k:
            sec = rng.choice(f, k, replace=False)
            top[j + 1:j + 1 + H] += M["REL"][d, sec].sum(axis=0) - k * muF + k * delta / H
            say[j + 1:j + 1 + H] += k
            pl[:, j + 1:j + 1 + H] += PLT[d][k][rng.permutation(PL_HAVUZ)[:PL_TEKRAR]] - k * muH
        j += 1
        if (say > 0).sum() >= N_maks + H:
            break
    a = say > 0
    return top[a] / say[a], pl[:, a] / say[a]


def takvim_karar(x, plm, N, futility):
    bak = [max(int(round(N * o)), 15) for o in TK_ORAN]
    sinir = ak.sinirlar([b / N for b in bak], 0.025)
    for b in bak:
        xb = x[:b]
        z = nw_t(xb, lag=TK_LAG)
        ort = float(np.mean(xb))
        pp = float((plm[:, :b].mean(axis=1) >= ort).mean())
        r = ak.karar(z, b, N, bak, 0.025, futility_cp=0.10 if futility else -1.0, sinir=sinir)
        d = r["durum"]
        if d in ("ERKEN_GECTI", "SON_GECTI") and not (ort > 0 and pp < 0.05):
            d = "DEVAM" if d == "ERKEN_GECTI" else "SON_GECMEDI"
        if d in ("ERKEN_GECTI", "SON_GECTI", "BEYHUDE", "SON_GECMEDI"):
            return d
    return "SON_GECMEDI"


def takvim_sim(M, gunler, muF_gun, muH_gun, rng, n_yol=YOL):
    PLT = takvim_havuzu(M, gunler, rng)
    sonuc = {}
    for dl in DELTA:
        say = {(N, f): 0 for N in TK_N for f in (True, False)}
        n = 0
        for _ in range(n_yol):
            x, plm = takvim_yolu(M, gunler, PLT, muF_gun, muH_gun, dl, rng, max(TK_N))
            if len(x) < max(TK_N):
                continue
            n += 1
            for N in TK_N:
                for f in (True, False):
                    say[(N, f)] += takvim_karar(x, plm, N, f) in ("ERKEN_GECTI", "SON_GECTI")
        sonuc[str(dl)] = {"yol": n, **{f"N{N}_{'beyhude' if f else 'beyhudesiz'}": round(v / max(n, 1), 4) for (N, f), v in say.items()}}
    return sonuc
