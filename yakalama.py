"""
YAKALAMA ORANI VE GETIRI AYRISTIRMASI (16.12.2026, paket153). SALT OLCUM; sinyal ya da islem uretmez. Gozlem amaclidir, tavsiye degildir.
On kayit: ON_KAYIT_YAKALAMA.md (ONAYLANDI degilse yalniz bilgi uretir; hukum satiri yazilmaz).

Soru (Altug, 16.12): "Dogru hisseyi dogru zamanda alabilirsek faiz + 20 puan dusuk kalir." Bunun on kosulu sistemin ZAMANLAMA ve SECIM
katkisinin piyasadan ayri olarak olculmesidir. Olculen yalniz sistemin SECTIGI hisselerdir; BIST 100 yalniz karsilastirma havuzudur.

Olaylar:
  A) Aday tablosu: her ARASTIR hissesi; giris d+1 acilis, cikis d+10 kapanis (aday tablosunun baglayici olcumuyle ayni pencere).
  B) P2 kollari (P2a, P2b): data/portfoy_kiyas/islemler.csv'deki kapanmis islemler; giris ve cikis acilis fiyatiyla (P2 simulasyonu gibi).
Her olay icin (getiriler maliyet sonrasi; gidis-donus %0,25):
  R  = sistemin getirisi.
  Kaydirilmis pencereler: ayni hisse, ayni elde tutma suresi, giris gunu j = -J..+J (j != 0, J = 10 islem gunu) kaydirilarak.
  Z (zamanlama katkisi) = R - ortalama(R_kaydirilmis)                -> giris ANININ degeri
  S (secim katkisi)     = ortalama(R_kaydirilmis) - ortalama(piyasa_kaydirilmis) -> HISSENIN degeri (yakin zamanlarda ortalama)
  P (piyasa)            = ortalama(piyasa_kaydirilmis); piyasa = o ceyregin BIST 100 uyelerinin esit agirlikli getirisi (maliyetsiz)
  Ozdeslik: R = P + S + Z (maliyet S'nin icindedir).
  Tavan = pencere icinde en iyi tek alis-satis (en dusuk girise en yuksek cikis) getirisi; yakalama orani = R / Tavan (Tavan > 0 iken).
Plasebo (Z icin): her olaya rastgele bir kaydirma secilir, ortalama getiri hesaplanir; 10.000 tekrar, tohum 20261216. p = plasebo ortalamasinin
  gercek ortalamaya esit ya da ustunde oldugu oran. Gun kumelenmis t: ayni giris gunundeki olaylarin Z ortalamasi uzerinden.
Cikti: data/yakalama/sonuc.json, sonuc.md
"""
import csv
import datetime as dt
import json
import os
import sys

import numpy as np

import aday_tablosu as A

KOK = "data/yakalama"
ON_KAYIT = "ON_KAYIT_YAKALAMA.md"
J, SIM, TOHUM = 10, 10000, 20261216
MALIYET_PCT = 0.25
MIN_OLAY = {"ADAY": 60, "P2a": 40, "P2b": 40}
EK1 = "ON_KAYIT_YAKALAMA_EK1.md"
KURAL_SURUMU = ("YAKALAMA + EK1 (16.12.2026, 17.12 eki): ayni fiyat kaynagi/maliyet, ortak yayin kaydi, gun bloklu plasebo, ilk N olay; "
                "kalici kimlik, OLCULEMEZ kurali (bekleme 5 islem gunu)")
BEKLEME = 5          # paket169: kaydirma penceresi bittikten sonra fiyat tamamlanmasi icin beklenen islem gunu (Cumartesi arsiv tamamlama)


def onay_tarihi(yol=ON_KAYIT):
    try:
        from arastirma_defteri import durum_onay_tarihi
        return durum_onay_tarihi(yol)
    except Exception:                                                  # noqa: BLE001
        return None


def fiyat(seri, gun, kod, tip):
    v = seri.get(gun, {}).get(kod)
    if not v:
        return None
    x = v[0] if tip == "O" else v[1]
    return x if x and x > 0 else None


def getiri(seri, gunler, kod, i_g, i_c, cikis_tip):
    """i_g acilis -> i_c (acilis ya da kapanis), maliyet sonrasi %; fiyat yoksa None."""
    if i_g < 0 or i_c >= len(gunler) or i_c < i_g:
        return None
    a, b = fiyat(seri, gunler[i_g], kod, "O"), fiyat(seri, gunler[i_c], kod, cikis_tip)
    return None if a is None or b is None else (b / a - 1) * 100 - MALIYET_PCT


def piyasa(seri, gunler, uyeler, i_g, i_c, cikis_tip):
    v = []
    for k in uyeler:
        a, b = fiyat(seri, gunler[i_g], k, "O"), fiyat(seri, gunler[i_c], k, cikis_tip) if i_c < len(gunler) else None
        if a and b:
            v.append((b / a - 1) * 100)
    return float(np.mean(v)) if len(v) >= 20 else None


def tavan(seri, gunler, kod, i_g, i_c):
    """Pencere icinde en iyi tek long: min(acilis/kapanis) sonrasinda max(kapanis) (maliyet sonrasi %)."""
    en_dusuk, en_iyi = None, None
    for i in range(i_g, i_c + 1):
        o, c = fiyat(seri, gunler[i], kod, "O"), fiyat(seri, gunler[i], kod, "C")
        for alis in (o, c):
            if alis and (en_dusuk is None or alis < en_dusuk):
                en_dusuk = alis
        if c and en_dusuk:
            g = (c / en_dusuk - 1) * 100 - MALIYET_PCT
            en_iyi = g if en_iyi is None or g > en_iyi else en_iyi
    return en_iyi


def uyeler_icin(uyelik, gun):
    return (uyelik.get("donemler", {}).get(A.ceyrek(gun), {}) or {}).get("uyeler", [])


def olay_ayristir(seri, gunler, uyelik, kod, i_g, i_c, cikis_tip, R=None):
    """16.12 (paket159; kurul P0): R, kaydirilmis pencerelerle AYNI fiyat kaynagindan (BIST resmi arsiv) ve AYNI maliyetle hesaplanir;
    boylece Z maliyet ve fiyat kaynagi farki tasimaz (sabit fiyatta Z = 0). Kaynak kaydin kendi getirisi (P2 islemler.csv) 'R_kayit' bilgidir."""
    R_kayit = R
    R = getiri(seri, gunler, kod, i_g, i_c, cikis_tip)
    if R is None:
        return None
    L = i_c - i_g
    uy = uyeler_icin(uyelik, gunler[i_g])
    kay, pyk = {}, []
    for j in range(-J, J + 1):
        if j == 0:
            continue
        r = getiri(seri, gunler, kod, i_g + j, i_g + j + L, cikis_tip)
        p = piyasa(seri, gunler, uy, i_g + j, i_g + j + L, cikis_tip) if i_g + j >= 0 and i_g + j + L < len(gunler) else None
        if r is not None and p is not None:
            kay[j] = r
            pyk.append(p)
    if len(kay) < 2 * J:                    # olgunluk: 20 kaydirmanin hepsi hesaplanabilmeli (sonuc sonradan degismesin)
        return {"olgun": False}
    ort_k, ort_p = float(np.mean(list(kay.values()))), float(np.mean(pyk))
    t = tavan(seri, gunler, kod, i_g, i_c)
    return {"olgun": True, "kod": kod, "giris": gunler[i_g], "cikis": gunler[i_c], "gun": L, "R": round(R, 3),
            "R_kayit": None if R_kayit is None else round(R_kayit, 3), "olgunluk_gunu": gunler[min(i_c + J, len(gunler) - 1)], "P": round(ort_p, 3),
            "S": round(ort_k - ort_p, 3), "Z": round(R - ort_k, 3), "tavan": None if t is None else round(t, 3),
            "yakalama": round(R / t, 3) if t and t > 0 else None, "kaydirilmis": {str(k): round(v, 3) for k, v in kay.items()}}


def aday_olaylari(seri, gunler, uyelik, kayitlar, bas=None, yz=None, sayac=None):
    """16.12 (paket159; kurul P0): aday tablosuyla AYNI yayin kaydi (data/aday_tablosu/yayin_zamani.json, depoya ilk commit) ve ayni kural.
    Yayin kaniti olmayan gun olcume girmez, ayrica sayilir (aday tablosu bu durumda uretim zamanina dusuyordu; burada temkinli dislanir)."""
    out = []
    sayac = sayac if sayac is not None else {}
    for k_ in ("gec_yayin", "yayin_kaniti_yok"):
        sayac.setdefault(k_, 0)
    for gun, k in sorted(kayitlar.items()):
        if gun not in seri or k.get("durum") == "VERI_EKSIK" or not k.get("arastir") or (bas and gun < bas):
            continue
        i = gunler.index(gun)
        olgunlasabilir = i + A.H < len(gunler)
        yd = A.yayin_kaniti(k, yz)                                    # paket195: ortak yayin kaydi
        if yd == "KANIT_YOK":
            if olgunlasabilir:
                sayac["yayin_kaniti_yok"] += 1
                continue
        elif yd == "GEC_YAYIN":
            sayac["gec_yayin"] += 1
            continue
        for kod in k["arastir"]:
            kim = {"kimlik": f"{kod}|{gun}", "kod": kod, "kayit_gunu": gun, "giris": gunler[i + 1] if i + 1 < len(gunler) else None}
            o = olay_ayristir(seri, gunler, uyelik, kod, i + 1, i + A.H, "C") if olgunlasabilir else {"olgun": False}
            out.append(_durumla(o, kim, gunler, i + 1, i + A.H))
    return out


def _durumla(o, kim, gunler, i_g, i_c):
    """paket169 (17.12; kurul onerisi): her olay ILK GORULDUGU anda kalici kimlik tasir (kod|kayit gunu; P2'de kod|giris|cikis).
    Durum: OLGUN | BEKLIYOR | OLCULEMEZ. OLCULEMEZ (kalici): kaydirma penceresinin son gunu + BEKLEME islem gunu arsivde varken hala
    fiyatlanamayan ya da pencerenin basi arsiv oncesine dusen olay. OLCULEMEZ ilk N'de sayilmaz; yerini siradaki olay alir."""
    if o and o.get("olgun"):
        return dict(o, **kim, durum="OLGUN")
    neden = "FIYAT_YOK" if o is None else "KAYDIRMA_EKSIK"
    kalici = i_g - J < 0 or i_c + J + BEKLEME < len(gunler)
    return dict(kim, olgun=False, durum="OLCULEMEZ" if kalici else "BEKLIYOR", neden=neden if kalici or o is None else "OLGUNLASMADI",
                fiyat_yok=(o is None))


    return out


def p2_olaylari(seri, gunler, uyelik, yol="data/portfoy_kiyas/islemler.csv"):
    out = {}
    if not os.path.exists(yol):
        return out
    for r in csv.DictReader(open(yol, encoding="utf-8")):
        if not r.get("sembol") or r.get("portfoy") not in ("P2a", "P2b") or r["giris"] not in gunler or r["cikis"] not in gunler:
            continue
        i_g, i_c = gunler.index(r["giris"]), gunler.index(r["cikis"])
        R = float(r["getiri_pct"]) if r.get("getiri_pct") else None
        kim = {"kimlik": f"{r['sembol']}|{r['giris']}|{r['cikis']}", "kod": r["sembol"], "giris": r["giris"], "cikis": r["cikis"]}
        o = _durumla(olay_ayristir(seri, gunler, uyelik, r["sembol"], i_g, i_c, "O", R=R), kim, gunler, i_g, i_c)
        o["sinyal"] = r.get("sinyal")
        out.setdefault(r["portfoy"], []).append(o)
    return out


MIN_GUN = {"ADAY": 20, "P2a": 15, "P2b": 15}           # 16.12 (paket159): asgari bagimsiz giris gunu


def blok_plasebo(olaylar, rng, n=SIM):
    """16.12 (paket159; kurul P0): ayni giris gunundeki olaylara AYNI kaydirma uygulanir (ortak piyasa hareketi korunur)."""
    gunler = {}
    for o in olaylar:
        gunler.setdefault(o["giris"], []).append(o)
    gruplar = list(gunler.values())
    ortak = sorted(set.intersection(*[set(o["kaydirilmis"]) for o in olaylar]))
    sim = np.empty(n)
    for s_ in range(n):
        v = []
        for g in gruplar:
            j = ortak[rng.integers(len(ortak))]
            v += [o["kaydirilmis"][j] for o in g]
        sim[s_] = np.mean(v)
    return sim


def _durum(o):
    return o.get("durum") or ("OLGUN" if o.get("olgun") else "BEKLIYOR")


def _sira(o, ad):
    """paket169: olayin VAR OLDUGU an. ADAY: kayit gunu (gunluk kayit degismez). P2: cikis gunu (islem kapaninca kayda girer);
    giris tarihine gore siralamak, uzun suren erken bir islemi sonradan kumeye sokardi."""
    if ad.startswith("P2"):
        return (o.get("cikis") or o.get("giris") or "", o.get("kod") or "")
    return (o.get("kayit_gunu") or o.get("giris") or "", o.get("kod") or "")


DURUM_KAYDI = f"{KOK}/durum_kaydi.json"


def kalici_durum(tum, yol=None, simdi=None):
    """18.12 (paket182; kurul 18.12): OLCULEMEZ kaliciligi KAYITLA korunur. Bir olay bir kez OLCULEMEZ yazildiysa sonradan gec gelen fiyat
    onu OLGUN yapmaz (yapsaydi ilk N kumesi kayardi). Kayit kimlik -> ilk gorulme; yalniz eklenir, silinmez. Donus: degisen kayit sayisi."""
    yol = yol or DURUM_KAYDI
    try:
        kayit = json.load(open(yol, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        kayit = {}
    yeni = 0
    for o in tum:
        kim = o.get("kimlik")
        if not kim:
            continue
        if kim in kayit:
            if _durum(o) != "OLCULEMEZ":
                o.update(olgun=False, durum="OLCULEMEZ", neden=kayit[kim].get("neden"), kalici_kayit=True,
                         gec_fiyat_yok_sayildi=bool(o.get("olgun") or _durum(o) == "OLGUN"))
        elif _durum(o) == "OLCULEMEZ":
            kayit[kim] = {"ilk_utc": simdi or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "neden": o.get("neden")}
            yeni += 1
    if yeni:
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        json.dump(dict(sorted(kayit.items())), open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return yeni


def karar_kumesi(tum, ad):
    """Hukum kumesi: olusma sirasina gore ILK N olcululebilir olay (N = MIN_OLAY). OLCULEMEZ olaylar atlanir (yerini siradaki alir);
    ilk N icinde BEKLIYOR varsa None. OLCULEMEZ kalici, olay sirasi da sonradan degismedigi icin kume bir kez olusunca sabittir."""
    sirali = sorted([o for o in tum if o.get("kayit_gunu") or o.get("giris") or o.get("cikis")], key=lambda o: _sira(o, ad))
    N = MIN_OLAY.get(ad, 60)
    ilk = [o for o in sirali if _durum(o) != "OLCULEMEZ"][:N]
    if len(ilk) < N or not all(_durum(o) == "OLGUN" for o in ilk):
        return None
    return ilk


def ozet(tum, ad, onayli):
    olaylar = [o for o in tum if o.get("olgun")]
    olculemez = sum(_durum(o) == "OLCULEMEZ" for o in tum)
    bekleyen = len(tum) - len(olaylar) - olculemez
    if not olaylar:
        return {"olay": 0, "bekleyen": bekleyen, "olculemez": olculemez, "hukum": "VERI_YOK"}
    R, P, S, Z = (np.array([o[k] for o in olaylar]) for k in ("R", "P", "S", "Z"))
    yk = [o["yakalama"] for o in olaylar if o["yakalama"] is not None]
    # gun kumelenmis t (Z)
    gun = {}
    for o in olaylar:
        gun.setdefault(o["giris"], []).append(o["Z"])
    gz = np.array([np.mean(v) for v in gun.values()])
    t = float(gz.mean() / (gz.std(ddof=1) / np.sqrt(len(gz)))) if len(gz) >= 3 and gz.std(ddof=1) > 0 else None
    # plasebo: giris gunu bloklu (16.12 paket159)
    sim = blok_plasebo(olaylar, np.random.default_rng(TOHUM))
    p = float((sim >= R.mean()).mean())
    out = {"olay": len(olaylar), "bekleyen": bekleyen, "olculemez": olculemez, "gun": len(gun), "R_ort": round(float(R.mean()), 3), "P_ort": round(float(P.mean()), 3),
           "S_ort": round(float(S.mean()), 3), "Z_ort": round(float(Z.mean()), 3), "Z_gun_t": None if t is None else round(t, 2),
           "Z_plasebo_p": round(p, 4), "yakalama_medyan": round(float(np.median(yk)), 3) if yk else None,
           "tavan_ort": round(float(np.mean([o["tavan"] for o in olaylar if o["tavan"] is not None])), 3),
           "gereken_olay": MIN_OLAY.get(ad)}
    out["gereken_gun"] = MIN_GUN.get(ad)
    kume = karar_kumesi(tum, ad)
    if kume is None or len({o["giris"] for o in kume}) < MIN_GUN.get(ad, 20):
        out["hukum"] = "BEKLIYOR"
    elif not onayli:
        out["hukum"] = "BILGI (on kayit ya da ek onaysiz)"
    else:
        k = ozet(kume, ad, False) if len(kume) != len(olaylar) else out
        out["karar_kumesi"] = {"olay": [o.get("kimlik") or f"{o['kod']}|{o['giris']}" for o in kume], "veri_kesimi": max(o["olgunluk_gunu"] for o in kume),
                               "kural": KURAL_SURUMU, "Z_ort": k["Z_ort"], "Z_gun_t": k["Z_gun_t"], "Z_plasebo_p": k["Z_plasebo_p"]}
        out["hukum"] = ("ZAMANLAMA_KATKISI_VAR" if k["Z_ort"] > 0 and (k["Z_gun_t"] or 0) >= 2 and k["Z_plasebo_p"] < 0.05
                        else "ZAMANLAMA_KATKISI_YOK")
    return out


SONLANDIRAN = ("ZAMANLAMA_KATKISI_VAR", "ZAMANLAMA_KATKISI_YOK")


def sabitle(sonuc, onceki_yol):
    """Ilk hukum sabittir (on kayit): onceki sonucta sonlandiran hukum varsa korunur; guncel olcum yalniz bilgi olarak kalir."""
    try:
        onceki = json.load(open(onceki_yol, encoding="utf-8")).get("ozet", {})
    except Exception:                                                  # noqa: BLE001
        onceki = {}
    for ad, o in sonuc["ozet"].items():
        e = onceki.get(ad) or {}
        if e.get("hukum") in SONLANDIRAN:
            o["guncel_hukum_bilgi"] = o.get("hukum")
            o["hukum"], o["hukum_ilk_utc"] = e["hukum"], e.get("hukum_ilk_utc") or e.get("uretim_utc")
            if e.get("karar_kumesi"):                                  # 18.12 (paket182): ilk karar kumesi de sabit
                if o.get("karar_kumesi") and o["karar_kumesi"] != e["karar_kumesi"]:
                    o["guncel_karar_kumesi_bilgi"] = o["karar_kumesi"]
                o["karar_kumesi"] = e["karar_kumesi"]
        elif o.get("hukum") in SONLANDIRAN:
            o["hukum_ilk_utc"] = sonuc["uretim_utc"]
    return sonuc


def md(sonuc):
    L = ["# Yakalama orani ve getiri ayristirmasi (bilgi katmani; tavsiye degildir)", "",
         f"Uretim {sonuc['uretim_utc']} UTC | on kayit: {sonuc['on_kayit'] or 'TASLAK (onaysiz; yalniz bilgi)'}", "",
         "R = P (piyasa, BIST 100 esit agirlik) + S (secim: ayni hissenin yakin pencerelerdeki ortalamasi - piyasa) + Z (zamanlama: secilen "
         "giris aninin yakin girislere ustunlugu). Yakalama = R / pencere icindeki en iyi tek alis-satis. Birim: olay basina %, maliyet sonrasi.", "",
         "Olay, kaydirilmis 20 pencerenin hepsi (giris -10..+10 islem gunu) fiyatlanabildiginde olgunlasir; oncesinde 'bekleyen' sayilir. "
         "Pencere bittikten 5 islem gunu sonra hala fiyatlanamayan olay kalici olarak 'olculemez' sayilir ve ilk N kumesine girmez.", "",
         "| Grup | Olay (gun) / bekleyen / olculemez | R | P | S | Z | Z gun-t | Z plasebo p | Yakalama medyan | Tavan ort. | Hukum |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for ad, o in sonuc["ozet"].items():
        if not o.get("olay"):
            L.append(f"| {ad} | 0 / {o.get('bekleyen', 0)} / {o.get('olculemez', 0)} | - | - | - | - | - | - | - | - | {o['hukum']} |")
            continue
        L.append(f"| {ad} | {o['olay']} ({o['gun']}) / {o['bekleyen']} / {o.get('olculemez', 0)} | {o['R_ort']} | {o['P_ort']} | {o['S_ort']} | {o['Z_ort']} | {o['Z_gun_t']} | "
                 f"{o['Z_plasebo_p']} | {o['yakalama_medyan']} | {o['tavan_ort']} | {o['hukum']} (gereken {o['gereken_olay']}) |")
    sy = sonuc.get("aday_sayac") or {}
    L += ["", f"Kural surumu: {sonuc.get('kural')}. Aday gunleri: gec yayin {sy.get('gec_yayin', 0)}, yayin kaniti yok {sy.get('yayin_kaniti_yok', 0)} "
          "(ikisi de olcume girmez).",
          "Hukum yalniz on kayit ve EK1 onayliyken; giris tarihine gore ilk N olay olgunlasinca ve asgari bagimsiz giris gunu saglaninca yazilir "
          "(ADAY 60 olay / 20 gun, P2a ve P2b 40 olay / 15 gun). Plasebo giris gunu bloklu. Az olayla ortalamalar cok oynaktir; yorumlanmaz.",
          "", "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


def main():
    seri = A.gunluk_seri()      # paket169: tum arsiv; kayan pencere erken olaylarin geri kaydirmalarini sonradan dusururdu
    gunler = list(seri)
    uyelik = json.load(open(A.UYELIK, encoding="utf-8"))
    kayitlar = {os.path.basename(f)[:10]: json.load(open(f, encoding="utf-8"))
                for f in sorted(__import__("glob").glob(f"{A.CIKTI}/gunluk/*.json"))}
    onay = onay_tarihi() if onay_tarihi(EK1) else None          # 16.12 (paket159): hukum icin on kayit VE ek onayi gerekir
    yz = A.yayin_zamanlari(sorted(kayitlar), bul=lambda p: None)  # yalniz aday tablosunun kalici yayin kaydi okunur
    sayac = {}
    aday = aday_olaylari(seri, gunler, uyelik, kayitlar, bas=A.onay_tarihi(), yz=yz, sayac=sayac)
    p2 = p2_olaylari(seri, gunler, uyelik)
    gruplar = {"ADAY": aday, "P2a": p2.get("P2a", []), "P2b": p2.get("P2b", [])}
    for v in gruplar.values():                                         # 18.12 (paket182): OLCULEMEZ kaydi kalici
        kalici_durum(v)
    simdi = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    sonuc = {"uretim_utc": simdi, "on_kayit": onay,
             "ozet": {ad: ozet(v, ad, bool(onay)) for ad, v in gruplar.items()}, "olaylar": gruplar, "aday_sayac": sayac,
             "kural": KURAL_SURUMU}
    sabitle(sonuc, f"{KOK}/sonuc.json")
    os.makedirs(KOK, exist_ok=True)
    json.dump(sonuc, open(f"{KOK}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{KOK}/sonuc.md", "w", encoding="utf-8").write(md(sonuc))
    print("Yakalama:", json.dumps({k: (v.get("olay"), v.get("hukum")) for k, v in sonuc["ozet"].items()}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
