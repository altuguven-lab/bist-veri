#!/usr/bin/env python3
"""
KOPRU OZ TESTI KONTROLU (11.12.2026, paket122; kurul P0 risk kabul senaryosu, kopru-arsiv bacagi). SALT OLCUM.
Kopru (cloudflare_kopru.js ozTest) hafta ici 16:00 UTC'de sahte bir gercek-pozisyon risk olayi uretir: OZTEST icin ACIL_CIK +
POZ_AZALT ve risk telemetrili GUNLUK_OZET (acil:1/1/0/0|poz:1/1/0/0), golge kabul yoluyla data/golge_test/'e yazar.
Bu betik her is gunu icin: (1) uc olay arsivde mi, (2) T4b uzlasmasi: telemetrinin "gonderilen" sayisi = arsive ulasan FARKLI
eventId sayisi (iki yonlu), (3) bar kapanisi -> kopru kabul gecikmesi. Pine bacagi (alarmin TradingView'da olusmasi) BU TESTIN
KAPSAMI DISINDADIR; o bacak gercek olaylarla (golge_kiyas.py) olculur.
Cikti: data/golge_test/kontrol.json, kontrol.md
"""
import datetime as dt
import json
import os

import golge_kiyas as gk

YOL = "data/golge_test/tv_alerts_test.json"
CIKTI = "data/golge_test"
BEKLENEN = ("ACIL_CIK", "POZ_AZALT", "GUNLUK_OZET")


def degerlendir(kayit, gunler):
    out = {}
    for gun in gunler:
        k = [x for x in kayit if x.get("sembol") == "OZTEST" and str(x.get("bar_kapanis_utc", ""))[:10] == gun]
        var = {x.get("sinyal") for x in k}
        eksik = [s for s in BEKLENEN if s not in var]
        oz = [x for x in k if x.get("sinyal") == "GUNLUK_OZET"]
        t4b = []
        if oz:
            t = gk.risk_tel(max(oz, key=lambda x: str(x.get("zaman_utc", ""))).get("risk_tel"))
            if t is None:
                t4b.append({"sorun": "telemetri bozuk"})
            else:
                for ad, s in (("acil", "ACIL_CIK"), ("poz", "POZ_AZALT")):
                    ulasan = len({x.get("eventId") for x in k if x.get("sinyal") == s})
                    if ulasan != t[ad][1]:
                        t4b.append({"sinyal": s, "pine_gonderdi": t[ad][1], "arsive_ulasan": ulasan})
        gec = [(gk._t(x.get("zaman_utc")) - gk._t(x.get("bar_kapanis_utc"))).total_seconds() for x in k
               if gk._t(x.get("zaman_utc")) and gk._t(x.get("bar_kapanis_utc"))]
        out[gun] = {"durum": "TAM" if not eksik and not t4b else "EKSIK", "eksik_olay": eksik, "t4b_fark": t4b,
                    "olay": len(k), "kabul_gecikme_sn_maks": round(max(gec), 1) if gec else None}
    return out


def main():
    try:
        d = json.load(open(YOL, encoding="utf-8"))
        kayit = list(d.get("sinyal_gecmisi", []))
    except Exception:                                                  # noqa: BLE001
        kayit = []
    ilk = min((str(x.get("bar_kapanis_utc", ""))[:10] for x in kayit if x.get("sembol") == "OZTEST"), default=None)
    simdi = dt.datetime.now(dt.timezone.utc)
    son = simdi.date() if simdi.hour * 60 + simdi.minute >= 16 * 60 + 30 else simdi.date() - dt.timedelta(days=1)
    gunler = gk.islem_gunleri(ilk, son.isoformat(), gk.tatil_kumesi()) if ilk else []
    s = {"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "ilk_test_gunu": ilk, "gunler": degerlendir(kayit, gunler)}
    s["ozet"] = {"gun": len(gunler), "tam": sum(v["durum"] == "TAM" for v in s["gunler"].values())}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(s, open(f"{CIKTI}/kontrol.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Kopru oz testi (risk olayi: kopru -> arsiv bacagi)", "",
         f"Uretim {s['uretim_utc']} UTC | ilk test gunu {ilk or '(henuz yok)'} | {s['ozet']['tam']}/{s['ozet']['gun']} gun TAM", "",
         "| Gun | Durum | Eksik olay | T4b fark | Olay | Kabul gecikmesi (sn, en cok) |", "|---|---|---|---|---|---|"]
    for g, v in sorted(s["gunler"].items(), reverse=True):
        L.append(f"| {g} | {v['durum']} | {', '.join(v['eksik_olay']) or '-'} | {v['t4b_fark'] or '-'} | {v['olay']} | {v['kabul_gecikme_sn_maks']} |")
    L += ["", "Kapsam: kopru kabulu (kayitlariKur), KV, GitHub yazimi ve teslim uzlasmasi. TradingView/Pine bacagi kapsam disidir.",
          "Kayitlar canli/golge dosyalarina, Telegram'a ve karneye girmez.", ""]
    open(f"{CIKTI}/kontrol.md", "w", encoding="utf-8").write("\n".join(L))
    print(f"Oz test: {s['ozet']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
