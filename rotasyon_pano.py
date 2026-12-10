#!/usr/bin/env python3
"""
ROTASYON OLCUM PANOSU - NOKTA-ZAMAN BIST 100 (10.12.2026, paket108). SALT OLCUM / BETIMLEME.
Hukum vermez, sinyal uretmez, alarm/Telegram/Pine/brifinge baglanmaz (kural 7: P2 hukmune kadar yeni brifing altyapisi yok).
TAVSIYE DEGILDIR.

Soru: "Para hangi sektore / hisseye donuyor?" sorusunu fiyat + hacim + toplam yabanci akimla betimlemek.
Evren: o haftanin ceyregindeki gercek BIST 100 uyeleri (data/arsiv/endeks_uyelik_geri/bist100.json), KAP kod degisiklikleri yeni koda eslenir.
Sektor: resmi BIST sektor endeksi uyeligi (data/arsiv/endeks_agirlik/sektor_resmi/harita.json). SINIR: tek tarihli harita, PIT degil.
Olcumler (parametreler veriden once sabit):
  RS_n  : sektorun esit agirlikli n seanslik getirisi - BIST 100 (PIT) esit agirlikli getiri, n = 5, 20, 60 (puan)
  HP    : sektorun BIST 100 TL hacmindeki payi, son 20 seans vs onceki 60 seans (puan farki). TL hacim = ham kapanis x adet.
  Gecis : (yalniz en az 3 uyeli sektorler) RS20 siralamasinda 4 hafta once alt ucte birlik dilimde olup bugun ust dilimde olan sektorler (yukselen) ve tersi (dusen).
  Teyit : RS20 ve HP ayni isaretli (fiyat ve hacim payi ayni yonde) -> "hacimle teyitli"; aksi -> "hacimsiz".
  Hisse : BIST 100 icinde RS20 ve hacim payi kaymasi en yuksek / en dusuk 10 pay.
  Yabanci (toplam): data/likidite/haftalik.csv TR_YABANCI_HISSE (EVDS TP.MKNETHAR.M7, 4 hafta toplami, mn USD) ve z-skoru.
  Yabanci (pay): data/yabanci_oran_arsiv.json (Is Yatirim acik metni) son 20 raporda BIST 100 uyelerinin "artan" ve "surekli artan"
         listelerinde gorunme sayisi. Takas payi degisimi NET ALIM DEGILDIR (rehin, saklamaci degisimi, blok satis oynatir).
Cikti: data/rotasyon/pano.json, pano.md, sektor_haftalik.csv (son 52 hafta RS20 ve HP; her calismada yeniden uretilir).
"""
import datetime as dt
import json
import os
import sys

import numpy as np
import pandas as pd

UYELIK = "data/arsiv/endeks_uyelik_geri/bist100.json"
HARITA = "data/arsiv/endeks_agirlik/sektor_resmi/harita.json"
LIKIDITE = "data/likidite/haftalik.csv"
YABANCI = "data/yabanci_oran_arsiv.json"
CIKTI = "data/rotasyon"
RS_N = (5, 20, 60)
HP_YAKIN, HP_ONCE = 20, 60
GECIS_HAFTA = 4
# 10.12: Is Yatirim sayfasi "acik iznimiz olmaksizin ... kismen veya tamamen cogaltilamaz" diyor; Altug karar verene kadar
# bu kaynaktan turetilen liste herkese acik panoya yazilmaz.
YABANCI_PAY_ACIK = os.environ.get("YABANCI_PAY_ACIK") == "1"
HAFTA_SAYI = 52
KAPANIS_UTC_DK = 15 * 60 + 45   # 18:45 TSI; bundan once bugunku satir atilir
ESIK_DOLU = 0.80          # son gun secimi: uyelerin en az %80i fiyatli
DAR = 3                      # bu sayidan az uyeli sektor "dar" isaretlenir


def ceyrek(t):
    return f"{t.year}Q{(t.month - 1) // 3 + 1}"


def yeni_kod_haritasi(kd):
    h = {e: y for _, e, y, _ in kd}
    out = {}
    for k in h:
        x, n = k, 0
        while x in h and n < 10:
            x, n = h[x], n + 1
        out[k] = x
    return out


def fiyat_hacim(kodlar, harita, bas):
    """Donus: (duzeltilmis kapanis, TL hacim) DataFrame'leri. Yahoo; ham kapanis x adet = TL hacim."""
    import yfinance as yf
    adj, tl = {}, {}
    for k in sorted(kodlar):
        t = harita.get(k, k)
        try:
            df = yf.Ticker(t + ".IS").history(start=bas, interval="1d", auto_adjust=False)
        except Exception:                                              # noqa: BLE001
            continue
        if df is None or df.empty:
            continue
        df.index = pd.to_datetime(df.index).tz_localize(None).normalize()
        df = df[~df.index.duplicated()]
        a = df["Adj Close"] if "Adj Close" in df else df["Close"]
        a = a.where(a > 0)
        if a.notna().sum() == 0:
            continue
        adj[k] = a
        tl[k] = (df["Close"] * df["Volume"]).where(df["Volume"] > 0)
    return pd.DataFrame(adj).sort_index(), pd.DataFrame(tl).sort_index()


def uyelik_maskesi(gunler, donemler, sutunlar):
    m = pd.DataFrame(False, index=gunler, columns=sutunlar)
    for q, d in donemler.items():
        gs = [g for g in gunler if ceyrek(g) == q]
        uy = [k for k in d["uyeler"] if k in m.columns]
        if gs and uy:
            m.loc[gs, uy] = True
    return m


def sektor_olcumleri(P, V, maske, sektor, i):
    """i: gun indeksi. Uyelik o gunun ceyregi. Donus: sektor -> olcumler, hisse tablosu."""
    uy = [k for k in maske.columns if maske.iloc[i][k]]
    sat = {}
    hisse = {}
    for n in RS_N:
        if i - n < 0:
            continue
        r = (P.iloc[i][uy] / P.iloc[i - n][uy] - 1).dropna() * 100
        if r.empty:
            continue
        ev = r.mean()
        for k, v in r.items():
            hisse.setdefault(k, {})[f"RS{n}"] = round(float(v - ev), 2)
        df = pd.DataFrame({"r": r, "s": [sektor.get(k, "Bilinmiyor") for k in r.index]})
        for s, g in df.groupby("s"):
            sat.setdefault(s, {"n": int(len(g))})[f"RS{n}"] = round(float(g["r"].mean() - ev), 2)
    if i - HP_YAKIN - HP_ONCE >= 0:
        yak = V.iloc[i - HP_YAKIN + 1:i + 1][uy].sum(min_count=1)
        onc = V.iloc[i - HP_YAKIN - HP_ONCE + 1:i - HP_YAKIN + 1][uy].sum(min_count=1)
        ok = yak.notna() & onc.notna()
        yak, onc = yak[ok], onc[ok]
        if yak.sum() > 0 and onc.sum() > 0:
            py, po = yak / yak.sum() * 100, onc / onc.sum() * 100
            for k in py.index:
                hisse.setdefault(k, {})["HP"] = round(float(py[k] - po[k]), 3)
            ss = pd.Series({k: sektor.get(k, "Bilinmiyor") for k in py.index})
            for s in ss.unique():
                ks = ss[ss == s].index
                sat.setdefault(s, {"n": int(len(ks))})["HP"] = round(float(py[ks].sum() - po[ks].sum()), 2)
    return sat, hisse


def ucte_bir(sira, s):
    """sira: RS20'ye gore azalan sektor listesi. 'ust' / 'orta' / 'alt'."""
    if s not in sira:
        return None
    n = len(sira)
    j = sira.index(s)
    return "ust" if j < n / 3 else ("alt" if j >= n - n / 3 else "orta")


def yabanci_toplam():
    if not os.path.exists(LIKIDITE):
        return None
    d = pd.read_csv(LIKIDITE, index_col=0)
    if "TR_YABANCI_HISSE" not in d:
        return None
    s = d[["TR_YABANCI_HISSE", "z_TR_YABANCI_HISSE"]].dropna()
    if s.empty:
        return None
    son = s.iloc[-1]
    return {"hafta": str(s.index[-1]), "dort_hafta_mn_usd": round(float(son.iloc[0]), 1),
            "z": round(float(son.iloc[1]), 2), "onceki_4": [round(float(x), 1) for x in s["TR_YABANCI_HISSE"].iloc[-5:-1]]}


def yabanci_pay(uyeler, son_n=20):
    if not os.path.exists(YABANCI):
        return None
    k = [r for r in json.load(open(YABANCI, encoding="utf-8")).get("kayitlar", []) if r.get("ayristi")]
    k = sorted(k, key=lambda r: r["tarih"])[-son_n:]
    if not k:
        return None
    say = {}
    for r in k:
        for kod, _ in r.get("artan", []):
            if kod in uyeler:
                say.setdefault(kod, {"artan": 0, "surekli": 0, "azalan": 0})["artan"] += 1
        for kod, _ in r.get("azalan", []):
            if kod in uyeler:
                say.setdefault(kod, {"artan": 0, "surekli": 0, "azalan": 0})["azalan"] += 1
        for kod, _ in r.get("surekli_artan", []):
            if kod in uyeler:
                say.setdefault(kod, {"artan": 0, "surekli": 0, "azalan": 0})["surekli"] += 1
    sira = sorted(say.items(), key=lambda x: (-(x[1]["artan"] + x[1]["surekli"]), x[1]["azalan"], x[0]))
    return {"rapor_sayisi": len(k), "ilk": k[0]["tarih"], "son": k[-1]["tarih"],
            "son_surekli_artan": k[-1].get("surekli_artan", []), "bist100_gorunme": [[a, b] for a, b in sira[:15]]}


def md(s):
    L = ["# Rotasyon olcum panosu (nokta-zaman BIST 100)", "",
         f"Uretim {s['uretim_utc']} UTC | veri gunu {s['veri_gunu']} | ceyrek {s['ceyrek']} | fiyatli uye {s['fiyatli_uye']}/100. "
         "Salt olcum; hukum ve sinyal degildir.", "",
         "## Sektorler (BIST 100 esit agirlik farki, puan)", "",
         "| Sektor | n | RS5 | RS20 | RS60 | Hacim payi kaymasi | Teyit | 4 hf once / bugun |", "|---|---|---|---|---|---|---|---|"]
    for r in s["sektorler"]:
        L.append(f"| {r['sektor']}{' (dar)' if r['n'] < DAR else ''} | {r['n']} | {r.get('RS5')} | {r.get('RS20')} | {r.get('RS60')} | "
                 f"{r.get('HP')} | {r.get('teyit')} | {r.get('dilim_once')} / {r.get('dilim')} |")
    g = s["gecis"]
    L += ["", f"Gecis (RS20, {GECIS_HAFTA} hafta): yukselen {', '.join(g['yukselen']) or '-'} | dusen {', '.join(g['dusen']) or '-'}", ""]
    for bas, ad in (("Hisse - RS20 en yuksek", "rs_ust"), ("Hisse - RS20 en dusuk", "rs_alt"), ("Hisse - hacim payi en cok artan", "hp_ust")):
        L.append(f"**{bas}:** " + ", ".join(f"{k} ({v})" for k, v in s["hisse"][ad]))
        L.append("")
    yt = s.get("yabanci_toplam")
    if yt:
        L.append(f"**Yabanci toplam (EVDS, 4 hafta, mn USD):** {yt['dort_hafta_mn_usd']} (z {yt['z']}, hafta {yt['hafta']}); onceki 4: {yt['onceki_4']}")
        L.append("")
    yp = s.get("yabanci_pay")
    if yp:
        L.append(f"**Yabanci payi listeleri (Is Yatirim acik metin, {yp['rapor_sayisi']} rapor {yp['ilk']}..{yp['son']}), BIST 100 gorunme "
                 "(artan/surekli/azalan):** " + ", ".join(f"{k} {v['artan']}/{v['surekli']}/{v['azalan']}" for k, v in yp["bist100_gorunme"]))
        L.append("")
    L += ["Sinirlar: sektor haritasi tek tarihli (PIT degil); takas payi degisimi net alim degildir; TL hacim Yahoo ham kapanis x adet; "
          "sektor ortalamasi esit agirlikli; dar sektorler tek paya duyarli.", "", "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


def main():
    u = json.load(open(UYELIK, encoding="utf-8"))
    h = json.load(open(HARITA, encoding="utf-8"))
    sektor = {k: v["sektor"] for k, v in h["harita"].items()}
    bugun = pd.Timestamp(dt.date.today())
    bas = bugun - pd.Timedelta(days=int((HAFTA_SAYI + GECIS_HAFTA) * 7 + (HP_YAKIN + HP_ONCE + 70) * 1.5))
    donemler = {q: d for q, d in u["donemler"].items() if d["bas"] >= str((bas - pd.Timedelta(days=100)).date())}
    kmap = yeni_kod_haritasi(u.get("kod_degisiklikleri") or [])
    kodlar = {k for d in donemler.values() for k in d["uyeler"]}
    P, V = fiyat_hacim(kodlar, kmap, str(bas.date()))
    if P.empty:
        print("Rotasyon: fiyat yok")
        return 1
    V = V.reindex(P.index)
    simdi = dt.datetime.now(dt.timezone.utc)
    if len(P) and P.index[-1].date() == simdi.date() and simdi.hour * 60 + simdi.minute < KAPANIS_UTC_DK:
        P, V = P.iloc[:-1], V.iloc[:-1]                                # seans suruyor: yarim gun kullanilmaz (10.12b)
    maske = uyelik_maskesi(P.index, donemler, P.columns)
    # 10.12 duzeltme: Yahoo son gunu eksik/kismi verebilir (ilk calismada son satirda RS hep bos cikti).
    # Son gun = uyelerin en az %80'inin fiyati olan son gun; aradaki tek tuk bosluklar en fazla 3 gun ileri doldurulur.
    dolu = (P.notna() & maske).sum(axis=1) / maske.sum(axis=1).replace(0, np.nan)
    gecerli = np.where(dolu.values >= ESIK_DOLU)[0]
    if not len(gecerli):
        print("Rotasyon: yeterli fiyatli gun yok")
        return 1
    son = int(gecerli[-1])
    P, V, maske = P.iloc[:son + 1].ffill(limit=3), V.iloc[:son + 1], maske.iloc[:son + 1]
    i_son = len(P) - 1
    sat, hisse = sektor_olcumleri(P, V, maske, sektor, i_son)
    cuma = [j for j in range(len(P)) if j == i_son or P.index[j].weekday() == 4]
    cuma = cuma[-(HAFTA_SAYI + 1):]
    satirlar, siralar = [], {}
    for j in cuma:
        sj, _ = sektor_olcumleri(P, V, maske, sektor, j)
        sira = sorted([x for x in sj if "RS20" in sj[x] and sj[x]["n"] >= DAR], key=lambda x: -sj[x]["RS20"])  # dar sektorler siralamaya girmez
        siralar[j] = sira
        for x, o in sj.items():
            satirlar.append({"tarih": str(P.index[j].date()), "sektor": x, "n": o["n"], "RS20": o.get("RS20"), "HP": o.get("HP")})
    j_once = cuma[-1 - GECIS_HAFTA] if len(cuma) > GECIS_HAFTA else None
    sira_son = siralar[cuma[-1]]
    sira_once = siralar.get(j_once, [])
    tablo = []
    for x, o in sat.items():
        r = dict(o, sektor=x)
        r["dilim"] = ucte_bir(sira_son, x)
        r["dilim_once"] = ucte_bir(sira_once, x)
        if "RS20" in o and "HP" in o:
            r["teyit"] = "hacimle teyitli" if (o["RS20"] > 0 and o["HP"] > 0) or (o["RS20"] < 0 and o["HP"] < 0) else "hacimsiz"
        tablo.append(r)
    tablo.sort(key=lambda r: -(r.get("RS20") if r.get("RS20") is not None else -1e9))
    gecis = {"yukselen": [r["sektor"] for r in tablo if r["dilim_once"] == "alt" and r["dilim"] == "ust"],
             "dusen": [r["sektor"] for r in tablo if r["dilim_once"] == "ust" and r["dilim"] == "alt"]}
    hs = pd.DataFrame(hisse).T

    def ilk(col, asc, n=10):
        if col not in hs:
            return []
        x = hs[col].dropna().sort_values(ascending=asc).head(n)
        return [[k, round(float(v), 2)] for k, v in x.items()]
    q = ceyrek(P.index[i_son])
    uyeler = set(u["donemler"].get(q, {}).get("uyeler", []))
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "veri_gunu": str(P.index[i_son].date()),
         "ceyrek": q, "fiyatli_uye": int(maske.iloc[i_son].sum()), "sektor_harita_tarihi": h.get("veri_tarihi"),
         "sektorler": tablo, "gecis": gecis,
         "hisse": {"rs_ust": ilk("RS20", False), "rs_alt": ilk("RS20", True), "hp_ust": ilk("HP", False), "hp_alt": ilk("HP", True)},
         "yabanci_toplam": yabanci_toplam(), "yabanci_pay": yabanci_pay(uyeler) if YABANCI_PAY_ACIK else None,
         "fiyatsiz": sorted(kodlar - set(P.columns)), "durum": "OLCUM"}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(s, open(f"{CIKTI}/pano.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}/pano.md", "w", encoding="utf-8").write(md(s))
    pd.DataFrame(satirlar).to_csv(f"{CIKTI}/sektor_haftalik.csv", index=False)
    print(f"Rotasyon: {s['veri_gunu']} | lider {[r['sektor'] for r in tablo[:3]]} | yukselen {gecis['yukselen']} dusen {gecis['dusen']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
