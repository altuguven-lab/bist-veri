#!/usr/bin/env python3
"""ORAN KURALI ILERI GOLGE OLCUMU (07.12.2026, paket83). SALT OLCUM, emir uretmez, TAVSIYE DEGILDIR.
Kurallar: ON_KAYIT_ORAN_GOLGE.md (Durum ONAYLANDI olmadan ileri donem hesaplanmaz; onay commit'inin tarihi kayit tarihidir).

Soru: Hisse orani kurali (faktor_portfoy.hisse_orani; aylik kayit data/faktor_portfoy/secim_gecmisi.json) ILERI donemde
nakdi ve sabit orani geciyor mu? Geriye testte 2021-26 gecti (p 0,017), 2016-21 gecemedi (TEYIT_YOK) -> rejime bagli olabilir.

Portfoyler (gunluk, kayit tarihinin ertesi gununden):
  ORAN  : w x XU030 + (1 - w) x nakit. w = t gunu kapanisinda bilinen SON aylik kayit (uretim tarihi < t+1); t+1 getirisine uygulanir.
  SABIT : 0,526 x XU030 + 0,474 x nakit (0,526 = geriye testte 2021-06..2026-11 aylik oranlarin ortalamasi; on kayitli sabit).
  XU030 : al-tut.   NAKIT : politika faizi (TCMB PPK; karar ertesi gun yururluge girer), takvim gunu / 365.
  Maliyet: oran degisiminde |dw| x %0,125 (tek yon).
Hukum (>= 120 islem gunu; 250. gunde ikinci bakis): ILERI_TEYIT = ORAN toplam getirisi NAKIT'ten VE SABIT'ten buyuk;
  ILERI_RED = ikisinden de kucuk; aksi KARISIK. t (gunluk fark) yalniz raporlanir (120 gunde guc dusuktur).
Cikti: data/oran_golge/sonuc.json, sonuc.md, nav.csv
"""
import datetime as dt
import json
import os
import subprocess

import pandas as pd

ON_KAYIT = "ON_KAYIT_ORAN_GOLGE.md"
CIKTI = "data/oran_golge"
SABIT_ORAN = 0.526
MALIYET_TEK = 0.00125
MIN_GUN = 120
IKINCI_BAKIS = 250


def onay_satiri_var(metin):
    return any(l.startswith("**Durum:** ONAYLANDI") for l in metin.splitlines())


def kayit_tarihi(yol=ON_KAYIT):
    """Satir basinda '**Durum:** ONAYLANDI' bulunan ILK commit'in tarihi (portfoy_kiyas ile ayni kural). Yoksa None."""
    try:
        satirlar = subprocess.run(["git", "log", "--reverse", "--format=%H %cs", "--", yol],
                                  capture_output=True, text=True, timeout=30).stdout.split("\n")
        for s in satirlar:
            if not s.strip():
                continue
            h, tarih = s.split()
            icerik = subprocess.run(["git", "show", f"{h}:{yol}"], capture_output=True, text=True, timeout=20).stdout
            if onay_satiri_var(icerik):
                return tarih
    except Exception:
        return None
    return None


def oran_serisi(kayitlar):
    """[(gecerlilik_tarihi, w)]: kaydin uretim (UTC) tarihinden SONRAKI islem gununden itibaren gecerli."""
    out = []
    for r in kayitlar or []:
        w = r.get("hisse_orani")
        w = w.get("hisse_orani") if isinstance(w, dict) else w
        u = (r.get("uretim_utc") or "")[:10]
        if w is None or not u:
            continue
        out.append((pd.Timestamp(u), float(w)))
    return sorted(out)


def simule(xu, faiz, oranlar, bas):
    """xu: XU030 kapanis Series; faiz: yillik % Series (ayni takvim); oranlar: [(tarih, w)]; bas: kayit tarihi.
    Donus: DataFrame[ORAN, SABIT, XU030, NAKIT, w] NAV (bas gunu kapanisi = 1)."""
    takvim = xu.index[xu.index >= pd.Timestamp(bas)]
    if len(takvim) < 2:
        return None
    r_xu = xu.pct_change().reindex(takvim)
    gun = pd.Series(takvim[1:] - takvim[:-1], index=takvim[1:]).dt.days
    r_n = (faiz.reindex(takvim).shift(1) / 100 * gun / 365).reindex(takvim)
    nav = {"ORAN": [1.0], "SABIT": [1.0], "XU030": [1.0], "NAKIT": [1.0]}
    w_onceki, ws = None, []

    def w_t(t):
        g = [w for d, w in oranlar if d < t]
        return g[-1] if g else None
    for i in range(1, len(takvim)):
        t0, t = takvim[i - 1], takvim[i]
        w = w_t(t0 + pd.Timedelta(days=1))           # t0 kapanisinda bilinen son kayit
        if w is None:
            w = w_onceki if w_onceki is not None else 0.0
        mal = abs(w - w_onceki) * MALIYET_TEK if w_onceki is not None else w * MALIYET_TEK
        rx, rn = float(r_xu[t]), float(r_n[t])
        nav["ORAN"].append(nav["ORAN"][-1] * (1 + w * rx + (1 - w) * rn - mal))
        nav["SABIT"].append(nav["SABIT"][-1] * (1 + SABIT_ORAN * rx + (1 - SABIT_ORAN) * rn - (SABIT_ORAN * MALIYET_TEK if i == 1 else 0)))
        nav["XU030"].append(nav["XU030"][-1] * (1 + rx))
        nav["NAKIT"].append(nav["NAKIT"][-1] * (1 + rn))
        ws.append(w)
        w_onceki = w
    D = pd.DataFrame(nav, index=takvim)
    D["w"] = [None] + ws
    return D


def olcu(D):
    gun = len(D) - 1
    out = {"gun": gun}
    for c in ("ORAN", "SABIT", "XU030", "NAKIT"):
        s = D[c]
        out[c] = {"toplam_pct": round((s.iloc[-1] - 1) * 100, 3), "maks_dusus_pct": round(((s / s.cummax()) - 1).min() * 100, 3)}
    for b in ("NAKIT", "SABIT", "XU030"):
        f_ = (D["ORAN"].pct_change() - D[b].pct_change()).dropna()
        t = float(f_.mean() / (f_.std() / len(f_) ** 0.5)) if len(f_) > 2 and f_.std() > 0 else None
        out[f"ORAN-{b}"] = {"toplam_fark_pct": round(out["ORAN"]["toplam_pct"] - out[b]["toplam_pct"], 3),
                            "t_gunluk": round(t, 2) if t is not None else None}
    return out


def hukum(o):
    if o["gun"] < MIN_GUN:
        return f"BEKLIYOR ({o['gun']}/{MIN_GUN} islem gunu)"
    n, s = o["ORAN-NAKIT"]["toplam_fark_pct"], o["ORAN-SABIT"]["toplam_fark_pct"]
    return "ILERI_TEYIT" if (n > 0 and s > 0) else ("ILERI_RED" if (n < 0 and s < 0) else "KARISIK")


def main():
    from portfoy_kiyas import faiz_serisi
    from h_testleri import _cek, sha256
    os.makedirs(CIKTI, exist_ok=True)
    kt = kayit_tarihi()
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "on_kayit_sha256": sha256(ON_KAYIT), "kayit_tarihi": kt,
           "sabit_oran": SABIT_ORAN, "min_gun": MIN_GUN}
    if not kt:
        out["durum"] = "ON_KAYIT_ONAYLANMADI"
        out["not"] = f"{ON_KAYIT} satir basinda '**Durum:** ONAYLANDI' ile main'e commit edilmeden ileri donem baslamaz."
    else:
        xu = _cek("XU030", False)["Close"]
        kararlar = json.load(open("data/tcmb_ppk.json", encoding="utf-8"))["kararlar"]
        faiz = faiz_serisi(xu.index, kararlar)
        kay = (json.load(open("data/faktor_portfoy/secim_gecmisi.json", encoding="utf-8")).get("kayitlar") or [])
        D = simule(xu, faiz, oran_serisi(kay), kt)
        if D is None:
            out["durum"] = "VERI_YOK (kayit tarihinden sonra en az iki islem gunu gerekir)"
        else:
            D.to_csv(f"{CIKTI}/nav.csv")
            o = olcu(D)
            out.update({"durum": "OLCULDU", "olcu": o, "hukum": hukum(o), "son_oran": D["w"].dropna().iloc[-1] if D["w"].notna().any() else None,
                        "ikinci_bakis_gunu": IKINCI_BAKIS})
    json.dump(out, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    L = ["# Oran kurali ileri golge olcumu", "", f"On kayit: {ON_KAYIT} · kayit tarihi {kt or '-'} · durum {out['durum']}", ""]
    if out.get("olcu"):
        o = out["olcu"]
        L += [f"Hukum: **{out['hukum']}** · {o['gun']} islem gunu · son oran {out.get('son_oran')}", "",
              "| Portfoy | Toplam % | Maks dusus % |", "|---|---|---|"] + \
             [f"| {c} | {o[c]['toplam_pct']} | {o[c]['maks_dusus_pct']} |" for c in ("ORAN", "SABIT", "XU030", "NAKIT")] + \
             ["", "| Fark | Toplam fark (puan) | t (gunluk) |", "|---|---|---|"] + \
             [f"| ORAN-{b} | {o['ORAN-' + b]['toplam_fark_pct']} | {o['ORAN-' + b]['t_gunluk']} |" for b in ("NAKIT", "SABIT", "XU030")]
    elif out.get("not"):
        L.append(out["not"])
    L += ["", "Salt olcum; emir uretmez. Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
