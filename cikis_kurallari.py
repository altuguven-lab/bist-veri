#!/usr/bin/env python3
"""
CIKIS AILESI EK-1 - PORTFOY CIKIS KURALLARI (09.12.2026, paket101). SALT OLCUM; Pine'a dokunmaz, emir uretmez. TAVSIYE DEGILDIR.
Kurallar: ON_KAYIT_CIKIS_EK1.md (Durum ONAYLANDI degilse calismaz). GG10 (XU100'e gore -%10) ve KAP_RISK (sozluk).
Pozisyonlar: P3 / P3_E100 secim gecmisi. Fiyat: 15 dk arsivi (cikis_ailesi.Barlar). Deger = nakit - hisse - %0,125.
Birincil: olay degeri - ayni gun ayni portfoyde tetiklememis hisselerin ortalamasi (eslestirilmis kontrol).
Cikti: data/cikis_ek1/sonuc.json, sonuc.md, olaylar.csv, deneme_kaydi.json
"""
import csv
import datetime as dt
import glob
import gzip
import hashlib
import json
import os
import sys
from collections import defaultdict

import numpy as np

import cikis_ailesi as ca

ON_KAYIT = "ON_KAYIT_CIKIS_EK1.md"
CIKTI = "data/cikis_ek1"
PORTFOYLER = {"P3": "data/faktor_portfoy/secim_gecmisi.json", "P3_E100": "data/faktor_portfoy/secim_gecmisi_e100.json"}
GG_ESIK = -0.10
KAP_SOZLUK = ("Aleyhine Dava", "Temerrüt", "Konkordato", "İflas", "Yakın İzleme", "İşlem Sırası Durdur", "Tedbir",
              "İdari Para Ceza", "Vergi İnceleme")
KAP_HARIC = ("Pay Bazında Devre Kesici",)
H_ANA, H_RAPOR = 10, (3, 20)
PL_MAX, PL_ONCE = 10, 3
MIN_OLAY, MIN_SEANS, AZAMI_GUN = 40, 20, 250
KURALLAR = ("GG10", "KAP_RISK")


def onayli():
    return ca.onayli(ON_KAYIT)


def kayit_tarihi():
    import portfoy_kiyas as pk
    eski = pk.ON_KAYIT
    try:
        pk.ON_KAYIT = ON_KAYIT
        return pk.kayit_tarihi()
    finally:
        pk.ON_KAYIT = eski


# ------------------------------------------------------------------ donguler
def donguler(B, kayitlar, portfoy):
    """[(portfoy, bas_i, bit_i, [semboller])]: secimden sonraki ilk islem gunu .. sonraki secimin fiyat gunu (dahil)."""
    k = sorted(kayitlar, key=lambda x: x["fiyat_tarihi"])
    out = []
    for n, x in enumerate(k):
        bas = next((i for i, g in enumerate(B.gunler) if g > x["fiyat_tarihi"]), None)
        if bas is None:
            continue
        if n + 1 < len(k):
            bit = max((i for i, g in enumerate(B.gunler) if g <= k[n + 1]["fiyat_tarihi"]), default=bas)
        else:
            bit = len(B.gunler) - 1
        out.append((portfoy, bas, bit, list(x.get("secilen") or [])))
    return out


def gg_tetik(B, sembol, bas, bit):
    """GG10: girisin (bas gunu ilk islem bari acilisi) ardindan XU100'e gore getiri <= -%10 olan ILK kapanis gunu."""
    p0, x0 = B.acilis(sembol, bas), B.acilis("XU100", bas)
    if not p0 or not x0:
        return None
    for i in range(bas, bit + 1):
        p, x = B.kapanis(sembol, i), B.kapanis("XU100", i)
        if p and x and (p / p0) / (x / x0) - 1 <= GG_ESIK:
            return i
    return None


def kap_olaylari(kok="data/arsiv/kap"):
    """{sembol: [(tr datetime, konu)]} sozluge uyan bildirimler + uymayan ama risk gibi gorunen konular (bilgi)."""
    out, benzer = defaultdict(list), defaultdict(int)
    for yol in sorted(glob.glob(f"{kok}/*/*/*.json.gz")):
        try:
            d = json.load(gzip.open(yol))
        except Exception:                                              # noqa: BLE001
            continue
        for b in d.get("bildirimler") or []:
            konu, ozet = str(b.get("subject") or ""), str(b.get("summary") or "")
            if any(h in konu for h in KAP_HARIC):
                continue
            metin = konu + " " + ozet
            if not any(s.lower() in metin.lower() for s in KAP_SOZLUK):
                if any(w in metin.lower() for w in ("dava", "ceza", "haciz", "soruşturma")):
                    benzer[konu[:60]] += 1
                continue
            try:
                t = dt.datetime.strptime(b["publishDate"], "%d.%m.%Y %H:%M:%S")
            except (KeyError, ValueError):
                continue
            kodlar = {s.strip().split(".")[0] for s in (str(b.get("stockCodes") or "") + "," + str(b.get("relatedStocks") or "")).split(",") if s.strip()}
            for s in kodlar:
                out[s].append((t, konu[:80]))
    return out, dict(benzer)


def kap_tetik(B, sembol, bas, bit, kap):
    """KAP_RISK: dongu icindeki ilk sozluk bildirimi -> (gun_i, karar_dk). Seans sonrasi ise ertesi gun seans basi."""
    for t, _ in sorted(kap.get(sembol, [])):
        i, m = ca.gun_konumu(B, t)
        if i is None or i < bas or i > bit:
            continue
        return i, m
    return None


# ------------------------------------------------------------------ olcum
def cikis_girisi(B, sembol, i, karar_dk=None):
    """GG10: tetik gunu kapanisi sonrasi -> ertesi seans ilk bar. KAP_RISK: karar anindan sonra acilan ilk bar."""
    if karar_dk is None:
        return ca.giris_ertesi_acilis(B, sembol, i)
    g = ca.giris_birincil(B, sembol, i, karar_dk)
    return (g[0], g[1]) if g else None


def fark(B, gf, sembol, kontroller, i, karar_dk, H):
    g = cikis_girisi(B, sembol, i, karar_dk)
    if not g:
        return None, None
    v = ca.deger(B, gf, sembol, g, H, ca.TEK_YON)
    kv = []
    for s in kontroller:
        gk = cikis_girisi(B, s, i, karar_dk)
        if gk and gk[1] == g[1]:
            x = ca.deger(B, gf, s, gk, H, ca.TEK_YON)
            if x is not None:
                kv.append(x)
    if v is None or not kv:
        return None, v
    return round(v - float(np.mean(kv)), 4), v


def olaylar_kur(B, gf, kap, rng):
    out, olculemeyen = [], 0
    for pf, yol in PORTFOYLER.items():
        try:
            kay = json.load(open(yol, encoding="utf-8")).get("kayitlar") or []
        except Exception:                                              # noqa: BLE001
            continue
        for _, bas, bit, sem in donguler(B, kay, pf):
            olc = [s for s in sem if B.islem(s, bas) is not None]
            olculemeyen += len(sem) - len(olc)
            tet = {}
            for s in olc:
                g = gg_tetik(B, s, bas, bit)
                if g is not None:
                    tet[("GG10", s)] = (g, None)
                k = kap_tetik(B, s, bas, bit, kap)
                if k is not None:
                    tet[("KAP_RISK", s)] = k
            for (kural, s), (i, m) in sorted(tet.items(), key=lambda x: x[1][0]):
                kontrol = [x for x in olc if x != s and not ((kural, x) in tet and tet[(kural, x)][0] <= i)]
                r = {"kural": kural, "portfoy": pf, "sembol": s, "gun": B.gunler[i], "gun_i": i, "karar_dk": m}
                for H in (H_ANA,) + H_RAPOR:
                    r[f"f{H}"], r[f"d{H}"] = fark(B, gf, s, kontrol, i, m, H)
                adaylar = [j for j in range(bas, i - PL_ONCE + 1)]
                pls = sorted(int(x) for x in rng.choice(adaylar, size=min(PL_MAX, len(adaylar)), replace=False)) if adaylar else []
                r["pl10"] = [x for x in (fark(B, gf, s, kontrol, j, None if m is None else m, H_ANA)[0] for j in pls) if x is not None]
                r["durum"] = "OLGUN" if r["f10"] is not None else ("KONTROL_YOK" if r["d10"] is not None else "OLGUNLASMADI")
                out.append(r)
    return out, olculemeyen


def rapor(kural, olaylar, gecen, rng):
    hepsi = [o for o in olaylar if o["kural"] == kural]
    olgun = [o for o in hepsi if o["durum"] == "OLGUN"]
    vals, kume = [o["f10"] for o in olgun], [o["gun"] for o in olgun]
    km = ca.kumelenmis(vals, kume) if len(vals) >= 2 else None
    p = None
    pls = [o["pl10"] for o in olgun if o["pl10"]]
    if vals and pls:
        ger, say = float(np.mean(vals)), 0
        for _ in range(ca.BOOT_B):
            say += np.mean([x[rng.integers(len(x))] for x in pls]) >= ger
        p = round((say + 1) / (ca.BOOT_B + 1), 4)
    ga = ca.hafta_bootstrap_alt(vals, kume, rng) if len(vals) >= 2 else None
    seans = len(set(kume))
    yeterli = len(vals) >= MIN_OLAY and seans >= MIN_SEANS
    if not yeterli:
        h = "VERI_YETERSIZ" if gecen >= AZAMI_GUN else "ARA_RAPOR"
    else:
        h = ca.hukum_ver(km, p, ga[0] if ga else None, len(vals), seans, gecen, 0.0)
    return {"hukum": h, "olay": len(hepsi), "olgun": len(olgun), "farkli_seans": seans,
            "ort_fark10": None if not km else round(km["ort"], 3), "t_gun_kumeli": None if not km or km["t"] is None else round(km["t"], 2),
            "plasebo_p": p, "hafta_bootstrap_ga95": ga, "ort_mutlak_d10": ca.ozet(olgun, "d10"),
            "ikincil": {k: ca.ozet(olgun, k) for k in ("f3", "f20")},
            "portfoy": {pf: len([o for o in olgun if o["portfoy"] == pf]) for pf in PORTFOYLER}}


def md(s):
    L = ["# Cikis ailesi EK-1: portfoy cikis kurallari", "",
         f"Uretim {s['uretim_utc']} UTC | on kayit sha `{s['on_kayit_sha'][:16]}` | ileri baslangic {s['baslangic']} | gecen gun {s['gecen_gun']}. "
         "Salt olcum, tavsiye degildir.",
         "Fark = (nakit - hisse - %0,125) - ayni gun ayni portfoydeki diger hisselerin ayni degeri; T+10, %. Pozitif = cikis ise yaradi.", "",
         "| Kural | Hukum | Olay / olgun | Seans | Ort fark T+10 | t (gun kumeli) | Plasebo p | Hafta GA95 |", "|---|---|---|---|---|---|---|---|"]
    for k, r in s["kurallar"].items():
        L.append(f"| {k} | **{r['hukum']}** | {r['olay']} / {r['olgun']} | {r['farkli_seans']} | {r['ort_fark10']} | {r['t_gun_kumeli']} | "
                 f"{r['plasebo_p']} | {r['hafta_bootstrap_ga95']} |")
    L += ["", f"Olculemeyen secilmis hisse (15 dk arsivinde yok): {s['olculemeyen']}.",
          f"KAP sozlugune uymayan ama dava/ceza iceren konular (bilgi): {s['kap_benzer']}", "", "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


def main():
    if not onayli():
        print("ON_KAYIT_CIKIS_EK1.md ONAYLANDI degil; calismaz.")
        return 0
    bas = kayit_tarihi()
    if not bas:
        print("Onay commit'i bulunamadi (fetch-depth 0?).")
        return 1
    ilk = (dt.date.fromisoformat(bas) + dt.timedelta(days=1)).isoformat()
    os.makedirs(CIKTI, exist_ok=True)
    sha = hashlib.sha256(open(ON_KAYIT, "rb").read()).hexdigest()
    B = ca.Barlar()
    son = ca.son_tamam_gun(B, dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) + ca.TR)
    B.gunler = B.gunler[:son + 1]
    B.idx = {g: i for i, g in enumerate(B.gunler)}
    gf = ca.faiz_fonksiyonu()
    kap, benzer = kap_olaylari()
    rng = np.random.default_rng(ca.TOHUM)
    olaylar, olculemeyen = olaylar_kur(B, gf, kap, rng)
    olaylar = [o for o in olaylar if o["gun"] >= ilk]                  # yalniz ileri donem
    gecen = sum(1 for g in B.gunler if g >= ilk)
    rng2 = np.random.default_rng(ca.TOHUM)
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "on_kayit_sha": sha, "baslangic": ilk,
         "gecen_gun": gecen, "olculemeyen": olculemeyen, "kap_benzer": dict(sorted(benzer.items(), key=lambda x: -x[1])[:15]),
         "kurallar": {k: rapor(k, olaylar, gecen, rng2) for k in KURALLAR}}
    json.dump(s, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write(md(s))
    with open(f"{CIKTI}/olaylar.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["kural", "portfoy", "sembol", "gun", "durum", "d10", "f3", "f10", "f20"], extrasaction="ignore")
        w.writeheader()
        w.writerows(olaylar)
    from arastirma_defteri import deneme_ekle, evren_bilgisi                      # 10.12 paket110: yalniz ekleme (kayit butunlugu)
    deneme_ekle(f"{CIKTI}/deneme_kaydi.json", ON_KAYIT, {f"EK1_{k}": v["hukum"] for k, v in s["kurallar"].items()},
                sha=sha, guncelleme_utc=s["uretim_utc"], **evren_bilgisi("ILERI"))
    print("Cikis EK-1: " + " | ".join(f"{k} {v['hukum']} ({v['olgun']} olgun)" for k, v in s["kurallar"].items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
