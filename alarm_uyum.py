#!/usr/bin/env python3
"""ALARM UYUM KONTROLU (29.12.2026, paket206). SALT DENETIM; Pine'a, alarma, karneye ve portfoye dokunmaz. Getiri OLCMEZ.

Soru: Canli Pine alarmlari (V163.2), kendi yazili kurallarina ve bagimsiz fiyat verisine uyuyor mu?
Kaynak kurallar: V163.2_BIST_IRE_FOCUS_ADAY.txt. Alarm: data/arsiv/tv_alerts_*.json (schemaVersion v163.2, 15 dk).
Fiyat: data/arsiv/intraday15 (Yahoo, 15 dk). Yahoo ile TradingView kucuk fark gosterebilir; bu yuzden tolerans var.
KAPSAM SINIRI: skor/KGS/karar motoru (yaklasik 3.400 satir) Python'a TASINMADI; bu degerler alarm mesajindan okunur, dogrulanmaz.

Toleranslar (sonuclar gorulmeden sabitlendi, 29.12.2026): fiyat %0,30; relvol +-%15; seviye kurallarinda fiyat toleransi kadar.
  K1 fiyat       : mesajdaki fiyat = o barin kapanisi
  K2 relvol      : relvol0 = hacim / ayni saat diliminin EWMA tabani (0,8 / 0,2); en az 25 onceki seans
  K3 P3_SKOR_AL  : her alarm icin 7 kural (skor0>=32, relvol0>=1,2, son 10 barin tepesi asildi, %6 kovalama siniri,
                   10 bar dibine mesafe <=%4, DEFENSIVE degil, gunde tek) + bilgi: HTF ve rejim (1 bar gecikmeli alan)
  K4 kacan P3    : baska alarm gelmis barlarda olculebilen TUM kurallar saglaniyor, poz_kaynak NONE/MANUAL, o gun P3 yok ->
                   ADAY EKSIK (gizli kosullar: skorun 5 bar once gore yukselisi, 20 bar ACIL sogumasi)
  K5 IC_STOP     : barin dusugu <= onceki barin stop seviyesi (1 bar gecikmeli 'stop' alani)
  K6 bekleme     : P2_ADAY/P3_RADAR/P4_HAZIRLIK/P1'den sonraki 3 barda canAlert'e bagli alarm gelmez
  K7 gunluk ozet : her sembol, her seans tam 1
  K8 mesaj kurali: P2_ADAY'da karar PAS GEC olamaz; giris siniflarinda poz_kaynak INTERNAL/RESEARCH olamaz;
                   TASIMA/EKLEME_ADAYI'nda poz_kaynak NONE olamaz; P3_HACIM_BEKLE'de karar AL/TEYITLI AL olamaz
Ek olcumler (ilk calistirmadaki sapmalarin nedeni arastirilinca EKLENDI; toleranslar degismedi, 29.12.2026):
  Eksen          : Yahoo'da 18:00 kapanis bari yok, TradingView'da var. Eksene degeri bos bir 18:00 bari konur; yoksa gun asan
                   pencereler bir bar kayar. (Ilk calistirma: K3 118/1, K6 2757/40.)
  yeniden_baslama: v112n kumulatif sayactir, dusemez. Dususu = TradingView alarmin gecmisini yeniden hesaplamis (en az bu kadar).
  cift_kopya     : ayni sembol ve barda icerigi farkli birden cok mesaj (kod bar basina tek mesaj gonderir).
  sessiz_dilim   : seans icinde hicbir sembolden alarm gelmeyen en az 8 bar (2 saat). Esik olagan azami 7 gorulerek secildi.
Cikti: data/alarm_uyum/sonuc.json, sonuc.md, uyumsuz.csv
"""
import csv
import datetime as dt
import glob
import gzip
import json
import math
import os
import statistics

CIKTI = "data/alarm_uyum"
SURUM = "v163.2"
FIYAT_TOL, RELVOL_TOL, EN_AZ_SEANS = 0.30, 0.15, 25
SKOR_TABAN, TETIK_HACIM, KOVALAMA, AZAMI_STOP, BEKLEME = 32, 1.2, 6.0, 4.0, 3
KURAN = {"P1_KALITELI_AL", "P1_AL", "P2_ADAY", "P3_RADAR", "P4_HAZIRLIK"}
KAPANIS, SESSIZ_BAR = "18:00", 8
BAGIMSIZ = {"STOP_KIRILDI", "IC_STOP", "P3_SKOR_AL", "GUNLUK_OZET"}
GIRIS = {"P3_SKOR_AL", "P1_KALITELI_AL", "P1_AL", "P2_ERKEN_AL", "P2_DIP_DONUS", "P2_DESTEK_DONUS", "P2_ADAY",
         "P3_HACIM_BEKLE", "P3_RADAR", "P4_HAZIRLIK"}


def f(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def barlar(kok="data/arsiv/intraday15"):
    """{sembol: [(gun, ss:dd, a, y, d, k, hacim)]} zaman sirali."""
    out = {}
    for yol in sorted(glob.glob(f"{kok}/*/*/*.json.gz")):
        with gzip.open(yol) as fh:
            d = json.load(fh)
        for s, v in (d.get("veri") or {}).items():
            for b in v:
                if None not in b[:6]:
                    out.setdefault(s, []).append((d["tarih"], *b[:6]))
    for s in out:
        saat = {(b[0], b[1]) for b in out[s]}
        out[s] += [(g, KAPANIS) + (None,) * 5 for g, st in saat if st == "17:45" and (g, KAPANIS) not in saat]
        out[s].sort(key=lambda b: (b[0], b[1]))
    return out


def alarmlar(kok="data/arsiv"):
    out, gor = [], set()
    for yol in sorted(glob.glob(f"{kok}/tv_alerts_*.json")):
        with open(yol, encoding="utf-8") as fh:
            L = json.load(fh).get("sinyaller") or []
        for r in L:
            if r.get("schemaVersion") != SURUM or str(r.get("interval")) != "15" or not r.get("eventId") or r["eventId"] in gor:
                continue
            gor.add(r["eventId"])
            z = dt.datetime.fromisoformat(r["eventId"].split("|")[-1].replace("Z", "+00:00")) + dt.timedelta(hours=3)
            out.append({**r, "gun": z.date().isoformat(), "saat": z.strftime("%H:%M")})
    return out


def relvol_seri(B):
    """Pine _todSlotVol: ayni saat dilimi EWMA'si (guncel bar haric). (relvol, onceki_seans_sayisi)"""
    taban, n, out = {}, {}, []
    for b in B:
        t, h = taban.get(b[1]), b[6]
        if h is None:
            out.append((None, 0))
            continue
        out.append((h / max(t, 1) if t is not None else None, n.get(b[1], 0)))
        taban[b[1]] = h if t is None else t * 0.8 + h * 0.2
        n[b[1]] = n.get(b[1], 0) + 1
    return out


def p3_kurallari(r, B, i):
    tol = FIYAT_TOL / 100
    c, onc = f(r["fiyat"]), [b for b in B[i - 10:i] if b[3] is not None]
    sev = max(b[3] for b in onc)
    dip = min([b[4] for b in B[i - 9:i + 1] if b[4] is not None] + [c])
    oz = f(r.get("p3ozet"))
    return {"skor>=32": f(r.get("skor0")) is not None and f(r["skor0"]) >= SKOR_TABAN,
            "relvol>=1.2": f(r.get("relvol0")) is not None and f(r["relvol0"]) >= TETIK_HACIM,
            "tepe_asimi": c > sev * (1 - tol),
            "kovalama<=%6": c <= sev * (1 + KOVALAMA / 100) * (1 + tol),
            "stop_mesafe<=%4": (c - dip) / c * 100 <= AZAMI_STOP + FIYAT_TOL,
            "defensive_degil": oz is None or (int(oz) % 1000) // 100 == 0}


def durum(A):
    """Yeniden baslama, cift kopya ve sessiz dilimler (yalniz alarm kaydindan)."""
    sirali, bar, gun = {}, {}, {}
    for r in sorted(A, key=lambda r: (r["gun"], r["saat"], r.get("zaman_utc") or "")):
        n = f(r.get("v112n"))
        if n is not None:
            sirali.setdefault(r["sembol"], []).append((r["gun"], r["saat"], n))
        bar.setdefault((r["sembol"], r["gun"], r["saat"]), set()).add(tuple(str(r.get(k)) for k in ("skor0", "kgs0", "relvol0", "v112n", "karar")))
        gun.setdefault(r["gun"], set()).add(r["saat"])
    yb = [{"sembol": s, "gun": L[i][0], "saat": L[i][1], "sayac": [int(L[i - 1][2]), int(L[i][2])]}
          for s, L in sorted(sirali.items()) for i in range(1, len(L)) if L[i][2] < L[i - 1][2]]
    cift = [{"sembol": k[0], "gun": k[1], "saat": k[2]} for k, v in sorted(bar.items(), key=lambda x: x[0][1:]) if len(v) > 1]
    eksen = [f"{m // 60:02d}:{m % 60:02d}" for m in range(585, 1081, 15)]
    ses = []
    for g in sorted(gun):
        bas = None
        for j, st in enumerate(eksen + ["son"]):
            if st != "son" and st not in gun[g]:
                bas = j if bas is None else bas
            elif bas is not None:
                if j - bas >= SESSIZ_BAR:
                    ses.append({"gun": g, "ilk_bar": eksen[bas], "son_bar": eksen[j - 1], "bar": j - bas})
                bas = None
    return {"yeniden_baslama": yb, "cift_kopya": cift, "sessiz_dilim": ses}


def denetle(A, BB):
    sonuc, kotu = {k: {"uyumlu": 0, "uyumsuz": 0, "olculemedi": 0} for k in
                   ("K1_fiyat", "K2_relvol", "K3_p3_skor_al", "K5_ic_stop", "K6_bekleme", "K7_gunluk_ozet", "K8_mesaj")}, []
    fark, oran, k4, bilgi = [], [], {"bakilan_bar": 0, "p3_geldi": 0, "aday_eksik": 0}, {"htf<1": 0, "rejim<1": 0, "hesaplanan_relvol<1.2": 0}

    def yaz(k, r, ok, neden=""):
        sonuc[k]["olculemedi" if ok is None else "uyumlu" if ok else "uyumsuz"] += 1
        if ok is False:
            kotu.append({"kontrol": k, "sembol": r["sembol"], "gun": r["gun"], "saat": r.get("saat", ""), "sinyal": r.get("sinyal", ""), "neden": neden})

    idx = {s: {(b[0], b[1]): i for i, b in enumerate(B)} for s, B in BB.items()}
    rv = {s: relvol_seri(B) for s, B in BB.items()}
    barda = {}
    for r in A:
        barda.setdefault((r["sembol"], r["gun"], r["saat"]), []).append(r)
    p3gun = {}
    for (s, g, st), L in sorted(barda.items()):
        r, B, i = L[0], BB.get(s), idx.get(s, {}).get((g, st))
        adlar = {x["sinyal"] for x in L}
        c = f(r["fiyat"])
        bos = i is None or B[i][5] is None
        if bos or not c:
            yaz("K1_fiyat", r, None)
            yaz("K2_relvol", r, None)
        else:
            d = (c / B[i][5] - 1) * 100
            fark.append(abs(d))
            yaz("K1_fiyat", r, abs(d) <= FIYAT_TOL, f"mesaj {c} / bar {round(B[i][5], 2)}")
            h, n = rv[s][i]
            m = f(r.get("relvol0"))
            if h is None or not m or n < EN_AZ_SEANS or not B[i][6]:
                yaz("K2_relvol", r, None)
            else:
                oran.append(m / h if h else float("inf"))
                yaz("K2_relvol", r, h > 0 and abs(m / h - 1) <= RELVOL_TOL, f"mesaj {m} / hesap {h:.2f}")
        for x in L:
            ad, kar, poz = x["sinyal"], x.get("karar"), x.get("poz_kaynak")
            if ad == "P2_ADAY":
                yaz("K8_mesaj", x, kar != "PAS GEC", "P2_ADAY + PAS GEC")
            elif ad == "P3_HACIM_BEKLE":
                yaz("K8_mesaj", x, kar not in ("AL", "TEYITLI AL"), f"karar {kar}")
            if ad in GIRIS:
                yaz("K8_mesaj", x, poz not in ("INTERNAL", "RESEARCH"), f"giris sinyali, poz_kaynak {poz}")
            elif ad in ("TASIMA", "EKLEME_ADAYI"):
                yaz("K8_mesaj", x, poz != "NONE", "pozisyon sinyali, poz_kaynak NONE")
            if ad == "IC_STOP":
                sp = f(x.get("stop"))
                if bos or not sp:
                    yaz("K5_ic_stop", x, None)
                else:
                    yaz("K5_ic_stop", x, B[i][4] <= sp * (1 + FIYAT_TOL / 100), f"dusuk {round(B[i][4], 2)} / stop {sp}")
        if not bos and i >= 10 and c:
            K = p3_kurallari(r, B, i)
            if "P3_SKOR_AL" in adlar:
                x = next(q for q in L if q["sinyal"] == "P3_SKOR_AL")
                K["gunde_tek"] = (s, g) not in p3gun
                bozuk = [k for k, v in K.items() if not v]
                yaz("K3_p3_skor_al", x, not bozuk, ", ".join(bozuk))
                oz = f(x.get("p3ozet"))
                bilgi["htf<1"] += oz is not None and (int(oz) % 10000) // 1000 < 1
                bilgi["hesaplanan_relvol<1.2"] += B[i][6] > 0 and rv[s][i][0] is not None and rv[s][i][1] >= EN_AZ_SEANS and rv[s][i][0] < TETIK_HACIM
                bilgi["rejim<1"] += (f(x.get("rejim")) or 0) < 1
            oz = f(r.get("p3ozet"))
            gor = (all(K.values()) and r.get("poz_kaynak") in ("NONE", "MANUAL") and (f(r.get("rejim")) or 0) >= 1
                   and oz is not None and (int(oz) % 10000) // 1000 >= 1 and (s, g) not in p3gun)
            if gor:
                k4["bakilan_bar"] += 1
                k4["p3_geldi" if "P3_SKOR_AL" in adlar else "aday_eksik"] += 1
        elif "P3_SKOR_AL" in adlar:
            yaz("K3_p3_skor_al", r, None)
        if "P3_SKOR_AL" in adlar:
            p3gun[(s, g)] = st
    # K6 bekleme: bar sirasi Yahoo + 18:00. Neden etiketi: arada sayac dustuyse yeniden baslama, sembolde cift kopya varsa o
    D = durum(A)
    yb = {(x["sembol"], x["gun"], x["saat"]) for x in D["yeniden_baslama"]}
    kopya = {x["sembol"] for x in D["cift_kopya"]}
    for s in idx:
        dizi = sorted((idx[s][(g, st)], g, st) for (q, g, st) in barda if q == s and (g, st) in idx[s])
        son = None
        for i, g, st in dizi:
            bagli = [x for x in barda[(s, g, st)] if x["sinyal"] not in BAGIMSIZ]
            if bagli:
                etiket = "yeniden baslama" if son is not None and any((s, *BB[s][j][:2]) in yb for j in range(son + 1, i + 1)) else \
                    "cift kopya" if s in kopya else "nedeni belirsiz"
                yaz("K6_bekleme", bagli[0], son is None or i - son > BEKLEME,
                    f"onceki kurucu alarmdan {None if son is None else i - son} bar sonra; {etiket}")
            if any(x["sinyal"] in KURAN for x in bagli):
                son = i
    # K7: beklenen = v163.2 donemindeki her seans x o gune kadar en az bir ozet gondermis semboller; son seans dahil degil
    ozet = {}
    for r in A:
        if r["sinyal"] == "GUNLUK_OZET":
            ozet[(r["sembol"], r["gun"])] = ozet.get((r["sembol"], r["gun"]), 0) + 1
    if ozet:
        ilk = {}
        for s, g in ozet:
            ilk[s] = min(g, ilk.get(s, g))
        gunler = sorted({b[0] for B in BB.values() for b in B})
        for g in gunler[:-1] if gunler and gunler[-1] >= max(x[1] for x in ozet) else gunler:
            for s in ilk:
                if g >= ilk[s]:
                    n = ozet.get((s, g), 0)
                    yaz("K7_gunluk_ozet", {"sembol": s, "gun": g, "sinyal": "GUNLUK_OZET"}, n == 1, f"{n} ozet")
    ek = {"fiyat_fark_medyan_pct": round(statistics.median(fark), 3) if fark else None,
          "relvol_oran_medyan": round(statistics.median(oran), 3) if oran else None}
    return sonuc, kotu, k4, bilgi, ek


def main():
    A, BB = alarmlar(), barlar()
    if not A or not BB:
        print("::warning::veri yok")
        return 0
    s, kotu, k4, bilgi, ek = denetle(A, BB)
    for v in s.values():
        n = v["uyumlu"] + v["uyumsuz"]
        v["uyum_pct"] = round(100 * v["uyumlu"] / n, 1) if n else None
    D = durum(A)
    gun = sorted(r["gun"] for r in A)
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "surum": SURUM, "donem": [gun[0], gun[-1]],
           "alarm": len(A), "kontroller": s, "K4_kacan_p3": k4, "p3_bilgi": bilgi, **ek, **D}
    os.makedirs(CIKTI, exist_ok=True)
    with open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    with open(f"{CIKTI}/uyumsuz.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, ["kontrol", "sembol", "gun", "saat", "sinyal", "neden"], lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(kotu, key=lambda x: tuple(x.values())))
    AD = {"K1_fiyat": "Fiyat, barın kapanışıyla aynı", "K2_relvol": "Göreli hacim yeniden hesapla aynı", "K3_p3_skor_al": "P3_SKOR_AL kurallarına uyuyor",
          "K5_ic_stop": "IC_STOP'ta stop gerçekten görülmüş", "K6_bekleme": "3 barlık bekleme korunuyor", "K7_gunluk_ozet": "Her sembol, her seans 1 günlük özet",
          "K8_mesaj": "Mesaj alanları kuralla tutarlı"}
    L = [f"# Canlı alarm uyum kontrolü ({SURUM})", "", f"Dönem {gun[0]} – {gun[-1]}, {len(A)} alarm. Üretim {out['uretim_utc']} UTC. Getiri ölçmez; Pine'a dokunmaz.", "",
         "| Kontrol | Uyumlu | Uyumsuz | Ölçülemedi | Uyum % |", "|---|---|---|---|---|"]
    L += [f"| {AD[k]} | {v['uyumlu']} | {v['uyumsuz']} | {v['olculemedi']} | {'—' if v['uyum_pct'] is None else v['uyum_pct']} |" for k, v in s.items()]
    L += ["", f"Kaçan P3_SKOR_AL taraması: ölçülebilen bütün kuralların sağlandığı {k4['bakilan_bar']} barın {k4['p3_geldi']}'inde alarm geldi, {k4['aday_eksik']}'inde gelmedi. "
          "Gelmeyenler hata sayılmaz: skorun yükselişi ve ACIL_CIK soğuması mesajda yok.",
          "", f"P3_SKOR_AL'da göreli hacmi Yahoo'dan yeniden hesaplayınca eşiğin altında kalan: {bilgi['hesaplanan_relvol<1.2']} (Yahoo'nun hacim vermediği 09:45 barları hariç).",
          "", "## Çalışma durumu", "",
          f"- Alarmın arka planda yeniden hesaplanması (sayaç düşüşü): en az {len(D['yeniden_baslama'])} kez, {len({x['sembol'] for x in D['yeniden_baslama']})} sembolde.",
          f"- Aynı barda farklı içerikli ikinci mesaj: {len(D['cift_kopya'])} bar ({', '.join(sorted({x['sembol'] for x in D['cift_kopya']})) or '-'}).",
          "- Seans içinde 2 saatten uzun sessizlik: " + ("; ".join(f"{x['gun']} {x['ilk_bar']}–{x['son_bar']}" for x in D["sessiz_dilim"]) or "yok") + ".",
          "", "Sınır: skor, KGS ve karar motoru Python'a taşınmadı; bu değerler mesajdan okunur ve doğrulanmaz. Uyumsuz kayıtlar: uyumsuz.csv.",
          "", "Gözlem amaçlıdır, tavsiye değildir."]
    with open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
