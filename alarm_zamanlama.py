#!/usr/bin/env python3
"""ALARM TETIKLEME ZAMANLAMASI TESHISI (07.12.2026, paket83). SALT TESHIS; hukum uretmez, Pine'a ve karneye dokunmaz.

Soru: Alarm fiyatindan olculen net getiri (karnede af_net) neden kapanistan olculenden (net) daha kotu?
  (a) Alarm hareket olduktan sonra mi geliyor (gec tetikleme)?  (b) Alarmdan sonra gun icinde fiyat geri mi donuyor?
  (c) Dagitim gecikmesi (TradingView -> kopru) mi?  (d) Karnedeki af_net endeksi kapanistan olcuyor (yaklasik); bu mu?
Plan (sonuclar gorulmeden yazildi; esik yok, yalniz betimleme):
  Evren   : data/alarm_karne_olaylar.csv olaylari; alarm TR gunu = taban gunu (seans ici) ve o gun icin 15 dk bar arsivi
            (data/arsiv/intraday15, Yahoo, 2026-08-11 ->) olanlar. Ham alarm kaydi (eventId, carrierLagBars) aylik arsivden.
  Olculer : gecikme_sn      = alarm zamani - (olay bari baslangici + bar araligi)   [dagitim gecikmesi]
            carrierLagBars  = Pine'in bildirdigi tasima gecikmesi (bar)
            on_hareket      = yon x (alarm fiyati / onceki kapanis - 1)            [alarm oncesi hareket, %]
            acilistan       = yon x (alarm fiyati / gunun acilisi - 1)
            gun_ici_konum   = (alarm fiyati - gun dibi) / (gun tepesi - gun dibi)   [YUKARI'da 1 = tepeden alim]
            tepe_once       = YUKARI: gunun tepesi alarm barina kadar goruldu mu (ASAGI: dip)
            sonrasi         = yon x (gun kapanisi / alarm fiyati - 1)              [alarmdan kapanisa, %]
  Giris karsilastirmasi (net T+3, XU100-goreli, YUKARI turlerde %0,25 maliyet; cikis hep T+3 kapanisi):
            A alarm fiyati (endeks alarm barindan -> karnedeki yaklasikligi giderir)
            B alarmdan sonraki 15 dk barin acilisi (gercekci dolum)
            C alarm gunu kapanisi (karnenin olcusu)
            D ertesi gun acilisi
  T+3 cikis fiyati = C0 x (1 + T3/100); C0 = alarm fiyati x (1 + giris_kaymasi/100) (karnedeki kapanis).
  XU100 T+3 = XU100 kapanis0 x (1 + (T3 - rel_T3)/100). Gun ici endeks seviyeleri 15 dk barlardan.
Cikti: data/alarm_zamanlama/sonuc.json, sonuc.md, olaylar.csv
"""
import csv
import datetime as dt
import glob
import gzip
import json
import math
import os
import statistics

CIKTI = "data/alarm_zamanlama"
MALIYET = 0.25
TR = dt.timedelta(hours=3)


def f(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def bar_gunu(tarih, kok="data/arsiv/intraday15"):
    yol = f"{kok}/{tarih[:4]}/{tarih[5:7]}/{tarih[8:10]}.json.gz"
    try:
        return json.load(gzip.open(yol)).get("veri") or {}
    except Exception:
        return None


def ham_alarmlar():
    out = {}
    for yol in sorted(glob.glob("data/arsiv/tv_alerts_*.json")):
        for r in (json.load(open(yol, encoding="utf-8")).get("sinyaller") or []):
            out[(r.get("sembol"), r.get("sinyal"), r.get("zaman_utc"))] = r
    try:
        for r in json.load(open("data/tv_alerts_latest.json", encoding="utf-8")).get("sinyal_gecmisi") or []:
            out.setdefault((r.get("sembol"), r.get("sinyal"), r.get("zaman_utc")), r)
    except Exception:
        pass
    return out


def dk(s):
    h, m = s.split(":")
    return int(h) * 60 + int(m)


def olay_olc(r, ham, gunler, onceki_gun):
    """Bir olay icin olculer (dict) ya da None."""
    z = dt.datetime.fromisoformat(r["zaman_utc"].replace("Z", "+00:00"))
    ztr = z + TR
    g = r["taban_gun"]
    if ztr.date().isoformat() != g:
        return None
    gun = gunler.get(g)
    if gun is None:
        gun = gunler[g] = bar_gunu(g)
    if not gun or r["sembol"] not in gun or "XU100" not in gun:
        return None
    B, X = gun[r["sembol"]], {b[0]: b for b in gun["XU100"]}
    af, gk, T3, rel3 = f(r["alarm_fiyat"]), f(r["giris_kaymasi_pct"]), f(r["T3"]), f(r["rel_T3"])
    if not af or gk is None:
        return None
    yon = 1 if r["yon"] == "YUKARI" else -1
    a_dk = ztr.hour * 60 + ztr.minute
    h0 = ham.get((r["sembol"], r["sinyal"], r["zaman_utc"])) or {}
    aralik = int(f(h0.get("interval")) or 15)
    # olay bari: eventId'deki barTime (UTC), yoksa alarm zamanindan once kapanan son bar
    bar_bas = None
    eid = str(h0.get("eventId") or "")
    if eid.count("|") >= 3:
        try:
            bar_bas = dt.datetime.fromisoformat(eid.split("|")[-1].replace("Z", "+00:00"))
        except ValueError:
            bar_bas = None
    gecikme = (z - (bar_bas + dt.timedelta(minutes=aralik))).total_seconds() if bar_bas else None
    gecmis = [b for b in B if dk(b[0]) + 15 <= a_dk]          # alarm aninda kapanmis barlar
    sonra = [b for b in B if dk(b[0]) + 15 > a_dk]
    if not B:
        return None
    acilis = next((b[1] for b in B if b[5]), B[0][1])
    tepe, dip = max(b[2] for b in B), min(b[3] for b in B)
    tepe_g = max((b[2] for b in gecmis), default=None)
    dip_g = min((b[3] for b in gecmis), default=None)
    C0 = af * (1 + gk / 100)
    o = {"sembol": r["sembol"], "sinyal": r["sinyal"], "yon": r["yon"], "gun": g, "saat_tr": ztr.strftime("%H:%M"),
         "seans": r.get("seans"), "gecikme_sn": round(gecikme, 1) if gecikme is not None else None,
         "carrierLagBars": f(h0.get("carrierLagBars")),
         "acilistan": round(yon * (af / acilis - 1) * 100, 3) if acilis else None,
         "gun_ici_konum": round((af - dip) / (tepe - dip), 3) if tepe > dip else None,
         "tepe_once": (tepe_g is not None and (tepe_g >= tepe if yon > 0 else dip_g <= dip)),
         "sonrasi": round(yon * (C0 / af - 1) * 100, 3)}
    pk = onceki_gun.get((r["sembol"], g))
    o["on_hareket"] = round(yon * (af / pk - 1) * 100, 3) if pk else None
    if T3 is None or rel3 is None:
        return o
    P3 = C0 * (1 + T3 / 100)
    xs = [X[b[0]] for b in B if b[0] in X]
    if not xs:
        return o
    x_kap0 = xs[-1][4]
    x3 = x_kap0 * (1 + (T3 - rel3) / 100)
    x_alarm = next((X[b[0]][4] for b in reversed(gecmis) if b[0] in X), None)
    giris = {"A_alarm": (af, x_alarm), "C_kapanis": (C0, x_kap0)}
    if sonra and sonra[0][0] in X:
        giris["B_sonraki_bar"] = (sonra[0][1], X[sonra[0][0]][1])
    ertesi = onceki_gun.get(("__ertesi__", g))
    if ertesi:
        eg = gunler.get(ertesi)
        if eg is None:
            eg = gunler[ertesi] = bar_gunu(ertesi)
        if eg and r["sembol"] in eg and "XU100" in eg:
            sb = next((b for b in eg[r["sembol"]] if b[5]), eg[r["sembol"]][0])
            xb = {b[0]: b for b in eg["XU100"]}.get(sb[0])
            if xb:
                giris["D_ertesi_acilis"] = (sb[1], xb[1])
    for ad, (p, xp) in giris.items():
        if p and xp:
            rel = (P3 / p - 1) * 100 - (x3 / xp - 1) * 100
            o[f"net_{ad}"] = round(yon * rel - (MALIYET if yon > 0 else 0), 3)
    return o


def onceki_kapanislar(olaylar):
    """{(sembol, gun): onceki islem gunu son 15 dk kapanisi} ve {('__ertesi__', gun): ertesi gun}."""
    dosyalar = sorted(glob.glob("data/arsiv/intraday15/*/*/*.json.gz"))
    gunler = [f"{p.split('/')[-3]}-{p.split('/')[-2]}-{p.split('/')[-1][:2]}" for p in dosyalar]
    sira = {g: i for i, g in enumerate(gunler)}
    out, onbellek = {}, {}
    for r in olaylar:
        g = r["taban_gun"]
        i = sira.get(g)
        if i is None:
            continue
        if i + 1 < len(gunler):
            out[("__ertesi__", g)] = gunler[i + 1]
        if i == 0:
            continue
        pg = gunler[i - 1]
        if pg not in onbellek:
            onbellek[pg] = bar_gunu(pg) or {}
        b = onbellek[pg].get(r["sembol"])
        if b:
            out[(r["sembol"], g)] = b[-1][4]
    return out


def ozet(satir, alan):
    v = [x[alan] for x in satir if x.get(alan) is not None]
    if not v:
        return None
    if isinstance(v[0], bool):
        return {"n": len(v), "oran_pct": round(100 * sum(v) / len(v), 1)}
    gunler = {}
    for x in satir:
        if x.get(alan) is not None:
            gunler.setdefault(x["gun"], []).append(x[alan])
    m = [statistics.mean(g) for g in gunler.values()]          # gun kumesi: gun ortalamalarinin t'si
    t = (statistics.mean(m) / (statistics.stdev(m) / math.sqrt(len(m)))) if len(m) > 2 and statistics.stdev(m) > 0 else None
    return {"n": len(v), "gun": len(m), "ort": round(statistics.mean(v), 3), "medyan": round(statistics.median(v), 3),
            "t_gun": round(t, 2) if t is not None else None}


ALANLAR = ["gecikme_sn", "carrierLagBars", "on_hareket", "acilistan", "gun_ici_konum", "tepe_once", "sonrasi",
           "net_A_alarm", "net_B_sonraki_bar", "net_C_kapanis", "net_D_ertesi_acilis"]


def main():
    olaylar = list(csv.DictReader(open("data/alarm_karne_olaylar.csv", encoding="utf-8")))
    ham = ham_alarmlar()
    ok = onceki_kapanislar(olaylar)
    gunler, satir = {}, []
    for r in olaylar:
        o = olay_olc(r, ham, gunler, ok)
        if o:
            satir.append(o)
    turler = {}
    for x in satir:
        turler.setdefault(x["sinyal"], []).append(x)
    grup = {"TUM_YUKARI": [x for x in satir if x["yon"] == "YUKARI"], "TUM_ASAGI": [x for x in satir if x["yon"] == "ASAGI"]}
    sonuc = {k: {a: ozet(v, a) for a in ALANLAR} for k, v in {**grup, **turler}.items() if len(v) >= 10}
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "olay_karnede": len(olaylar), "olay_olculen": len(satir),
           "bar_arsivi": [min((x["gun"] for x in satir), default=None), max((x["gun"] for x in satir), default=None)],
           "maliyet_pct": MALIYET, "sonuc": sonuc,
           "not": "Teshistir; hukum ve esik yoktur. Yon-ayarli: YUKARI turlerde + iyi, ASAGI turlerde + = kacinilan dusus."}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(out, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(f"{CIKTI}/olaylar.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["sembol", "sinyal", "yon", "gun", "saat_tr", "seans"] + ALANLAR)
        w.writeheader()
        for x in satir:
            w.writerow({k: x.get(k) for k in w.fieldnames})

    def h(o, a, k="ort"):
        z = (o.get(a) or {})
        return "-" if not z else (f"%{z['oran_pct']}" if "oran_pct" in z else f"{z.get(k)}")
    L = ["# Alarm tetikleme zamanlamasi teshisi", "",
         f"{out['olay_olculen']} / {out['olay_karnede']} olay (seans ici ve 15 dk bar arsivi olan gunler: {out['bar_arsivi'][0]} -> {out['bar_arsivi'][1]}).",
         "Yon-ayarli %; t_gun = gun ortalamalarinin t'si. Teshistir, hukum yoktur.", "",
         "## Zamanlama", "",
         "| Grup | n | Dagitim gecikmesi sn (medyan) | carrierLagBars | Onceki kapanistan alarma % | Acilistan alarma % | Gun ici konum | Tepe/dip alarmdan once | Alarmdan kapanisa % (t_gun) |",
         "|---|---|---|---|---|---|---|---|---|"]
    for k, o in sonuc.items():
        L.append(f"| {k} | {(o.get('sonrasi') or {}).get('n')} | {h(o, 'gecikme_sn', 'medyan')} | {h(o, 'carrierLagBars')} | {h(o, 'on_hareket')} | "
                 f"{h(o, 'acilistan')} | {h(o, 'gun_ici_konum')} | {h(o, 'tepe_once')} | {h(o, 'sonrasi')} ({h(o, 'sonrasi', 't_gun')}) |")
    L += ["", "## Giris anina gore net T+3 (XU100-goreli, YUKARI'da maliyetli)", "",
          "| Grup | A alarm fiyati | B sonraki bar acilisi | C alarm gunu kapanisi | D ertesi gun acilisi |", "|---|---|---|---|---|"]
    for k, o in sonuc.items():
        L.append(f"| {k} | {h(o, 'net_A_alarm')} ({h(o, 'net_A_alarm', 't_gun')}) | {h(o, 'net_B_sonraki_bar')} ({h(o, 'net_B_sonraki_bar', 't_gun')}) | "
                 f"{h(o, 'net_C_kapanis')} ({h(o, 'net_C_kapanis', 't_gun')}) | {h(o, 'net_D_ertesi_acilis')} ({h(o, 'net_D_ertesi_acilis', 't_gun')}) |")
    L += ["", "Okuma: 'Onceki kapanistan alarma' buyuk ve pozitif, 'gun ici konum' 1'e yakin ve 'alarmdan kapanisa' negatifse alarm hareketin",
          "sonunda geliyor demektir (gec tetikleme). Dagitim gecikmesi saniyelerle olculur; dakikalar degilse sorun iletimde degildir.",
          "", out["not"], "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
    try:                                   # 07.12 (paket85): eventId uctan uca izleme (ayni is akisi, ayni commit dizini)
        import sinyal_izleme
        sinyal_izleme.main()
    except Exception as e:
        print(f"UYARI: sinyal izleme: {e}")
    try:                                   # 08.12 (paket91): V163.2 - V163.3 golge teknik kiyasi (GECIS_V163_3.md)
        import golge_kiyas
        golge_kiyas.main()
    except Exception as e:
        print(f"UYARI: golge kiyas: {e}")
