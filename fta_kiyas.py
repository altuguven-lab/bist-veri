#!/usr/bin/env python3
"""
F+T ve F+T+A SEPET KARSILASTIRMASI (17.12.2026, paket171; dis degerlendirme 17.12). BILGI; on kayit ON_KAYIT_FTA.md (TASLAK).
Gozlem amaclidir, tavsiye degildir; alim-satim onerisi degildir.

Soru: Pine giris bileseni (A: canli GIRIS sinyali + AL karari) F (20 seanslik goreli guc ust %20) ve T (P3 sepeti / H6 G1-G2) uzerine
EK DEGER katiyor mu? Son yayimlanan ARASTIR adaylarinin (DOHOL, THYAO, ALARK) ucu de F+T ile secildi, A = 0.
Tasarim: aday tablosunun gunluk kaydi (kayit d kapanisinda yazilir, sonradan degismez). Uygun havuz = SPK ve celiski vetosu olmayan uyeler.
  FTA = F=1, T=1, A=1 hisseler; FT = F=1, T=1, A=0 hisseler. Ikisi de varsa k = min(|FTA|, |FT|, 3); her gruptan RS20'ye gore ilk k.
  Getiri aday tablosunun baglayici olcumuyle ayni: d+1 acilis -> d+10 kapanis, gidis-donus %0,25 maliyet. Gun farki = ort(FTA) - ort(FT).
  Gec yayin (d+1 acilisindan sonra yayimlanan) gun olcume girmez.
Istatistik: gunluk farklarin ortalamasi, NW t (gecikme 9; pencereler ortusur), plasebo: ayni gun F+T havuzunda A etiketleri karistirilir
  (gruplarin boyu ayni), 2000 tekrar, tohum 20261218; p = plasebo ortalamasinin gercege esit ya da ustunde oldugu oran.
Cikti: data/fta_kiyas/sonuc.json, sonuc.md
"""
import datetime as dt
import glob
import json
import os
import sys

import numpy as np

import aday_tablosu as A

KOK = "data/fta_kiyas"
ON_KAYIT = "ON_KAYIT_FTA.md"
K_MAKS, SIM, TOHUM, GEREKEN_GUN = 3, 2000, 20261218, 60


def uygun(r):
    return "SPK" not in r.get("neden", []) and not r.get("C")


def gun_satiri(k):
    s = [r for r in k.get("satirlar", []) if uygun(r) and r.get("F") and r.get("T")]
    fta = sorted([r for r in s if r.get("A")], key=lambda r: -r.get("rs20_puan", 0))
    ft = sorted([r for r in s if not r.get("A")], key=lambda r: -r.get("rs20_puan", 0))
    return fta, ft


def getiri_pct(seri, gunler, i, kod):
    r = A.getiri(seri, gunler, i, kod, True)
    return None if r is None else r * 100 - A.MALIYET


def olc(kayit, seri, bas=None, yz=None, sayac=None):
    gunler = list(seri)
    sayac = sayac if sayac is not None else {}
    out = []
    for gun, k in sorted(kayit.items()):
        if gun not in seri or k.get("durum") == "VERI_EKSIK" or (bas and gun < bas):
            continue
        fta, ft = gun_satiri(k)
        if not fta:
            sayac["fta_yok"] = sayac.get("fta_yok", 0) + 1
            continue
        if not ft:
            sayac["ft_yok"] = sayac.get("ft_yok", 0) + 1
            continue
        if yz is not None and A.yayin_durumu(k, yz) == "GEC_YAYIN":
            sayac["gec_yayin"] = sayac.get("gec_yayin", 0) + 1
            continue
        i = gunler.index(gun)
        if i + A.H >= len(gunler):
            sayac["bekleyen"] = sayac.get("bekleyen", 0) + 1
            continue
        kk = min(len(fta), len(ft), K_MAKS)
        a = [getiri_pct(seri, gunler, i, r["kod"]) for r in fta[:kk]]
        b = [getiri_pct(seri, gunler, i, r["kod"]) for r in ft[:kk]]
        a, b = [x for x in a if x is not None], [x for x in b if x is not None]
        if not a or not b:
            sayac["fiyat_yok"] = sayac.get("fiyat_yok", 0) + 1
            continue
        havuz = [r["kod"] for r in fta + ft]
        out.append({"gun": gun, "k": kk, "fta": [r["kod"] for r in fta[:kk]], "ft": [r["kod"] for r in ft[:kk]],
                    "fta_ort": round(float(np.mean(a)), 3), "ft_ort": round(float(np.mean(b)), 3),
                    "fark": round(float(np.mean(a) - np.mean(b)), 3), "_i": i, "_havuz": havuz, "_n_fta": len(fta)})
    return out


def plasebo(satir, seri, gercek, n=SIM):
    """Ayni gun F+T havuzunda A etiketi rastgele (|FTA| kadar hisse 'A' olur), her gruptan ilk k yerine rastgele k (RS20 sirasi da karisir)."""
    if not satir or gercek is None:
        return None
    gunler = list(seri)
    rng = np.random.default_rng(TOHUM)
    getiri = {}
    sim = np.empty(n)
    for t in range(n):
        v = []
        for s in satir:
            h = list(s["_havuz"])
            rng.shuffle(h)
            ga, gb = h[:s["_n_fta"]], h[s["_n_fta"]:]
            k = min(s["k"], len(ga), len(gb))
            if k == 0:
                continue
            ra = [getiri.setdefault((s["_i"], c), getiri_pct(seri, gunler, s["_i"], c)) for c in ga[:k]]
            rb = [getiri.setdefault((s["_i"], c), getiri_pct(seri, gunler, s["_i"], c)) for c in gb[:k]]
            ra, rb = [x for x in ra if x is not None], [x for x in rb if x is not None]
            if ra and rb:
                v.append(np.mean(ra) - np.mean(rb))
        sim[t] = np.mean(v) if v else np.nan
    sim = sim[np.isfinite(sim)]
    return round(float((sim >= gercek).mean()), 4) if len(sim) else None


def main():
    kayit = {os.path.basename(f)[:10]: json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(f"{A.CIKTI}/gunluk/*.json"))}
    seri = A.gunluk_seri()
    yz = A.yayin_zamanlari(sorted(kayit), bul=lambda p: None)
    sayac = {}
    s = olc(kayit, seri, bas=A.onay_tarihi(), yz=yz, sayac=sayac)
    x = [r["fark"] for r in s]
    ort = float(np.mean(x)) if x else None
    t = A.nw_t(x, lag=A.H - 1) if len(x) >= A.H + 4 else None
    p = plasebo(s, seri, ort) if len(s) >= 10 else None
    onay = None
    try:
        from arastirma_defteri import durum_onay_tarihi
        onay = durum_onay_tarihi(ON_KAYIT)
    except Exception:                                                  # noqa: BLE001
        pass
    hk = "BILGI (on kayit onaysiz)" if not onay else ("BEKLIYOR" if len(s) < GEREKEN_GUN else
                                                       ("A_EK_DEGER_VAR" if ort > 0 and (t or 0) >= 2 and p is not None and p < 0.05 else "A_EK_DEGER_YOK"))
    simdi = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    ozet = {"uretim_utc": simdi, "olculen_gun": len(s), "gereken_gun": GEREKEN_GUN, "ort_fark_pct": None if ort is None else round(ort, 3),
            "nw_t": None if t is None else round(t, 2), "plasebo_p": p, "hukum": hk, "sayac": sayac, "on_kayit": onay}
    os.makedirs(KOK, exist_ok=True)
    json.dump({"ozet": ozet, "olcum": [{k: v for k, v in r.items() if not k.startswith("_")} for r in s]},
              open(f"{KOK}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# F+T ve F+T+A sepet karsilastirmasi (bilgi; tavsiye degildir)", "",
         f"Uretim {simdi} UTC | olculen gun {len(s)}/{GEREKEN_GUN} | ort. fark (FTA - FT) {ozet['ort_fark_pct']} puan | NW t {ozet['nw_t']} | "
         f"plasebo p {p} | **{hk}**", "",
         f"Gun sayaci: FTA yok {sayac.get('fta_yok', 0)}, FT yok {sayac.get('ft_yok', 0)}, gec yayin {sayac.get('gec_yayin', 0)}, "
         f"T+10 bekleyen {sayac.get('bekleyen', 0)}, fiyat yok {sayac.get('fiyat_yok', 0)}.", "",
         "Ayni gun, ayni aday sayisi (k = en fazla 3), RS20 sirasi; d+1 acilis -> d+10 kapanis, maliyet %0,25. A: canli GIRIS sinyali + AL karari.",
         "Az gunle sonuc cok oynaktir; hukum yalniz ON_KAYIT_FTA.md onaylanirsa 60 olculen gunde verilir.", "",
         "| Gun | k | FTA | FT | FTA ort. % | FT ort. % | Fark |", "|---|---|---|---|---|---|---|"]
    L += [f"| {r['gun']} | {r['k']} | {', '.join(r['fta'])} | {', '.join(r['ft'])} | {r['fta_ort']} | {r['ft_ort']} | {r['fark']} |" for r in s[-30:]]
    L += ["", "Gozlem amaclidir, tavsiye degildir."]
    open(f"{KOK}/sonuc.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("FTA kiyas:", json.dumps(ozet, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
