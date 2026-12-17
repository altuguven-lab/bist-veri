#!/usr/bin/env python3
"""
POZ_AZALT GOLGE KARSILASTIRMASI (17.12.2026, paket171; dis degerlendirme 17.12). BILGI; on kayit ON_KAYIT_POZ_AZALT.md (TASLAK).
Pine'a dokunmaz, emir uretmez. Gozlem amaclidir, tavsiye degildir.

Cikis bilancosunda POZ_AZALT (39 olay, 19 gun) XU100'e gore maliyetli net T+1 -1,08, T+3 -2,06 puan: kisa vadede kacirilan toparlanma
onlenen kayiptan agir basmis. Ancak olaylar GERCEK POZISYON sartiyla secilmedi. Burada yalniz P2a'nin TUTTUGU pozisyonlardaki POZ_AZALT'lar
uc kuralla karsilastirilir (diger her sey ayni; P2a motoru, ayni fiyat, ayni maliyet):
  cik  : mevcut kural - ertesi acilista tam cikis
  yari : ertesi acilista pozisyonun yarisi satilir (pozisyon basina ilk POZ_AZALT; sonrakiler yok sayilir)
  koru : POZ_AZALT yok sayilir (pozisyon zaman stopu ya da diger cikis alarmina kadar tutulur)
Olculenler: toplam getiri, en buyuk dusus, en kotu 5 islemin ortalamasi (kuyruk), olay duzeyinde 'koru - cik' (POZ_AZALT sonrasi tutmanin
getirisi), cik kuralinda 10 seans icinde ayni hisseye yeniden giris sayisi ve fiyat farki (yeniden giris maliyeti), T4a olayi (TRALT 15.12).
"""
import numpy as np
import pandas as pd

KURALLAR = ("cik", "yari", "koru")
T4A = ("2026-12-15", "TRALT")
YENIDEN_GIRIS_SEANS = 10


def _maks_dusus(nav):
    v = np.asarray(nav, float)
    tepe = np.maximum.accumulate(v)
    return round(float(((v / tepe) - 1).min()) * 100, 3)


def _kuyruk(isl, k=5):
    if isl is None or not len(isl):
        return None
    g = sorted(isl["getiri_pct"].astype(float))
    return round(float(np.mean(g[:k])), 3)


def olay_farki(olaylar, isl_cik, isl_koru):
    """Her POZ_AZALT olayi icin: cik kuralinda gerceklesen cikis fiyati ve koru kuralinda ayni pozisyonun sonraki cikis fiyati."""
    out = []
    for gun, sembol in sorted(set(olaylar)):
        c = isl_cik[(isl_cik["sembol"] == sembol) & (isl_cik["cikis_sinyali"] == "POZ_AZALT") & (isl_cik["cikis"] > gun)]
        k = isl_koru[(isl_koru["sembol"] == sembol) & (isl_koru["giris"] <= gun) & (isl_koru["cikis"] > gun)]
        if not len(c) or not len(k):
            continue
        c, k = c.sort_values("cikis").iloc[0], k.sort_values("cikis").iloc[0]
        out.append({"gun": gun, "sembol": sembol, "cik_cikis": c["cikis"], "cik_fiyat": float(c["cikis_fiyat"]),
                    "koru_cikis": k["cikis"], "koru_fiyat": float(k["cikis_fiyat"]), "koru_neden": k["neden"],
                    "koru_eksi_cik_pct": round((float(k["cikis_fiyat"]) / float(c["cikis_fiyat"]) - 1) * 100, 3)})
    return out


def yeniden_giris(isl, takvim):
    """cik kuralinda POZ_AZALT cikisindan sonra 10 seans icinde ayni hisseye yeni giris: sayi ve fiyat farki (yeni giris / cikis - 1)."""
    if isl is None or not len(isl):
        return {"sayi": 0, "ort_fiyat_farki_pct": None}
    sira = {str(d.date()): n for n, d in enumerate(takvim)}
    farklar = []
    for _, r in isl[isl["cikis_sinyali"] == "POZ_AZALT"].iterrows():
        sonra = isl[(isl["sembol"] == r["sembol"]) & (isl["giris"] >= r["cikis"])]
        sonra = sonra[[0 <= sira.get(g, 10 ** 9) - sira.get(r["cikis"], 0) <= YENIDEN_GIRIS_SEANS for g in sonra["giris"]]]
        if len(sonra):
            farklar.append(float(sonra.sort_values("giris").iloc[0]["giris_fiyat"]) / float(r["cikis_fiyat"]) - 1)
    return {"sayi": len(farklar), "ort_fiyat_farki_pct": round(float(np.mean(farklar)) * 100, 3) if farklar else None}


def tablo(pk, alarm, C, O, takvim, gf, bas, son, sektor):
    sonuc, isl, olay = {}, {}, {}
    for kural in KURALLAR:
        ol = []
        nav, i_ = pk.p2(alarm, C, O, takvim, gf, bas, son, sektor, False, poz_azalt=kural, olaylar=ol)
        isl[kural], olay[kural] = i_, ol
        v = np.asarray(nav, float)
        sonuc[kural] = {"toplam_pct": round(float(v[-1] / v[0] - 1) * 100, 3), "maks_dusus_pct": _maks_dusus(v),
                        "en_kotu5_ort_pct": _kuyruk(i_), "islem": int(len(i_)), "poz_azalt_olay": len(set(ol))}
    of = olay_farki(olay["cik"], isl["cik"], isl["koru"]) if len(isl["cik"]) and len(isl["koru"]) else []
    t4a = next((o for o in of if (o["gun"], o["sembol"]) == T4A), None)
    return {"seans": son - bas, "kurallar": sonuc, "olaylar": of,
            "koru_eksi_cik_ort_pct": round(float(np.mean([o["koru_eksi_cik_pct"] for o in of])), 3) if of else None,
            "koru_eksi_cik_isabet": round(float(np.mean([o["koru_eksi_cik_pct"] > 0 for o in of])), 3) if of else None,
            "yeniden_giris_cik": yeniden_giris(isl["cik"], takvim), "t4a": t4a or "donemde yok ya da P2a pozisyonu degil"}


def md(t, baslik):
    L = [f"### POZ_AZALT golge: koru / yari / cik ({baslik}; bilgi, ON_KAYIT_POZ_AZALT TASLAK)", "",
         f"Seans {t['seans']}. Yalniz P2a'nin tuttugu pozisyonlardaki POZ_AZALT olaylari; diger her sey ayni.", "",
         "| Kural | Toplam % | En buyuk dusus % | En kotu 5 islem ort. % | Islem | POZ_AZALT olayi |", "|---|---|---|---|---|---|"]
    L += [f"| {k} | {v['toplam_pct']} | {v['maks_dusus_pct']} | {v['en_kotu5_ort_pct']} | {v['islem']} | {v['poz_azalt_olay']} |"
          for k, v in t["kurallar"].items()]
    yg = t["yeniden_giris_cik"]
    L += ["", f"Olay duzeyinde 'koru - cik' (POZ_AZALT sonrasi tutmanin brut getirisi): ortalama {t['koru_eksi_cik_ort_pct']}%, "
          f"pozitif oran {t['koru_eksi_cik_isabet']} ({len(t['olaylar'])} olay). Cik kuralinda 10 seans icinde yeniden giris: {yg['sayi']} "
          f"(yeni giris fiyati / cikis fiyati ort. {yg['ort_fiyat_farki_pct']}%). T4a (TRALT 15.12): {t['t4a']}.", ""]
    if t["olaylar"]:
        L += ["| Gun | Hisse | Cik: cikis | Koru: cikis (neden) | Koru - cik % |", "|---|---|---|---|---|"]
        L += [f"| {o['gun']} | {o['sembol']} | {o['cik_cikis']} @ {round(o['cik_fiyat'], 2)} | {o['koru_cikis']} @ {round(o['koru_fiyat'], 2)} "
              f"({o['koru_neden']}) | {o['koru_eksi_cik_pct']} |" for o in sorted(t["olaylar"], key=lambda o: o["koru_eksi_cik_pct"])[:15]]
        L += [""]
    L += ["Az olayla sonuc cok oynaktir; hukum yalniz on kayit onaylanirsa ileri donemde verilir. Gozlem amaclidir, tavsiye degildir.", ""]
    return L
