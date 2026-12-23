#!/usr/bin/env python3
"""
ADAY TABLOSU GOLGE KOLLARI (21.12.2026, paket190; C4 kapsam simetrisi + C5 IC_STOP'suz veto). On kayit: ON_KAYIT_ADAY_KAPSAM.md
(onaysizken yalniz BILGI; hukum yazilmaz). Ana aday tablosunun kurali DEGISMEZ; bu betik ayni gunluk kayittan uc golge secim kurar:
  KAPSAM    : yalniz Pine evreni (config/universe.yml; kayda o gunun listesi yazilir) icinde, ana kuralla ilk 3.
  ICSTOPSUZ : C yeniden kurulur, IC_STOP risk sayilmaz (ACIL_CIK, POZ_AZALT, CIK kalir).
  VETOSUZ   : (yalniz bilgi, olculmez) celiski vetosu hic uygulanmaz. 11-18.12 kayitlarinda her gun ICSTOPSUZ ile ayni secimi verdi
              (vetolarin hepsi IC_STOP kaynakliydi); ayni testi iki kez saymamak icin hukum kolu degildir.
Siralama ana kuralla ayni: skor (F+T+A) azalan, sonra RS20 azalan; esitlikte kod. Secim kaydi data/aday_golge_kol/gunluk/<gun>.json
bir kez yazilir (degismez). Olcum: d+1 acilis -> d+10 kapanis, gidis-donus %0,25; kiyas = ayni pencerede BIST 100 uyelerinin
esit agirlikli getirisi (maliyetsiz). Kol farki D = (kol - kiyas) - (ANA - kiyas), iki secim de bos olmayan ve fiyati tam gunlerde.
Hukum (onayliyken, onay tarihinden sonraki ilk 60 gecerli gun, bir kez): NW t (gecikme 9) >= 2,24 KOL_LEHINE, <= -2,24 ANA_LEHINE,
aksi FARK_GOSTERILEMEDI; 24 ayda 60 gune ulasilamazsa OLCULEMEDI. Esik 2,24 = iki kol icin Bonferroni (iki yonlu %5/2). Gozlem amaclidir, tavsiye degildir.
"""
import datetime as dt
import glob
import json
import os
import sys

import numpy as np

import aday_tablosu as A

ON_KAYIT = "ON_KAYIT_ADAY_KAPSAM.md"
KOK = "data/aday_golge_kol"
KOLLAR = ("KAPSAM", "ICSTOPSUZ")                 # olculen kollar; VETOSUZ yalniz bilgi (asagi bak)
GEREKEN, ESIK, LAG = 60, 2.24, 9
KURAL_SURUM = "ON_KAYIT_ADAY_KAPSAM (21.12.2026, paket190)"


def onay_tarihi():
    from arastirma_defteri import durum_onay_tarihi
    return durum_onay_tarihi(ON_KAYIT)


def sec(satirlar, haric_neden=(), izin=None, c_yeni=None):
    uygun = []
    for r in satirlar:
        if izin is not None and r["kod"] not in izin:
            continue
        neden = [n for n in r["neden"] if n not in haric_neden and n != "CELISKI"]
        c = r.get("C") if c_yeni is None else int(r["kod"] in c_yeni)
        if c and "CELISKI" not in haric_neden:
            neden.append("CELISKI")
        if not neden:
            uygun.append(r)
    uygun.sort(key=lambda r: (-r["skor"], -r["rs20_puan"], r["kod"]))
    return [r["kod"] for r in uygun[:A.ILK_N]]


BILGI_KOLLAR = ("KAPSAM_ICSTOPSUZ",)    # paket195 (dis inceleme 21.12 madde 2): ayni 32 hisse havuzunda IC_STOP haric; teshis, hukum yok


def kollar(kayit, evren, risk_icstopsuz):
    s = kayit.get("satirlar") or []
    return {"ANA": list(kayit.get("arastir") or []),
            "KAPSAM": sec(s, izin=set(evren)),
            "VETOSUZ": sec(s, haric_neden=("CELISKI",)),
            "ICSTOPSUZ": sec(s, c_yeni=risk_icstopsuz),
            "KAPSAM_ICSTOPSUZ": sec(s, izin=set(evren), c_yeni=risk_icstopsuz)}


def risk_icstopsuz(gun):
    kayit, _ = A.canli_kayitlar(gun)
    return {x.get("sembol") for x in kayit if x.get("sinyal") in (A.RISK - {"IC_STOP"})}


def kaydet(gun, kayit, evren, simdi, kok=KOK, risk_bul=risk_icstopsuz):
    yol = f"{kok}/gunluk/{gun}.json"
    if os.path.exists(yol):                                            # DEGISMEZ
        return None
    k = {"gun": gun, "ana_durum": kayit.get("durum"), "ana_yayin": kayit.get("yayin"), "kollar": kollar(kayit, evren, risk_bul(gun)) if kayit.get("durum") == "TAMAM" else None,
         "pine_evreni": sorted(evren), "kural": KURAL_SURUM, "yazilma_utc": simdi.strftime("%Y-%m-%dT%H:%M"),
         "geriye_dolduruldu": gun < simdi.date().isoformat() and (simdi.date() - dt.date.fromisoformat(gun)).days > 3}
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    json.dump(k, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return k


def sepet(seri, gunler, i, kodlar):
    r = [A.getiri(seri, gunler, i, k, True) for k in kodlar]
    return None if not kodlar or any(x is None for x in r) else float(np.mean(r)) * 100 - A.MALIYET


def kiyas(seri, gunler, i, uyeler):
    r = [A.getiri(seri, gunler, i, k, True) for k in uyeler]
    r = [x for x in r if x is not None]
    return float(np.mean(r)) * 100 if len(r) >= 30 else None


def olc(kayitlar, seri, uyelik, bas=None, yz=None, kollar_=None, yz_kol=None):
    """paket195: yalniz ana aday kaydi ZAMANINDA yayimlanan gunler (ortak yayin kaydi, aday_tablosu.yayin_kaniti).
    paket203 (dis inceleme 23.12): KOL DOSYASININ kendi ilk commit'i de d+1 acilisindan once olmali (yz_kol); sonradan kurulan kol sayilmaz."""
    KOLLAR_ = kollar_ or KOLLAR
    gunler = list(seri)
    D = {k: [] for k in KOLLAR_}
    bilgi = {k: {"gun": 0, "bos": 0, "ayni_secim": 0, "gec_yayin": 0, "yayin_kaniti_yok": 0} for k in KOLLAR_}
    for g, k in sorted(kayitlar.items()):
        if bas and g < bas or not k.get("kollar") or g not in gunler:
            continue
        yd = A.yayin_kaniti({"gun": g, "yayin": k.get("ana_yayin")}, yz)
        if yd == "ZAMANINDA" and yz_kol is not None:
            yd = A.yayin_kaniti({"gun": g}, yz_kol)
        if yd != "ZAMANINDA":
            for kol in KOLLAR_:
                bilgi[kol]["gec_yayin" if yd == "GEC_YAYIN" else "yayin_kaniti_yok"] += 1
            continue
        for kol in KOLLAR_:
            s = k["kollar"].get(kol) or []
            bilgi[kol]["bos"] += int(not s)
            bilgi[kol]["ayni_secim"] += int(bool(s) and sorted(s) == sorted(k["kollar"]["ANA"]))
        i = gunler.index(g)
        if i + A.H >= len(gunler):
            continue
        kz = kiyas(seri, gunler, i, uyelik.get(A.ceyrek(g), {}).get("uyeler", []))
        ana = sepet(seri, gunler, i, k["kollar"]["ANA"])
        for kol in KOLLAR_:
            s = k["kollar"].get(kol) or []
            if not s:
                continue
            r = sepet(seri, gunler, i, s)
            if r is None or ana is None or kz is None:
                continue
            D[kol].append((g, (r - kz) - (ana - kz)))
            bilgi[kol]["gun"] += 1
    return D, bilgi


def hukum(D, onay, simdi, kok=KOK):
    yol = f"{kok}/resmi_hukum.json"
    mevcut = json.load(open(yol, encoding="utf-8")) if os.path.exists(yol) else {}
    if not onay:
        return mevcut
    for kol in KOLLAR:
        if kol in mevcut:
            continue
        sec_ = [(g, v) for g, v in D[kol] if g >= onay][:GEREKEN]
        x = [v for _, v in sec_]
        if len(x) >= GEREKEN:
            t = A.nw_t(x, lag=LAG)
            gunler_ = [g for g, _ in sec_]                             # paket195: hukme giren gunler ve girdi izleri saklanir
            izler = {g: A.iz(f"{kok}/gunluk/{g}.json") for g in gunler_}
            h = "KOL_LEHINE" if t is not None and t >= ESIK else "ANA_LEHINE" if t is not None and t <= -ESIK else "FARK_GOSTERILEMEDI"
            mevcut[kol] = {"hukum": h, "nw_t": round(t, 3) if t is not None else None, "ort_puan": round(float(np.mean(x)), 4),
                           "gun": len(x), "kural": KURAL_SURUM, "yazilma_utc": simdi.strftime("%Y-%m-%dT%H:%M"),
                           "gunler": gunler_, "seri": [round(v, 4) for v in x], "girdi_izi": izler,
                           "yayin_kaydi_izi": A.iz(A.YAYIN_ZAMANI)}
        elif simdi.date() > dt.date.fromisoformat(onay) + dt.timedelta(days=730):
            mevcut[kol] = {"hukum": "OLCULEMEDI", "gun": len(x), "kural": KURAL_SURUM, "yazilma_utc": simdi.strftime("%Y-%m-%dT%H:%M")}
    json.dump(mevcut, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return mevcut


def md(o):
    L = ["# Aday tablosu gölge kolları (kapsam simetrisi + IC_STOP'suz veto)", "",
         f"Üretim {o['uretim_utc']} UTC · ön kayıt {o['on_kayit'] or 'TASLAK (yalnız bilgi, hüküm yazılmaz)'} · kural {KURAL_SURUM}. "
         "Ana aday tablosunun kuralı değişmez. **KANIT YOK.** Gözlem amaçlıdır, tavsiye değildir.", "",
         "| Kol | Son gün seçimi | Ölçülen gün | Boş gün (kayıtlı) | Ana ile aynı (kayıtlı) | Ort. fark (puan) | NW t | Hüküm |", "|---|---|---|---|---|---|---|---|"]
    for kol in KOLLAR:
        b = o["bilgi"][kol]
        x = [v for _, v in o["D"][kol]]
        t = A.nw_t(x, lag=LAG) if len(x) >= LAG + 5 else None
        L.append(f"| {kol} | {', '.join(o['son'].get(kol) or []) or '(boş)'} | {b['gun']}/{GEREKEN} (geç yayın {b['gec_yayin']}, kanıt yok {b['yayin_kaniti_yok']}) | {b['bos']} | {b['ayni_secim']} | "
                 f"{round(float(np.mean(x)), 3) if x else '-'} | {round(t, 2) if t is not None else '-'} | {(o['hukum'].get(kol) or {}).get('hukum', 'BEKLIYOR')} |")
    ay = sum(1 for k in o.get("_kayitlar", {}).values() if k.get("kollar") and k["kollar"].get("VETOSUZ") == k["kollar"].get("ICSTOPSUZ"))
    for kb, tb in (o.get("teshis") or {}).items():
        xb = [v for _, v in tb["D"]]
        kz = [k for k in o.get("_kayitlar", {}).values() if k.get("kollar") and kb in k["kollar"]]
        L += ["", f"Teşhis (yalnız bilgi, hüküm yok): {kb} — aynı 32 hisse havuzu, IC_STOP hariç. Son gün {', '.join((o['son'] or {}).get(kb) or []) or '(boş)'}; "
              f"KAPSAM ile aynı seçim {sum(1 for k in kz if k['kollar'][kb] == k['kollar'].get('KAPSAM'))}/{len(kz)} gün; ölçülen {len(xb)} gün, "
              f"ANA'ya göre ort. fark {round(float(np.mean(xb)), 3) if xb else '-'} puan."]
    L += ["", f"VETOSUZ (yalnız bilgi): kayıtlı {o.get('kayitli_gun', 0)} günün {ay}'inde ICSTOPSUZ ile aynı seçim (vetoların IC_STOP payı)."]
    L += ["", f"Ana tablo son gün ({o.get('son_gun') or '-'}): {', '.join(o['son'].get('ANA') or []) or '(boş)'}. "
          "Fark = (kol − BIST 100 eşit ağırlık) − (ana − BIST 100 eşit ağırlık), d+1 açılış → d+10 kapanış, %0,25 maliyet. "
          "Onay öncesi günler yalnız bilgidir; hükme onay tarihinden sonraki ilk 60 geçerli gün girer."]
    return "\n".join(L) + "\n"


def main():
    simdi = dt.datetime.now(dt.timezone.utc)
    try:
        from universe import yukle_evren
        evren = yukle_evren()[0]
    except Exception:                                                  # noqa: BLE001
        evren = []
    for y in sorted(glob.glob(f"{A.CIKTI}/gunluk/*.json")):
        kaydet(os.path.basename(y)[:10], json.load(open(y, encoding="utf-8")), evren, simdi)
    kayitlar = {os.path.basename(y)[:10]: json.load(open(y, encoding="utf-8")) for y in sorted(glob.glob(f"{KOK}/gunluk/*.json"))}
    seri = A.gunluk_seri()
    uyelik = json.load(open(A.UYELIK, encoding="utf-8"))["donemler"]
    yz = A.yayin_zamanlari(sorted(kayitlar), bul=lambda p: None)      # aday tablosunun kalici yayin kaydi (ilk commit)
    yz_kol = A.yayin_zamanlari(sorted(kayitlar), kok=f"{KOK}/gunluk", yol=f"{KOK}/yayin_zamani.json")   # bu kosuda yazilan dosya sonraki kosuda kanitlanir
    D, bilgi = olc(kayitlar, seri, uyelik, yz=yz, yz_kol=yz_kol)
    Db, bilgi_b = olc(kayitlar, seri, uyelik, yz=yz, kollar_=BILGI_KOLLAR, yz_kol=yz_kol)
    onay = onay_tarihi()
    h = hukum(D, onay, simdi)
    son_gun = max((g for g, k in kayitlar.items() if k.get("kollar")), default=None)
    o = {"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "on_kayit": onay, "bilgi": bilgi, "hukum": h, "son_gun": son_gun,
         "teshis": {k: {"bilgi": bilgi_b[k], "D": [[g, round(v, 4)] for g, v in Db[k]]} for k in BILGI_KOLLAR},
         "son": kayitlar[son_gun]["kollar"] if son_gun else {}, "D": {k: [[g, round(v, 4)] for g, v in D[k]] for k in KOLLAR},
         "kayitli_gun": sum(1 for k in kayitlar.values() if k.get("kollar"))}
    o["_kayitlar"] = kayitlar
    open(f"{KOK}/sonuc.md", "w", encoding="utf-8").write(md(o))
    o.pop("_kayitlar")
    json.dump(o, open(f"{KOK}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Golge kollar: son {son_gun} {o['son']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
