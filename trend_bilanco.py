#!/usr/bin/env python3
"""TREND + BILANCO, TREND BOZULANA KADAR TUT (TREND_BILANCO; 30.12.2026, paket214). ON KAYIT: ON_KAYIT_TREND_BILANCO.md (ONAYLANDI degilse calismaz).
Tarihsel KESIF, BIR KEZ. Sinyal, alarm, Pine, portfoy agirligi URETMEZ. Motor: geriye_asamali.py (nokta-zaman BIST 100, KAP tarihli bilanco).
Her ay sonu (karar), ertesi islem gunu acilisi (islem):
  TREND UP : kapanis > 200 gunluk basit ortalama (en az 200 gozlem).
  BILANCO  : S = (YTD net kar - gecen yil ayni donem) / gecen yil ozkaynak (P5 tanimi); uygun evrende yuzdelik.
  TUT      : elde olan hisse, uygun + trend yukari + S yuzdeligi >= 0,50 oldukca tutulur.
  AL       : bos yer varsa S yuzdeligi >= 0,70, S > 0 ve trend yukari olanlardan en yuksek S; en fazla 10 hisse, P5 sektor sinirlari.
  AGIRLIK  : hisse basi 1/10; dolmayan yer nakitte (fonlama maliyeti / politika faizi). Tek yon maliyet %0,125.
Donemler: 2016 (30.06.2016-05.2021 secimleri) ve 2021 (30.06.2021-11.2026 secimleri). Hukum iki donem birlikte.
Cikti: data/trend_bilanco/{sonuc.json,sonuc.md,secimler.json,nav.csv,deneme_kaydi.json}
"""
import datetime as dt
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd

ON_KAYIT, CIKTI = "ON_KAYIT_TREND_BILANCO.md", "data/trend_bilanco"
SMA, YUVA, AL_ESIK, TUT_ESIK, MAKS_ATLANAN, MIN_KAPSAMA, MAKS_FIYAT_HATASI = 200, 10, 0.70, 0.50, 0.25, 80.0, 0.10
DONEM_AD = {3: "2016", 1: "2021"}
SON_SECIM, SON_GUN = "2026-11-30", "2026-12-31"                 # calistirma gunu degisse de on kayittaki donem degismez


# ------------------------------------------------------------------ saf kural (testli)
def trend_yukari(seri, gun):
    c = seri.loc[:gun].dropna().tail(SMA)
    return len(c) >= SMA and float(c.iat[-1]) > float(c.mean())


def sinir_uygun(s, sec, sek):
    from test_portfoyleri import MAKS_BANKA_HOLDING, MAKS_SEKTOR
    k = sek.get(s, "_" + s)
    g = [sek.get(x, "_" + x) for x in sec]
    return g.count(k) < MAKS_SEKTOR and not (k in ("Banka", "Holding") and sum(x in ("Banka", "Holding") for x in g) >= MAKS_BANKA_HOLDING)


def yuru(aylar, sek, tut=True):
    """aylar: [{ds, S: {hisse: deger} (uygun evren), up: kume}] sirali. Donus: [{ds, secilen}]; tut=False -> her ay sifirdan (bilgi)."""
    out, elde = [], []
    for a in aylar:
        S = pd.Series(a["S"], dtype=float).dropna()
        y = S.rank(pct=True)
        sec = [s for s in elde if s in a["up"] and y.get(s, 0) >= TUT_ESIK] if tut else []
        for s in S[(y >= AL_ESIK) & (S > 0)].sort_values(ascending=False, kind="stable").index:
            if len(sec) >= YUVA:
                break
            if s not in sec and s in a["up"] and sinir_uygun(s, sec, sek):
                sec.append(s)
        out.append({"ds": a["ds"], "secilen": sec})
        elde = sec
    return out


def karistir(aylar, rng):
    """Plasebo: her hisse baska bir hissenin S gecmisini alir (kalicilik, trend kurali, evren ve islem duzeni korunur)."""
    h = sorted({s for a in aylar for s in a["S"]})
    e = dict(zip(h, rng.permutation(h)))
    out = []
    for a in aylar:
        d = list(a["S"].values())
        S = {s: a["S"].get(e[s]) for s in a["S"]}
        eksik = [s for s, v in S.items() if v is None]
        for s in eksik:                                       # eslesen hisse o ay evrende degilse ayni ayin rastgele bir degeri
            S[s] = d[rng.integers(len(d))]
        out.append({**a, "S": S})
    return out


def kayit(yol, agirlik=1.0 / YUVA):
    return [{"fiyat_tarihi": r["ds"], "secilen": r["secilen"], "agirlik_hisse_basi": agirlik} for r in yol]


def ayni_oran(yol, aylar):
    """Secim olcutu: ayni ay ayni toplam hisse orani, uygun evrene esit dagitilmis."""
    out = []
    for r, a in zip(yol, aylar):
        u = list(a["S"])
        out.append({"fiyat_tarihi": r["ds"], "secilen": u, "agirlik_hisse_basi": len(r["secilen"]) / YUVA / len(u)})
    return out


def tutma_suresi(yol):
    sure, acik = [], {}
    for i, r in enumerate(yol):
        for s in list(acik):
            if s not in r["secilen"]:
                sure.append(i - acik.pop(s))
        for s in r["secilen"]:
            acik.setdefault(s, i)
    return sure + [len(yol) - b for b in acik.values()]


def hukum(b):
    """b: birlesik istatistikler."""
    iki = all(x > 0 for x in b["secim_donem_ort"]) and all(x > 0 for x in b["nakit_donem_ort"])
    if b["secim_t"] is None or b["nakit_t"] is None:
        return "VERI_YETERSIZ"
    if b["secim_t"] <= -1.96:
        return "TERS"
    if b["secim_t"] >= 1.96 and b["nakit_t"] >= 1.65 and iki and b["plasebo_p"] < 0.05 and b["sharpe"] > b["sharpe_xu030"]:
        return "TARIHSEL_TEYIT"
    if b["secim_t"] >= 1.65 and iki:
        return "ZAYIF"
    return "KENAR_YOK"


# ------------------------------------------------------------------ hesap
def aylik_pct(nav):
    return nav.resample("ME").last().pct_change().dropna() * 100


def donem_hesapla(cx, aylar, p5, bas, son, n_pl, tohum):
    import geriye_p3 as g
    import portfoy_kiyas as pk

    def nav(k):
        return pk.p3(k, cx["C"], cx["O"], cx["takvim"], cx["gf"], bas, son)
    sek, yol = cx["sek6"], yuru(aylar, cx["sek6"])
    N, devir = {}, {}
    N["TB"], devir["TB"] = nav(kayit(yol))
    N["Evren_ayni_oran"], _ = nav(ayni_oran(yol, aylar))
    N["Nakit"], N["XU030"] = g.nakit_nav(cx["gf"], cx["takvim"], bas, son), pk.p0(cx["xu"], bas, son)
    # bilgi kollari
    N["P5_tam"], devir["P5_tam"] = nav(p5)
    N["TB_tutmadan"], devir["TB_tutmadan"] = nav(kayit(yuru(aylar, sek, tut=False)))
    N["Trend_evren"], _ = nav([{"fiyat_tarihi": a["ds"], "secilen": [s for s in a["S"] if s in a["up"]],
                                "agirlik_hisse_basi": 1.0 / len(a["S"])} for a in aylar])
    N["Evren_esit"], _ = nav([{"fiyat_tarihi": a["ds"], "secilen": list(a["S"]), "agirlik_hisse_basi": 1.0 / len(a["S"])} for a in aylar])
    rng, top = np.random.default_rng(tohum), []
    for _ in range(n_pl):
        x, _ = nav(kayit(yuru(karistir(aylar, rng), sek)))
        top.append(float(x.iat[-1] / x.iat[0]))
    sure, yil = tutma_suresi(yol), (son - bas + 1) / 252
    bilgi = {"ay": len(aylar), "olcu": {k: g.ozet(v, N["Nakit"]) for k, v in N.items()}, "yillik_devir": {k: round(float(v) / yil, 2) for k, v in devir.items()},
             "ort_hisse_orani_pct": round(float(np.mean([len(r["secilen"]) for r in yol])) * 100 / YUVA, 1),
             "ort_tutma_ay": round(float(np.mean(sure)), 1) if sure else None, "en_uzun_tutma_ay": max(sure, default=None),
             "trend_yukari_pay_pct": round(100 * float(np.mean([len([s for s in a["S"] if s in a["up"]]) / len(a["S"]) for a in aylar])), 1)}
    return N, yol, np.array(top), bilgi


def birlestir(navs, plasebo):
    """navs: donem -> {ad: nav}. Aylik farklar iki donemde ayri hesaplanir, sonra ucustelenir (donemler arasi getiri tasinmaz)."""
    from h_testleri import newey_west
    A = {ad: {k: aylik_pct(v) for k, v in N.items()} for ad, N in navs.items()}

    def fark(a, b):
        L = [(A[d][a] - A[d][b]).dropna() for d in A]
        return newey_west([x for s in L for x in s.values], 3) or {}, [round(float(s.mean()), 3) for s in L]

    def sharpe(k):
        x = np.concatenate([(A[d][k] - A[d]["Nakit"]).dropna().values for d in A])
        return round(float(x.mean() / x.std(ddof=1) * np.sqrt(12)), 3)
    s, sd = fark("TB", "Evren_ayni_oran")
    n, nd = fark("TB", "Nakit")
    gercek = float(np.prod([N["TB"].iat[-1] / N["TB"].iat[0] for N in navs.values()]))
    top = np.prod(np.vstack(list(plasebo.values())), axis=0)
    b = {"ay": s.get("n"), "secim_aylik_ort_puan": s.get("ort"), "secim_t": s.get("t"), "secim_donem_ort": sd, "nakit_aylik_ort_puan": n.get("ort"),
         "nakit_t": n.get("t"), "nakit_donem_ort": nd, "sharpe": sharpe("TB"), "sharpe_xu030": sharpe("XU030"), "sharpe_p5": sharpe("P5_tam"),
         "plasebo_p": round(float((1 + (top >= gercek).sum()) / (len(top) + 1)), 4), "plasebo_n": len(top),
         "plasebo_medyan_kat": round(float(np.median(top)), 2), "gercek_kat": round(gercek, 2),
         "bilgi": {k: dict(zip(("t_ort", "donem_ort"), fark(*k.split(" - ")))) for k in
                   ("TB - P5_tam", "TB - TB_tutmadan", "Trend_evren - Evren_esit", "TB - XU030")}}
    return b


def md(s):
    b = s["birlesik"]
    L = ["# Trend + bilanço, trend bozulana kadar tut (TREND_BILANCO; tarihsel keşif, bir kez)", "",
         f"Üretim {s['uretim_utc']} UTC · ön kayıt sha {s['on_kayit_sha256'][:16]}.", "", f"**Hüküm: {s['hukum']}**", "",
         f"- Seçim (aynı hisse oranıyla evrene göre): ayda {b['secim_aylik_ort_puan']} puan, t {b['secim_t']}; dönemler {b['secim_donem_ort']}",
         f"- Nakde göre: ayda {b['nakit_aylik_ort_puan']} puan, t {b['nakit_t']}; dönemler {b['nakit_donem_ort']}",
         f"- Sharpe (nakit üstü): TB {b['sharpe']} · XU030 {b['sharpe_xu030']} · P5 {b['sharpe_p5']}",
         f"- Plasebo (bilanço bilgisi karıştırılmış, aynı trend kuralı): p {b['plasebo_p']} (n {b['plasebo_n']}; gerçek {b['gercek_kat']} kat, medyan {b['plasebo_medyan_kat']} kat)", ""]
    for ad, d in s["donemler"].items():
        L += [f"## {ad} dönemi ({d['ay']} ay)", "", f"Ortalama hisse oranı %{d['ort_hisse_orani_pct']}, ortalama tutma {d['ort_tutma_ay']} ay (en uzun {d['en_uzun_tutma_ay']}), "
              f"trendi yukarı hisse payı %{d['trend_yukari_pay_pct']}, yıllık devir {d['yillik_devir']}", "",
              "| Portföy | Yıllık % | Nakde fark (puan) | Oynaklık % | En büyük düşüş % |", "|---|---|---|---|---|"]
        L += [f"| {k} | {o.get('yillik_pct')} | {o.get('fark_nakit_puan')} | {o.get('yillik_vol_pct')} | {o.get('maks_dusus_pct')} |" for k, o in d["olcu"].items()] + [""]
    L += ["## Katkı ayrıştırması (bilgi; hükme girmez)", ""] + [f"- {k}: {v}" for k, v in b["bilgi"].items()]
    L += ["", "TB: kural · TB_tutmadan: her ay sıfırdan seçim · P5_tam: yalnız bilanço · Trend_evren: trendi yukarı bütün hisseler, kalan nakit · Evren_esit: bütün uygun hisseler.",
          "Bileşenler bu veride daha önce görüldü; TARIHSEL_TEYIT yalnız ayrı ön kayıtlı gölge ölçüme aday yapar. Diğer hükümlerde fikir kapanır (kural 6).",
          "", "Gözlem amaçlıdır, tavsiye değildir."]
    return "\n".join(L) + "\n"


def yaz(s, navs, yollar):
    os.makedirs(CIKTI, exist_ok=True)
    pd.concat({d: pd.DataFrame(N) for d, N in navs.items()}, names=["donem", "tarih"]).round(6).to_csv(f"{CIKTI}/nav.csv")
    with open(f"{CIKTI}/secimler.json", "w", encoding="utf-8") as fh:
        json.dump(yollar, fh, ensure_ascii=False)
    with open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8") as fh:
        fh.write(md(s))
    with open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8") as fh:
        json.dump(s, fh, ensure_ascii=False, indent=1, default=str)
    from arastirma_defteri import deneme_ekle, evren_bilgisi
    deneme_ekle(f"{CIKTI}/deneme_kaydi.json", ON_KAYIT, {"TREND_BILANCO": s["hukum"], "TB_TUTMADAN": "BILGI", "TREND_EVREN": "BILGI"},
                guncelleme_utc=s["uretim_utc"], **evren_bilgisi("PIT", uyelik_dosyasi="data/endeks_uyelik/donemsel.json", veri_kesim_tarihi=s["veri_son"]))


def durdur(neden):
    print(f"::error::TREND_BILANCO: {neden}; olcum YAPILMADI, hak harcanmadi")
    return 1


def main():
    from arastirma_defteri import durum_onay_tarihi
    if not durum_onay_tarihi(ON_KAYIT):
        print("TREND_BILANCO: on kayit ONAYLANDI degil; calismadi.")
        return 0
    if os.path.exists(f"{CIKTI}/sonuc.json"):
        print("TREND_BILANCO: tarihsel olcum zaten yapildi (bir kez).")
        return 0
    if not os.environ.get("TCMB_EVDS_API_KEY"):
        return durdur("EVDS anahtari yok")
    import geriye_asamali as ga
    import test_portfoyleri as tp
    n_pl = int(os.environ.get("PLASEBO_N", "1000"))
    girdi = {}
    for asama, ad in DONEM_AD.items():                          # once iki donemin verisi denetlenir; sonuc ancak ikisi de yeterliyse hesaplanir
        cx = ga.baglam(asama)
        if cx["reel_kaynak"] == "YOK" or cx["reel_kaynak"].startswith("YEDEK"):
            return durdur(f"{ad}: faiz serisi {cx['reel_kaynak']}")
        if cx["fiyat_hatasi"] > MAKS_FIYAT_HATASI * len(cx["tum"]):
            return durdur(f"{ad}: fiyat hatasi {cx['fiyat_hatasi']}/{len(cx['tum'])}")
        cx["ay_sonlari"] = [x for x in cx["ay_sonlari"] if x <= pd.Timestamp(SON_SECIM)]
        tablo, atl = ga.aylik_tablo(cx, 0, None)
        gec = [r for r in tablo if not r.get("atlandi")]
        kaps = float(np.median([r["kapsama_pct"] for r in tablo])) if tablo else 0
        if not gec or len(atl) > MAKS_ATLANAN * len(tablo) or kaps < MIN_KAPSAMA:
            return durdur(f"{ad}: atlanan ay {len(atl)}/{len(tablo)}, bilanco kapsamasi %{kaps}")
        aylar = []
        for r in gec:
            d, gun = dt.date.fromisoformat(r["ds"]), pd.Timestamp(r["ds"])
            S = {h: tp.ivme_pit(h, d, cx["kapt"])[0] for h in r["uygun"]}
            aylar.append({"ds": r["ds"], "S": {h: (np.nan if v is None else float(v)) for h, v in S.items()},
                          "up": {h for h in r["uygun"] if trend_yukari(cx["C"][h], gun)}})
        if min(len(a["up"]) for a in aylar) == 0 and np.mean([len(a["up"]) for a in aylar]) < 5:
            return durdur(f"{ad}: 200 gunluk ortalama hesaplanamiyor")
        bas, son = ga.bas_son(cx, tablo)
        son = min(son, int(cx["takvim"].searchsorted(pd.Timestamp(SON_GUN), side="right")) - 1)
        if asama == 3:
            son = min(son, int(cx["takvim"].searchsorted(pd.Timestamp(ga.DONEM[3][1]), side="right")) + 21)
        girdi[ad] = (cx, aylar, ga.kayitlar(tablo, "P5", "tam"), bas, son)
    navs, yollar, pl, don = {}, {}, {}, {}
    for i, (ad, (cx, aylar, p5, bas, son)) in enumerate(girdi.items()):
        navs[ad], yollar[ad], pl[ad], don[ad] = donem_hesapla(cx, aylar, p5, bas, son, n_pl, 214 + i)
        don[ad]["fiyat_hatasi"] = f"{cx['fiyat_hatasi']}/{len(cx['tum'])}"
    b = birlestir(navs, pl)
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "on_kayit_sha256": hashlib.sha256(open(ON_KAYIT, "rb").read()).hexdigest(),
         "veri_son": str(list(navs.values())[-1]["TB"].index[-1].date()), "hukum": hukum(b), "birlesik": b, "donemler": don}
    yaz(s, navs, yollar)
    print(md(s))
    return 0


if __name__ == "__main__":
    sys.exit(main())
