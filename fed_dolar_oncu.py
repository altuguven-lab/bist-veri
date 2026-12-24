#!/usr/bin/env python3
"""FED NET LIKIDITESI + DOLAR -> NASDAQ-100 SONRAKI 3 AY (24.12.2026, paket204). ON_KAYIT_FED_DOLAR.md.

Salt olcum: alarm, emir, Pine, portfoy agirligi URETMEZ. TAVSIYE DEGILDIR.
Asama A: 2003-06..2014-09 skor aylari, BIR KEZ (data/fed_dolar/asama_a.json varsa yeniden kosulmaz).
Asama B: yalniz A TARIHSEL_TEYIT ise; her ay bir skor eklenir (ileri_kayit.json yalniz ekleme), hukum ilk 36 olgun ayda.
Kaynak: FRED (WALCL, WTREGEN, RRPONTSYD, DEXUSEU, DEXJPUS), Yahoo ^NDX. Kimlik/anahtar gerekmez.
"""
import datetime as dt
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd

import likidite_pano as lp
from arastirma_defteri import deneme_ekle, durum_onay_tarihi, evren_bilgisi

KAYIT = "ON_KAYIT_FED_DOLAR.md"
CIKTI = "data/fed_dolar"
A_BAS, A_BIT = "2003-06-30", "2014-09-30"
SABIT = {"x1": (0.605, 7.07), "x2": (-0.415, 3.826)}          # 2015-2026; DONDURULDU
KIRP, UFUK = 3.0, 3
T_A, T_B, T_KONTROL = 2.03, 2.47, 1.645
N_A_MIN, N_B = 120, 36
GECIKME = {"fed": 2, "kur": 1}
KRIZ = ("2008-09-30", "2009-06-30")


# ---------------------------------------------------------------- hesap
def ay_sonlari(bas, bit):
    return pd.date_range(bas, bit, freq="ME")


def skor_tablosu(fed, eur, jpy, aylar):
    """Her ay sonunda yalniz yayimlanmis degerlerle x1, x2, skor. aylar: ardisik ay sonlari (ilk UFUK ay isinma)."""
    e, j = eur.align(jpy, join="inner")
    kur = 0.5 * np.log(e) - 0.5 * np.log(j)
    f = lp.bilinen(np.log(fed), GECIKME["fed"], aylar)
    k = lp.bilinen(kur, GECIKME["kur"], aylar)
    t = pd.DataFrame({"x1": (f - f.shift(UFUK)) * 100, "x2": (k - k.shift(UFUK)) * 100}, index=aylar)
    z = [((t[c] - m) / s).clip(-KIRP, KIRP) for c, (m, s) in SABIT.items()]
    t["skor"] = (z[0] + z[1]) / 2
    return t


def getiri_tablosu(ndx, aylar):
    """hedef: ay sonu kapanisi -> 3 ay sonrasi, log %. Son ay sonu fiyat serisinin otesindeyse NaN (yarim ay sayilmaz)."""
    p = lp.bilinen(np.log(ndx), 0, aylar).where(aylar <= ndx.index[-1] + pd.Timedelta(days=4))
    p = p.where(aylar >= ndx.index[0])
    return pd.DataFrame({"hedef": (p.shift(-UFUK) - p) * 100, "gecmis": (p - p.shift(UFUK)) * 100}, index=aylar)


def nw_t(y, X, gecikme=UFUK):
    """OLS + Newey-West (Bartlett). X sabitsiz sutunlar. Donus: ilk sutunun (egim, t)."""
    y = np.asarray(y, float)
    X = np.column_stack([np.ones(len(y)), np.asarray(X, float)])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    h = X * (y - X @ b)[:, None]
    S = h.T @ h
    for l in range(1, gecikme + 1):
        G = h[l:].T @ h[:-l]
        S = S + (1 - l / (gecikme + 1)) * (G + G.T)
    B = np.linalg.inv(X.T @ X)
    return float(b[1]), float(b[1] / np.sqrt((B @ S @ B)[1, 1]))


def plasebo_p(x, y, en_az=12):
    x, y = np.asarray(x, float), np.asarray(y, float)
    if len(x) < 2 * en_az + 1:
        return None
    r = np.corrcoef(x, y)[0, 1]
    return float(np.mean([np.corrcoef(np.roll(x, k), y)[0, 1] >= r for k in range(en_az, len(x) - en_az + 1)]))


def olc(d):
    """d: skor, hedef, gecmis (NaN'siz)."""
    egim, t = nw_t(d["hedef"], d[["skor"]])
    _, tk = nw_t(d["hedef"], d[["skor", "gecmis"]])
    return {"ay": int(len(d)), "r": round(float(d["skor"].corr(d["hedef"])), 3), "egim": round(egim, 3), "t_nw": round(t, 2),
            "t_kontrollu": round(tk, 2), "plasebo_p": plasebo_p(d["skor"], d["hedef"])}


def hukum_a(s):
    if s["ay"] < N_A_MIN:
        return "VERI_YETERSIZ"
    if s["egim"] > 0 and s["t_nw"] >= T_A and s["plasebo_p"] is not None and s["plasebo_p"] < 0.05:
        return "TARIHSEL_TEYIT" if s["t_kontrollu"] >= T_KONTROL else "KONTROLU_GECEMEDI"
    return "KENAR_YOK"


def hukum_b(s):
    if s["ay"] < N_B:
        return "ARA_RAPOR"
    ok = s["egim"] > 0 and s["t_nw"] >= T_B and s["plasebo_p"] is not None and s["plasebo_p"] < 0.05
    return "GECTI" if ok else "KENAR_YOK"


# ---------------------------------------------------------------- veri
def veri_topla():
    f = {k: lp.fred_seri(k) for k in lp.FRED}
    lp.birim_denetle(f)
    import yfinance as yf
    h = yf.Ticker("^NDX").history(start="2002-06-01", interval="1d", auto_adjust=False)["Close"].dropna()
    h.index = pd.to_datetime(h.index).tz_localize(None).normalize()
    return {"fed": lp.fed_net(f["WALCL"], f["WTREGEN"], f["RRPONTSYD"]), "eur": lp.fred_seri("DEXUSEU"), "jpy": lp.fred_seri("DEXJPUS"), "ndx": h}


def tablo(v, bas, bit):
    aylar = ay_sonlari(pd.Timestamp(bas) - pd.DateOffset(months=UFUK + 1), pd.Timestamp(bit) + pd.DateOffset(months=UFUK + 1))
    return skor_tablosu(v["fed"], v["eur"], v["jpy"], aylar).join(getiri_tablosu(v["ndx"], aylar))


def oku(yol, yok=None):
    try:
        with open(yol, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return yok


def yaz(yol, d):
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    with open(yol, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- asamalar
def asama_a(v, sha, simdi):
    d = tablo(v, A_BAS, A_BIT).loc[A_BAS:A_BIT, ["x1", "x2", "skor", "hedef", "gecmis"]].dropna()
    s = olc(d)
    kriz = d[(d.index < KRIZ[0]) | (d.index > KRIZ[1])]
    out = {"asama": "A", "uretim_utc": simdi, "on_kayit_sha256": sha, "ilk_ay": str(d.index[0].date()), "son_ay": str(d.index[-1].date()), **s,
           "hukum": hukum_a(s), "bilgi": {"r_fed": round(float(d["x1"].corr(d["hedef"])), 3), "r_dolar": round(float(d["x2"].corr(d["hedef"])), 3),
                                           "kriz_haric": olc(kriz)},
           "satirlar": [{"ay": str(i.date()), **{k: round(float(r[k]), 3) for k in d.columns}} for i, r in d.iterrows()],
           "not": "Gecmis veri; islem izni degildir. Gozlem amaclidir, tavsiye degildir."}
    yaz(f"{CIKTI}/asama_a.json", out)
    deneme_ekle(f"{CIKTI}/deneme_kaydi.json", KAYIT, {"FD1_asama_a": out["hukum"]}, sha=sha, guncelleme_utc=simdi,
                **evren_bilgisi("ENDEKS", veri_kesim_tarihi=A_BIT))
    return out


def ileri_ekle(kayit, t, ilk, son):
    """[ilk, son] ay sonlarindan kayitta olmayan ve skoru hesaplanabilenleri ekler; var olan satira DOKUNMAZ."""
    var = {k["ay"] for k in kayit}
    for i, r in t.loc[ilk:son].iterrows():
        a = str(i.date())
        if a not in var and np.isfinite(r["skor"]):
            kayit.append({"ay": a, "x1": round(float(r["x1"]), 3), "x2": round(float(r["x2"]), 3), "skor": round(float(r["skor"]), 3)})
    return kayit


def asama_b(v, sha, simdi, onay):
    if oku(f"{CIKTI}/asama_b_hukum.json"):
        return oku(f"{CIKTI}/asama_b_hukum.json")
    ilk = pd.Timestamp(onay) + pd.offsets.MonthEnd(0)
    # Skor ayi ancak veriler o ay sonunu gectikten sonra yazilir (gec gelen kur/bilanco gozlemi atlanmasin)
    son = min(v["fed"].index[-1], v["eur"].index[-1], v["jpy"].index[-1])
    t = tablo(v, ilk, max(son, ilk))
    k = ileri_ekle(oku(f"{CIKTI}/ileri_kayit.json", []), t, ilk, son)
    yaz(f"{CIKTI}/ileri_kayit.json", k)
    d = pd.DataFrame(k)
    if d.empty:
        return {"asama": "B", "ay": 0, "hukum": "BEKLIYOR", "uretim_utc": simdi}
    d = d.set_index(pd.to_datetime(d["ay"]))[["skor"]].join(t[["hedef", "gecmis"]]).dropna().iloc[:N_B]
    s = olc(d) if len(d) >= 12 else {"ay": int(len(d))}
    out = {"asama": "B", "uretim_utc": simdi, "on_kayit_sha256": sha, "kayitli_ay": len(k), **s, "hukum": hukum_b(s) if len(d) >= N_B else "ARA_RAPOR",
           "not": "Ara okuma hukum degildir."}
    if out["hukum"] in ("GECTI", "KENAR_YOK"):
        yaz(f"{CIKTI}/asama_b_hukum.json", out)
        deneme_ekle(f"{CIKTI}/deneme_kaydi.json", KAYIT, {"FD1_ileri": out["hukum"]}, sha=sha, guncelleme_utc=simdi, **evren_bilgisi("ILERI"))
    return out


def md(a, b):
    s = ["# Fed net likiditesi + dolar → Nasdaq-100 sonraki 3 ay (FD1)", "", "Ölçüm; işlem kararı için kullanılmaz. Kural: `ON_KAYIT_FED_DOLAR.md`.", "",
         f"## Aşama A (görülmemiş geçmiş, {a['ilk_ay']} – {a['son_ay']}): **{a['hukum']}**", "",
         f"- {a['ay']} ay, korelasyon {a['r']}, t {a['t_nw']} (eşik {T_A}), plasebo p {a['plasebo_p']}, kontrollü t {a['t_kontrollu']} (eşik {T_KONTROL})",
         f"- Bilgi: yalnız Fed r {a['bilgi']['r_fed']}, yalnız dolar r {a['bilgi']['r_dolar']}; 2008-09 – 2009-06 hariç r {a['bilgi']['kriz_haric']['r']}, t {a['bilgi']['kriz_haric']['t_nw']}"]
    if b:
        s += ["", f"## Aşama B (ileri): **{b['hukum']}**", "", f"- Olgun ay: {b['ay']}/{N_B}"]
    else:
        s += ["", "Aşama B başlamadı: Aşama A TARIHSEL_TEYIT vermedi (kural 6)."]
    return "\n".join(s + ["", "Gözlem amaçlıdır, tavsiye değildir.", ""])


def main():
    onay = durum_onay_tarihi(KAYIT)
    if not onay:
        print("FED_DOLAR: on kayit onayli degil; olcum yok.")
        return 0
    sha = hashlib.sha256(open(KAYIT, "rb").read()).hexdigest()
    simdi = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    a = oku(f"{CIKTI}/asama_a.json")
    if a and a["hukum"] != "TARIHSEL_TEYIT":
        print(f"FED_DOLAR: kapali ({a['hukum']}).")
        return 0
    v = veri_topla()
    a = a or asama_a(v, sha, simdi)
    b = asama_b(v, sha, simdi, onay) if a["hukum"] == "TARIHSEL_TEYIT" else None
    if b:
        yaz(f"{CIKTI}/asama_b.json", b)
    with open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8") as f:
        f.write(md(a, b))
    print(f"FED_DOLAR: A {a['hukum']} (r {a['r']}, t {a['t_nw']})" + (f" | B {b['hukum']} {b['ay']} ay" if b else " | B baslamadi"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
