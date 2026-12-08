#!/usr/bin/env python3
"""MODEL KAPILARI (04.12.2026, paket80). Canliya gecis icin dort kapi; CI'da calisir.

Kapi 1 Veri          : veri sozlesmesi GECTI
Kapi 2 Istatistik    : aile PBO < 0,25; DSR (deneme 'merkez' senaryosu) > 0,95; bagimsiz donemde BAGIMSIZ_TEYIT
Kapi 3 Uygulanabilir : tanimli satis kurali; kapasite >= planlanan portfoy (PLAN_MN_TL)
Kapi 4 Canli golge   : modelin DEGISMEZ hukum dosyasindaki (ileri_hukum_dosya; paket86) ilk 120 seans kaydi: kayit 120 seans, hukum
                       ileri_gecer listesinde (varsayilan GECTI) ve hukmun on kayit parmak izi bugunku on kayitla ayni.
                       07.12 (paket84): elle yazilan ileri_hukum ve takvim sayimi kapiyi ACAMAZ; sonuc dosyasi yoksa kapi kapali.
                       Ileri kayit gunu BIST tatilleri (config/market_calendar.yml) dusulerek sayilir (yalniz bilgi).
Nicel degerler config'ten degil, sonuc dosyalarindan okunur. Durumu 'kucuk_sermaye' ya da sonrasi olup kapilardan biri
kapali model, kartsiz model ya da gecersiz durum varsa cikis 1. --yaz: data/model_kapilari/durum.{json,md} yazar.
"""
import datetime as dt
import json
import os
import sys

import numpy as np
import yaml

DURUMLAR = ["fikir", "on_kayit", "kesif", "ic_dogrulama", "bagimsiz_dogrulama", "golge", "kucuk_sermaye", "kademeli", "emekli"]
SERMAYE = DURUMLAR.index("kucuk_sermaye")
PLAN_MN_TL = 5.0
MIN_SEANS = 120
BAGIMSIZ_ANAHTAR = {"P6": "P6", "P3": "P3_E30", "F1": "F1", "F2": "F2", "F3": "F3", "ORAN_KURALI": "Oran_kurali"}
CIKTI = "data/model_kapilari"


def oku(yol):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except Exception:
        return None


def tatiller(kok="."):
    import re
    try:
        return sorted(set(re.findall(r'date:\s*"?(\d{4}-\d{2}-\d{2})', open(os.path.join(kok, "config/market_calendar.yml"), encoding="utf-8").read())))
    except OSError:
        return []


def sha256(yol):
    import hashlib
    try:
        return hashlib.sha256(open(yol, "rb").read()).hexdigest()
    except OSError:
        return None


def ileri_hukum_oku(m, kok="."):
    """07.12 (paket86): DEGISMEZ hukum dosyasindan (ileri_hukum_dosya; kayit_butunluk.py yalniz eklemeye izin verir) ILK 120
    seans kaydi okunur. Yeniden uretilen sonuc dosyasi (ileri_sonuc) kapi icin KULLANILMAZ. Kayit tam MIN_SEANS gecerli seans
    icermeli (kaydin kendi olcusu); guncel raporun seans sayisi karistirilmaz. Donus: (hukum, kayit_seans, gerekce)."""
    yol = m.get("ileri_hukum_dosya")
    if not yol:
        return None, 0, "degismez hukum dosyasi (ileri_hukum_dosya) tanimli degil"
    tam = os.path.join(kok, yol)
    if not os.path.exists(tam):
        return None, 0, f"{yol} henuz yok (120 seans hukmu yazilmadi)"
    d = oku(tam)
    if d is None or not isinstance(d.get("hukumler"), list):
        return None, 0, f"{yol} okunamadi ya da bicim bozuk"
    H = [h for h in d["hukumler"] if h.get("bakis") == MIN_SEANS]
    if not H:
        return None, 0, f"{MIN_SEANS} seans hukmu henuz yazilmadi"
    h = H[0]
    seans = int((h.get("olcu") or {}).get("gun") or 0)
    if seans != MIN_SEANS:
        return h.get("hukum"), seans, f"hukum kaydi {seans} seans iceriyor ({MIN_SEANS} olmali)"
    if m.get("on_kayit") and h.get("on_kayit_sha256") != sha256(os.path.join(kok, m["on_kayit"])):
        return h.get("hukum"), seans, "hukmun on kayit parmak izi bugunku on kayittan farkli"
    return h.get("hukum"), seans, None


def ileri_gun(yol, bugun=None):
    """Ileri kayit dosyasindaki ilk kaydin tarihinden bugune is gunu sayisi (BIST tatilleri haric; yalniz bilgi)."""
    d = oku(yol) if yol else None
    if not d:
        return 0
    L = d if isinstance(d, list) else (d.get("kayitlar") or [v for v in d.values() if isinstance(v, dict)] or [d])
    tarihler = [x.get("fiyat_tarihi") for x in L if isinstance(x, dict) and x.get("fiyat_tarihi")]
    if not tarihler:
        return 0
    bugun = bugun or dt.date.today()
    return int(np.busday_count(dt.date.fromisoformat(min(tarihler)), bugun, holidays=tatiller()))


def degerlendir(m, pbo, asama3, kartlar, bugun=None):
    kural = (pbo or {}).get("kural", {}).get(m.get("pbo_anahtari") or "", {})
    dsr_m = next((v for k, v in (kural.get("dsr") or {}).items() if k.startswith("merkez")), None)
    aile_pbo = ((pbo or {}).get("cscv") or {}).get("pbo")
    bag = ((asama3 or {}).get("yorum") or {}).get("sonuc", {})
    bag = bag.get(BAGIMSIZ_ANAHTAR.get(m["id"], ""), None) if isinstance(bag, dict) else None
    gun = ileri_gun(m.get("ileri_kayit"), bugun)
    ih, seans, ih_not = ileri_hukum_oku(m)
    k = {"kapi1_veri": m.get("sozlesme") == "GECTI",
         "kapi2_istatistik": bool(aile_pbo is not None and aile_pbo < 0.25 and dsr_m is not None and dsr_m > 0.95 and bag == "BAGIMSIZ_TEYIT"),
         "kapi3_uygulanabilirlik": bool(m.get("satis_kurali")) and (m.get("kapasite_mn_tl") or 0) >= PLAN_MN_TL,
         "kapi4_canli_golge": bool(ih_not is None and seans == MIN_SEANS and ih in (m.get("ileri_gecer") or ["GECTI"]))}
    hata = []
    if m.get("durum") not in DURUMLAR:
        hata.append(f"gecersiz durum: {m.get('durum')}")
    elif DURUMLAR.index(m["durum"]) >= SERMAYE and not all(k.values()):
        hata.append(f"durum {m['durum']} ama kapali kapi: {[a for a, v in k.items() if not v]}")
    if f"**{m['id']}" not in kartlar and f"**{m['id'].replace('_', ' ').title()}" not in kartlar and m["id"] != "ORAN_KURALI":
        hata.append("MODEL_KARTLARI.md'de kart yok")
    if m["id"] == "ORAN_KURALI" and "**Oran kuralı**" not in kartlar:
        hata.append("MODEL_KARTLARI.md'de kart yok")
    return {"id": m["id"], "durum": m.get("durum"), "kapilar": k, "aile_pbo": aile_pbo, "dsr_merkez": dsr_m,
            "maks_dusus_pct": kural.get("maks_dusus_pct"), "bagimsiz_donem": bag, "ileri_kayit_gun": gun,
            "ileri_hukum": ih, "olculen_seans": seans, "kapi4_not": ih_not,
            "canli_aday": all(k.values()), "hata": hata}


def main(kok="."):
    cfg = yaml.safe_load(open(os.path.join(kok, "config/model_kayit.yaml"), encoding="utf-8"))
    pbo = oku(os.path.join(kok, "data/pbo/sonuc.json"))
    asama3 = oku(os.path.join(kok, "data/geriye_asamali/asama3/sonuc.json"))
    kartlar = open(os.path.join(kok, "MODEL_KARTLARI.md"), encoding="utf-8").read()
    R = [degerlendir(m, pbo, asama3, kartlar) for m in cfg["modeller"]]
    L = ["# Model kapilari", "", f"Planlanan portfoy {PLAN_MN_TL} mn TL. Canli aday: " + (", ".join(r["id"] for r in R if r["canli_aday"]) or "YOK"), "",
         "| Model | Durum | Veri | Istatistik | Uygulanabilirlik | Canli golge | Aile PBO | DSR merkez | Bagimsiz donem | Ileri kayit (gun) | Ileri hukum / olculen seans | Hata |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    isr = lambda v: "✅" if v else "✖"  # noqa: E731
    for r in R:
        k = r["kapilar"]
        L.append(f"| {r['id']} | {r['durum']} | {isr(k['kapi1_veri'])} | {isr(k['kapi2_istatistik'])} | {isr(k['kapi3_uygulanabilirlik'])} | "
                 f"{isr(k['kapi4_canli_golge'])} | {r['aile_pbo']} | {r['dsr_merkez']} | {r['bagimsiz_donem']} | {r['ileri_kayit_gun']} | {r['ileri_hukum'] or '-'} / {r['olculen_seans']} ({r['kapi4_not'] or 'tamam'}) | {'; '.join(r['hata'])} |")
    print("\n".join(L))
    if "--yaz" in sys.argv:
        os.makedirs(CIKTI, exist_ok=True)
        json.dump(R, open(f"{CIKTI}/durum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(f"{CIKTI}/durum.md", "w", encoding="utf-8").write("\n".join(L) + "\n\nGozlem amaclidir, tavsiye degildir.\n")
    return 1 if any(r["hata"] for r in R) else 0


if __name__ == "__main__":
    sys.exit(main())
