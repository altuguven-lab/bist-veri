#!/usr/bin/env python3
"""MODEL KAPILARI (04.12.2026, paket80). Canliya gecis icin dort kapi; CI'da calisir.

Kapi 1 Veri          : veri sozlesmesi GECTI
Kapi 2 Istatistik    : aile PBO < 0,25; DSR (deneme 'merkez' senaryosu) > 0,95; bagimsiz donemde BAGIMSIZ_TEYIT
Kapi 3 Uygulanabilir : tanimli satis kurali; kapasite >= planlanan portfoy (PLAN_MN_TL)
Kapi 4 Canli golge   : >= 120 islem gunu ileri kayit ve ileri donem hukmu GECTI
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
BAGIMSIZ_ANAHTAR = {"P6": "P6", "P3": "P3_E30", "F1": "F1", "F2": "F2", "F3": "F3", "ORAN_KURALI": "Oran_kurali"}
CIKTI = "data/model_kapilari"


def oku(yol):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except Exception:
        return None


def ileri_gun(yol, bugun=None):
    """Ileri kayit dosyasindaki ilk kaydin tarihinden bugune is gunu sayisi."""
    d = oku(yol) if yol else None
    if not d:
        return 0
    L = d if isinstance(d, list) else (d.get("kayitlar") or [v for v in d.values() if isinstance(v, dict)] or [d])
    tarihler = [x.get("fiyat_tarihi") for x in L if isinstance(x, dict) and x.get("fiyat_tarihi")]
    if not tarihler:
        return 0
    bugun = bugun or dt.date.today()
    return int(np.busday_count(dt.date.fromisoformat(min(tarihler)), bugun))


def degerlendir(m, pbo, asama3, kartlar, bugun=None):
    kural = (pbo or {}).get("kural", {}).get(m.get("pbo_anahtari") or "", {})
    dsr_m = next((v for k, v in (kural.get("dsr") or {}).items() if k.startswith("merkez")), None)
    aile_pbo = ((pbo or {}).get("cscv") or {}).get("pbo")
    bag = ((asama3 or {}).get("yorum") or {}).get("sonuc", {})
    bag = bag.get(BAGIMSIZ_ANAHTAR.get(m["id"], ""), None) if isinstance(bag, dict) else None
    gun = ileri_gun(m.get("ileri_kayit"), bugun)
    k = {"kapi1_veri": m.get("sozlesme") == "GECTI",
         "kapi2_istatistik": bool(aile_pbo is not None and aile_pbo < 0.25 and dsr_m is not None and dsr_m > 0.95 and bag == "BAGIMSIZ_TEYIT"),
         "kapi3_uygulanabilirlik": bool(m.get("satis_kurali")) and (m.get("kapasite_mn_tl") or 0) >= PLAN_MN_TL,
         "kapi4_canli_golge": gun >= 120 and m.get("ileri_hukum") == "GECTI"}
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
            "canli_aday": all(k.values()), "hata": hata}


def main(kok="."):
    cfg = yaml.safe_load(open(os.path.join(kok, "config/model_kayit.yaml"), encoding="utf-8"))
    pbo = oku(os.path.join(kok, "data/pbo/sonuc.json"))
    asama3 = oku(os.path.join(kok, "data/geriye_asamali/asama3/sonuc.json"))
    kartlar = open(os.path.join(kok, "MODEL_KARTLARI.md"), encoding="utf-8").read()
    R = [degerlendir(m, pbo, asama3, kartlar) for m in cfg["modeller"]]
    L = ["# Model kapilari", "", f"Planlanan portfoy {PLAN_MN_TL} mn TL. Canli aday: " + (", ".join(r["id"] for r in R if r["canli_aday"]) or "YOK"), "",
         "| Model | Durum | Veri | Istatistik | Uygulanabilirlik | Canli golge | Aile PBO | DSR merkez | Bagimsiz donem | Ileri kayit (gun) | Hata |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    isr = lambda v: "✅" if v else "✖"  # noqa: E731
    for r in R:
        k = r["kapilar"]
        L.append(f"| {r['id']} | {r['durum']} | {isr(k['kapi1_veri'])} | {isr(k['kapi2_istatistik'])} | {isr(k['kapi3_uygulanabilirlik'])} | "
                 f"{isr(k['kapi4_canli_golge'])} | {r['aile_pbo']} | {r['dsr_merkez']} | {r['bagimsiz_donem']} | {r['ileri_kayit_gun']} | {'; '.join(r['hata'])} |")
    print("\n".join(L))
    if "--yaz" in sys.argv:
        os.makedirs(CIKTI, exist_ok=True)
        json.dump(R, open(f"{CIKTI}/durum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(f"{CIKTI}/durum.md", "w", encoding="utf-8").write("\n".join(L) + "\n\nGozlem amaclidir, tavsiye degildir.\n")
    return 1 if any(r["hata"] for r in R) else 0


if __name__ == "__main__":
    sys.exit(main())
