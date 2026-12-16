"""
H16 - V163 ALARM DENGESI PIYASA YONUNU ONCEDEN GOSTERIYOR MU? (16.12.2026, paket144). Uygulanan on kayit: ON_KAYIT_H16.md (23.11.2026).
Bu kod on kayittaki tanimlari AYNEN uygular; esik, ufuk, gecikme ya da alt grup degistirilmez. Salt olcum, tavsiye degildir.
  Olay: data/alarm_karne_olaylar.csv, schemaVersion "v163" ile baslar, taban_gun >= 2026-11-24, GUNLUK_OZET ve STOP_KIRILDI haric;
        ayni (sembol, sinyal, gun) tek olay.
  S_d = (Y_d - A_d) / evren   (Y/A: en az bir YUKARI / ASAGI alarm ureten farkli hisse sayisi; evren = kapsama kaydindaki beklenen)
  D_d = (G_d - C_d) / (G_d + C_d)   (G: giris sinifi, C: cikis sinifi hisse sayisi; G + C = 0 ise gun H16c'den cikar)
  r_d = ln(P_d / P_{d-1}), R1_d = ln(P_{d+1} / P_d), R3_d = ln(P_{d+3} / P_d); P = XU100 kapanisi (borsaistanbul.com resmi gecmis;
        yoksa Yahoo arsivi, gun isaretlenir).
  Kapsam disi: gunluk ozet kapsamasi < %80 (kayit yoksa da disarida tutulur ve ayri sayilir).
  Model: R = a + b*S + c*r ; test istatistigi b'nin t degeri (H16b: Newey-West gecikme 3). Plasebo: sinyal serisi 5 gunluk bloklarla
        karistirilir, 10.000 simulasyon, tohum 20261123; p = P(|t_plasebo| >= |t_gercek|).
  Resmi bakis: her ayin son islem gunu kapanisindan sonraki ilk calisma; data/h16/bakis.json'a EKLENIR, sonradan degistirilmez.
        31.12.2026 bakisi yalniz durum raporudur. Karar: >= 40 gun ve p < 0,002 -> ERKEN_GECTI; aksi DEVAM.
        Son bakis 30.04.2027: >= 60 gun ve p < 0,05 -> GECTI, degilse KALDI; < 60 gun -> VERI_YETERSIZ.
  Ara tablolar (data/h16/ara.json) hukum DEGILDIR.
"""
import csv
import datetime as dt
import glob
import gzip
import json
import math
import os
import sys

BASLANGIC = "2026-11-24"
ILK_RESMI = "2026-12-31"
SON_BAKIS = "2027-04-30"
GIRIS = {"P1_KALITELI_AL", "P1_AL", "P2_ERKEN_AL", "P2_DIP_DONUS", "P2_DESTEK_DONUS", "P2_ADAY", "P3_SKOR_AL", "EKLEME_ADAYI"}
CIKIS = {"ACIL_CIK", "POZ_AZALT", "IC_STOP"}
HARIC = {"GUNLUK_OZET", "STOP_KIRILDI"}
TOHUM, SIM, BLOK = 20261123, 10_000, 5
ERKEN_GUN, ERKEN_P, SON_GUN, SON_P = 40, 0.002, 60, 0.05
KAPSAMA_ESIK = 0.80
DIZIN = "data/h16"


def oku(yol):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except (OSError, ValueError):
        return None


# ---------------------------------------------------------------- veri
def olaylar(yol="data/alarm_karne_olaylar.csv"):
    tek, surumler = {}, set()
    for x in csv.DictReader(open(yol, encoding="utf-8")):
        if not (x.get("schemaVersion") or "").startswith("v163") or (x.get("taban_gun") or "") < BASLANGIC or x.get("sinyal") in HARIC:
            continue
        tek[(x["sembol"], x["sinyal"], x["taban_gun"])] = x
        surumler.add(x["schemaVersion"])
    return list(tek.values()), sorted(surumler)


def islem_gunleri(bas, bit, tatiller):
    g, out = dt.date.fromisoformat(bas), []
    while g <= bit:
        if g.weekday() < 5 and g.isoformat() not in tatiller:
            out.append(g.isoformat())
        g += dt.timedelta(days=1)
    return out


def fiyatlar():
    p, kaynak = {}, {}
    for yol in sorted(glob.glob("data/arsiv/gunluk/*/*/*.json.gz")):
        try:
            d = json.load(gzip.open(yol))
            i = d["alanlar"].index("kapanis")
            v = (d.get("veri") or {}).get("XU100")
            if v and v[i]:
                p[d["tarih"]], kaynak[d["tarih"]] = float(v[i]), "yahoo_arsiv"
        except (OSError, ValueError, KeyError, IndexError):
            continue
    for gun, k in (oku("data/bist_resmi_gecmis.json") or {}).items():          # resmi kapanis onceliklidir
        v = (k.get("XU100") or {}).get("son")
        if v:
            p[gun], kaynak[gun] = float(v), "borsaistanbul"
    return p, kaynak


def gunluk_seri(ola, gunler, kapsama, fiyat):
    """Her islem gunu icin S, D, r, R1, R3 ve dislama nedeni."""
    by = {}
    for x in ola:
        by.setdefault(x["taban_gun"], []).append(x)
    out = []
    for i, d in enumerate(gunler):
        k = kapsama.get(d)
        satir = {"gun": d}
        if not k:
            satir["disarida"] = "kapsama_kaydi_yok"
        elif k.get("beklenen") and k.get("gelen", 0) / k["beklenen"] < KAPSAMA_ESIK:
            satir["disarida"] = "kapsama_80_alti"
        evren = (k or {}).get("beklenen") or 32
        o = by.get(d, [])
        y = {x["sembol"] for x in o if x.get("yon") == "YUKARI"}
        a = {x["sembol"] for x in o if x.get("yon") == "ASAGI"}
        g = {x["sembol"] for x in o if x["sinyal"] in GIRIS}
        c = {x["sembol"] for x in o if x["sinyal"] in CIKIS}
        satir.update({"Y": len(y), "A": len(a), "G": len(g), "C": len(c), "S": (len(y) - len(a)) / evren,
                      "D": (len(g) - len(c)) / (len(g) + len(c)) if (len(g) + len(c)) else None})
        def lg(j0, j1):
            if j0 < 0 or j1 >= len(gunler) or gunler[j0] not in fiyat or gunler[j1] not in fiyat:
                return None
            return math.log(fiyat[gunler[j1]] / fiyat[gunler[j0]])
        satir.update({"r": lg(i - 1, i), "R1": lg(i, i + 1), "R3": lg(i, i + 3)})
        out.append(satir)
    return out


# ---------------------------------------------------------------- istatistik (numpy)
def ols_t(y, x_sinyal, x_kontrol, nw_gecikme=0):
    import numpy as np
    y = np.asarray(y, float)
    X = np.column_stack([np.ones(len(y)), np.asarray(x_sinyal, float), np.asarray(x_kontrol, float)])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    e = y - X @ beta
    n, k = X.shape
    if nw_gecikme:
        S = (X * e[:, None]).T @ (X * e[:, None])
        for L in range(1, nw_gecikme + 1):
            w = 1 - L / (nw_gecikme + 1)
            G = (X[L:] * e[L:, None]).T @ (X[:-L] * e[:-L, None])
            S += w * (G + G.T)
        V = XtX_inv @ S @ XtX_inv
    else:
        V = XtX_inv * (e @ e) / max(n - k, 1)
    se = math.sqrt(max(V[1, 1], 1e-300))
    return float(beta[1]), float(beta[1] / se)


def blok_karistir(seri, rng):
    bloklar = [seri[i:i + BLOK] for i in range(0, len(seri), BLOK)]
    sira = rng.permutation(len(bloklar))
    return [v for j in sira for v in bloklar[j]]


def plasebo_p(y, s, r, nw, t_gercek, sim=SIM, tohum=TOHUM):
    import numpy as np
    rng = np.random.default_rng(tohum)
    buyuk = 0
    for _ in range(sim):
        _, t = ols_t(y, blok_karistir(list(s), rng), r, nw)
        buyuk += abs(t) >= abs(t_gercek)
    return buyuk / sim


def spearman(a, b):
    import numpy as np
    ra, rb = np.argsort(np.argsort(a)), np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1]) if len(a) > 2 else None


def iddia(seri, sinyal, hedef, nw, sim=SIM, yalniz_sayim=False):
    sat = [x for x in seri if not x.get("disarida") and x.get(sinyal) is not None and x.get(hedef) is not None and x.get("r") is not None]
    n = len(sat)
    out = {"n": n}
    if yalniz_sayim:                                                   # ara tablo: t/p hesaplanmaz (erken bakis onlenir)
        out["durum"] = "ARA_SAYIM"
        return out
    if n < 8:
        out["durum"] = "AZ_GOZLEM"
        return out
    s, y, r = [x[sinyal] for x in sat], [x[hedef] for x in sat], [x["r"] for x in sat]
    b, t = ols_t(y, s, r, nw)
    p = plasebo_p(y, s, r, nw, t, sim)
    sirali = sorted(zip(s, y))
    uc = [sirali[i * n // 3:(i + 1) * n // 3] for i in range(3)]
    out.update({"b": round(b, 6), "t": round(t, 3), "plasebo_p": round(p, 4), "yon": "pozitif (momentum)" if b > 0 else "negatif (karsit)",
                "ek": {"spearman": round(spearman(s, y), 3), "ucte_bir_ort_getiri_pct": [round(sum(v for _, v in d) / len(d) * 100, 3) if d else None for d in uc],
                       "isabet": round(sum(1 for a_, b_ in zip(s, y) if a_ * b_ > 0) / max(sum(1 for a_, b_ in zip(s, y) if a_ * b_ != 0), 1), 3)},
                "durum": "OK"})
    return out


def karar(sonuc, bakis_gunu):
    n, p = sonuc.get("n", 0), sonuc.get("plasebo_p")
    if bakis_gunu <= ILK_RESMI:
        return "DURUM_RAPORU (31.12 bakisi; karar verilmez)"
    if bakis_gunu >= SON_BAKIS:
        if n < SON_GUN:
            return "VERI_YETERSIZ"
        return "GECTI" if p is not None and p < SON_P else "KALDI"
    if n >= ERKEN_GUN and p is not None and p < ERKEN_P:
        return "ERKEN_GECTI"
    return "DEVAM"


# ---------------------------------------------------------------- resmi bakis takvimi
def ay_sonu_islem_gunu(yil, ay, tatiller):
    g = (dt.date(yil + (ay == 12), ay % 12 + 1, 1) - dt.timedelta(days=1))
    while g.weekday() >= 5 or g.isoformat() in tatiller:
        g -= dt.timedelta(days=1)
    return g


def bekleyen_bakis(bugun, tatiller, yapilmis):
    """Bugune kadar kapanmis ve henuz yapilmamis ilk resmi bakis (ay sonu islem gunu, ISO). 31.12.2026'dan once yoktur."""
    g = dt.date(2026, 12, 1)
    while g <= bugun:
        son = ay_sonu_islem_gunu(g.year, g.month, tatiller)
        if son.isoformat() >= ILK_RESMI and son < bugun and son.isoformat() not in yapilmis and son.isoformat() <= SON_BAKIS:
            return son.isoformat()
        g = dt.date(g.year + (g.month == 12), g.month % 12 + 1, 1)
    return None


def main():
    import yaml
    tatiller = {h["date"] for h in (yaml.safe_load(open("config/market_calendar.yml", encoding="utf-8")).get("full_day_holidays") or [])}
    bugun = dt.date.today()
    ola, surumler = olaylar()
    fiyat, fk = fiyatlar()
    kapsama = (oku("data/gunluk_ozet_kapsama.json") or {}).get("gunler") or {}
    os.makedirs(DIZIN, exist_ok=True)
    bakis_yol = f"{DIZIN}/bakis.json"
    bakislar = oku(bakis_yol) or {"not": "Yalniz ekleme; kayitlar sonradan degistirilmez (ON_KAYIT_H16.md).", "bakislar": []}
    yapilmis = {b["bakis_gunu"] for b in bakislar["bakislar"]}
    hedef_gun = bekleyen_bakis(bugun, tatiller, yapilmis)
    sinir = dt.date.fromisoformat(hedef_gun) if hedef_gun else bugun
    gunler = islem_gunleri(BASLANGIC, sinir + dt.timedelta(days=10), tatiller)
    seri = [x for x in gunluk_seri(ola, gunler, kapsama, fiyat) if x["gun"] <= sinir.isoformat()]
    for x in seri:                                                      # hedef getirisi sinirdan sonraki fiyata uzaniyorsa kullanilmaz
        i = gunler.index(x["gun"])
        if i + 1 >= len(gunler) or gunler[i + 1] > sinir.isoformat() and hedef_gun:
            x["R1"] = None
        if i + 3 >= len(gunler) or gunler[i + 3] > sinir.isoformat() and hedef_gun:
            x["R3"] = None
    ara = not hedef_gun
    sonuc = {"H16a": iddia(seri, "S", "R1", 0, yalniz_sayim=ara), "H16b": iddia(seri, "S", "R3", 3, yalniz_sayim=ara),
             "H16c": iddia(seri, "D", "R1", 0, yalniz_sayim=ara)}
    disarida = {}
    for x in seri:
        if x.get("disarida"):
            disarida[x["disarida"]] = disarida.get(x["disarida"], 0) + 1
    yahoo_gun = [x["gun"] for x in seri if fk.get(x["gun"]) == "yahoo_arsiv"]
    ozet = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "pencere": [BASLANGIC, sinir.isoformat()],
            "islem_gunu": len(seri), "disarida": disarida, "yahoo_fiyatli_gunler": yahoo_gun, "surumler": surumler,
            "olay_sayisi": len(ola), "sonuc": sonuc}
    if hedef_gun:
        for ad in sonuc:
            sonuc[ad]["karar"] = karar(sonuc[ad], hedef_gun)
        kayit = dict(ozet, bakis_gunu=hedef_gun, resmi=True)
        bakislar["bakislar"].append(kayit)
        json.dump(bakislar, open(bakis_yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"H16 RESMI BAKIS {hedef_gun}: " + "; ".join(f"{k} n={v.get('n')} t={v.get('t')} p={v.get('plasebo_p')} -> {v.get('karar')}" for k, v in sonuc.items()))
    else:
        ozet["not"] = "Ara tablo; hukum DEGILDIR ve t/p HESAPLANMAZ (yalniz gecerli gun sayisi ve veri kalitesi). Resmi bakis her ayin son islem gunu kapanisindan sonraki ilk calismada (ilk: 31.12.2026)."
        json.dump(ozet, open(f"{DIZIN}/ara.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("H16 ara tablo: " + "; ".join(f"{k} n={v.get('n')}" for k, v in sonuc.items()))
    json.dump(seri, open(f"{DIZIN}/gunluk_seri.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
