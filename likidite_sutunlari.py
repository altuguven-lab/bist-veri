"""
LIKIDITE, DORT SUTUN (23.12.2026, paket199) - BETIMLEME. Hukum, sinyal ya da emir uretmez. TAVSIYE DEGILDIR.

Soru: likidite "bol mu" degil, dort ayri yerde ne oluyor?
  FONLAMA            borc bulmak ne kadar pahali?      KREDI              bankalar veriyor mu?
  BILANCO_KAPASITESI risk tasiyacak yer var mi?        PIYASA_LIKIDITESI  fiyati bozmadan islem yapilabiliyor mu?

Yontem: her gosterge icin son 4 haftalik degisim, kendi gecmisindeki 4 haftalik degisimlerin standart sapmasina bolunur ve
isaretlenir (+ = daha bol). |deger| >= 0,5 ise yon yazilir. Sutun yonu gostergelerin ortalamasidir. Getiri testi YAPILMADI;
bu yuzden defterde deneme degildir ve L1 rejimine (likidite_pano.py) girmez.
BIST gostergesi: Amihud olcusu (|gunluk getiri| / islem hacmi TL), BIST 100 medyani; son 10 gun, onceki 20 gune gore.
Kaynak: TCMB EVDS, FRED (Chicago Fed NFCI alt endeksleri), Yahoo (VIX), depodaki gunluk BIST arsivi.
Cikti: data/likidite/dort_sutun.json, data/likidite/dort_sutun.md
"""
import datetime as dt
import glob
import gzip
import json
import os
import sys

import numpy as np
import pandas as pd

import likidite_pano as lp

CIKTI = "data/likidite"
ESIK, GUN, PENCERE_GUN, MIN_GECMIS = 0.5, 28, 1095, 26
BAYAT_GUN = {"evds": 21, "fred": 21, "yahoo": 7}
GOSTERGELER = [
    {"sutun": "FONLAMA", "grup": "TR", "ad": "TCMB ortalama fonlama maliyeti (%)", "kaynak": "evds", "seri": "TP.APIFON4", "isaret": -1},
    {"sutun": "FONLAMA", "grup": "TR", "ad": "TL mevduat faizi, 3 aya kadar (%)", "kaynak": "evds", "seri": "TP.TRY.MT02", "isaret": -1},
    {"sutun": "FONLAMA", "grup": "ABD", "ad": "Chicago Fed NFCI, risk alt endeksi", "kaynak": "fred", "seri": "NFCIRISK", "isaret": -1},
    {"sutun": "KREDI", "grup": "TR", "ad": "Kredi stoku, son 13 hafta artisi (%)", "kaynak": "evds", "seri": "TP.HPBITABLO6.1", "isaret": +1, "yuzde_hafta": 13},
    {"sutun": "KREDI", "grup": "TR", "ad": "TL ticari kredi faizi (%)", "kaynak": "evds", "seri": "TP.KTF17", "isaret": -1},
    {"sutun": "KREDI", "grup": "ABD", "ad": "Chicago Fed NFCI, kredi alt endeksi", "kaynak": "fred", "seri": "NFCICREDIT", "isaret": -1},
    {"sutun": "BILANCO_KAPASITESI", "grup": "TR", "ad": "Bankalar serbest mevduati (bin TL, 13 hafta %)", "kaynak": "evds", "seri": "TP.PPIBSM", "isaret": +1, "yuzde_hafta": 13},
    {"sutun": "BILANCO_KAPASITESI", "grup": "ABD", "ad": "Chicago Fed NFCI, kaldirac alt endeksi", "kaynak": "fred", "seri": "NFCILEVERAGE", "isaret": -1},
    {"sutun": "PIYASA_LIKIDITESI", "grup": "ABD", "ad": "VIX", "kaynak": "yahoo", "seri": "^VIX", "isaret": -1},
]
SUTUNLAR = {"FONLAMA": "Fonlama", "KREDI": "Kredi", "BILANCO_KAPASITESI": "Bilanço kapasitesi (dolaylı)", "PIYASA_LIKIDITESI": "Piyasa likiditesi"}


def yon(z):
    if z is None or not np.isfinite(z):
        return "VERI_YOK"
    return "GEVSIYOR" if z >= ESIK else "SIKISIYOR" if z <= -ESIK else "YATAY"


def olc(s, isaret, bugun, yuzde_hafta=None):
    """Haftalik (Cuma) hizali seride son 4 hafta degisimi / gecmis 4 haftalik degisimlerin std'si. Son gozlem pencereye girmez."""
    s = s.dropna().sort_index()
    s = s[s.index >= pd.Timestamp(bugun) - pd.Timedelta(days=PENCERE_GUN + 200)]
    if len(s) < 2:
        return None
    h = s.resample("W-FRI").last().ffill()
    if yuzde_hafta:
        h = (h.pct_change(yuzde_hafta) * 100).dropna()
    d = h.diff(GUN // 7).dropna()
    if len(d) < MIN_GECMIS + 1:
        return None
    std = float(d.iloc[:-1].std())
    z = float(np.clip(d.iloc[-1] / std, -3, 3)) * isaret if std > 0 else 0.0
    return {"son": round(float(h.iloc[-1]), 3), "tarih": str(s.index[-1].date()), "degisim_4h": round(float(d.iloc[-1]), 3), "z": round(z, 2)}


def bist_amihud(kok="data/arsiv/gunluk", uyeler=None, son=10, once=20):
    """BIST 100 medyan Amihud: son 10 gun / onceki 20 gun. >1 = ayni TL islem fiyati daha cok oynatiyor (likidite kotulesti)."""
    dosyalar = sorted(glob.glob(f"{kok}/*/*/*.json.gz"))[-(son + once + 1):]
    if len(dosyalar) < son + once + 1:
        return None
    gun, kap, hac = [], [], []
    for y in dosyalar:
        with gzip.open(y, "rt", encoding="utf-8") as f:
            d = json.load(f)
        v = {k: x for k, x in d["veri"].items() if not uyeler or k in uyeler}
        gun.append(d.get("tarih") or os.path.basename(y)[:2])
        kap.append({k: x[3] for k, x in v.items()})
        hac.append({k: (x[3] or 0) * (x[4] or 0) for k, x in v.items()})
    c = pd.DataFrame(kap, dtype=float)
    tl = pd.DataFrame(hac, dtype=float)
    r = c.pct_change(fill_method=None).abs()
    a = (r / tl.where(tl > 0) * 1e8).where(r <= 0.105).iloc[1:]             # 100 mn TL basina; bolunme/bedelsiz gunleri disarida
    g = a.median(axis=1)
    x, y = float(g.iloc[-son:].mean()), float(g.iloc[-(son + once):-son].mean())
    if not (np.isfinite(x) and np.isfinite(y)) or y <= 0:
        return None
    return {"son": round(x * 100, 3), "onceki": round(y * 100, 3), "oran": round(x / y, 2), "tarih": gun[-1], "hisse": int(c.shape[1]),
            "gunluk_medyan_hacim_mn": round(float(tl.iloc[-son:].median(axis=1).mean()) / 1e6)}


def bist_yonu(oran):
    return "SIKISIYOR" if oran >= 1.15 else "GEVSIYOR" if oran <= 0.87 else "YATAY"


def bist100(bugun):
    try:
        d = json.load(open("data/arsiv/endeks_uyelik_geri/bist100.json", encoding="utf-8"))["donemler"]
        uygun = [x for x in d.values() if x["bas"] <= str(bugun)]
        return set(max(uygun, key=lambda x: x["bas"])["uyeler"])
    except Exception:                                                  # noqa: BLE001
        return None


def cek(g, anahtar):
    if g["kaynak"] == "evds":
        return lp.evds_seri(g["seri"], anahtar, bas=dt.date.today() - dt.timedelta(days=PENCERE_GUN + 200))
    return lp.fred_seri(g["seri"]) if g["kaynak"] == "fred" else lp.yahoo_seri(g["seri"])


def uret(anahtar, bugun=None, cekici=cek):
    bugun = bugun or dt.date.today()
    sut = {k: {"ad": v, "gostergeler": []} for k, v in SUTUNLAR.items()}
    hata = []
    for g in GOSTERGELER:
        try:
            o = olc(cekici(g, anahtar), g["isaret"], bugun, g.get("yuzde_hafta"))
        except Exception as e:                                         # noqa: BLE001
            o = None
            hata.append(f"{g['seri']}: {type(e).__name__}")
        k = {"ad": g["ad"], "grup": g["grup"], "seri": g["seri"], **(o or {"z": None})}
        if o and (bugun - dt.date.fromisoformat(o["tarih"])).days > BAYAT_GUN[g["kaynak"]]:
            k["z"], k["bayat"] = None, True
        k["yon"] = "BAYAT" if k.get("bayat") else yon(k["z"])
        sut[g["sutun"]]["gostergeler"].append(k)
    a = bist_amihud(uyeler=bist100(bugun))
    if a:
        sut["PIYASA_LIKIDITESI"]["gostergeler"].insert(0, {"ad": "BIST 100 fiyat etkisi (Amihud, 100 mn TL islem basina %)", "grup": "TR", "seri": "depo arsivi",
                                                          "z": None, "yon": bist_yonu(a["oran"]), **a})
    for v in sut.values():
        for gr in ("TR", "ABD"):
            z = [x["z"] for x in v["gostergeler"] if x["grup"] == gr and x["z"] is not None]
            tek = [x["yon"] for x in v["gostergeler"] if x["grup"] == gr and x["z"] is None and x["yon"] in ("GEVSIYOR", "SIKISIYOR", "YATAY")]
            v[f"yon_{gr}"] = yon(float(np.mean(z))) if z else tek[0] if tek else "VERI_YOK"
    return {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "sutunlar": sut, "hatalar": hata,
            "not": "Betimleme; getiri testi yapilmadi. Portfoy, aday listesi ya da alarm karari icin kullanilmaz."}


def md(p):
    et = {"GEVSIYOR": "gevşiyor", "SIKISIYOR": "sıkışıyor", "YATAY": "yatay", "VERI_YOK": "veri yok", "BAYAT": "bayat"}
    s = ["# Likidite: dört sütun", "", f"Üretim {p['uretim_utc']} UTC. Betimlemedir; getiri testi yapılmadı, işlem kararı için kullanılmaz. Tavsiye değildir.", "",
         "| Sütun | Türkiye | ABD |", "|---|---|---|"]
    s += [f"| {v['ad']} | {et[v['yon_TR']]} | {et[v['yon_ABD']]} |" for v in p["sutunlar"].values()]
    s += ["", "| Sütun | Gösterge | Son | 4 hafta değişim | Yön | Tarih |", "|---|---|---|---|---|---|"]
    for v in p["sutunlar"].values():
        for g in v["gostergeler"]:
            d = f"{g['oran']} kat (önceki 20 güne göre)" if "oran" in g else g.get("degisim_4h", "—")
            s.append(f"| {v['ad']} | {g['ad']} ({g['grup']}) | {g.get('son', '—')} | {d} | {et[g['yon']]} | {g.get('tarih', '—')} |")
    s += ["", "Yön, son 4 haftanın değişimini göstergenin kendi geçmişiyle karşılaştırır; düzeyin iyi ya da kötü olduğunu söylemez.",
          "Bilanço kapasitesi doğrudan ölçülemiyor; göstergeler dolaylıdır. **Neden** sorusunu bu tablo cevaplamaz, haftalık kurul kaynakla cevaplar."]
    if p["hatalar"]:
        s += ["", "Çekilemeyenler: " + "; ".join(p["hatalar"])]
    return "\n".join(s) + "\n\nGözlem amaçlıdır, tavsiye değildir.\n"


def main():
    anahtar = os.environ.get("TCMB_EVDS_API_KEY")
    if not anahtar:
        print("HATA: TCMB_EVDS_API_KEY yok", file=sys.stderr)
        return 1
    p = uret(anahtar)
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(p, open(f"{CIKTI}/dort_sutun.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    open(f"{CIKTI}/dort_sutun.md", "w", encoding="utf-8").write(md(p))
    print("Dort sutun:", {k: (v["yon_TR"], v["yon_ABD"]) for k, v in p["sutunlar"].items()}, "| hata", len(p["hatalar"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
