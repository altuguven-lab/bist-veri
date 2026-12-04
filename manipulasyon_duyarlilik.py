#!/usr/bin/env python3
"""MANIPULASYON DUYARLILIGI (04.12.2026, paket81). SALT OLCUM, KESIF; kurallari DEGISTIRMEZ.
Kurallar ON_KAYIT_MANIPULASYON.md'de. Soru: fon sorusturmasi ve SPK yaptirimlariyla anilan hisselerin evrene alinma bicimi
geriye donuk test sonuclarini (asamali test, 2016-21 ve 2021-26) degistiriyor mu?

Varyantlar (her ay sonu secimde):
  TEMEL       : bugunku kapsam disi + fon krizi listeleri BUTUN tarihlere (asamali testteki gibi); P3 filtresiz
  A_LISTESIZ  : liste yok (hisseler endekste olduklari aylarda evrende; geriye donuk bilgi yok); P3 filtresiz
  B_SPK_NOKTA : liste yok; SPK bulteninde yaptirim bolumunde (islem yasagi/tedbir/suc duyurusu) ilk gectigi tarihten
                SONRA haric (o gun bilinen bilgi). P3'e de ayni haric uygulanir.
  C_SPK_HEPSI : 2016-2026 arasinda herhangi bir tarihte yaptirim bolumunde gecen her kod + iki liste BUTUN tarihlerde haric
                (geriye donuk bilginin ust siniri). P3'e de uygulanir.
Cikti: data/manipulasyon/sonuc.json, sonuc.md
"""
import datetime as dt
import json
import os

import pandas as pd

import faktor_portfoy as fp
import geriye_asamali as ga
import geriye_p3 as g
import portfoy_kiyas as pk
import test_portfoyleri as tp

ON_KAYIT = "ON_KAYIT_MANIPULASYON.md"
CIKTI = "data/manipulasyon"
VARYANTLAR = ("TEMEL", "A_LISTESIZ", "B_SPK_NOKTA", "C_SPK_HEPSI")
OLCULEN = ("P6_tam", "P6_sistem", "P5_tam", "F1_tam", "P3_E30_tam", "P3_E30_sistem", "P3_E100_tam", "Evren_esit")
ESIK_FARK_PUAN = 5.0


def haric_fonk(varyant, yaptirim, listeler):
    """d (date) -> (P5/P6/F evren haric kumesi, P3 haric kumesi)."""
    ilk = {k: v[0]["tarih"] for k, v in yaptirim.items() if v}
    hepsi = set(ilk) | listeler

    def f(d):
        if varyant == "TEMEL":
            return listeler, set()
        if varyant == "A_LISTESIZ":
            return set(), set()
        if varyant == "B_SPK_NOKTA":
            h = {k for k, t in ilk.items() if t <= str(d)}
            return h, h
        return hepsi, hepsi
    return f


def varyant_tablo(cx, f):
    """ga.aylik_tablo'yu, uygunluk ve P3 haric kumeleri varyanta gore degistirilmis olarak calistirir."""
    eski_u, eski_s, durum = tp.uygun_evren, fp.secim, {"d": None}

    def u(ev, T, hacim=None, d=None, kd=None):
        durum["d"] = d
        return eski_u(ev, T, hacim, d, kd=f(d)[0])

    def s(T, ev, P, sektor, haric=()):
        return eski_s(T, ev, P, sektor, haric=set(haric) | f(durum["d"])[1])
    tp.uygun_evren, fp.secim = u, s
    try:
        return ga.aylik_tablo(cx, 0, None)
    finally:
        tp.uygun_evren, fp.secim = eski_u, eski_s


def donem_olc(cx, aylar, n_pl, son_sinir=None, isaretli=frozenset()):
    bas, son = ga.bas_son(cx, aylar)
    if son_sinir:
        son = min(son, son_sinir)
    navs, _, _ = ga.ortak_navlar(cx, aylar, ("P6", "P5", "F1", "P3_E30", "P3_E100"), bas, son, cx["sek6"])
    nak = g.nakit_nav(cx["gf"], cx["takvim"], bas, son)
    navs["XU030"] = pk.p0(cx["xu"], bas, son)
    o = {k: g.ozet(navs[k], nak) for k in OLCULEN + ("XU030",) if k in navs}
    o["P6_tam-Evren_aylik_nw"] = ga.nw_aylik(navs["P6_tam"], navs["Evren_esit"])
    o["P6_tam-XU030_gunluk_nw"] = ga.nw(navs["P6_tam"], navs["XU030"])
    if n_pl:
        um = {r["ds"]: r["uygun"] for r in aylar if not r.get("atlandi")}
        o["P6_tam_plasebo"] = ga.duz_plasebo(ga.kayitlar(aylar, "P6", "tam"), um, cx["sek6"], cx["C"], cx["O"], cx["takvim"], cx["gf"],
                                             bas, son, navs["P6_tam"], n_pl)
    # secimlere giren isaretli (yaptirim/liste) hisseler: model -> {kod: ay sayisi}
    o["secilen_isaretli"] = {k: {x: sum(x in (r.get(k) or []) for r in aylar) for x in sorted({y for r in aylar for y in (r.get(k) or []) if y in isaretli})}
                             for k in ("P6", "P5", "F1", "P3_E30", "P3_E100")}
    return o


def yorum(D):
    """D[donem][varyant] -> karar. TEMEL'e gore: P6 evren t sinifi (>1,65), plasebo sinifi (<0,05) ve sistem farklari."""
    out = {}
    for donem, V in D.items():
        T = V.get("TEMEL") or {}
        for var, o in V.items():
            if var == "TEMEL" or not o:
                continue
            fark = {k: round(float((o.get(k, {}).get("fark_nakit_puan") or 0) - (T.get(k, {}).get("fark_nakit_puan") or 0)), 2)
                    for k in ("P6_sistem", "P3_E30_sistem", "P6_tam")}
            sinif_t = lambda x: (x.get("P6_tam-Evren_aylik_nw") or {}).get("t", 0) > 1.65  # noqa: E731
            sinif_p = lambda x: (x.get("P6_tam_plasebo") or {}).get("p", 1) < 0.05  # noqa: E731
            degisen = [k for k, v in fark.items() if abs(v) >= ESIK_FARK_PUAN]
            if sinif_t(o) != sinif_t(T):
                degisen.append("P6 evren t sinifi")
            if "P6_tam_plasebo" in o and "P6_tam_plasebo" in T and sinif_p(o) != sinif_p(T):
                degisen.append("P6 plasebo sinifi")
            out[f"{donem}/{var}"] = {"fark_puan_TEMELe_gore": fark, "degisen": degisen,
                                     "karar": "DUYARLI" if degisen else "SONUC_DEGISMEZ"}
    genel = "DUYARLI" if any(v["karar"] == "DUYARLI" for v in out.values()) else "SONUC_DEGISMEZ"
    return {"varyantlar": out, "genel": genel}


def main():
    from h_testleri import sha256
    import sonuc_meta as sm
    sha = sha256(ON_KAYIT)
    if not sha:
        raise SystemExit(f"{ON_KAYIT} yok")
    yp = json.load(open("data/spk_tedbir/yaptirim.json", encoding="utf-8"))
    yaptirim = yp.get("yaptirim") or {}
    if not yaptirim:
        raise SystemExit("data/spk_tedbir/yaptirim.json bos: once 'SPK Arsiv' calistirilmali")
    listeler = set(tp.liste("config/kapsam_disi.txt")) | set(tp.liste("config/fon_krizi_baglantili.txt"))
    isaretli = set(yaptirim) | listeler
    n_pl = int(os.environ.get("PLASEBO_N", "500"))
    D = {}
    for donem, asama, sinir in (("2021-2026", 1, None), ("2016-2021", 3, "2021-07-30")):
        cx = ga.baglam(asama)
        son_sinir = int(cx["takvim"].searchsorted(pd.Timestamp(sinir))) if sinir else None
        D[donem] = {}
        for var in VARYANTLAR:
            aylar, atl = varyant_tablo(cx, haric_fonk(var, yaptirim, listeler))
            D[donem][var] = {**donem_olc(cx, aylar, n_pl, son_sinir, isaretli), "atlanan_ay": len(atl)}
    y = yorum(D)
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "on_kayit_sha256": sha, "yaptirim_kod_sayisi": len(yaptirim),
         "yaptirim_uretim": yp.get("uretim_utc"), "liste_kod": sorted(listeler), "donem": D, "yorum": y,
         "meta": sm.meta_guvenli(aile="MANIPULASYON", evren="nokta-zaman BIST 100 / XU030")}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(s, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    L = [f"# Manipulasyon duyarliligi ({s['uretim_utc'][:16]} UTC)", "", f"On kayit `{sha[:16]}`. Kesif; kurallari degistirmez. "
         f"SPK yaptirim bolumlerinde gecen kod: {len(yaptirim)}. Genel karar: **{y['genel']}**.", ""]
    for donem, V in D.items():
        L += [f"## {donem}", "", "| Varyant | " + " | ".join(OLCULEN) + " | P6-Evren t | P6-XU030 t | P6 plasebo p |", "|---" * (len(OLCULEN) + 4) + "|"]
        for var, o in V.items():
            L.append(f"| {var} | " + " | ".join(str((o.get(k) or {}).get("fark_nakit_puan")) for k in OLCULEN) +
                     f" | {(o.get('P6_tam-Evren_aylik_nw') or {}).get('t')} | {(o.get('P6_tam-XU030_gunluk_nw') or {}).get('t')} | "
                     f"{(o.get('P6_tam_plasebo') or {}).get('p')} |")
        L.append("")
    L += ["Hucreler: nakde gore yillik fark (puan).", "", "## Yorum", ""] + \
        [f"- {k}: {v['karar']} {v['degisen'] or ''} {v['fark_puan_TEMELe_gore']}" for k, v in y["varyantlar"].items()] + \
        ["", "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
