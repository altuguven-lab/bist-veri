"""
LIKIDITE PANOSU (09.12.2026, paket99) - SALT OLCUM. Pine'a dokunmaz, sinyal/emir uretmez. TAVSIYE DEGILDIR.

Soru (Altug, 09.12): "Piyasayi bilancolar degil likidite hareket ettirir (Druckenmiller). Likidite hareketlerini dogru izleyebiliyor muyuz?"
Bu betik yurt ici ve kuresel likiditeyi HAFTALIK (Cuma) olarak, YALNIZ O CUMA BILINEN veriyle (yayim gecikmesi uygulanarak) olcer,
bilesenleri kendi 3 yillik gecmisine gore z-skora cevirir ve bilesik skor + rejim (GEVSEK / NOTR / SIKI) yazar.
Rejimin P1'e katkisi ayrica ON_KAYIT_LIKIDITE.md ile (likidite_test.py) olculur; bu pano hukum vermez.

Kaynaklar (hepsi otomatik, elle giris yok):
  - TCMB EVDS (anahtar TCMB_EVDS_API_KEY ortam degiskeninden; kodda/ciktida yazilmaz)
  - FRED fredgraph.csv (St. Louis Fed; robots.txt'te serbest, istekler arasi >= 1 sn)
  - Yahoo (yfinance): DXY (DX-Y.NYB), ABD 10Y (^TNX)
Cikti: data/likidite/pano.json, data/likidite/pano.md, data/likidite/haftalik.csv, data/likidite/rejim_kayit.json (yalniz ekleme)
"""
import datetime as dt
import io
import json
import os
import sys
import time
import urllib.request

import numpy as np
import pandas as pd

CIKTI = "data/likidite"
Z_PENCERE, Z_MIN = 156, 104          # hafta: 3 yil pencere, en az 2 yil
Z_KIRP = 3.0
ESIK = 0.5                           # bilesik z >= +0,5 GEVSEK, <= -0,5 SIKI
MIN_BILESEN = 5                      # bilesik skor icin en az 5 bilesen
VERI_BAS = dt.date(2010, 1, 1)

# Bilesenler. isaret: +1 ise artis = daha bol likidite. gecikme: gozlem tarihinden yayima kadar (takvim gunu, temkinli).
# donusum: "duzey" | "fark" (n hafta) | "yuzde" (n hafta % degisim) | "toplam" (n hafta toplami)
BILESENLER = [
    {"kod": "TR_FONLAMA_MALIYETI", "ad": "TCMB ag. ort. fonlama maliyeti (AOFM) 13 hafta degisimi", "kaynak": "evds", "seri": "TP.APIFON4",
     "gecikme": 1, "donusum": ("fark", 13), "isaret": -1, "grup": "TR"},
    {"kod": "TR_SISTEM_LIKIDITESI", "ad": "Gun basi toplam likidite / M3", "kaynak": "oran", "pay": "TP.PPIGBTL", "payda": "TP.HPBITABLO1.18",
     "gecikme": 1, "payda_gecikme": 13, "donusum": ("duzey", 0), "isaret": +1, "grup": "TR"},
    {"kod": "TR_M3", "ad": "M3 para arzi 13 hafta % degisimi", "kaynak": "evds", "seri": "TP.HPBITABLO1.18",
     "gecikme": 13, "donusum": ("yuzde", 13), "isaret": +1, "grup": "TR"},
    {"kod": "TR_YABANCI_HISSE", "ad": "Yabanci hisse net alimi, 4 hafta toplami (mn USD)", "kaynak": "evds", "seri": "TP.MKNETHAR.M7",
     "gecikme": 8, "donusum": ("toplam", 4), "isaret": +1, "grup": "TR"},
    {"kod": "TR_REZERV", "ad": "TCMB brut rezerv 4 hafta degisimi (mn USD)", "kaynak": "evds", "seri": "TP.AB.TOPLAM",
     "gecikme": 8, "donusum": ("fark", 4), "isaret": +1, "grup": "TR"},
    {"kod": "KU_FED_NET_LIKIDITE", "ad": "Fed net likidite (WALCL - WTREGEN - RRPONTSYD) 13 hafta degisimi (mlr USD)", "kaynak": "fed_net",
     "gecikme": 2, "donusum": ("fark", 13), "isaret": +1, "grup": "KURESEL"},
    {"kod": "KU_DOLAR", "ad": "DXY 4 hafta % degisimi", "kaynak": "yahoo", "seri": "DX-Y.NYB",
     "gecikme": 1, "donusum": ("yuzde", 4), "isaret": -1, "grup": "KURESEL"},
    {"kod": "KU_ABD10Y", "ad": "ABD 10 yillik faiz 4 hafta degisimi (puan)", "kaynak": "yahoo", "seri": "^TNX",
     "gecikme": 1, "donusum": ("fark", 4), "isaret": -1, "grup": "KURESEL"},
]
# Yalniz bilgi (bilesige girmez): isaret yorumu belirsiz. Pozitif net fonlama sistemin TCMB'den borclandigini (TL acigi),
# negatif deger TCMB'nin fazla TL'yi cektigini gosterir; yon, rezerv hareketine ve sterilizasyona gore degisir.
BILGI_SERILERI = {"TP.APIFON3": "TCMB net fonlama (bin TL)", "TP.APIFON2.TOP": "Sterilizasyon (bin TL)",
                  "TP.PPIBSM": "Bankalar serbest mevduati (bin TL)", "TP.HPBITABLO1.11": "M2 (bin TL)"}
# paket199 (EK1): WTREGEN FRED'de MILYON USD'dir (sayfa: "Millions of U.S. Dollars"); 23.12'ye kadar milyar sayiliyordu.
FRED = {"WALCL": 1e-3, "WTREGEN": 1e-3, "RRPONTSYD": 1.0}    # milyar USD'ye cevrim: WALCL ve WTREGEN milyon, RRPONTSYD milyar
FRED_HATALI = {"WALCL": 1e-3, "WTREGEN": 1.0, "RRPONTSYD": 1.0}   # yalniz EK1 kiyasi icin (eski, hatali birim)
FRED_ARALIK = {"WALCL": (2000, 12000), "WTREGEN": (0, 3000), "RRPONTSYD": (0, 4000)}   # milyar USD; son deger disindaysa seri kullanilmaz
FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={seri}"


# ------------------------------------------------------------------ veri
def evds_seri(kod, anahtar, bas=VERI_BAS):
    from geriye_p3 import evds_parcali
    out = {}
    for x in evds_parcali(kod, bas, dt.date.today(), anahtar, gun=900):
        try:
            out[pd.to_datetime(x["tarih"], format="%d-%m-%Y")] = float(x["deger"])
        except (ValueError, KeyError, TypeError):
            continue
    return pd.Series(out, dtype=float).sort_index()


def fred_seri(kod):
    istek = urllib.request.Request(FRED_URL.format(seri=kod), headers={"User-Agent": "bist-veri-arastirma-botu"})
    with urllib.request.urlopen(istek, timeout=30) as y:
        ham = y.read().decode("utf-8", errors="replace")
    time.sleep(1.1)                                              # robots.txt crawl-delay 1
    return fred_csv_coz(ham)


def fred_csv_coz(ham):
    df = pd.read_csv(io.StringIO(ham))
    df.columns = ["tarih", "deger"]
    df["deger"] = pd.to_numeric(df["deger"], errors="coerce")
    s = df.dropna().set_index(pd.to_datetime(df.dropna()["tarih"]))["deger"]
    return s.sort_index()


def yahoo_seri(kod):
    import yfinance as yf
    df = yf.Ticker(kod).history(start=str(VERI_BAS), interval="1d", auto_adjust=False)
    s = df["Close"].dropna()
    s.index = pd.to_datetime(s.index).tz_localize(None).normalize()
    return s


def birim_denetle(f):
    """paket199: milyar USD'ye cevrilen son deger makul aralikta degilse ValueError (birim degisikligi sessizce gecmesin)."""
    for k, s in f.items():
        son = float(s.iloc[-1]) * FRED[k]
        alt, ust = FRED_ARALIK[k]
        if not alt <= son <= ust:
            raise ValueError(f"BIRIM_SUPHELI {k}: {son:.0f} milyar USD")


def fed_net(walcl, tga, rrp, birim=None):
    """Haftalik (WALCL Carsamba) net likidite, milyar USD. TGA ve RRP o tarihteki son degerle hizalanir."""
    b = birim or FRED
    w = walcl * b["WALCL"]
    t = tga.reindex(w.index, method="ffill") * b["WTREGEN"]
    r = rrp.reindex(w.index, method="ffill").fillna(0.0) * b["RRPONTSYD"]        # RRP 2013 oncesi pratikte sifir
    return (w - t - r).dropna()


# ------------------------------------------------------------------ nokta-zaman donusum
def cumalar(bas, bit):
    return pd.date_range(pd.Timestamp(bas), pd.Timestamp(bit), freq="W-FRI")


def bilinen(seri, gecikme, gunler):
    """Her Cuma icin, (gozlem tarihi + gecikme) <= Cuma olan SON gozlem. Gelecek bilgisi yok."""
    if seri is None or len(seri) == 0:
        return pd.Series(np.nan, index=gunler)
    s = seri.copy()
    s.index = s.index + pd.Timedelta(days=gecikme)
    s = s[~s.index.duplicated(keep="last")].sort_index()
    return s.reindex(s.index.union(gunler)).ffill().reindex(gunler)


def donustur(h, donusum):
    tur, n = donusum
    if tur == "duzey":
        return h
    if tur == "fark":
        return h - h.shift(n)
    if tur == "yuzde":
        return (h / h.shift(n) - 1) * 100
    if tur == "toplam":
        return h.rolling(n, min_periods=n).sum()
    raise ValueError(tur)


def toplam_bilinen(seri, gecikme, gunler, n):
    """Akim serisi (haftalik net alim): her Cuma bilinen SON n gozlemin toplami (eksik hafta ikinci kez sayilmaz)."""
    out = []
    s = seri.copy()
    s.index = s.index + pd.Timedelta(days=gecikme)
    for g in gunler:
        x = s[s.index <= g]
        out.append(float(x.iloc[-n:].sum()) if len(x) >= n else np.nan)
    return pd.Series(out, index=gunler)


def zskor(x):
    """Gecmis 156 haftalik pencereye gore z (o haftanin degeri pencereye dahil DEGIL), +-3'te kirpilir."""
    gecmis = x.shift(1).rolling(Z_PENCERE, min_periods=Z_MIN)
    z = (x - gecmis.mean()) / gecmis.std()
    return z.clip(-Z_KIRP, Z_KIRP)


def rejim(z):
    if z is None or not np.isfinite(z):
        return "VERI_YOK"
    return "GEVSEK" if z >= ESIK else ("SIKI" if z <= -ESIK else "NOTR")


def haftalik_tablo(ham, gunler):
    """ham: {seri_kodu: pd.Series}. Donus: bilesen degerleri, z'ler, grup ve bilesik skor (haftalik DataFrame)."""
    df = pd.DataFrame(index=gunler)
    for b in BILESENLER:
        if b["kaynak"] == "oran":
            p, q = ham.get(b["pay"]), ham.get(b["payda"])
            hp, hq = bilinen(p, b["gecikme"], gunler), bilinen(q, b["payda_gecikme"], gunler)
            deger = hp / hq * 100
        elif b["donusum"][0] == "toplam":
            s = ham.get(b["seri"])
            deger = toplam_bilinen(s, b["gecikme"], gunler, b["donusum"][1]) if s is not None and len(s) else pd.Series(np.nan, index=gunler)
        else:
            anahtar = "FED_NET" if b["kaynak"] == "fed_net" else b["seri"]
            deger = donustur(bilinen(ham.get(anahtar), b["gecikme"], gunler), b["donusum"])
        df[b["kod"]] = deger
        df["z_" + b["kod"]] = zskor(deger) * b["isaret"]
    zk = [c for c in df.columns if c.startswith("z_")]
    say = df[zk].notna().sum(axis=1)
    df["bilesen_sayisi"] = say
    df["z_bilesik"] = df[zk].mean(axis=1).where(say >= MIN_BILESEN)
    for grup in ("TR", "KURESEL"):
        kol = ["z_" + b["kod"] for b in BILESENLER if b["grup"] == grup]
        df["z_" + grup] = df[kol].mean(axis=1).where(df[kol].notna().sum(axis=1) >= 2)
    df["rejim"] = [rejim(z) for z in df["z_bilesik"]]
    return df


# ------------------------------------------------------------------ toplama
def veri_topla(anahtar):
    ham, hatalar = {}, []
    evds_kodlar = sorted({b.get("seri") for b in BILESENLER if b["kaynak"] == "evds"}
                         | {b.get(k) for b in BILESENLER if b["kaynak"] == "oran" for k in ("pay", "payda")} | set(BILGI_SERILERI))
    for kod in evds_kodlar:
        try:
            ham[kod] = evds_seri(kod, anahtar)
        except Exception as e:                                      # noqa: BLE001
            hatalar.append(f"EVDS {kod}: {type(e).__name__}")
    try:
        f = {k: fred_seri(k) for k in FRED}
        birim_denetle(f)
        ham["FED_NET"] = fed_net(f["WALCL"], f["WTREGEN"], f["RRPONTSYD"])
        ham["FED_NET_HATALI"] = fed_net(f["WALCL"], f["WTREGEN"], f["RRPONTSYD"], FRED_HATALI)     # yalniz EK1 kiyasi
    except Exception as e:                                          # noqa: BLE001
        hatalar.append(f"FRED: {e}" if str(e).startswith("BIRIM_SUPHELI") else f"FRED: {type(e).__name__}")
    for b in BILESENLER:
        if b["kaynak"] == "yahoo":
            try:
                ham[b["seri"]] = yahoo_seri(b["seri"])
            except Exception as e:                                  # noqa: BLE001
                hatalar.append(f"Yahoo {b['seri']}: {type(e).__name__}")
    return ham, hatalar


def son_cuma(bugun):
    return pd.Timestamp(bugun) - pd.Timedelta(days=(pd.Timestamp(bugun).weekday() - 4) % 7)


def bilgi_ozet(ham):
    out = {}
    for kod, ad in BILGI_SERILERI.items():
        s = ham.get(kod)
        if s is None or not len(s):
            out[kod] = {"ad": ad, "durum": "VERI_YOK"}
            continue
        out[kod] = {"ad": ad, "son_tarih": str(s.index[-1].date()), "son": round(float(s.iloc[-1]), 2),
                    "4_hafta_once": round(float(s[s.index <= s.index[-1] - pd.Timedelta(days=28)].iloc[-1]), 2)
                    if (s.index <= s.index[-1] - pd.Timedelta(days=28)).any() else None}
    return out


def yaz(df, ham, hatalar, simdi):
    os.makedirs(CIKTI, exist_ok=True)
    df.to_csv(f"{CIKTI}/haftalik.csv", float_format="%.4f")
    gecerli = df.dropna(subset=["z_bilesik"])
    son = gecerli.iloc[-1] if len(gecerli) else None
    bilesen = []
    for b in BILESENLER:
        v = df[b["kod"]].dropna()
        z = df["z_" + b["kod"]].dropna()
        bilesen.append({"kod": b["kod"], "ad": b["ad"], "grup": b["grup"], "kaynak": b.get("seri") or b["kaynak"],
                        "yayim_gecikmesi_gun": b["gecikme"],
                        "son_deger": round(float(v.iloc[-1]), 3) if len(v) else None,
                        "z": round(float(z.iloc[-1]), 2) if len(z) else None,
                        "z_tarih": str(z.index[-1].date()) if len(z) else None})
    pano = {"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"),
            "hafta": str(son.name.date()) if son is not None else None,
            "z_bilesik": round(float(son["z_bilesik"]), 2) if son is not None else None,
            "z_TR": round(float(son["z_TR"]), 2) if son is not None and np.isfinite(son["z_TR"]) else None,
            "z_KURESEL": round(float(son["z_KURESEL"]), 2) if son is not None and np.isfinite(son["z_KURESEL"]) else None,
            "rejim": son["rejim"] if son is not None else "VERI_YOK",
            "bilesen_sayisi": int(son["bilesen_sayisi"]) if son is not None else 0,
            "bilesenler": bilesen, "bilgi_serileri": bilgi_ozet(ham), "hatalar": hatalar,
            "son_12_hafta": [{"hafta": str(i.date()), "z": round(float(r["z_bilesik"]), 2), "rejim": r["rejim"]}
                             for i, r in gecerli.tail(12).iterrows()],
            "not": "Salt olcum, tavsiye degildir. Rejimin getiriye katkisi ON_KAYIT_LIKIDITE.md ile ileri donemde olculur; o hukum gelene kadar islem karari icin kullanilmaz."}
    with open(f"{CIKTI}/pano.json", "w", encoding="utf-8") as f:
        json.dump(pano, f, ensure_ascii=False, indent=1)
    with open(f"{CIKTI}/pano.md", "w", encoding="utf-8") as f:
        f.write(md(pano))
    kayit_ekle(pano)
    return pano


def kayit_ekle(pano, yol=None):
    """Ileri donem icin nokta-zaman kaydi: her hafta bir kez eklenir, var olan satir DEGISTIRILMEZ."""
    yol = yol or f"{CIKTI}/rejim_kayit.json"
    try:
        kayit = json.load(open(yol, encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        kayit = []
    if pano.get("hafta") and pano.get("z_bilesik") is not None and all(k["hafta"] != pano["hafta"] for k in kayit):
        kayit.append({"hafta": pano["hafta"], "z_bilesik": pano["z_bilesik"], "rejim": pano["rejim"],
                      "kayit_utc": pano["uretim_utc"], "bilesen_sayisi": pano["bilesen_sayisi"]})
        with open(yol, "w", encoding="utf-8") as f:
            json.dump(kayit, f, ensure_ascii=False, indent=1)
    return kayit


def md(p):
    s = [f"# Likidite panosu — hafta {p['hafta']}", "",
         f"Uretim {p['uretim_utc']} UTC. Salt olcum, tavsiye degildir. Her bilesen yalniz o Cuma yayimlanmis veriyle hesaplanir.", "",
         f"**Bilesik z: {p['z_bilesik']} → {p['rejim']}** (TR {p['z_TR']}, Kuresel {p['z_KURESEL']}; {p['bilesen_sayisi']}/{len(BILESENLER)} bilesen)", "",
         "| Bilesen | Grup | Son deger | z (isaretli) | Tarih | Yayim gecikmesi |", "|---|---|---|---|---|---|"]
    for b in p["bilesenler"]:
        s.append(f"| {b['ad']} | {b['grup']} | {b['son_deger']} | {b['z']} | {b['z_tarih']} | {b['yayim_gecikmesi_gun']} g |")
    s += ["", "z > 0 daha bol likidite demektir (isaret uygulanmis). Esik ±0,5. Pencere: onceki 156 hafta.", "",
          "## Yalniz bilgi (bilesige girmez)", ""]
    for kod, b in p["bilgi_serileri"].items():
        s.append(f"- {b['ad']} (`{kod}`): {b.get('son', '—')} ({b.get('son_tarih', '—')}); 4 hafta once {b.get('4_hafta_once', '—')}")
    if p["hatalar"]:
        s += ["", "## Cekilemeyenler", ""] + [f"- {h}" for h in p["hatalar"]]
    s += ["", "## Son 12 hafta", "", "| Hafta | z | Rejim |", "|---|---|---|"]
    s += [f"| {x['hafta']} | {x['z']} | {x['rejim']} |" for x in p["son_12_hafta"]]
    return "\n".join(s) + "\n"


def main():
    anahtar = os.environ.get("TCMB_EVDS_API_KEY")
    if not anahtar:
        print("HATA: TCMB_EVDS_API_KEY yok", file=sys.stderr)
        sys.exit(1)
    simdi = dt.datetime.now(dt.timezone.utc)
    ham, hatalar = veri_topla(anahtar)
    df = haftalik_tablo(ham, cumalar(VERI_BAS, son_cuma(simdi.date())))
    p = yaz(df, ham, hatalar, simdi)
    print(f"Likidite: hafta {p['hafta']} z {p['z_bilesik']} {p['rejim']} | hata {len(hatalar)}")


if __name__ == "__main__":
    main()
