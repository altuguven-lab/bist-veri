"""ADAY SINYAL AILESI - ILERI DONEM VE GOLGE (09.12.2026, paket98). SALT OLCUM, TAVSIYE DEGILDIR.

ON_KAYIT_ADAY_SINYALLER.md (ONAYLANDI 09.12; Degisiklik 1) ileri donemini uygular:
  A4  ATR stop  : her 10 seansta A1 kurali ile kurulan portfoyde stoplu - stopsuz (CVaR %5 + ortalama fark). TARIHSEL_TEYIT aldi.
  A2  Buyukluk  : her 10 seansta BIST 100'un piyasa degerine gore en kucuk %20'si (esit agirlik) - BIST 100 esit agirlikli,
                  net %0,25. Piyasa degeri = toplam pay sayisi (Borsa Istanbul endeks agirlik dosyasi, donem basindan ONCEKI
                  en son arsiv) x sinyal gunu kapanisi. Uyelik ayni dosyanin XU100 satirlarindan.
  A1, A3 tarihsel olcumde KENAR_YOK / TERS aldi -> kural 6 geregi ileri doneme alinmadi.
Ileri donem 10.12.2026 (onay commit'inden sonraki ilk islem gunu) baslar; hukum 25 donemde (250 islem gunu).
Hukumden once yalniz ara bakis yazilir; ara bakis hukum degildir, erken durdurma yoktur.

Golge (kural 7c): evrendeki her hisse icin bugunku 2 x ATR14 stop mesafesi (% olarak) - brifingde "aday (golge)" bilgisi.
Telegram'a gitmez, AKSIYON etiketi almaz, Pine'a girmez.
Cikti: data/aday_sinyaller/ileri.json, ileri.md, golge.json
"""
import datetime as dt
import glob
import gzip
import io
import json
import os
import sys

import numpy as np
import pandas as pd

import aday_sinyaller as a

ILERI_BAS = "2026-12-10"
HUKUM_DONEM = 25
VERI_BAS = "2026-09-01"
AGIRLIK_DESEN = "data/arsiv/endeks_agirlik/*.csv.gz"


# ------------------------------------------------------------------ endeks agirlik dosyasi
def agirlik_oku(yol):
    """Borsa Istanbul endeks agirlik CSV'si -> (veri tarihi, {kod: toplam pay sayisi}) yalniz XU100 satirlari."""
    ham = gzip.open(yol, "rb").read().decode("utf-8", "replace")
    df = pd.read_csv(io.StringIO(ham), sep=";", skiprows=[1], dtype=str)
    df.columns = [c.strip() for c in df.columns]
    df = df[df["ENDEKS KODU"].str.strip() == "XU100"]
    if "DUZELTME ONCESI/DUZELTME SONRASI/YENI GUN" in df.columns:
        son = df[df["DUZELTME ONCESI/DUZELTME SONRASI/YENI GUN"].str.contains("SONRASI", na=False)]
        df = son if len(son) else df
    tarih = pd.to_datetime(df["TARIH"].iloc[0], dayfirst=True).date() if len(df) else None
    pay = {}
    for _, r in df.iterrows():
        kod = str(r["PAY KODU"]).split(".")[0].strip().upper()
        try:
            pay[kod] = float(str(r["TOPLAM PAY SAYISI"]).replace(",", "."))
        except ValueError:
            continue
    return tarih, pay


def agirlik_arsivi(desen=AGIRLIK_DESEN):
    out = []
    for y in sorted(glob.glob(desen)):
        try:
            t, p = agirlik_oku(y)
            if t and p:
                out.append((t, p))
        except Exception as e:
            print(f"UYARI: {y}: {e}", file=sys.stderr)
    return sorted(out)


def gecerli_agirlik(arsiv, gun):
    """Sinyal gununden ONCE yayimlanmis en son dosya (ileriye bakma yok)."""
    uygun = [p for t, p in arsiv if t < gun]
    return uygun[-1] if uygun else None


# ------------------------------------------------------------------ A2
def a2_donemleri(C, O, arsiv, bas, son, kantil=a.KANTIL):
    idx = C.index
    out = []
    for t in a.donem_baslari(idx, bas, son, geri=1):
        pay = gecerli_agirlik(arsiv, idx[t].date())
        if not pay:
            continue
        giris, cikis = O.iloc[t + 1], O.iloc[t + 1 + a.K]
        uye = [k for k in pay if k in C.columns]
        ok = [k for k in uye if np.isfinite(C[k].iloc[t]) and np.isfinite(giris.get(k, np.nan)) and np.isfinite(cikis.get(k, np.nan))]
        if len(ok) < 40:
            continue
        pd_ = pd.Series({k: pay[k] * C[k].iloc[t] for k in ok}).sort_values()
        n = max(1, int(round(len(ok) * kantil)))
        kucuk = list(pd_.index[:n])
        r = cikis[ok] / giris[ok] - 1
        strat = float(r[kucuk].mean()) - a.MALIYET
        endeks = float(r.mean())
        out.append({"tarih": idx[t].strftime("%Y-%m-%d"), "strateji": strat, "evren": endeks, "fark": strat - endeks, "secilen": kucuk})
    return out


# ------------------------------------------------------------------ golge
def golge_stop(C, kat=a.ATR_KAT, gun=a.ATR_GUN):
    t = len(C) - 1
    out = {}
    for s in C.columns:
        c = C[s].dropna()
        if len(c) < gun + 2:
            continue
        atr = a.atr_kk(c, len(c) - 1, gun)
        out[s] = {"kapanis": round(float(c.iloc[-1]), 4), "atr14": round(atr, 4),
                  "stop_mesafe_yuzde": round(100 * kat * atr / float(c.iloc[-1]), 2), "tarih": c.index[-1].strftime("%Y-%m-%d")}
    return {"uretim_tarihi": C.index[t].strftime("%Y-%m-%d") if len(C) else None, "kural": f"{kat} x ATR{gun} (kapanistan kapanisa)",
            "not": "Aday (golge). Islem karari icin kullanilmaz; Telegram/AKSIYON/Pine yok (ARASTIRMA_CERCEVESI kural 7c).",
            "hisseler": dict(sorted(out.items(), key=lambda kv: -kv[1]["stop_mesafe_yuzde"]))}


# ------------------------------------------------------------------ degerlendirme
def ara_ozet(donemler):
    f = [x["fark"] for x in donemler]
    return {"donem": len(donemler), "fark": a.t_basit(f) if f else {"n": 0}}


def a2_hukum(C, O, arsiv, bas, son, d):
    s = a.t_basit([x["fark"] for x in d])
    r = np.random.default_rng(a.TOHUM)
    plasebo = []
    for _ in range(200):
        ff = []
        for x in d:
            t = C.index.get_loc(pd.Timestamp(x["tarih"]))
            pay = gecerli_agirlik(arsiv, C.index[t].date())
            g, c = O.iloc[t + 1], O.iloc[t + 1 + a.K]
            ok = [k for k in pay if k in C.columns and np.isfinite(g.get(k, np.nan)) and np.isfinite(c.get(k, np.nan))]
            sec = list(r.choice(ok, size=len(x["secilen"]), replace=False))
            rr = c[ok] / g[ok] - 1
            ff.append(float(rr[sec].mean()) - a.MALIYET - float(rr.mean()))
        plasebo.append(float(np.mean(ff)))
    p95 = float(np.percentile(plasebo, 95))
    gecti = s["ort"] is not None and s["ort"] > p95
    h = a.hukum(s["t"], s["ort"], gecti)
    return {"birincil": s, "plasebo_p95": round(p95, 5), "plasebo_gecti": gecti, "hukum": "GECTI" if h == "TARIHSEL_TEYIT" else h}


def a4_hukum(ciftler):
    """aday_sinyaller.a4_degerlendir ile ayni kural (on kayit), hazir (stoplu, stopsuz) ciftleri uzerinden."""
    p, q = np.array([c[0] for c in ciftler]), np.array([c[1] for c in ciftler])
    ort = a.t_basit(p - q)
    ara = a.blok_bootstrap_fark(p, q, a.cvar)
    cv_p, cv_q = a.cvar(p), a.cvar(q)
    if ara is None:
        h = "VERI_YETERSIZ"
    elif ort["t"] is not None and ort["t"] <= -a.Z_AILE:
        h = "TERS"
    elif ara[0] > 0:
        h = "GECTI"
    elif cv_p > cv_q:
        h = "ZAYIF"
    else:
        h = "KENAR_YOK"
    return {"ortalama_fark": ort, "cvar5_stoplu": round(cv_p, 5), "cvar5_stopsuz": round(cv_q, 5),
            "cvar5_fark_bootstrap_95": ara, "hukum": h, "n": len(ciftler)}


def calistir(Ce, Oe, C100, O100, arsiv, bugun):
    son = bugun.isoformat()
    a1 = a.a1_donemleri(Ce, Oe, ILERI_BAS, son)
    a1s = a.a1_donemleri(Ce, Oe, ILERI_BAS, son, stop=True)
    a2 = a2_donemleri(C100, O100, arsiv, ILERI_BAS, son)
    A4 = {"donem": len(a1), "ara": None, "hukum": None}
    ciftler = []
    if a1:
        sto = {x["tarih"]: x["strateji"] for x in a1s}
        ciftler = [(sto[x["tarih"]], x["strateji"]) for x in a1 if x["tarih"] in sto]
        A4["ara"] = {"ortalama_fark": a.t_basit([p - q for p, q in ciftler]) if ciftler else None,
                     "cvar5_stoplu": round(a.cvar([p for p, _ in ciftler]), 5) if len(ciftler) >= 20 else None,
                     "cvar5_stopsuz": round(a.cvar([q for _, q in ciftler]), 5) if len(ciftler) >= 20 else None}
    if len(a1) >= HUKUM_DONEM:
        A4["hukum"] = a4_hukum(ciftler[:HUKUM_DONEM])
    A2 = {"donem": len(a2), "ara": ara_ozet(a2), "hukum": None}
    if len(a2) >= HUKUM_DONEM:
        A2["hukum"] = a2_hukum(C100, O100, arsiv, ILERI_BAS, son, a2[:HUKUM_DONEM])
    return {"A4": A4, "A2": A2, "agirlik_dosyasi": [t.isoformat() for t, _ in arsiv]}


def md(s, g):
    A4, A2 = s["A4"], s["A2"]
    L = ["# Aday sinyal ailesi - ileri donem ve golge", "",
         f"Ileri donem {ILERI_BAS} basladi · hukum {HUKUM_DONEM} donemde (250 islem gunu) · uretim {s['uretim_utc'][:16]} UTC", "",
         "Salt olcum, tavsiye degildir. Ara bakis hukum degildir; erken durdurma yoktur.",
         "Evren notu (Asama 2 V1): A4 evreni 10.12 itibariyla sabit 32 hisse (ileri donemde hayatta kalma yanliligi yok; "
         "ama sonuc bu buyuk hisselere ozgudur). A2 her donem o gun gecerli BIST 100 agirlik dosyasini kullanir.", "",
         "| Aday | Tamamlanan donem | Ara bakis | Hukum |", "|---|---|---|---|",
         f"| A4 ATR stop | {A4['donem']}/{HUKUM_DONEM} | {json.dumps(A4.get('ara'), ensure_ascii=False)[:160] if A4.get('ara') else '-'} | {(A4.get('hukum') or {}).get('hukum', 'bekliyor')} |",
         f"| A2 buyukluk | {A2['donem']}/{HUKUM_DONEM} | {json.dumps((A2.get('ara') or {}).get('fark'), ensure_ascii=False) if A2['donem'] else '-'} | {(A2.get('hukum') or {}).get('hukum', 'bekliyor')} |",
         "", f"Agirlik dosyalari (piyasa degeri icin): {', '.join(s['agirlik_dosyasi']) or 'YOK - A2 olculemez'}", "",
         "## Aday (golge): 2 x ATR14 stop mesafesi", "", g["not"], "",
         "| Hisse | Kapanis | ATR14 | Stop mesafesi % |", "|---|---|---|---|"]
    for k, v in list(g["hisseler"].items()):
        L.append(f"| {k} | {v['kapanis']} | {v['atr14']} | {v['stop_mesafe_yuzde']} |")
    return "\n".join(L) + "\n"


def fiyatlar(semboller, fallback=None):
    from h_testleri import panel_kur
    import h_testleri
    h_testleri.BAS = VERI_BAS
    C, O, _b, hata = panel_kur(semboller, fallback or {}, adj=False)
    return C, O, hata


def main():
    if "**Durum:** ONAYLANDI" not in open(a.ON_KAYIT, encoding="utf-8").read():
        print("On kayit onayli degil; calismiyor.")
        return 0
    from h_testleri import evren_oku
    ev, fb = evren_oku()
    arsiv = agirlik_arsivi()
    uye100 = sorted(set(arsiv[-1][1]) if arsiv else set())
    Ce, Oe, h1 = fiyatlar(ev, fb)
    C100, O100, h2 = fiyatlar(uye100) if uye100 else (pd.DataFrame(), pd.DataFrame(), {})
    bugun = dt.date.today()
    s = calistir(Ce, Oe, C100, O100, arsiv, bugun) | {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
                                                       "veri_hatasi": {**h1, **h2}}
    g = golge_stop(Ce)
    os.makedirs(a.CIKTI, exist_ok=True)
    json.dump(s, open(os.path.join(a.CIKTI, "ileri.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    json.dump(g, open(os.path.join(a.CIKTI, "golge.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(a.CIKTI, "ileri.md"), "w", encoding="utf-8").write(md(s, g))
    print(md(s, g)[:1500])
    return 0


if __name__ == "__main__":
    sys.exit(main())
