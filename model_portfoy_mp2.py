#!/usr/bin/env python3
"""
MODEL PORTFOY MP2 - MP1 + yalniz haber karari (23.12.2026, paket202). SANAL PARA; gercek emir YOK. KANIT YOK; tavsiye degildir.
Kurallar: MODEL_PORTFOY_KURALLARI.md, "MP2" bolumu.
  python3 model_portfoy_mp2.py --tetik                                  (Actions, her aksam: gunun olculen tetikleri, bir kez yazilir)
  python3 model_portfoy_mp2.py --kararlar mp2.json --cikti mp2.md       (haftalik kurul: MP1 - MP2 haftalik ve aylik kiyas)
mp2.json: "MP2 Kararlar" sayfasinin readCells cevabi. Depoya karar yazilmaz.
Yontem: MP2 adetleri = durus carpani x MP1 adetleri (SAVUNMA 0,5; NORMAL 1; ATAK 1,5). Karar d aksami, uygulama d+1 acilisi. Boylece hic karar
yoksa MP2 = MP1 (kurusu kurusuna); fark yalniz karardan ve islem maliyetinden gelir.
"""
import argparse
import datetime as dt
import json
import math
import os
import re
import sys

import numpy as np

import aday_kart as K
import golge_defter as G
import golge_defter_kiyas as GK
import model_portfoy_takip as M

TETIK_KOK = f"{M.KOK}/mp2_tetik"
CARPAN = {"SAVUNMA": 0.5, "NORMAL": 1.0, "ATAK": 1.5}
YON = {"SAVUNMA": -1, "ATAK": 1}
ALANLAR = {"MAKRO", "ASKERİ", "SİYASİ"}
SURE = 10                 # islem gunu; yeni tetik yoksa NORMAL
AYLIK_SINIR = 2           # takvim ayinda yeni SAVUNMA/ATAK karari
ESIK = {"ppk_puan": 1.0, "tufe_puan": 0.5, "xu100_pct": 3.0, "brent_pct": 5.0, "usdtry_pct": 1.0}
RESMI = ("resmigazete.gov.tr", "tcmb.gov.tr", "spk.gov.tr", "bddk.org.tr", "hmb.gov.tr", "tuik.gov.tr", "kap.org.tr", "borsaistanbul.com",
         "tccb.gov.tr", "ticaret.gov.tr", "epdk.gov.tr", "rekabet.gov.tr", "mkk.com.tr", "takasbank.com.tr", "tbmm.gov.tr", "msb.gov.tr", "mfa.gov.tr")
RESMI_DEPO = re.compile(r"data/(?:arsiv/)?(?:resmi_gazete|tcmb_|kurum_taramasi|tuik_)")
SUTUN = ["Gün", "Yazılma (TR)", "Duruş", "Alan", "Hisse işlemi", "Gerekçe", "Karşı senaryo", "Kaynaklar", "P yükseliş %", "Tetik özeti", "Not"]


# ---------------------------------------------------------------- tetik (olculen, bir kez yazilir)
def yon(x, esik, ters=False):
    """Hisse icin yon: +1 olumlu, -1 olumsuz, 0 esik alti. ters=True: buyuk deger hisse icin olumsuz (faiz, enflasyon, petrol, kur)."""
    if x is None or abs(x) < esik - 1e-9:
        return 0
    return (-1 if x > 0 else 1) if ters else (1 if x > 0 else -1)


def tetik_hesapla(d, resmi, intraday, beklenti, ppk, onceki):
    """d gununun tetikleri. Beklenti, ONCEKI tetik dosyasinda kayitli degerdir (karar gunu sonradan guncellenen anket kullanilmaz)."""
    onceki = onceki or {}
    eksik, o = [], {"gun": d, "esik": ESIK}
    xu = ((resmi.get(d) or {}).get("XU100") or {}).get("degisim_yuzde")
    if xu is None:
        eksik.append("XU100 resmi kapanis")
    g = intraday.get("gostergeler") or {}

    def pct(ad):
        z = g.get(ad) or {}
        gs = z.get("gun_sonlari") or {}
        once = [t for t in sorted(gs) if t < d]
        if d not in gs or not once or not gs[once[-1]]:
            eksik.append(ad)
            return None
        return round((gs[d] / gs[once[-1]] - 1) * 100, 2)       # ayni seri, son bardan son bara: vade gecisi kapanisi karistirmaz
    br, us = pct("BRENT"), pct("USDTRY")
    parca = {"xu100_pct": (xu, yon(xu, ESIK["xu100_pct"])), "brent_pct": (br, yon(br, ESIK["brent_pct"], True)),
             "usdtry_pct": (us, yon(us, ESIK["usdtry_pct"], True))}
    yonler = {y for _, y in parca.values() if y}
    o["piyasa"] = {"yon": yonler.pop() if len(yonler) == 1 else 0, "karisik": len(yonler) > 1,
                   **{k: (None if v is None else round(v, 2)) for k, (v, _) in parca.items()}}
    bek = next((x.get("son") for x in beklenti.get("beklenti") or [] if x.get("kod") == "TP.PKAUO.S04.C.U"), None)
    sur = [x for x in beklenti.get("surpriz") or [] if x.get("surpriz_puan") is not None]
    son = max(sur, key=lambda x: x["ay"]) if sur else None
    mak = {"yon": 0, "ppk_fark": None, "tufe_surpriz": None}
    y = []
    yeni = [t for t in sorted(ppk.get("kararlar") or {}) if onceki.get("gun") and onceki["gun"] < t <= d]
    if yeni and onceki.get("ppk_beklenti") is not None:
        mak["ppk_fark"] = round(ppk["kararlar"][yeni[-1]]["politika_faizi"] - onceki["ppk_beklenti"], 2)
        y.append(yon(mak["ppk_fark"], ESIK["ppk_puan"], True))
    if son and onceki.get("tufe_ay") and son["ay"] > onceki["tufe_ay"]:
        mak["tufe_surpriz"] = son["surpriz_puan"]
        y.append(yon(son["surpriz_puan"], ESIK["tufe_puan"], True))
    s = {v for v in y if v}
    mak["yon"] = s.pop() if len(s) == 1 else 0
    o["makro"] = mak
    o["ppk_beklenti"], o["tufe_ay"] = bek, son["ay"] if son else onceki.get("tufe_ay")
    o["durum"], o["eksik"] = ("EKSIK" if eksik else "TAMAM"), eksik
    return o


def tetik_oku(kok=TETIK_KOK):
    out = {}
    if os.path.isdir(kok):
        for f in sorted(os.listdir(kok)):
            if re.fullmatch(r"\d{4}-\d\d-\d\d\.json", f):
                t = G.oku(f"{kok}/{f}")
                if t:
                    out[f[:10]] = t
    return out


def tetik_yaz(d, kok=TETIK_KOK):
    hep = tetik_oku(kok)
    if (hep.get(d) or {}).get("durum") == "TAMAM":
        return hep[d]                                            # dondurulmus
    once = [t for t in hep if t < d]
    o = tetik_hesapla(d, G.oku("data/bist_resmi_gecmis.json", {}) or {}, G.oku("data/endeks_intraday.json", {}) or {},
                      G.oku("data/makro_beklenti.json", {}) or {}, G.oku("data/tcmb_ppk.json", {}) or {}, hep[max(once)] if once else None)
    o["uretim_tr"] = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=3)).strftime("%Y-%m-%d %H:%M")
    os.makedirs(kok, exist_ok=True)
    G.yaz(f"{kok}/{d}.json", o)
    return o


# ---------------------------------------------------------------- karar satirlari
def metin(x):
    x = GK.hucre(x)
    return "" if x is None else str(x).strip()


def buyuk(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


def satir_oku(yol):
    d = json.load(open(yol, encoding="utf-8"))
    d = d.get("value", d) if isinstance(d, dict) else d
    d = d.get("rows", d) if isinstance(d, dict) else d
    ham = [d[k] for k in sorted(d, key=int)] if isinstance(d, dict) else d
    if not ham:
        raise ValueError("MP2 Kararlar sayfasi bos: baslik satiri bile yok")
    bas = [metin(x) for x in ham[0]]
    eksik = [s for s in SUTUN[:9] if s not in bas]
    if eksik:
        raise ValueError(f"baslikta eksik sutun: {eksik}")
    out = []
    for n, r in enumerate(ham[1:], 2):
        o = {s: (r[bas.index(s)] if s in bas and bas.index(s) < len(r) else None) for s in SUTUN}
        if all(metin(v) == "" for v in o.values()):
            continue
        out.append({"satir": n, "gun": metin(o["Gün"])[:10], "yazilma": GK.zaman(o["Yazılma (TR)"]), "durus": buyuk(metin(o["Duruş"])),
                    "alan": buyuk(metin(o["Alan"])), "hisse": buyuk(metin(o["Hisse işlemi"])), "kaynak": metin(o["Kaynaklar"]),
                    "gerekce": metin(o["Gerekçe"]), "p": GK.sayi(o["P yükseliş %"])})
    return out


def ele(satirlar, gunler, giris_gun, tatil=()):
    iyi, red = {}, []
    for s in satirlar:
        neden = None
        if s["gun"] not in gunler or s["gun"] < giris_gun:
            neden = "GUN_GECERSIZ"
        elif s["durus"] not in CARPAN:
            neden = "DURUS_OKUNAMADI"
        elif s["yazilma"] is None:
            neden = "YAZILMA_SAATI_YOK"
        elif s["yazilma"] < dt.datetime.fromisoformat(s["gun"] + "T18:10"):
            neden = "KAPANISTAN_ONCE_YAZILDI"
        elif s["yazilma"] >= GK.son_an(s["gun"], gunler, tatil):
            neden = "GEC_YAZILDI"
        elif s["gun"] in iyi:
            neden = "GUN_ZATEN_YAZILDI"                          # ilk satir gecerlidir; sonradan fikir degistirilmez
        if neden:
            red.append(dict(s, neden=neden))
        else:
            iyi[s["gun"]] = s
    return iyi, red


def alanlar(kaynak):
    return {re.sub(r"^www\d?\.", "", x.lower()) for x in re.findall(r"https?://([^/\s)>\]]+)", kaynak)}


def resmi_mi(kaynak):
    return any(a == r or a.endswith("." + r) for a in alanlar(kaynak) for r in RESMI) or bool(RESMI_DEPO.search(kaynak))


def kapi(s, yon_, tetik):
    """Yeni SAVUNMA/ATAK (ya da uzatma) gecerli mi? None = gecerli, yoksa neden."""
    a = s["alan"]
    if a not in ALANLAR:
        return "ALAN_YOK"
    if a == "SİYASİ":
        return None if resmi_mi(s["kaynak"]) else "RESMI_KAYNAK_YOK"
    if not tetik:
        return "TETIK_DOSYASI_YOK"
    if a == "MAKRO":
        return None if tetik["makro"]["yon"] == yon_ else "MAKRO_ESIK_ASILMADI"
    if len(alanlar(s["kaynak"])) < 2:
        return "IKI_BAGIMSIZ_KAYNAK_YOK"
    return None if tetik["piyasa"]["yon"] == yon_ else "PIYASA_TEYIDI_YOK"


def duruslari_coz(iyi, gunler, tetikler, kodlar):
    """Her karar gunu icin ertesi acilista gecerli durus ve disarida tutulan hisseler."""
    durus, bas, haric, sayac, cik, olay, red = "NORMAL", None, set(), {}, {}, [], []
    for i, d in enumerate(gunler):
        s = iyi.get(d)
        uzadi = False
        if s:
            yeni = s["durus"]
            if yeni == "NORMAL" and durus != "NORMAL":
                durus, bas = "NORMAL", None
                olay.append({"gun": d, "durus": durus, "alan": "", "neden": "KARAR"})
            elif yeni != "NORMAL" and (yeni != durus or s["alan"]):
                neden = kapi(s, YON[yeni], tetikler.get(d))
                if not neden and yeni != durus and sayac.get(d[:7], 0) >= AYLIK_SINIR:
                    neden = "AYLIK_SINIR"
                if neden:
                    red.append(dict(s, neden=neden))
                else:
                    if yeni != durus:
                        sayac[d[:7]] = sayac.get(d[:7], 0) + 1
                        olay.append({"gun": d, "durus": yeni, "alan": s["alan"], "neden": "KARAR"})
                    durus, bas, uzadi = yeni, i, True
            if s["hisse"]:
                for tur, kod in re.findall(r"(ÇIK|GERİ AL)\s+([A-Z0-9]{3,6})", s["hisse"]):
                    n = "PORTFOYDE_YOK" if kod not in kodlar else None
                    if not n and not resmi_mi(s["kaynak"]) and len(alanlar(s["kaynak"])) < 2:
                        n = "SIRKET_KAYNAGI_YETERSIZ"
                    if n:
                        red.append(dict(s, neden=f"{kod}: {n}"))
                    elif (tur == "ÇIK") != (kod in haric):
                        haric ^= {kod}
                        olay.append({"gun": d, "durus": f"{tur} {kod}", "alan": "ŞİRKET", "neden": "KARAR"})
        if durus != "NORMAL" and not uzadi and i - bas >= SURE:
            durus, bas = "NORMAL", None
            olay.append({"gun": d, "durus": "NORMAL", "alan": "", "neden": "SURE_DOLDU"})
        cik[d] = (durus, frozenset(haric))
    return cik, olay, red


# ---------------------------------------------------------------- defter
def yurut(p, seri, faiz, plan):
    """MP2 seyri. plan: karar gunu -> (durus, haric). plan bossa MP1 ile ayni sonucu verir."""
    tum = list(seri)
    gunler = [g for g in tum if g >= p["giris_gun"]]
    if not gunler or gunler[0] != p["giris_gun"]:
        return None
    g0, i0, serm = gunler[0], tum.index(gunler[0]), p["sermaye"]
    nakit, ref, adet, son, uyari, maliyet, islem, faiz_tl = float(serm), {}, {}, {}, [], 0.0, [], 0.0
    for kod, w in p["agirlik"].items():
        if kod not in seri[g0]:
            continue
        ham = seri[g0][kod][3]
        f = ham * (1 + G.kayma(seri, tum, i0, kod))
        ref[kod] = math.floor(serm * p["hisse_orani"] * w / (f * (1 + G.KOMISYON)))
        nakit -= ref[kod] * f * (1 + G.KOMISYON)
        adet[kod], son[kod] = ref[kod], ham
    duz = {}
    for x in p.get("duzeltmeler") or []:
        duz.setdefault((x["gun"], x["kod"]), []).append(x)
    seyir = []
    for i, g in enumerate(gunler):
        if i:
            o = gunler[i - 1]
            fz = nakit * (faiz(g) or 0) / 100 * M.gun_farki(o, g) / 365
            nakit, faiz_tl = nakit + fz, faiz_tl + fz
            durus, haric = plan.get(o, ("NORMAL", frozenset()))
            for kod in ref:
                carp = 1.0
                for x in duz.get((g, kod), []):
                    nakit += adet[kod] * x.get("temettu_tl", 0.0)
                    carp *= x.get("carpan", 1.0)
                ref[kod] *= carp
                adet[kod] *= carp
                onc = son[kod] / carp
                hedef = 0 if kod in haric else (ref[kod] if durus == "NORMAL" else math.floor(ref[kod] * CARPAN[durus]))
                fark = hedef - adet[kod]
                if fark:
                    ac = seri[g].get(kod, (0,))[0]
                    if ac <= 0:
                        uyari.append(f"{g} {kod}: acilis fiyati yok, islem ertesi gune kaldi")
                    elif (fark > 0 and ac >= onc * 1.095) or (fark < 0 and ac <= onc * 0.905):
                        uyari.append(f"{g} {kod}: tavan/taban acilis, islem ertesi gune kaldi")
                    else:
                        kay = G.kayma(seri, tum, tum.index(g) - 1, kod)
                        mal = abs(fark) * ac * kay + abs(fark) * ac * (1 + math.copysign(kay, fark)) * G.KOMISYON
                        nakit -= fark * ac + mal
                        maliyet += mal
                        adet[kod] = hedef
                        islem.append({"gun": g, "kod": kod, "adet": round(fark, 2), "acilis": ac, "maliyet": round(mal, 2)})
                son[kod] = seri[g][kod][3] if kod in seri[g] else onc
        hisse = sum(adet[k] * son[k] for k in ref)
        seyir.append({"gun": g, "toplam": round(nakit + hisse, 2), "hisse_pay": round(hisse / (nakit + hisse) * 100, 1), "nakit": nakit})
    return {"seyir": seyir, "uyari": uyari, "maliyet": round(maliyet, 2), "islem": islem, "faiz_tl": round(faiz_tl, 2)}


def donemler(s1, s2, anahtar):
    """[(donem, gun sayisi, MP1 %, MP2 %, fark puan, sans bandi puan, sepet %)]. Sans bandi: farkin gunluk oynakligindan %95 aralik."""
    t1 = [x["toplam"] for x in s1["seyir"]]
    t2 = [x["toplam"] for x in s2["seyir"]]
    sp = [1 + x["sepet_pct"] / 100 for x in s1["seyir"]]
    g = [x["gun"] for x in s1["seyir"]]
    fark = [0.0] + [(b / b0 - a / a0) * 100 for a0, a, b0, b in zip(t1, t1[1:], t2, t2[1:])]
    grup = {}
    for i in range(1, len(g)):
        grup.setdefault(anahtar(g[i]), []).append(i)
    out = []
    for k, ix in grup.items():
        a, z = ix[0] - 1, ix[-1]
        r1, r2, r3 = ((x[z] / x[a] - 1) * 100 for x in (t1, t2, sp))
        band = 1.96 * float(np.std([fark[i] for i in range(1, z + 1)], ddof=1)) * len(ix) ** 0.5 if z >= 10 else None
        out.append((k, len(ix), r1, r2, r2 - r1, band, r3))
    return out


def tahmin_skoru(iyi, gunler, resmi):
    """Gunluk P(XU100 ertesi gun yukselir) -> isabet ve Brier (0,25 = yazi tura). Kapanistan kapanisa, resmi seri."""
    v = []
    for d, s in iyi.items():
        i = gunler.index(d)
        if s["p"] is None or not 0 <= s["p"] <= 100 or i + 1 >= len(gunler):
            continue
        a, b = (((resmi.get(x) or {}).get("XU100") or {}).get("son") for x in (d, gunler[i + 1]))
        if a and b and a != b:
            v.append((s["p"] / 100, b > a))
    if not v:
        return None
    br = [(q - y) ** 2 for q, y in v]
    net = [(q > .5) == y for q, y in v if q != .5]
    return {"n": len(v), "brier": round(float(np.mean(br)), 4), "isabet": sum(net), "yon_n": len(net)}


def hafta(g):
    y, w, _ = dt.date.fromisoformat(g).isocalendar()
    return f"{y}-H{w:02d}"


def f(x, b="+.2f"):
    return "-" if x is None else format(x, b)


def md(s1, s2, iyi, red, olay, yok, skor, simdi):
    L = ["# MP1 ve MP2 kıyası (sanal para; KANIT YOK; tavsiye değildir)", ""]
    e1, e2 = s1["seyir"][-1], s2["seyir"][-1]
    n = len(s1["seyir"]) - 1
    karar = sum(1 for o in olay if o["neden"] == "KARAR" and o["durus"] in YON)
    L += [f"Başlangıç {s1['giris_gun']} kapanışı · son {e1['gun']} · {n} işlem günü · üretim {simdi:%Y-%m-%d %H:%M} TR", "",
          "| | Toplam (TL) | Getiri % | Hisse payı % |", "|---|---|---|---|",
          f"| MP1 (al ve tut) | {M.tl(e1['toplam'])} | {e1['getiri_pct']:+.2f} | {e1['hisse'] / e1['toplam'] * 100:.1f} |",
          f"| MP2 (haber kararı) | {M.tl(e2['toplam'])} | {(e2['toplam'] / s1['_sermaye'] - 1) * 100:+.2f} | {e2['hisse_pay']:.1f} |",
          "", f"**Haber kararının katkısı: {'+' if e2['toplam'] >= e1['toplam'] else '-'}{M.tl(abs(e2['toplam'] - e1['toplam']))} TL** (işlem maliyeti {M.tl(s2['maliyet'])} TL dahil). "
          + ("Henüz duruş kararı yok; iki portföy aynıdır." if not karar and not s2["islem"] else f"Duruş kararı: {karar}.")]
    fark, dfaiz = e2["toplam"] - e1["toplam"], s2["faiz_tl"] - s1["faiz_tl"]
    if s2["islem"]:
        L += ["", "| Farkın kaynağı | TL |", "|---|---|", f"| Hisse payını değiştirmenin fiyat etkisi | {fark - dfaiz + s2['maliyet']:+,.0f} |",
              f"| Nakit faizi farkı | {dfaiz:+,.0f} |", f"| İşlem maliyeti | {-s2['maliyet']:+,.0f} |"]
    for ad, anahtar in (("Haftalık", hafta), ("Aylık", lambda g: g[:7])):
        L += ["", f"## {ad} ölçüm", "", "| Dönem | Gün | MP1 % | MP2 % | Fark (puan) | Şans bandı ± | BIST 100 sepeti % |", "|---|---|---|---|---|---|---|"]
        for k, m, a, b, c, d, h in donemler(s1, s2, anahtar):
            L.append(f"| {k} | {m} | {f(a)} | {f(b)} | {f(c)} | {f(d, '.2f')} | {f(h)} |")
    L += ["", "Fark şans bandının içindeyse o dönem iki portföy ayırt edilemez. İlk 10 işlem gününde bant hesaplanmaz. "
          f"{'20 duruş kararı dolmadan' if karar < 20 else 'Bu ölçümle'} \"MP2 daha iyi/kötü\" hükmü verilmez ({karar}/20)."]
    L += ["", "## Günlük okuma sınavı", ""]
    L += ["Puanlanacak gün yok."] if not skor else [
        f"{skor['n']} gün · yön isabeti {skor['isabet']}/{skor['yon_n']} · Brier {skor['brier']:.3f} (0,250 = yazı tura; düşük iyidir)"
        + (". 60 günden önce yorumlanmaz." if skor["n"] < 60 else ".")]
    if olay:
        L += ["", "## Kararlar", "", "| Gün | Duruş / işlem | Alan | Neden |", "|---|---|---|---|"]
        L += [f"| {o['gun']} | {o['durus']} | {o['alan']} | {o['neden']} |" for o in olay]
    if yok:
        L += ["", f"**KARAR_YOK (satır yazılmayan gün):** {', '.join(yok)}. Önceki duruş sürdü; geriye doldurulmaz."]
    if red:
        L += ["", "## Uygulanmayan satırlar", ""] + [f"- {r['gun']} satır {r['satir']} {r['durus']}: {r['neden']}" for r in red]
    L += [""] + [f"- ⚠ {u}" for u in s1["uyari"] + s2["uyari"]]
    return "\n".join(L).rstrip() + "\n\nGözlem amaçlıdır, tavsiye değildir.\n"


def kiyasla(p, satirlar, seri, uyelik, faiz, tetikler, resmi, simdi, tatil=()):
    s1 = M.hesapla(p, seri, uyelik, faiz, {g: (v.get("XU100") or {}).get("son") for g, v in resmi.items() if isinstance(v, dict)})
    if s1 is None:
        return None
    s1["_sermaye"] = p["sermaye"]
    gunler = [g for g in seri if g >= p["giris_gun"]]
    iyi, red = ele(satirlar, gunler, p["giris_gun"], tatil)
    plan, olay, red2 = duruslari_coz(iyi, gunler, tetikler, set(p["agirlik"]))
    s2 = yurut(p, seri, faiz, plan)
    yok = [g for g in gunler if g not in iyi and simdi >= GK.son_an(g, gunler, tatil)]
    return s1, s2, md(s1, s2, iyi, red + red2, olay, yok, tahmin_skoru(iyi, gunler, resmi), simdi)


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    a.add_argument("--tetik", action="store_true")
    a.add_argument("--kararlar")
    a.add_argument("--cikti")
    a = a.parse_args(argv)
    seri = K.ham_seri()
    if a.tetik:
        d = max(seri)
        o = tetik_yaz(d)
        print(f"MP2 tetik {d}: {o['durum']} makro {o['makro']['yon']:+d} piyasa {o['piyasa']['yon']:+d} eksik {o['eksik']}")
        return 0
    if not a.kararlar or not a.cikti:
        print("--tetik ya da --kararlar ve --cikti gerekli")
        return 2
    p = json.load(open(f"{M.KOK}/mp1.json", encoding="utf-8"))
    uyelik = (G.oku("data/arsiv/endeks_uyelik_geri/bist100.json", {}) or {}).get("donemler") or {}
    simdi = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) + dt.timedelta(hours=3)
    r = kiyasla(p, satir_oku(a.kararlar), seri, uyelik, G.repo_faizi(), tetik_oku(), G.oku("data/bist_resmi_gecmis.json", {}) or {}, simdi, GK.tatiller())
    if r is None:
        print(f"Bekliyor: {p['giris_gun']} kapanisi arsivde yok")
        return 0
    open(a.cikti, "w", encoding="utf-8").write(r[2])
    print(r[2])
    return 0


if __name__ == "__main__":
    sys.exit(main())
