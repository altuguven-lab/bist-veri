#!/usr/bin/env python3
"""
MODEL PORTFOY TAKIBI - MP1 (23.12.2026, paket197). SANAL PARA; gercek emir YOK; SALT OLCUM. Tavsiye degildir.
Kurallar: MODEL_PORTFOY_KURALLARI.md. Girdi data/model_portfoy/mp1.json (degismez). Her calismada giristen bugune bastan hesaplar
(durum dosyasi yok); fiyat depo gunluk arsivi, faiz TCMB 1 hafta repo, maliyet golge defterle ayni.
Cikti: data/model_portfoy/takip.json, takip.md
"""
import datetime as dt
import json
import math
import sys

import numpy as np

import aday_kart as K
import golge_defter as G

KOK = "data/model_portfoy"
ESIK = 0.11


def gun_farki(a, b):
    return (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days


def sepet_getiri(seri, uyelik, g0, g1):
    """BIST 100 esit agirlik kapanis-kapanis; %11'i asan (hak kullanimi suphesi) degisimler o gun disarida."""
    v = [seri[g1][k][3] / seri[g0][k][3] - 1 for k in uyelik.get(G.ceyrek(g1), {}).get("uyeler", [])
         if k in seri[g0] and k in seri[g1] and seri[g0][k][3] > 0]
    v = [x for x in v if abs(x) <= ESIK]
    return float(np.mean(v)) if len(v) >= 30 else None


def sepet_disi(seri, uyelik, g0, g1):
    """%11 sinirinda disarida birakilanlar. BIST gunluk fiyat marji %10 oldugundan bu boyda hareket normal seansta olusmaz (hak kullanimi, marj disi gun)."""
    return [f"{k} %{(seri[g1][k][3] / seri[g0][k][3] - 1) * 100:+.1f}" for k in uyelik.get(G.ceyrek(g1), {}).get("uyeler", [])
            if k in seri[g0] and k in seri[g1] and seri[g0][k][3] > 0 and abs(seri[g1][k][3] / seri[g0][k][3] - 1) > ESIK]


def hak_uyari(p, son_gun, yol="data/hak_yahoo.json"):
    """paket203: giristen sonra hak kullanimi gorulen ama duzeltmeler listesine islenmemis MP1 hisseleri (Yahoo, ikincil). %11 alti temettuler icin."""
    var = {(x["gun"], x["kod"]) for x in p.get("duzeltmeler") or []}
    ol = (G.oku(yol, {}) or {}).get("olaylar") or {}
    return [f"{o['gun']} {k}: {o['tur']} {o['deger']} (Yahoo, ikincil) duzeltmeler listesinde yok; getiri temettu kadar DUSUK gorunur, teyit edip ekleyin"
            for k in p["agirlik"] for o in ol.get(k) or [] if p["giris_gun"] < o["gun"] <= son_gun and (o["gun"], k) not in var]


def hesapla(p, seri, uyelik, faiz, xu=None):
    gunler = [g for g in seri if g >= p["giris_gun"]]
    if not gunler or gunler[0] != p["giris_gun"]:
        return None
    g0, tum = gunler[0], list(seri)
    i0, serm = tum.index(g0), p["sermaye"]
    poz, nakit, uyari = {}, float(serm), []
    for kod, w in p["agirlik"].items():
        if kod not in seri[g0]:
            uyari.append(f"{kod}: giris gunu fiyati yok, alinmadi")
            continue
        ham = seri[g0][kod][3]
        kay = G.kayma(seri, tum, i0, kod)
        fiyat = ham * (1 + kay)
        adet = math.floor(serm * p["hisse_orani"] * w / (fiyat * (1 + G.KOMISYON)))
        mal = adet * fiyat * (1 + G.KOMISYON)
        nakit -= mal
        poz[kod] = {"adet": adet, "alis": ham, "maliyet": mal, "son": ham, "temettu": 0.0}
    duz = {}
    for x in p.get("duzeltmeler") or []:
        duz.setdefault((x["gun"], x["kod"]), []).append(x)
    hisse0 = serm - nakit
    sep, sep_nakit, tam_nakit, faiz_tl, seyir, eksik_gun = hisse0, nakit, float(serm), 0.0, [], []
    for i, g in enumerate(gunler):
        if i:
            o = gunler[i - 1]
            r = (faiz(g) or 0) / 100 * gun_farki(o, g) / 365
            faiz_tl += nakit * r
            nakit, sep_nakit, tam_nakit = nakit * (1 + r), sep_nakit * (1 + r), tam_nakit * (1 + r)
            s = sepet_getiri(seri, uyelik, o, g)
            if s is None:
                eksik_gun.append(g)
            disi = sepet_disi(seri, uyelik, o, g)
            if disi:
                uyari.append(f"{g} BIST 100 sepetinden cikarilan (%11 siniri, incelenmeli): {', '.join(disi)}")
            sep *= 1 + (s or 0)
            for kod, z in poz.items():
                duzelt = duz.get((g, kod), [])
                for x in duzelt:
                    t = z["adet"] * x.get("temettu_tl", 0.0)
                    nakit, z["temettu"] = nakit + t, z["temettu"] + t
                    z["adet"] *= x.get("carpan", 1.0)
                if kod not in seri[g]:
                    uyari.append(f"{g} {kod}: fiyat yok, son fiyat kullanildi")
                    continue
                yeni = seri[g][kod][3]
                if abs(yeni / z["son"] - 1) > ESIK and not duzelt:
                    uyari.append(f"{g} {kod}: gunluk degisim %{(yeni / z['son'] - 1) * 100:+.1f}; hak kullanimi olabilir, duzeltmeler listesini kontrol edin")
                z["son"] = yeni
        hisse = sum(z["adet"] * z["son"] for z in poz.values())
        x0, x1 = (xu or {}).get(g0), (xu or {}).get(g)
        seyir.append({"gun": g, "toplam": round(nakit + hisse, 2), "hisse": round(hisse, 2), "nakit": round(nakit, 2),
                      "getiri_pct": round(((nakit + hisse) / serm - 1) * 100, 3), "sepet_pct": round(((sep + sep_nakit) / serm - 1) * 100, 3),
                      "xu100_pct": round((x1 / x0 - 1) * 100, 3) if x0 and x1 else None,
                      "faizde_pct": round((tam_nakit / serm - 1) * 100, 3),
                      "hedef_pct": round(((faiz(g) or 0) + p["hedef_puan"]) * gun_farki(g0, g) / 365, 3)})
    hisseler = [{"kod": k, "adet": z["adet"], "alis": z["alis"], "son": z["son"], "maliyet": round(z["maliyet"], 2),
                 "kazanc_tl": round(z["adet"] * z["son"] + z["temettu"] - z["maliyet"], 2),
                 "getiri_pct": round(((z["adet"] * z["son"] + z["temettu"]) / z["maliyet"] - 1) * 100, 2) if z["maliyet"] else None}
                for k, z in poz.items()]
    return {"ad": p["ad"], "giris_gun": g0, "son_gun": gunler[-1], "islem_gunu": len(gunler) - 1, "hisseler": hisseler, "seyir": seyir,
            "faiz_tl": round(faiz_tl, 2), "hisse_kazanc_tl": round(sum(h["kazanc_tl"] for h in hisseler), 2), "uyari": uyari,
            "sepet_eksik_gun": eksik_gun}


def tl(x):
    return f"{x:,.0f}".replace(",", ".")


def md(s, p):
    L = [f"# Model portföy takibi — {p['ad']} (sanal para; KANIT YOK; tavsiye değildir)", ""]
    if s is None:
        return "\n".join(L + [f"Bekliyor: {p['giris_gun']} kapanışı henüz fiyat arşivinde yok."]) + "\n\nGözlem amaçlıdır, tavsiye değildir.\n"
    e = s["seyir"][-1]
    L += [f"Alış {s['giris_gun']} kapanışı · son {s['son_gun']} · {s['islem_gunu']} işlem günü · başlangıç {tl(p['sermaye'])} TL", "",
          f"**Toplam {tl(e['toplam'])} TL (%{e['getiri_pct']:+.2f})** · hisselerden {tl(s['hisse_kazanc_tl'])} TL (alış maliyeti dahil) · "
          f"nakit faizinden {tl(s['faiz_tl'])} TL", "", "| Kıyas | Getiri % | MP1 farkı (puan) |", "|---|---|---|"]
    for ad, k in (("Aynı hisse oranıyla BIST 100 eşit ağırlık + faiz", "sepet_pct"), ("XU100", "xu100_pct"), ("Tamamı faizde", "faizde_pct"),
                  (f"Hedef: faiz + {p['hedef_puan']} puan", "hedef_pct")):
        L.append(f"| {ad} | {'-' if e[k] is None else format(e[k], '+.2f')} | {'-' if e[k] is None else format(e['getiri_pct'] - e[k], '+.2f')} |")
    L += ["", "| Hisse | Adet | Alış | Son | Getiri % | Kazanç (TL) |", "|---|---|---|---|---|---|"]
    for h in sorted(s["hisseler"], key=lambda h: -h["kazanc_tl"]):
        L.append(f"| {h['kod']} | {h['adet']:g} | {h['alis']:g} | {h['son']:g} | {h['getiri_pct']:+.2f} | {tl(h['kazanc_tl'])} |")
    if s["islem_gunu"] < 60:
        L += ["", f"Ara sonuç, hüküm değildir ({s['islem_gunu']}/60 işlem günü)."]
    if s["sepet_eksik_gun"]:
        L += ["", f"BIST 100 sepeti hesaplanamayan gün (getiri 0 sayıldı): {', '.join(s['sepet_eksik_gun'])}"]
    L += [""] + [f"- ⚠ {u}" for u in s["uyari"]]
    L += ["", "## Seyir (son 20 gün)", "", "| Gün | Toplam TL | MP1 % | BIST 100 sepeti % | XU100 % | Faiz % | Hedef % |", "|---|---|---|---|---|---|---|"]
    for x in s["seyir"][-20:]:
        L.append(f"| {x['gun']} | {tl(x['toplam'])} | {x['getiri_pct']:+.2f} | {x['sepet_pct']:+.2f} | "
                 f"{'-' if x['xu100_pct'] is None else format(x['xu100_pct'], '+.2f')} | {x['faizde_pct']:+.2f} | {x['hedef_pct']:+.2f} |")
    return "\n".join(L) + "\n\nGözlem amaçlıdır, tavsiye değildir.\n"


def main():
    p = json.load(open(f"{KOK}/mp1.json", encoding="utf-8"))
    uyelik = (G.oku("data/arsiv/endeks_uyelik_geri/bist100.json", {}) or {}).get("donemler") or {}
    xu = {g: (v.get("XU100") or {}).get("son") for g, v in (G.oku("data/bist_resmi_gecmis.json", {}) or {}).items() if isinstance(v, dict)}
    s = hesapla(p, K.ham_seri(), uyelik, G.repo_faizi(), xu)
    if s:
        s["uyari"] += hak_uyari(p, s["son_gun"])
    G.yaz(f"{KOK}/takip.json", s or {"ad": p["ad"], "durum": "BEKLIYOR", "giris_gun": p["giris_gun"]})
    open(f"{KOK}/takip.md", "w", encoding="utf-8").write(md(s, p))
    print(f"Model portfoy {p['ad']}: " + (f"{s['son_gun']} %{s['seyir'][-1]['getiri_pct']:+.2f}" if s else "bekliyor"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
