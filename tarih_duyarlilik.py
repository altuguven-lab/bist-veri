#!/usr/bin/env python3
"""BILANCO TARIHI DUYARLILIGI (31.12.2026, paket215). OLCUT: ON_KAYIT_TARIH_DUYARLILIK.md (ONAYLANDI degilse calismaz). BIR KEZ.
Yeni strateji DEGILDIR: P5/P6 gecmis sonuclarinin, KAP tarihi bilinmeyen bilancolarda varsayilan sabit gecikmeye ne kadar bagli oldugunu olcer.
Senaryolar (yalniz KAP tarihi OLMAYAN bilancolarin tarihi degisir; varsayilan kural ve secim kurallari aynidir):
  MEVCUT        : donem sonu + sabit gecikme (h4_bilanco_surprizi.GECIKME) - bugune kadarki butun testlerdeki varsayim
  GERCEKCI (x60): her hisseye tarihi bilinen rastgele bir hissenin gercek gecikme gecmisi verilir
  KOTUMSER      : tarihi bilinen bilancolarin %95'lik gecikmesi
  KAP_YOK       : (yalniz 2021 donemi) bilinen KAP tarihleri de silinir; sabit gecikmenin gercek tarihe gore yanilgisi
Cikti: data/tarih_duyarlilik/{sonuc.json,sonuc.md}
"""
import datetime as dt
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd

ON_KAYIT, CIKTI = "ON_KAYIT_TARIH_DUYARLILIK.md", "data/tarih_duyarlilik"
CEKIM, TOHUM, MAKS_GECIKME, MIN_KAYIT = 60, 215, 150, 8
DONEM_AD, SON_SECIM, SON_GUN = {3: "2016", 1: "2021"}, "2026-11-30", "2026-12-31"
NORMAL_YIL = (2021, 2022)                       # 2020 ve oncesi icin; 2023-24 enflasyon muhasebesi ek sureleri eski yillara tasinmaz
PORTFOY = ("P5", "P6")


# ------------------------------------------------------------------ saf (testli)
def donem_sonu(y, p):
    return (pd.Timestamp(year=y, month=p, day=1) + pd.offsets.MonthEnd(0)).date()


def gecikmeler(kapt):
    """{hisse: {(yil, ay): gun}}. Ozel hesap donemli hisseler (bir gecikmesi > MAKS_GECIKME gun) ve az kayitlilar bagisci olmaz."""
    G = {}
    for (s, d), t in kapt.items():
        y, p = map(int, d.split("/"))
        G.setdefault(s, {})[(y, p)] = (dt.date.fromisoformat(t) - donem_sonu(y, p)).days
    return {s: v for s, v in G.items() if len(v) >= MIN_KAYIT and max(v.values()) <= MAKS_GECIKME and min(v.values()) >= 0}


def havuz(G, y, p):
    yil = NORMAL_YIL if y < NORMAL_YIL[0] else (y,)
    h = [g for v in G.values() for (a, b), g in v.items() if b == p and a in yil]
    return h or [g for v in G.values() for (a, b), g in v.items() if b == p]


def tarihler(kapt, G, semboller, yillar, senaryo, rng=None):
    """kapt'in kopyasi + eksik (hisse, donem) icin senaryo tarihi. Bilinen KAP tarihi hic degismez."""
    out, bag = dict(kapt), sorted(G)
    H = {(y, p): havuz(G, y, p) for y in yillar for p in (3, 6, 9, 12)}
    for s in semboller:
        b = G[bag[rng.integers(len(bag))]] if senaryo == "GERCEKCI" else None
        for (y, p), h in H.items():
            a = (s, f"{y}/{p:02d}")
            if a in out:
                continue
            if senaryo == "KOTUMSER":
                g = int(np.ceil(np.percentile(h, 95)))
            else:
                g = b.get((int(rng.choice(NORMAL_YIL)) if y < NORMAL_YIL[0] else y, p))
                g = int(rng.choice(h)) if g is None else g
            out[a] = (donem_sonu(y, p) + dt.timedelta(days=int(g))).isoformat()
    return out


def etiket(mevcut, cekimler):
    """Evrene gore yillik puan farki uzerinden (on kayittaki tablo)."""
    m, a = float(np.median(cekimler)), float(np.percentile(cekimler, 5))
    if mevcut <= 0:
        return "KENAR_ZATEN_YOK"
    if m <= 0:
        return "ERIYOR"
    return "DAYANIKLI" if m >= 0.75 * mevcut and a > 0 else "DUYARLI"


def kapsama(kapt, aylar):
    """Secim gununde, son alti ayda biten bir donemi gercek KAP tarihiyle bilinen uygun hisse payi (%)."""
    x = [any(kapt.get((s, k), "9999") <= a["ds"] for k in _son_donemler(a["ds"])) for a in aylar for s in a["uygun"]]
    return round(100 * float(np.mean(x)), 1) if x else None


def _son_donemler(ds):
    t = pd.Timestamp(ds)
    d = [(t - pd.DateOffset(months=i)) for i in range(1, 7)]
    return [f"{x.year}/{x.month:02d}" for x in d if x.month % 3 == 0]


# ------------------------------------------------------------------ hesap
def secimler(cx, kapt):
    """geriye_asamali.aylik_tablo'nun yalniz P5/P6 kismi (ayni fonksiyonlar, ayni sira). Atlanan ay: MIN_E30/MIN_UYGUN ayni."""
    import geriye_asamali as ga
    import geriye_p3 as g
    import test_portfoyleri as tp
    C, onb, eski, out = cx["C"], {}, g.temel_listeler, []

    def tl_(s, _k):
        if s not in onb:
            onb[s] = eski(s, kapt)
        return onb[s]
    g.temel_listeler = tl_
    try:
        for gun in cx["ay_sonlari"]:
            d, uu = gun.date(), cx["usd"].loc[:gun].dropna()
            kur = float(uu.iat[-1]) if len(uu) else None
            e30 = [s for s in ga.uyeler(cx["uyelik"], d, "XU030") if s in C.columns]
            e100 = [s for s in ga.uyeler(cx["uyelik"], d, "XU100") if s in C.columns]
            fiyat = {}
            for s in set(e30) | set(e100):
                c = C[s].loc[:gun].dropna()
                if len(c):
                    fiyat[s] = float(c.iat[-1])
            T = tp.temel_tablo(sorted(fiyat), d, fiyat, kur, kapt)
            uygun, _ = tp.uygun_evren(e100, T, hacim=None, d=d)
            if sum(s in T for s in e30) < ga.MIN_E30 or len(uygun) < ga.MIN_UYGUN:
                continue
            df, K, D = tp.kalite_deger(T, uygun)
            s6 = pd.concat([K, D, tp.yuzdelik(df["S"])], axis=1).mean(axis=1, skipna=False)
            out.append({"ds": str(d), "uygun": uygun, "P5": tp.sec(df["S"], cx["sek6"]), "P6": tp.sec(s6, cx["sek6"])})
    finally:
        g.temel_listeler = eski
    return out


def yillik(nav):
    return float((nav.iat[-1] / nav.iat[0]) ** (252 / (len(nav) - 1)) - 1) * 100


def olc(cx, aylar, bas, son):
    import portfoy_kiyas as pk

    def nav(ad):
        L = [{"fiyat_tarihi": a["ds"], "secilen": a[ad], "agirlik_hisse_basi": 1 / max(1, len(a[ad]))} for a in aylar]
        return yillik(pk.p3(L, cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son)[0])
    e = nav("uygun")
    return {"Evren_esit": e, **{p: nav(p) for p in PORTFOY}, **{p + "_fark": nav(p) - e for p in PORTFOY}}


class HamOnbellek:
    """Mali tablo dosyalari her cekimde yeniden okunmasin: test_portfoyleri.ivme_pit ile ayni hesap, seri onbellekli."""

    def __enter__(self):
        import geriye_p3 as g
        import test_portfoyleri as tp
        from h4_bilanco_surprizi import GECIKME
        from temel_carpan_gozlem import seri
        self.tp, self.eski, S = tp, tp.ivme_pit, {}

        def oku(s):
            if s not in S:
                try:
                    with open(g.ham_yol(s), encoding="utf-8") as fh:
                        ham = json.load(fh)
                    S[s] = (seri(ham, "TRY", "3Z"), seri(ham, "TRY", "2O"))
                except Exception:                                      # noqa: BLE001
                    S[s] = None
            return S[s]

        def ivme(s, d, kapt):
            v = oku(s)
            if not v:
                return None, None
            kar, oz = v
            for (y, p) in sorted(kar, reverse=True):
                k = kapt.get((s, f"{y}/{p:02d}"))
                bil = dt.date.fromisoformat(k) if k else donem_sonu(y, p) + dt.timedelta(days=GECIKME[p])
                if bil <= d:
                    k0, o0 = kar.get((y - 1, p)), oz.get((y - 1, p))
                    return ((kar[(y, p)] - k0) / o0 if (k0 is not None and o0 and o0 > 0) else None), oz.get((y, p))
            return None, None
        tp.ivme_pit = ivme
        return self

    def __exit__(self, *a):
        self.tp.ivme_pit = self.eski


def eslesme(aylar, asama):
    """MEVCUT senaryonun, depodaki onceki P5/P6 secimleriyle ayni ciktigini dogrular (ortak hisse payi %)."""
    try:
        with open(f"data/geriye_asamali/asama{asama}/secimler.json", encoding="utf-8") as fh:
            E = {r["ds"]: r for r in json.load(fh)}
    except Exception:                                                  # noqa: BLE001
        return None
    x = [len(set(a[p]) & set(E[a["ds"]].get(p) or [])) / 10 for a in aylar if a["ds"] in E for p in PORTFOY]
    return round(100 * float(np.mean(x)), 1) if x else None


def donem_kos(cx, asama, n):
    import geriye_asamali as ga
    kapt, G = cx["kapt"], gecikmeler(cx["kapt"])
    yillar = range(2012, 2027)
    ay0 = secimler(cx, kapt)
    if not ay0 or len(ay0) < (1 - ga.MAKS_ATLANAN) * len(cx["ay_sonlari"]):
        return None
    bas = int(cx["takvim"].searchsorted(pd.Timestamp(ay0[0]["ds"])))
    ust = pd.Timestamp(SON_GUN) if asama == 1 else None
    son = int(cx["takvim"].searchsorted(ust, side="right")) - 1 if ust is not None else \
        min(len(cx["takvim"]) - 1, int(cx["takvim"].searchsorted(pd.Timestamp(ga.DONEM[3][1]), side="right")) + 21)
    S = {"MEVCUT": olc(cx, ay0, bas, son),
         "KOTUMSER": olc(cx, secimler(cx, tarihler(kapt, G, cx["tum"], yillar, "KOTUMSER")), bas, son)}
    if asama == 1:
        S["KAP_YOK"] = olc(cx, secimler(cx, {}), bas, son)
    rng, L = np.random.default_rng(TOHUM + asama), []
    for i in range(n):
        L.append(olc(cx, secimler(cx, tarihler(kapt, G, cx["tum"], yillar, "GERCEKCI", rng)), bas, son))
        if i % 10 == 9:
            print(f"donem {DONEM_AD[asama]}: {i + 1}/{n} cekim", flush=True)
    D = pd.DataFrame(L)
    S["GERCEKCI"] = {k: {"medyan": round(float(D[k].median()), 2), "p5": round(float(D[k].quantile(.05)), 2), "p95": round(float(D[k].quantile(.95)), 2)}
                     for k in D}
    return {"ay": len(ay0), "bagisci": len(G), "kap_tarihli_pay_pct": kapsama(kapt, ay0), "onceki_secimle_eslesme_pct": eslesme(ay0, asama),
            "nakit": round(yillik(_nakit(cx, bas, son)), 2),
            "senaryo": {k: (v if k == "GERCEKCI" else {a: round(b, 2) for a, b in v.items()}) for k, v in S.items()},
            "etiket": {p: etiket(S["MEVCUT"][p + "_fark"], D[p + "_fark"]) for p in PORTFOY}}


def _nakit(cx, bas, son):
    import geriye_p3 as g
    return g.nakit_nav(cx["gf"], cx["takvim"], bas, son)


def md(s):
    L = ["# Bilanço tarihi duyarlılığı: P5 ve P6 geçmiş sonuçları", "", f"Üretim {s['uretim_utc']} UTC · ölçüt sha {s['on_kayit_sha256'][:16]}. Yeni strateji değildir; hüküm değiştirmez.", ""]
    for ad, d in s["donemler"].items():
        g = d["senaryo"]["GERCEKCI"]
        L += [f"## {ad} dönemi ({d['ay']} ay)", "", f"Etiket: **P5 {d['etiket']['P5']}, P6 {d['etiket']['P6']}**. Yakın bilançosunun gerçek KAP tarihi bilinen hisse payı %{d['kap_tarihli_pay_pct']}. "
              f"Önceki seçimlerle eşleşme %{d['onceki_secimle_eslesme_pct']}. Nakit yıllık %{d['nakit']}.", "",
              "| Senaryo | P5 yıllık % | P6 yıllık % | Evren % | P5 − evren | P6 − evren |", "|---|---|---|---|---|---|"]
        for k, v in d["senaryo"].items():
            if k != "GERCEKCI":
                L.append(f"| {k} | {v['P5']} | {v['P6']} | {v['Evren_esit']} | {v['P5_fark']} | {v['P6_fark']} |")
        L.append("| GERCEKCI (medyan; %5–%95) | " + " | ".join(f"{g[k]['medyan']} ({g[k]['p5']}; {g[k]['p95']})" for k in ("P5", "P6", "Evren_esit", "P5_fark", "P6_fark")) + " |")
        L.append("")
    L += ["MEVCUT: testlerde kullanılan sabit gecikme · GERCEKCI: tarihi bilinen hisselerin gerçek gecikmeleri · KOTUMSER: %95'lik gecikme · KAP_YOK: bilinen tarihler de silinmiş.",
          "", "Gözlem amaçlıdır, tavsiye değildir."]
    return "\n".join(L) + "\n"


def main():
    from arastirma_defteri import durum_onay_tarihi
    import geriye_asamali as ga
    import sonuc_meta
    if not durum_onay_tarihi(ON_KAYIT):
        print("TARIH_DUYARLILIK: olcut ONAYLANDI degil; calismadi.")
        return 0
    if os.path.exists(f"{CIKTI}/sonuc.json"):
        print("TARIH_DUYARLILIK: olcum zaten yapildi (bir kez).")
        return 0
    n, don, paneller = int(os.environ.get("CEKIM", CEKIM)), {}, []
    girdi = {}
    for asama, ad in DONEM_AD.items():
        cx = ga.baglam(asama)
        if cx["reel_kaynak"] == "YOK" or cx["fiyat_hatasi"] > ga.SOZLESME_FIYAT_HATASI * len(cx["tum"]):
            print(f"::error::TARIH_DUYARLILIK: {ad} verisi yetersiz (faiz {cx['reel_kaynak']}, fiyat hatasi {cx['fiyat_hatasi']}/{len(cx['tum'])}); sonuc YAZILMADI")
            return 1
        cx["ay_sonlari"] = [x for x in cx["ay_sonlari"] if x <= pd.Timestamp(SON_SECIM)]
        girdi[asama] = cx
        paneller.append(cx["C"])
    with HamOnbellek():
        for asama, cx in girdi.items():
            r = donem_kos(cx, asama, n)
            if r is None:
                print(f"::error::TARIH_DUYARLILIK: {DONEM_AD[asama]} bilanco kapsamasi yetersiz; sonuc YAZILMADI")
                return 1
            don[DONEM_AD[asama]] = r
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "on_kayit_sha256": hashlib.sha256(open(ON_KAYIT, "rb").read()).hexdigest(),
         "cekim": n, "donemler": don, "meta": sonuc_meta.meta_guvenli(fiyat_paneller=tuple(paneller), aile="TARIH_DUYARLILIK")}
    os.makedirs(CIKTI, exist_ok=True)
    with open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8") as fh:
        json.dump(s, fh, ensure_ascii=False, indent=1, default=str)
    with open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8") as fh:
        fh.write(md(s))
    print(md(s))
    return 0


if __name__ == "__main__":
    sys.exit(main())
