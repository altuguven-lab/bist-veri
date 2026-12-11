#!/usr/bin/env python3
"""
CIKIS AILESI - IRE KOHORTU (09.12.2026, paket100). SALT OLCUM; Pine'a dokunmaz, emir uretmez. TAVSIYE DEGILDIR.
Kurallar: ON_KAYIT_CIKIS.md ("IRE kohortu" ve "Uygulama ayrintilari" bolumleri). Durum ONAYLANDI degilse hicbir sey yapmaz.
Bu betik ON_KAYIT_CIKIS.md'nin SHA-256'sini sonuca yazar.

Olcer: canli ACIL_CIK, POZ_AZALT (%50 pay), IC_STOP alarmlarinin "nakitte kal" degeri
        deger_H = nakit getirisi - hisse getirisi - %0,125   (giris -> H islem gunu sonraki kapanis; pozitif = cikis ise yaradi)
Kohortlar: S (tum olaylar; hukum) ve G (alarm aninda islem gunlugune gore net adedi > 0 pozisyon; yalniz isaret/buyukluk).
Veri: canli webhook arsivi (data/arsiv/tv_alerts_*.json + data/tv_alerts_latest.json; golge kayitlar ayri klasorde, girmez),
      15 dk bar arsivi data/arsiv/intraday15 (Yahoo; saatler TR, bar BASLANGICI), nakit = politika faizi (geriye_p3.faiz_kararlari).
Cikti: data/cikis/sonuc.json, sonuc.md, olaylar.csv, deneme_kaydi.json
"""
import csv
import datetime as dt
import glob
import gzip
import hashlib
import json
import math
import os
import sys
from collections import defaultdict

import numpy as np

ON_KAYIT = "ON_KAYIT_CIKIS.md"
CIKTI = "data/cikis"
KOK15 = "data/arsiv/intraday15"
ALARMLAR = {"ACIL_CIK": 1.0, "POZ_AZALT": 0.5, "IC_STOP": 1.0}      # deger carpani (POZ_AZALT payin %50'si)
H_ANA, H_RAPOR = 10, (3, 20)
TEKRAR_GUN = 10
PLASEBO_N, PL_ARALIK, TOHUM = 20, (11, 60), 91
BOOT_B = 10000
MIN_OLAY, MIN_SEANS, AZAMI_GUN = 60, 30, 250
T_GECTI, T_ZAYIF, P_PLASEBO = 2.58, 1.65, 0.05
BAYRAK_ESIK = 0.20
TEK_YON, CIFT_YON = 0.125, 0.25
TR = dt.timedelta(hours=3)
KAPANIS_TR = dt.time(18, 30)          # bu saatten sonra o gunun arsivi tamam sayilir


# ------------------------------------------------------------------ yardimcilar
def onayli(yol=ON_KAYIT):
    try:
        return any(l.startswith("**Durum:** ONAYLANDI") for l in open(yol, encoding="utf-8").read().splitlines())
    except FileNotFoundError:
        return False


def kayit_tarihi():
    import portfoy_kiyas as pk
    eski = pk.ON_KAYIT
    try:
        pk.ON_KAYIT = ON_KAYIT
        return pk.kayit_tarihi()
    finally:
        pk.ON_KAYIT = eski


def f(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def dk(saat):
    h, m = saat.split(":")
    return int(h) * 60 + int(m)


class Barlar:
    """intraday15 arsivi: gun listesi ve sembol barlari (yalniz hacimli = islem yapilabilir barlar)."""

    def __init__(self, kok=KOK15):
        self.kok = kok
        self.gunler = sorted(p[-18:-8].replace("/", "-") for p in glob.glob(f"{kok}/*/*/*.json.gz"))
        self.idx = {g: i for i, g in enumerate(self.gunler)}
        self._c = {}

    def gun(self, tarih):
        if tarih not in self._c:
            try:
                self._c[tarih] = json.load(gzip.open(f"{self.kok}/{tarih[:4]}/{tarih[5:7]}/{tarih[8:10]}.json.gz")).get("veri") or {}
            except Exception:                                          # noqa: BLE001
                self._c[tarih] = {}
        return self._c[tarih]

    def islem(self, sembol, i):
        if i < 0 or i >= len(self.gunler):
            return None
        b = self.gun(self.gunler[i]).get(sembol)
        if not b:
            return None
        endeks = sembol.startswith("XU")                  # endeks barlarinda hacim 0 gelir; hacim sarti yalniz paylar icin
        out = [(dk(x[0]), f(x[1]), f(x[4])) for x in b
               if len(x) >= 6 and (endeks or (x[5] or 0) > 0) and f(x[1]) and f(x[4]) and not (endeks and x[0] < "10:00")]
        return out or None

    def kapanis(self, sembol, i):
        b = self.islem(sembol, i)
        return b[-1][2] if b else None

    def acilis(self, sembol, i):
        b = self.islem(sembol, i)
        return b[0][1] if b else None


# ------------------------------------------------------------------ giris kurallari
def giris_birincil(B, sembol, i, karar_dk):
    """Karar anindan SONRA acilan ilk islem barinin acilisi; o gun yoksa ertesi seansin ilk bari. (fiyat, gun, bar_dk, kapanis)"""
    b = B.islem(sembol, i)
    if b is None:
        return None
    for s, o, c in b:
        if s > karar_dk:
            return o, i, s, c
    n = B.islem(sembol, i + 1)
    return (n[0][1], i + 1, n[0][0], n[0][2]) if n else None


def giris_iyimser(B, sembol, i, olay_bar_dk):
    b = B.islem(sembol, i)
    if b is None:
        return None
    for s, o, c in b:
        if s >= olay_bar_dk + 15:
            return o, i
    n = B.islem(sembol, i + 1)
    return (n[0][1], i + 1) if n else None


def giris_ertesi_acilis(B, sembol, i):
    a = B.acilis(sembol, i + 1)
    return (a, i + 1) if a else None


def nakit_getiri(gf, gunler, i, H):
    """giris gunu i'den i+H kapanisina: gunluk bilesik politika faizi (takvim gunu / 365)."""
    top = 1.0
    for k in range(i, i + H):
        if k + 1 >= len(gunler):
            break
        d = (dt.date.fromisoformat(gunler[k + 1]) - dt.date.fromisoformat(gunler[k])).days
        top *= 1 + gf(gunler[k]) / 100 * d / 365
    return top - 1


def deger(B, gf, sembol, giris, H, maliyet, kiyas=None):
    """(nakit - hisse) % - maliyet. kiyas verilirse (endeks/sektor getirisi fonksiyonu) goreli: (kiyas - hisse) - maliyet."""
    p0, i = giris[0], giris[1]
    if i + H >= len(B.gunler):
        return None
    pc = B.kapanis(sembol, i + H)
    if not pc or not p0:
        return None
    hisse = pc / p0 - 1
    ref = nakit_getiri(gf, B.gunler, i, H) if kiyas is None else kiyas(i, H)
    if ref is None:
        return None
    return round((ref - hisse) * 100 - maliyet, 4)


# ------------------------------------------------------------------ olaylar
def ham_kayitlar():
    out = {}
    for yol in sorted(glob.glob("data/arsiv/tv_alerts_*.json")):
        try:
            for r in json.load(open(yol, encoding="utf-8")).get("sinyaller") or []:
                out[r.get("eventId") or (r.get("sembol"), r.get("sinyal"), r.get("zaman_utc"))] = r
        except Exception:                                              # noqa: BLE001
            continue
    try:
        for r in json.load(open("data/tv_alerts_latest.json", encoding="utf-8")).get("sinyal_gecmisi") or []:
            out.setdefault(r.get("eventId") or (r.get("sembol"), r.get("sinyal"), r.get("zaman_utc")), r)
    except Exception:                                                  # noqa: BLE001
        pass
    return [r for r in out.values() if r.get("sinyal") in ALARMLAR and r.get("sembol") and r.get("zaman_utc")]


def tr_zaman(z):
    return dt.datetime.fromisoformat(z.replace("Z", "+00:00")).replace(tzinfo=None) + TR


def olay_bar_dk(r, karar):
    e = str(r.get("eventId") or "").split("|")
    if len(e) >= 4:
        try:
            t = tr_zaman(e[3])
            return t.hour * 60 + t.minute
        except ValueError:
            pass
    m = karar.hour * 60 + karar.minute
    return m - m % 15


def gun_konumu(B, tarih_tr):
    """Karar aninin islem gunu indeksi ve seans dakikasi. Islem gunu degilse sonraki ilk gun, seans basi (-1)."""
    g = tarih_tr.date().isoformat()
    if g in B.idx:
        return B.idx[g], tarih_tr.hour * 60 + tarih_tr.minute
    for k, x in enumerate(B.gunler):
        if x > g:
            return k, -1
    return None, None


def olaylari_kur(ham, B, baslangic):
    """Kayit tarihinden sonraki olaylar; ayni sembol + alarm 10 islem gunu icinde tekrar ederse ilki."""
    out, son = [], {}
    for r in sorted(ham, key=lambda x: x["zaman_utc"]):
        karar = tr_zaman(r["zaman_utc"])
        if karar.date().isoformat() < baslangic:
            continue
        i, m = gun_konumu(B, karar)
        if i is None:
            continue
        k = (r["sembol"], r["sinyal"])
        if k in son and i - son[k] < TEKRAR_GUN:
            continue
        son[k] = i
        out.append({"sembol": r["sembol"], "sinyal": r["sinyal"], "zaman_utc": r["zaman_utc"], "gun_i": i, "gun": B.gunler[i],
                    "karar_dk": m, "olay_bar_dk": olay_bar_dk(r, karar), "poz_kaynak": r.get("poz_kaynak") or "BILINMIYOR",
                    "surum": str(r.get("schemaVersion") or "bilinmiyor")[:6], "eventId": r.get("eventId")})
    return out


def tum_alarm_gunleri(ham, B):
    s = defaultdict(set)
    for r in ham:
        i, _ = gun_konumu(B, tr_zaman(r["zaman_utc"]))
        if i is not None:
            s[(r["sembol"], r["sinyal"])].add(i)
    return s


def plasebo_gunleri(o, yasak, rng):
    adaylar = [o["gun_i"] - k for k in range(PL_ARALIK[0], PL_ARALIK[1] + 1)
               if o["gun_i"] - k >= 0 and (o["gun_i"] - k) not in yasak]
    if not adaylar:
        return []
    return sorted(int(x) for x in rng.choice(adaylar, size=min(PLASEBO_N, len(adaylar)), replace=False))


# ------------------------------------------------------------------ olcum
def endeks_kiyas(B, kod):
    def g(i, H):
        a, b = B.kapanis(kod, i), B.kapanis(kod, i + H)
        return (b / a - 1) if a and b else None
    return g


def sektor_kiyas(B, sembol, harita):
    sek = harita.get(sembol)

    def g(i, H):
        if not sek:
            return None
        r = []
        for s, v in harita.items():
            if v == sek and s != sembol:
                a, b = B.kapanis(s, i), B.kapanis(s, i + H)
                if a and b:
                    r.append(b / a - 1)
        return float(np.mean(r)) if len(r) >= 3 else None
    return g


def olay_olc(o, B, gf, pl_gunler, harita):
    s, i = o["sembol"], o["gun_i"]
    c = ALARMLAR[o["sinyal"]]
    pl_veri_tam = all(B.islem(s, j) is not None for j in pl_gunler)
    gb = giris_birincil(B, s, i, o["karar_dk"]) if B.islem(s, i) is not None else None
    bayrak = gb is None or not pl_veri_tam
    r = dict(o, bayrak=bayrak, plasebo_gun=len(pl_gunler))
    if bayrak:                                          # yedek kural: iki taraf da ertesi seans acilisi
        g0 = giris_ertesi_acilis(B, s, i)
        pl_giris = [giris_ertesi_acilis(B, s, j) for j in pl_gunler]
    else:
        g0 = gb
        pl_giris = [giris_birincil(B, s, j, o["karar_dk"]) for j in pl_gunler]
    if g0 is None:
        r["durum"] = "FIYAT_YOK"
        return r
    r["giris_fiyat"], r["giris_gun"] = g0[0], B.gunler[g0[1]]
    for H in (H_ANA,) + H_RAPOR:
        v = deger(B, gf, s, g0, H, TEK_YON)
        r[f"d{H}"] = None if v is None else round(v * c, 4)
        pv = [deger(B, gf, s, p, H, TEK_YON) for p in pl_giris if p]
        pv = [x * c for x in pv if x is not None]
        r[f"pl{H}"] = pv
    r["d10_cift_yon"] = None if r["d10"] is None else round((deger(B, gf, s, g0, H_ANA, CIFT_YON) or 0) * c, 4)
    r["d10_stres"] = None if r["d10"] is None else round((deger(B, gf, s, g0, H_ANA, 2 * TEK_YON) or 0) * c, 4)          # nakitte kal x2
    r["d10_cift_yon_stres"] = None if r["d10"] is None else round((deger(B, gf, s, g0, H_ANA, 2 * CIFT_YON) or 0) * c, 4)
    if not bayrak:
        iy = giris_iyimser(B, s, i, o["olay_bar_dk"])
        r["d10_iyimser"] = None if not iy else (lambda v: None if v is None else round(v * c, 4))(deger(B, gf, s, iy, H_ANA, TEK_YON))
        mh = (gb[3], gb[1])
        r["d10_muhafazakar"] = (lambda v: None if v is None else round(v * c, 4))(deger(B, gf, s, mh, H_ANA, TEK_YON))
        kp = B.kapanis(s, gb[1])
        r["seans_ici"] = None if not kp else round(-(kp / gb[0] - 1) * 100 * c, 4)
    ea = giris_ertesi_acilis(B, s, i)
    r["d10_ertesi_acilis"] = None if not ea else (lambda v: None if v is None else round(v * c, 4))(deger(B, gf, s, ea, H_ANA, TEK_YON))
    r["d10_xu100"] = (lambda v: None if v is None else round(v * c, 4))(deger(B, gf, s, g0, H_ANA, TEK_YON, endeks_kiyas(B, "XU100")))
    r["d10_sektor"] = (lambda v: None if v is None else round(v * c, 4))(deger(B, gf, s, g0, H_ANA, TEK_YON, sektor_kiyas(B, s, harita)))
    r["durum"] = "OLGUN" if r["d10"] is not None else "OLGUNLASMADI"
    return r


def poz_cizelgesi(gunluk):
    """11.12 (paket114; dis inceleme): G kohortu icin pozisyon zaman cizelgesi DOGRUDAN islem gunlugunden kurulur
    (data/islem_gunlugu.json). portfoy.json'daki kapanan pozisyonlarda giris tarihi olmayabiliyordu; bu yuzden gecmiste acik
    olup sonradan kapanan pozisyon G'den dusebiliyordu. Donus: {sembol: [(tarih_utc, net_adet_sonra), ...]} (zaman sirali).
    ACILIS_BAKIYESI pozisyon acar; ALIS adet ekler; SATIS adet dusurur (kismi satis desteklenir); diger tipler yok sayilir."""
    olay = sorted((x for x in (gunluk or {}).get("olaylar", []) if x.get("tarih_utc")), key=lambda x: x["tarih_utc"])
    net, out = {}, {}
    for x in olay:
        tip = x.get("tip")
        if tip == "ACILIS_BAKIYESI":
            for p in x.get("pozisyonlar") or []:
                net[p["sembol"]] = net.get(p["sembol"], 0) + float(p.get("adet") or 0)
                out.setdefault(p["sembol"], []).append((x["tarih_utc"], net[p["sembol"]]))
        elif tip in ("ALIS", "SATIS") and x.get("sembol"):
            d = float(x.get("adet") or 0) * (1 if tip == "ALIS" else -1)
            net[x["sembol"]] = max(0.0, net.get(x["sembol"], 0) + d)
            out.setdefault(x["sembol"], []).append((x["tarih_utc"], net[x["sembol"]]))
    return out


def g_kohortu(o, cizelge):
    """Alarm aninda (zaman_utc) o sembolde net adet > 0 mi? cizelge: poz_cizelgesi() ciktisi. Dogrulanamazsa False."""
    t = o["zaman_utc"]
    son = 0.0
    for z, n in (cizelge or {}).get(o["sembol"], []):
        if z <= t:
            son = n
        else:
            break
    return son > 0


# ------------------------------------------------------------------ istatistik
def kumelenmis(vals, kume):
    import alarm_karne as ak
    return ak.kumelenmis(vals, kume)


def plasebo_p(olgun, H, rng, B_=BOOT_B):
    ger = float(np.mean([o[f"d{H}"] for o in olgun]))
    pls = [o[f"pl{H}"] for o in olgun]
    if any(len(p) == 0 for p in pls):
        pls = [p for p in pls if p]
        if not pls:
            return None
    say = 0
    for _ in range(B_):
        m = np.mean([p[rng.integers(len(p))] for p in pls])
        say += m >= ger
    return round((say + 1) / (B_ + 1), 4)


def hafta_bootstrap_alt(vals, gunler, rng, B_=BOOT_B):
    gr = defaultdict(list)
    for v, g in zip(vals, gunler):
        y, w, _ = dt.date.fromisoformat(g).isocalendar()
        gr[(y, w)].append(v)
    k = list(gr)
    if len(k) < 2:
        return None
    ort = []
    for _ in range(B_):
        sec = [gr[k[j]] for j in rng.integers(len(k), size=len(k))]
        x = [v for s in sec for v in s]
        ort.append(np.mean(x))
    return [round(float(np.quantile(ort, 0.025)), 4), round(float(np.quantile(ort, 0.975)), 4)]


def carpiklik(x):
    x = np.asarray(x, float)
    if len(x) < 3 or x.std() == 0:
        return None
    return round(float(((x - x.mean()) ** 3).mean() / x.std() ** 3), 3)


def azami_dusus_kumulatif(x):
    """Olay degerlerinin zaman sirali kumulatif toplaminda en buyuk geri cekilme (puan). Asama 2: cikis raporu icin."""
    c = np.cumsum(np.asarray(x, float))
    if not len(c):
        return None
    return round(float((c - np.maximum.accumulate(np.r_[0, c])[1:]).min()), 3)


def hukum_ver(km, p, alt, n, seans, gun_gecti, bayrak_orani):
    yeterli = n >= MIN_OLAY and seans >= MIN_SEANS
    if not yeterli:
        return "VERI_YETERSIZ" if gun_gecti >= AZAMI_GUN else "ARA_RAPOR"
    if bayrak_orani > BAYRAK_ESIK:
        return "VERI_YETERSIZ"
    t = (km or {}).get("t")
    if t is None:
        return "VERI_YETERSIZ"
    if km["ort"] > 0 and t > T_GECTI and p is not None and p < P_PLASEBO and alt is not None and alt > 0:
        return "GECTI"
    if t < -T_GECTI:
        return "TERS"
    if km["ort"] > 0 and T_ZAYIF <= t <= T_GECTI:
        return "ZAYIF"
    return "KENAR_YOK"


def ozet(liste, alan):
    v = [o[alan] for o in liste if o.get(alan) is not None]
    if not v:
        return None
    return {"n": len(v), "ort": round(float(np.mean(v)), 3), "medyan": round(float(np.median(v)), 3)}


def alarm_raporu(sinyal, olaylar, gun_gecti, rng, portfoy):
    hepsi = [o for o in olaylar if o["sinyal"] == sinyal]
    olgun = [o for o in hepsi if o.get("durum") == "OLGUN"]
    bayrak_orani = round(sum(o["bayrak"] for o in hepsi if "bayrak" in o) / len(hepsi), 3) if hepsi else 0.0
    vals = [o["d10"] for o in olgun]
    kume = [o["gun"] for o in olgun]
    km = kumelenmis(vals, kume) if len(vals) >= 2 else None
    p = plasebo_p(olgun, H_ANA, rng) if olgun else None
    ga = hafta_bootstrap_alt(vals, kume, rng) if len(vals) >= 2 else None
    seans = len(set(kume))
    h = hukum_ver(km, p, ga[0] if ga else None, len(vals), seans, gun_gecti, bayrak_orani)
    g = [o for o in olgun if g_kohortu(o, portfoy)]
    surum = defaultdict(list)
    for o in olgun:
        surum[o["surum"]].append(o["d10"])
    return {"hukum": h, "olay": len(hepsi), "olgun": len(olgun), "farkli_seans": seans, "bayrakli_oran": bayrak_orani,
            "ort_d10": None if not km else round(km["ort"], 3), "t_gun_kumeli": None if not km or km["t"] is None else round(km["t"], 2),
            "G_kume": None if not km else km["G"], "plasebo_p": p, "hafta_bootstrap_ga95": ga,
            "carpiklik": carpiklik(vals), "kumulatif_azami_dusus_puan": azami_dusus_kumulatif(vals),
            "en_kotu": round(min(vals), 3) if vals else None,
            "ikincil": {k: ozet(olgun, k) for k in ("d3", "d20", "d10_iyimser", "d10_muhafazakar", "d10_cift_yon", "d10_stres", "d10_cift_yon_stres",
                                                     "d10_ertesi_acilis", "seans_ici", "d10_xu100", "d10_sektor")},
            "plasebo_ort_d10": round(float(np.mean([np.mean(o["pl10"]) for o in olgun if o["pl10"]])), 3) if any(o["pl10"] for o in olgun) else None,
            "G_kohortu": {"olay": len(g), "ort_d10": round(float(np.mean([o["d10"] for o in g])), 3) if g else None,
                          "isaret": None if not g else ("+" if np.mean([o["d10"] for o in g]) > 0 else "-"),
                          "etiket_sarti_10_olay": len(g) >= 10},
            "poz_kaynak": dict(sorted({k: sum(1 for o in hepsi if o["poz_kaynak"] == k) for k in {o["poz_kaynak"] for o in hepsi}}.items())),
            "surum_kirilimi": {k: {"n": len(v), "ort": round(float(np.mean(v)), 3)} for k, v in sorted(surum.items())}}


# ------------------------------------------------------------------ calistir
def faiz_fonksiyonu():
    import geriye_p3 as g
    k = sorted((t, v["politika_faizi"]) for t, v in g.faiz_kararlari().items() if v.get("politika_faizi") is not None)

    def gf(gun):
        o = None
        for t, v in k:
            if t < gun:                       # karar, karar tarihinden SONRAKI gun yururluge girer
                o = v
            else:
                break
        return o if o is not None else 0.0
    return gf


def son_tamam_gun(B, simdi_tr):
    if not B.gunler:
        return -1
    j = len(B.gunler) - 1
    if B.gunler[j] == simdi_tr.date().isoformat() and simdi_tr.time() < KAPANIS_TR:
        j -= 1
    return j


def md(s):
    L = ["# Cikis ailesi - IRE kohortu", "",
         f"Uretim {s['uretim_utc']} UTC | on kayit sha `{s['on_kayit_sha'][:16]}` | ileri baslangic {s['baslangic']} | "
         f"gecen islem gunu {s['gecen_gun']}. Salt olcum, tavsiye degildir.",
         "Karar ani = kopru kabul zamani (bildirimin kullaniciya ulastigi anin vekili; Telegram teslimi ve gorulmesi olculmez).",
         "Deger = nakit getirisi - hisse getirisi - %0,125 (T+10, %); pozitif = cikis ise yaradi. POZ_AZALT x 0,5.", "",
         "| Alarm | Hukum | Olay / olgun | Seans | Ort T+10 | t (gun kumeli) | G | Plasebo ort | p | Hafta GA95 | Bayrakli |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, r in s["alarmlar"].items():
        L.append(f"| {k} | **{r['hukum']}** | {r['olay']} / {r['olgun']} | {r['farkli_seans']} | {r['ort_d10']} | {r['t_gun_kumeli']} | "
                 f"{r['G_kume']} | {r['plasebo_ort_d10']} | {r['plasebo_p']} | {r['hafta_bootstrap_ga95']} | {r['bayrakli_oran']} |")
    L += ["", f"Hukum: >= {MIN_OLAY} olgun olay ve >= {MIN_SEANS} seans ya da {AZAMI_GUN} islem gunu. Ara rapor hukum degildir; erken durdurma yok.", "",
          "## Ikincil (hukme girmez)", ""]
    for k, r in s["alarmlar"].items():
        L.append(f"- {k}: " + "; ".join(f"{a} {v['ort']} (n {v['n']})" for a, v in r["ikincil"].items() if v)
                 + f" | carpiklik {r['carpiklik']} | kumulatif azami dusus {r['kumulatif_azami_dusus_puan']} | en kotu {r['en_kotu']}")
        L.append(f"  - G kohortu: {r['G_kohortu']} | poz_kaynak: {r['poz_kaynak']} | surum: {r['surum_kirilimi']}")
    L += ["", f"Defter: {s.get('defter_bilgi', '')}", "", "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


def main():
    if not onayli():
        print("ON_KAYIT_CIKIS.md ONAYLANDI degil; calismaz.")
        return 0
    bas = kayit_tarihi()
    if not bas:
        print("Onay commit'i bulunamadi (fetch-depth 0?).")
        return 1
    ilk = (dt.date.fromisoformat(bas) + dt.timedelta(days=1)).isoformat()
    os.makedirs(CIKTI, exist_ok=True)
    sha = hashlib.sha256(open(ON_KAYIT, "rb").read()).hexdigest()
    B = Barlar()
    simdi_tr = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) + TR
    son = son_tamam_gun(B, simdi_tr)
    B.gunler = B.gunler[:son + 1]
    B.idx = {g: i for i, g in enumerate(B.gunler)}
    gf = faiz_fonksiyonu()
    try:
        from sektor_resmi import resmi_harita
        harita = resmi_harita()
    except Exception:                                                  # noqa: BLE001
        harita = {}
    try:                             # 11.12 (paket114): G kohortu islem gunlugunden (portfoy.json yerine)
        portfoy = poz_cizelgesi(json.load(open("data/islem_gunlugu.json", encoding="utf-8")))
    except Exception:                                                  # noqa: BLE001
        portfoy = {}
    ham = ham_kayitlar()
    yasak = tum_alarm_gunleri(ham, B)
    rng = np.random.default_rng(TOHUM)
    olaylar = []
    for o in olaylari_kur(ham, B, ilk):
        pl = plasebo_gunleri(o, yasak[(o["sembol"], o["sinyal"])], rng)
        olaylar.append(olay_olc(o, B, gf, pl, harita))
    gecen = sum(1 for g in B.gunler if g >= ilk)
    rng2 = np.random.default_rng(TOHUM)
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "on_kayit_sha": sha, "baslangic": ilk,
         "gecen_gun": gecen, "alarmlar": {k: alarm_raporu(k, olaylar, gecen, rng2, portfoy) for k in ALARMLAR}}
    try:
        from arastirma_defteri import duzeltilmis_esik, toplam_deneme
        n = toplam_deneme()
        s["defter_bilgi"] = f"toplam deneme {n}; global esik z {duzeltilmis_esik(n)} (aile esigi kural 10'a gore ayrica)"
    except Exception:                                                  # noqa: BLE001
        s["defter_bilgi"] = "defter okunamadi"
    json.dump(s, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write(md(s))
    alanlar = ["sembol", "sinyal", "zaman_utc", "gun", "giris_gun", "giris_fiyat", "poz_kaynak", "surum", "bayrak", "durum",
               "d3", "d10", "d20", "d10_iyimser", "d10_muhafazakar", "d10_ertesi_acilis", "seans_ici", "d10_xu100", "d10_sektor", "plasebo_gun"]
    with open(f"{CIKTI}/olaylar.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=alanlar, extrasaction="ignore")
        w.writeheader()
        w.writerows(olaylar)
    hk = {f"IRE_{k}": v["hukum"] for k, v in s["alarmlar"].items()}
    from arastirma_defteri import deneme_ekle, evren_bilgisi                      # 10.12 paket110: yalniz ekleme (kayit butunlugu)
    deneme_ekle(f"{CIKTI}/deneme_kaydi.json", ON_KAYIT, hk, sha=sha, guncelleme_utc=s["uretim_utc"], **evren_bilgisi("ILERI"))
    print("Cikis ailesi: " + " | ".join(f"{k} {v['hukum']} ({v['olgun']} olgun)" for k, v in s["alarmlar"].items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
