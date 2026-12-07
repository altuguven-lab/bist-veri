"""
H10d-H10e: H10c'NIN ZAMANLAMA MI HISSE OZELLIGI MI OLDUGU - SALT OLCUM, TAVSIYE DEGILDIR.
Kurallar: ON_KAYIT_H10D.md (bu betikten ONCE main'e commit edilmis olmali; commit tarihi Asama 2'nin baslangicidir).
Girdi : data/yabanci_oran_arsiv.json, data/endeks_uyelik/donemsel.json, yfinance (h_testleri.panel_kur)
Cikti : data/h10d/sonuc.json, data/h10d/sonuc.md, data/h10d/olaylar.csv, data/h10d/deneme_kaydi.json
"""
import datetime
import json
import os
import subprocess

import numpy as np
import pandas as pd

from h_testleri import fiyat_cek, newey_west, panel_kur, sha256
from h10_yabanci_olay import giris_idx, liste_oku, uyelik_bul

ON_KAYIT = "ON_KAYIT_H10D.md"
CIKTI = "data/h10d"
H = 10
KONTROL_KAYMA = (63, 126)
MOM_GUN = 63
ESLESME = 3
MALIYET = 0.25
OOS_BAS = "2024-01-01"
T_ESIK, T_ZAYIF, T_ILERI = 2.58, 1.65, 1.65
MIN_GUN, MIN_GUN_ILERI, MIN_KIYAS = 200, 60, 30
POZITIF_EK = 3.0
ZAYIF_ESLESME = 0.5
TAVAN = 9.5


def onay_satiri_var(metin):
    """03.12 (paket72): yalniz satir BASINDA "**Durum:** ONAYLANDI" varsa onaylidir (TASLAK satirindaki
    `**Durum:** ONAYLANDI` aciklamasi sayilmaz; is akisindaki grep '^\\*\\*Durum:\\*\\* ONAYLANDI' ile ayni kural)."""
    return any(l.startswith("**Durum:** ONAYLANDI") for l in metin.splitlines())


def kayit_tarihi():
    """On kayitta satir basinda "**Durum:** ONAYLANDI" bulunan ILK commit'in tarihi (baglayici donemin baslangici).
    03.12 (paket72) duzeltmesi: eski surum `git log -S` kullaniyordu; TASLAK satiri da bu metni (ters tirnak icinde)
    icerdigi icin dosyanin olusturuldugu commit'i buluyordu (02.12) ve onay yokken bile tarih donuyordu.
    Bulunamazsa None -> ileri donem hesaplanmaz. fetch-depth: 0 gerekir."""
    try:
        satirlar = subprocess.run(["git", "log", "--reverse", "--format=%H %cs", "--", ON_KAYIT],
                                  capture_output=True, text=True, timeout=30).stdout.split("\n")
        for satir in satirlar:
            if not satir.strip():
                continue
            h, tarih = satir.split()
            icerik = subprocess.run(["git", "show", f"{h}:{ON_KAYIT}"], capture_output=True, text=True, timeout=20).stdout
            if onay_satiri_var(icerik):
                return tarih
        return None
    except Exception:
        return None


def paneller(C, O):
    """Satir = giris gunu indeksi. Getiri: giris acilisindan h. gun kapanisina (%)."""
    ret = (C.shift(-(H - 1)) / O - 1) * 100
    ret = ret.where(O > 0)
    mom = C.shift(1) / C.shift(MOM_GUN + 1) - 1
    vol = C.pct_change(fill_method=None).rolling(MOM_GUN, min_periods=40).std().shift(1)
    return ret, mom, vol


def kiyas_getiri(ret, i, uyeler):
    if i < 0 or i >= len(ret):
        return None
    v = ret.iloc[i][[s for s in uyeler if s in ret.columns]].dropna()
    return float(v.mean()) if len(v) >= MIN_KIYAS else None


def olaylar(kay, uyelik, kd, C, O, takvim, ek=0.0):
    ret, mom, vol = paneller(C, O)
    havuz_tum = [s for s in C.columns if s not in kd]
    gun, satir = [], []
    for k in kay:
        i0 = giris_idx(takvim, k["tarih"], k.get("yayin_utc"))
        if i0 is None or i0 < max(KONTROL_KAYMA) + 1:
            continue
        surekli = [s for s, _ in k["surekli_artan"] if s not in kd]
        olay = {s for g in ("artan", "azalan", "surekli_artan") for s, _ in k[g]}
        kiyas = [s for s in uyelik_bul(uyelik, k["tarih"]) if s not in olay and s not in kd]
        k0 = kiyas_getiri(ret, i0, kiyas)
        kk = {d: kiyas_getiri(ret, i0 - d, kiyas) for d in KONTROL_KAYMA}
        # eslestirme havuzu: o gun olay listesinde olmayan, iki ozelligi ve getirisi tanimli hisseler
        r_i0, m_i0, v_i0 = ret.iloc[i0], mom.iloc[i0], vol.iloc[i0]
        havuz = [s for s in havuz_tum if s not in olay and np.isfinite(r_i0.get(s, np.nan))
                 and np.isfinite(m_i0.get(s, np.nan)) and np.isfinite(v_i0.get(s, np.nan))]
        if len(havuz) >= 10:
            mh, vh = m_i0[havuz], v_i0[havuz]
            mz = lambda x: (x - mh.mean()) / (mh.std() or 1)
            vz = lambda x: (x - vh.mean()) / (vh.std() or 1)
            havuz_z = pd.DataFrame({"m": mz(mh), "v": vz(vh)})
        else:
            havuz_z = None
        d_vals, e_vals = [], []
        for s in surekli:
            r0 = r_i0.get(s, np.nan)
            if not np.isfinite(r0):
                continue
            r0 = float(r0) + ek
            onceki = C[s].iat[i0 - 1] if s in C.columns else np.nan
            acilis = O[s].iat[i0] if s in O.columns else np.nan
            sat = {"tarih": k["tarih"], "kod": s, "getiri": round(r0, 3),
                   "tavan_suphe": bool(np.isfinite(onceki) and np.isfinite(acilis) and onceki > 0
                                       and (acilis / onceki - 1) * 100 > TAVAN)}
            # H10d: ayni hissenin gecmis iki penceresi
            if k0 is not None:
                gecmis = [ret.iloc[i0 - d].get(s, np.nan) - kk[d] for d in KONTROL_KAYMA
                          if kk[d] is not None and np.isfinite(ret.iloc[i0 - d].get(s, np.nan))]
                if gecmis:
                    sat["h10d"] = (r0 - k0) - float(np.mean(gecmis))
                    d_vals.append(sat["h10d"])
            # H10e: momentum + oynaklik eslestirmesi
            if havuz_z is not None and np.isfinite(m_i0.get(s, np.nan)) and np.isfinite(v_i0.get(s, np.nan)):
                hz = np.array([float(mz(m_i0[s])), float(vz(v_i0[s]))])
                mesafe = np.sqrt(((havuz_z.values - hz) ** 2).sum(axis=1))
                en_yakin = havuz_z.index[np.argsort(mesafe)[:ESLESME]]
                sat["h10e"] = r0 - float(r_i0[en_yakin].mean())
                sat["eslesme_z_fark"] = float(np.abs(havuz_z.loc[en_yakin].values - hz).mean())
                sat["esler"] = ",".join(en_yakin)
                e_vals.append(sat["h10e"])
            satir.append(sat)
        gun.append({"tarih": k["tarih"], "h10d": float(np.mean(d_vals)) if d_vals else None,
                    "h10e": float(np.mean(e_vals)) if e_vals else None})
    return pd.DataFrame(gun), pd.DataFrame(satir)


def ozet(seri, tarih):
    x = pd.Series(seri.values, index=tarih.values).dropna()
    nw = newey_west(list(x.values), H) or {"n": len(x), "ort": None, "t": None}
    ois, oos = x[x.index < OOS_BAS], x[x.index >= OOS_BAS]
    return {"n": nw["n"], "ort": nw["ort"], "t": nw["t"],
            "is_n": len(ois), "is_ort": round(float(ois.mean()), 3) if len(ois) else None,
            "oos_n": len(oos), "oos_ort": round(float(oos.mean()), 3) if len(oos) else None,
            "yillar": x.groupby(x.index.str[:4]).mean().round(3).to_dict()}


def hukum1(o):
    if o["n"] < MIN_GUN or o["t"] is None:
        return "VERI_YETERSIZ"
    if o["t"] < -T_ESIK:
        return "TERS"
    if o["t"] > T_ESIK and o["ort"] > 0 and (o["oos_ort"] or 0) > 0:
        return "GECTI"
    if o["t"] > T_ZAYIF and o["ort"] > 0:
        return "ZAYIF"
    return "KENAR_YOK"


def testler(G):
    out = {}
    for ad in ("h10d", "h10e"):
        o = ozet(G[ad], G["tarih"])
        out[ad.upper().replace("H10", "H10")] = {**o, "hukum": hukum1(o)}
    f = ozet(G["h10e"] - MALIYET, G["tarih"])
    out["H10F"] = {**f, "hukum": "BILGI"}
    return out


def asama2(G, bas, acik=True):
    """03.12 (paket73): on kayit "Asama 2 yalniz Asama 1'de H10d VE H10e en az ZAYIF ise baslar". acik=False iken
    hukum BASLATILMADI'dir; rakamlar yalniz bilgi olarak raporlanir (eski surum her durumda GECTI/KENAR_YOK yazabiliyordu)."""
    if not bas:
        return {"durum": "KAYIT_TARIHI_YOK", "not": "ON_KAYIT git gecmisinde bulunamadi (fetch-depth 0 gerekir)"}
    x = G[G["tarih"] > bas]
    e = ozet(x["h10e"], x["tarih"])
    f = ozet(x["h10e"] - MALIYET, x["tarih"])
    if e["n"] < MIN_GUN_ILERI or e["t"] is None:
        h = "BEKLIYOR"
    elif e["ort"] > 0 and e["t"] > T_ILERI and (f["ort"] or 0) > 0:
        h = "GECTI"
    else:
        h = "KENAR_YOK"
    if not acik:
        return {"baslangic": bas, "gun": e["n"], "gerekli_gun": MIN_GUN_ILERI, "H10e": e, "H10f": f,
                "hukum": "BASLATILMADI", "bilgi_hukum": h,
                "not": "Asama 1'de H10d ve H10e ikisi birden en az ZAYIF degil; on kayit geregi Asama 2 baslatilmadi."}
    return {"baslangic": bas, "gun": e["n"], "gerekli_gun": MIN_GUN_ILERI, "H10e": e, "H10f": f, "hukum": h}


def main():
    os.makedirs(CIKTI, exist_ok=True)
    sha = sha256(ON_KAYIT)
    if not sha:
        raise SystemExit(f"{ON_KAYIT} yok")
    kay = sorted((k for k in json.load(open("data/yabanci_oran_arsiv.json", encoding="utf-8"))["kayitlar"]
                  if k.get("ayristi") and k.get("tarih")), key=lambda k: k["tarih"])
    uyelik = json.load(open("data/endeks_uyelik/donemsel.json", encoding="utf-8"))["uyelik"]
    kd = liste_oku("config/kapsam_disi.txt")
    semboller = sorted({s for k in kay for g in ("artan", "azalan", "surekli_artan") for s, _ in k[g]} |
                       {s for v in uyelik.values() for s in v.get("XU100", [])})
    xu, _ = fiyat_cek("XU100")
    takvim = xu.index
    C, O, _, hata = panel_kur([s for s in semboller if s not in kd], {}, adj=False)
    C, O = C.reindex(takvim), O.reindex(takvim)

    G, S = olaylar(kay, uyelik, kd, C, O, takvim)
    S.to_csv(f"{CIKTI}/olaylar.csv", index=False)
    ana = testler(G)
    Gp, _ = olaylar(kay, uyelik, kd, C, O, takvim, ek=POZITIF_EK)
    pozitif = {k: v["hukum"] for k, v in testler(Gp).items() if k in ("H10D", "H10E")}
    zfark = float(S["eslesme_z_fark"].mean()) if "eslesme_z_fark" in S else None
    if zfark is not None and zfark > ZAYIF_ESLESME:
        ana["H10E"]["not"] = "eslestirme zayif"
    yorum = ("HISSE_OZELLIGI: H10c kenari zamanlamadan gelmiyor; 'rapor gunu al' kurali gecerli sayilmaz"
             if all(ana[k]["hukum"] in ("KENAR_YOK", "TERS") for k in ("H10D", "H10E"))
             else "ASAMA2_ACIK" if all(ana[k]["hukum"] in ("GECTI", "ZAYIF") for k in ("H10D", "H10E"))
             else "KARISIK: Asama 2 baslatilmaz (iki testin ikisi de en az ZAYIF olmali)")
    ileri = asama2(G, kayit_tarihi(), acik=(yorum == "ASAMA2_ACIK"))
    out = {"uretim_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "on_kayit_sha256": sha,
           "git_sha": os.environ.get("GITHUB_SHA"), "gun_sayisi": len(G), "asama1": ana, "asama1_yorum": yorum,
           "asama2": ileri, "pozitif_kontrol": pozitif,
           "eslesme_ortalama_z_fark": round(zfark, 3) if zfark is not None else None,
           "kapsama": {"olay": len(S), "h10d": int(S["h10d"].notna().sum()) if "h10d" in S else 0,
                       "h10e": int(S["h10e"].notna().sum()) if "h10e" in S else 0,
                       "tavan_suphe": int(S["tavan_suphe"].sum()) if len(S) else 0},
           "en_buyuk_5_katki": (S.dropna(subset=["h10e"]).assign(m=lambda d: d.h10e.abs()).sort_values("m", ascending=False)
                                .head(5)[["tarih", "kod", "h10e"]].round(2).to_dict("records") if "h10e" in S else []),
           "fiyat_hatasi_sayisi": len(hata)}
    import sonuc_meta as sm      # 04.12 (paket80)
    out["meta"] = sm.meta_guvenli(aile="H10D", evren="yabanci payi yayin evreni", islem="olay gunu sonrasi kapanis",
                                  maliyet="gidis-donus %0,25 (ON_KAYIT_H10D)")
    json.dump(out, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    kyol = f"{CIKTI}/deneme_kaydi.json"
    kayit = json.load(open(kyol, encoding="utf-8")) if os.path.exists(kyol) else {"denemeler": []}
    kayit["denemeler"].append({"zaman_utc": out["uretim_utc"], "on_kayit_sha256": sha, "git_sha": out["git_sha"],
                               "asama1": {k: v["hukum"] for k, v in ana.items()}, "asama2": ileri.get("hukum")})
    json.dump(kayit, open(kyol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ad = {"H10D": "olay sonrasi − ayni hissenin gecmisi", "H10E": "olay − momentum/oynaklik esleri",
          "H10F": "H10E − %0,25 maliyet (bilgi)"}
    L = ["# H10d–H10e: H10c zamanlama mi, hisse ozelligi mi", "",
         f"Uretim {out['uretim_utc'][:16]} UTC | on kayit `{sha[:16]}` | deneme no {len(kayit['denemeler'])} | gun {len(G)}", "",
         "Salt olcum, tavsiye degildir. Kurallar ON_KAYIT_H10D.md'de. Asama 1 gecmis veride YENIDEN ANALIZDIR (veri daha once goruldu).", "",
         "## Asama 1 (h = 10)", "", "| Test | Gun | Ort % | t (NW) | IS ort (n) | OOS ort (n) | Hukum |", "|---|---|---|---|---|---|---|"]
    for k, v in ana.items():
        L.append(f"| {k} {ad[k]} | {v['n']} | {v['ort']} | {v['t']} | {v['is_ort']} ({v['is_n']}) | {v['oos_ort']} ({v['oos_n']}) | "
                 f"**{v['hukum']}**{' (' + v['not'] + ')' if v.get('not') else ''} |")
    L += ["", f"**Yorum:** {yorum}", "", "## Asama 2 (ileri donem, baglayici)", "", f"- {json.dumps(ileri, ensure_ascii=False)}", "",
          "## Kontroller", "", f"- Pozitif kontrol (+%3): {pozitif}", f"- Eslesme ortalama |z| farki: {out['eslesme_ortalama_z_fark']}",
          f"- Kapsama: {out['kapsama']} | fiyat hatasi {len(hata)}",
          "- Yillar: " + "; ".join(f"{k} {v['yillar']}" for k, v in ana.items()),
          f"- En buyuk 5 katki (H10E): {out['en_buyuk_5_katki']}"]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
    try:                                   # 07.12 (paket85): kesif duyarliligi (hukme girmez)
        import h10d_duyarlilik
        h10d_duyarlilik.main()
    except Exception as e:
        print(f"UYARI: h10d duyarlilik: {e}")
