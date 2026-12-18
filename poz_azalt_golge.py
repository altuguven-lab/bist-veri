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
paket171b (17.12): ON_KAYIT_POZ_AZALT ONAYLANDI 17.12.2026. Hukum yalniz ileri donemde (portfoy kiyasi kayit tarihinden), olay gunune gore
ILK 40 olayla bir kez; ilk 40'in hepsinin koru kuralindaki pozisyonu kapanmadan hukum yazilmaz (kume sonradan degismez). Ilk sonlandiran
hukum data/portfoy_kiyas/poz_azalt_hukum.json'a bir kez yazilir.
Olculenler: toplam getiri, en buyuk dusus, en kotu 5 islemin ortalamasi (kuyruk), olay duzeyinde 'koru - cik' (POZ_AZALT sonrasi tutmanin
getirisi), cik kuralinda 10 seans icinde ayni hisseye yeniden giris sayisi ve fiyat farki (yeniden giris maliyeti), T4a olayi (TRALT 15.12).
"""
import json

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


N_HUKUM, T_ESIK, DUSUS_TOLERANS = 40, 2.0, 2.0
SONLANDIRAN = ("KORU_LEHINE", "CIK_LEHINE", "FARK_GOSTERILEMEDI")


def gun_t(olaylar):
    g = {}
    for o in olaylar:
        g.setdefault(o["gun"], []).append(o["koru_eksi_cik_pct"])
    x = np.array([np.mean(v) for v in g.values()])
    return round(float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))), 2) if len(x) >= 3 and x.std(ddof=1) > 0 else None


def hukum(t, navs, onayli):
    """ON_KAYIT_POZ_AZALT 5. madde. t: tablo() ciktisi (ileri donem). navs: {kural: NAV serisi (tarih indeksli)}."""
    if not onayli:
        return {"hukum": "BILGI (on kayit onaysiz)"}
    tum = sorted(set(t.get("_tum_olaylar") or []))
    tam = {(o["gun"], o["sembol"]): o for o in t.get("olaylar") or []}
    if len(tum) < N_HUKUM:
        return {"hukum": "BEKLIYOR", "olay": len(tum), "gereken": N_HUKUM}
    ilk = tum[:N_HUKUM]
    eksik = [k for k in ilk if k not in tam]
    if eksik:
        return {"hukum": "BEKLIYOR", "olay": len(tum), "gereken": N_HUKUM, "kapanmamis": len(eksik)}
    oo = [tam[k] for k in ilk]
    ort = float(np.mean([o["koru_eksi_cik_pct"] for o in oo]))
    tt = gun_t(oo)
    kesim = max(max(o["koru_cikis"], o["cik_cikis"]) for o in oo)
    dd = {k: _maks_dusus(v[v.index <= pd.Timestamp(kesim)].values) for k, v in navs.items() if k in ("cik", "koru")}
    if ort > 0 and (tt or 0) >= T_ESIK and dd["koru"] >= dd["cik"] - DUSUS_TOLERANS:
        h = "KORU_LEHINE"
    elif ort < 0 and (tt or 0) <= -T_ESIK:
        h = "CIK_LEHINE"
    else:
        h = "FARK_GOSTERILEMEDI"
    return {"hukum": h, "olay": N_HUKUM, "ort_koru_eksi_cik_pct": round(ort, 3), "gun_t": tt, "veri_kesimi": kesim,
            "maks_dusus_pct": dd, "karar_kumesi": [f"{g}|{s}" for g, s in ilk]}


def sabitle(h, yol):
    """Ilk sonlandiran hukum sabittir; sonraki calismalarda guncel olcum yalniz bilgi olarak kalir."""
    import json
    import os
    try:
        e = json.load(open(yol, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        e = None
    if e and e.get("hukum") in SONLANDIRAN:
        return dict(e, guncel_bilgi=h.get("hukum"), sabit=True)
    if h.get("hukum") in SONLANDIRAN:
        import datetime as _dt
        h = dict(h, hukum_ilk_utc=_dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"))
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        json.dump(h, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return h


def tablo(pk, alarm, C, O, takvim, gf, bas, son, sektor):
    sonuc, isl, olay, navs = {}, {}, {}, {}
    for kural in KURALLAR:
        ol = []
        nav, i_ = pk.p2(alarm, C, O, takvim, gf, bas, son, sektor, False, poz_azalt=kural, olaylar=ol)
        isl[kural], olay[kural], navs[kural] = i_, ol, nav
        v = np.asarray(nav, float)
        sonuc[kural] = {"toplam_pct": round(float(v[-1] / v[0] - 1) * 100, 3), "maks_dusus_pct": _maks_dusus(v),
                        "en_kotu5_ort_pct": _kuyruk(i_), "islem": int(len(i_)), "poz_azalt_olay": len(set(ol))}
    of = olay_farki(olay["cik"], isl["cik"], isl["koru"]) if len(isl["cik"]) and len(isl["koru"]) else []
    t4a = next((o for o in of if (o["gun"], o["sembol"]) == T4A), None)
    return {"seans": son - bas, "kurallar": sonuc, "olaylar": of,
            "koru_eksi_cik_ort_pct": round(float(np.mean([o["koru_eksi_cik_pct"] for o in of])), 3) if of else None,
            "koru_eksi_cik_isabet": round(float(np.mean([o["koru_eksi_cik_pct"] > 0 for o in of])), 3) if of else None,
            "yeniden_giris_cik": yeniden_giris(isl["cik"], takvim), "t4a": t4a or "donemde yok ya da P2a pozisyonu degil",
            "_tum_olaylar": sorted(set(olay["cik"])), "_navs": navs}


def md(t, baslik):
    L = [f"### POZ_AZALT golge: koru / yari / cik ({baslik}; ON_KAYIT_POZ_AZALT)", "",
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
    if t.get("hukum"):
        hk = t["hukum"]
        L += [f"**Hukum (ileri, ilk {N_HUKUM} olay): {hk.get('hukum')}** "
              + json.dumps({k: v for k, v in hk.items() if k not in ("hukum", "karar_kumesi")}, ensure_ascii=False), ""]
    L += ["Hukum yalniz ileri donemde, ilk 40 olayla bir kez (ON_KAYIT_POZ_AZALT); Pine degisikligi ayrica karar ister. "
          "Gozlem amaclidir, tavsiye degildir.", ""]
    return L
