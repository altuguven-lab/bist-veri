#!/usr/bin/env python3
"""
PINE POLITIKASI GOLGE DEFTERI (18.12.2026, paket183; dis kurul 18.12 madde 5). On kayit: ON_KAYIT_PINE_POLITIKA.md (onaysizken BILGI).
Gozlem amaclidir, tavsiye degildir; emir uretmez, portfoy agirligini degistirmez.

Soru (FTA deneyinden farkli): FTA, Pine alarminin (A) BILGI degerini ayni gun, ayni aday sayisiyla olcer. Bu defter, A'yi PORTFOY
KURALI yapmanin sonucunu olcer:
  Z (Pine teyidi zorunlu): uygun F+T+A hisseleri, RS20 sirasi, ilk 3; yoksa o gunun dilimi NAKIT.
  S (Pine sadece siralama destegi): uygun F+T hisseleri; once A=1 olanlar, sonra RS20 (esitlikte kod), ilk 3; yoksa NAKIT.
  (Uygun = SPK ve celiski vetosu yok; aday tablosunun gunluk kaydi, d kapanisinda yazilir.)
Portfoy: takvim-zaman, 10 dilim. Her karar gununun kohortu sermayenin 1/10'u ile d+1 acilista girer, d+10 kapanista cikar; dilim
  bossa (aday yok, kayit yok, gec yayin) NAKIT: TCMB 1 hafta repo (data/tcmb_faiz_tablolari.json) gunluk tahakkuk. Kohort ici esit agirlik
  (gunluk yeniden dengeleme yaklasimi). Maliyet: giris ve cikista %0,125 (gidis-donus %0,25; aday tablosuyla ayni). Eksik fiyatli hisse
  o gun %0 sayilir ve 'eksik_fiyat' sayacina yazilir.
Birincil olcu: gunluk getiri farki D = r_S - r_Z (net). Hukum ilk 120 AKTIF gunde (10 dilimin hepsi baslangictan sonraki karar
  gunlerinden) bir kez: NW t (gecikme 9) >= 2 SIRALAMA_DESTEGI_LEHINE; <= -2 PINE_ZORUNLU_LEHINE; aksi FARK_GOSTERILEMEDI.
  data/pine_politika/resmi_hukum.json bir kez yazilir.
Bilgi (hukmu degistirmez): islem sayisi, devir, nakit gun orani, Z'nin nakitte oldugu gunlerde S kohortlarinin net getirisi (kacirilan
  firsat), brut ve net toplam, azami dusus, en kotu 10 gunluk donem, maliyet stresi (gidis-donus %0,50 ve %1,00).
Cikti: data/pine_politika/sonuc.json, sonuc.md, resmi_hukum.json (bir kez)
"""
import datetime as dt
import glob
import json
import os
import sys

import numpy as np

KOK = "data/pine_politika"
ON_KAYIT = "ON_KAYIT_PINE_POLITIKA.md"
RESMI = f"{KOK}/resmi_hukum.json"
H, K_MAKS, DILIM, GEREKEN, MALIYET_TEK = 10, 3, 10, 120, 0.125
KURAL_SURUM = "ON_KAYIT_PINE_POLITIKA (18.12.2026, paket183)"


def oku(yol, vars=None):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return vars


def uygun(r):
    return "SPK" not in r.get("neden", []) and not r.get("C")


def politikalar(k):
    """(Z secimi, S secimi). Ikisi de karar aninda bilinenle (gunluk kayit)."""
    s = [r for r in k.get("satirlar", []) if uygun(r) and r.get("F") and r.get("T")]
    sira = lambda r: (-(r.get("rs20_puan") or 0), r["kod"])            # noqa: E731
    z = [r["kod"] for r in sorted([r for r in s if r.get("A")], key=sira)][:K_MAKS]
    sp = [r["kod"] for r in sorted(s, key=lambda r: (0 if r.get("A") else 1,) + sira(r))][:K_MAKS]
    return z, sp


def nakit_orani(yol="data/tcmb_faiz_tablolari.json"):
    d = oku(yol, {}) or {}
    try:
        v = d["sayfalar"]["bir_hafta_repo"]["ozet"]["son"]["borc_verme"]
        return float(v), d["sayfalar"]["bir_hafta_repo"]["ozet"]["son"].get("tarih")
    except Exception:                                                  # noqa: BLE001
        return None, None


def kohort_gunluk(seri, gunler, i, kodlar, sayac, maliyet_tek=MALIYET_TEK):
    """Karar gunu i kohortunun d+1..d+10 gunluk net getirileri (%). Esit agirlik; eksik fiyat %0."""
    out = []
    for j in range(i + 1, min(i + H, len(gunler) - 1) + 1):           # mevcut gunlere kadar (cikis gelecekteyse kismi)
        g, gp = gunler[j], gunler[j - 1]
        v = []
        for kod in kodlar:
            if kod not in seri[g] or (j > i + 1 and kod not in seri[gp]):
                sayac["eksik_fiyat"] = sayac.get("eksik_fiyat", 0) + 1
                v.append(0.0)
                continue
            if j == i + 1:
                ac = seri[g][kod][0]
                v.append((seri[g][kod][3] / ac - 1) * 100 if ac > 0 else 0.0)
            else:
                v.append((seri[g][kod][3] / seri[gp][kod][3] - 1) * 100)
        r = float(np.mean(v))
        if j == i + 1:
            r -= maliyet_tek
        if j == i + H:
            r -= maliyet_tek
        out.append(r)
    return out


def portfoy(kayit, seri, bas, yz=None, nakit_yillik=None, maliyet_tek=MALIYET_TEK, sayac=None):
    """{politika: [(gun, getiri_pct, aktif)]}, kohort bilgisi. aktif: 10 dilimin karar gunleri >= bas."""
    import aday_tablosu as A
    gunler = list(seri)
    sayac = sayac if sayac is not None else {}
    nakit = (nakit_yillik or 0.0) / 252                                 # islem gunu basina basit tahakkuk
    kohort = {"Z": {}, "S": {}}
    secim = {}
    for i, g in enumerate(gunler):
        k = kayit.get(g)
        if not k or k.get("durum") == "VERI_EKSIK" or (bas and g < bas):
            continue
        yd = A.yayin_kaniti(k, yz)                                    # paket195: ortak yayin kaydi
        if yd != "ZAMANINDA":
            anahtar = "gec_yayin" if yd == "GEC_YAYIN" else "yayin_kaniti_yok"
            sayac[anahtar] = sayac.get(anahtar, 0) + 1
            continue
        z, s = politikalar(k)
        secim[g] = {"Z": z, "S": s}
        for ad, kod in (("Z", z), ("S", s)):
            if kod and i + 1 < len(gunler):
                kohort[ad][i] = kohort_gunluk(seri, gunler, i, kod, sayac, maliyet_tek)
    out = {"Z": [], "S": []}
    i_bas = next((i for i, g in enumerate(gunler) if bas and g >= bas), None)
    for j in range(1, len(gunler)):
        dilimler = range(j - H, j)
        if j - H < 0:
            continue
        aktif = i_bas is not None and j - H >= i_bas                    # 10 dilimin hepsi baslangictan sonraki karar gunlerinden
        for ad in ("Z", "S"):
            r = 0.0
            for i in dilimler:
                kh = kohort[ad].get(i)
                r += kh[j - i - 1] if kh else nakit
            out[ad].append((gunler[j], r / DILIM, aktif))
    return out, secim


def portfoy_kontrol(kayit, seri, bas, yz=None, nakit_bul=None, maliyet_tek=MALIYET_TEK, sayac=None):
    """21.12 (paket195; dis inceleme 21.12 madde 3) KONTROL KOSUSU - YALNIZ BILGI, hukmu degistirmez. Ana kosudan farklar:
      (1) nakit: o gun bilinen 1 hafta repo orani (tarih bazli), takvim gunu/365; (2) eksik fiyat: o hisse o gun ortalamaya girmez
      ('islem_yapilamadi'); kohortun hic fiyati yoksa dilim o gun nakit; (3) gerceklesen devir: ayni dilimde biri cikip digeri girerken
      ortak hisseler satilip alinmaz -> giris/cikis maliyeti ortak olmayan pay kadar."""
    import aday_tablosu as A
    gunler = list(seri)
    sayac = sayac if sayac is not None else {}
    secim = {}
    for i, g in enumerate(gunler):
        k = kayit.get(g)
        if not k or k.get("durum") == "VERI_EKSIK" or (bas and g < bas):
            continue
        if A.yayin_kaniti(k, yz) != "ZAMANINDA":
            continue
        z, s_ = politikalar(k)
        secim[i] = {"Z": z, "S": s_}

    def ortak(a, b):
        return len(set(a) & set(b)) / len(a) if a and b else 0.0

    kohort = {"Z": {}, "S": {}}
    for i, sc in secim.items():
        for ad in ("Z", "S"):
            kod = sc[ad]
            if not kod or i + 1 >= len(gunler):
                continue
            onceki = (secim.get(i - DILIM) or {}).get(ad) or []
            sonraki = (secim.get(i + DILIM) or {}).get(ad) or []
            gm, cm = maliyet_tek * (1 - ortak(kod, onceki)), maliyet_tek * (1 - ortak(kod, sonraki))
            out = []
            for j in range(i + 1, min(i + H, len(gunler) - 1) + 1):
                g, gp = gunler[j], gunler[j - 1]
                v = []
                for k_ in kod:
                    if k_ not in seri[g] or (j > i + 1 and k_ not in seri[gp]) or (j == i + 1 and seri[g][k_][0] <= 0):
                        sayac["islem_yapilamadi"] = sayac.get("islem_yapilamadi", 0) + 1
                        continue
                    v.append((seri[g][k_][3] / seri[g][k_][0] - 1) * 100 if j == i + 1 else (seri[g][k_][3] / seri[gp][k_][3] - 1) * 100)
                r = float(np.mean(v)) if v else None
                if r is not None:
                    r -= (gm if j == i + 1 else 0) + (cm if j == i + H else 0)
                out.append(r)
            kohort[ad][i] = out
    sonuc = {"Z": [], "S": []}
    i_bas = next((i for i, g in enumerate(gunler) if bas and g >= bas), None)
    for j in range(1, len(gunler)):
        if j - H < 0:
            continue
        oran = (nakit_bul(gunler[j]) if nakit_bul else None) or 0.0
        nk = oran * (dt.date.fromisoformat(gunler[j]) - dt.date.fromisoformat(gunler[j - 1])).days / 365
        aktif = i_bas is not None and j - H >= i_bas
        for ad in ("Z", "S"):
            r = 0.0
            for i in range(j - H, j):
                kh = kohort[ad].get(i)
                x = kh[j - i - 1] if kh and j - i - 1 < len(kh) else None
                r += nk if x is None else x
            sonuc[ad].append((gunler[j], r / DILIM, aktif))
    return sonuc


def nw_t(x, lag=H - 1):
    x = np.asarray(x, float)
    n = len(x)
    if n < lag + 5:
        return None
    e = x - x.mean()
    var = (e @ e) / n + sum(2 * (1 - l / (lag + 1)) * (e[l:] @ e[:-l]) / n for l in range(1, lag + 1))
    return float(x.mean() / np.sqrt(var / n)) if var > 0 else None


def karar(t):
    if t is None:
        return "FARK_GOSTERILEMEDI"
    return "SIRALAMA_DESTEGI_LEHINE" if t >= 2 else ("PINE_ZORUNLU_LEHINE" if t <= -2 else "FARK_GOSTERILEMEDI")


def metrikler(seri_g):
    r = np.array([x[1] for x in seri_g], float)
    if not len(r):
        return {}
    nav = np.cumprod(1 + r / 100)
    dd = float((nav / np.maximum.accumulate(nav) - 1).min() * 100)
    w10 = [float((np.prod(1 + r[i:i + 10] / 100) - 1) * 100) for i in range(max(0, len(r) - 9))]
    return {"gun": len(r), "toplam_pct": round(float((nav[-1] - 1) * 100), 3), "azami_dusus_pct": round(dd, 3),
            "en_kotu_10g_pct": round(min(w10), 3) if w10 else None}


def resmi_hukum(D, gunler_aktif, onay, simdi, yol=None):
    yol = yol or RESMI
    var = oku(yol)
    if var:
        return var, False
    if not onay:
        return None, False
    if len(D) < GEREKEN:
        bitis = dt.date.fromisoformat(onay) + dt.timedelta(days=730)
        if simdi.date() <= bitis:
            return None, False
        k = {"hukum": "OLCULEMEDI", "aktif_gun": len(D), "son_tarih": bitis.isoformat(), "kural_surumu": KURAL_SURUM,
             "yazilma_utc": simdi.strftime("%Y-%m-%dT%H:%M")}
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        json.dump(k, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        return k, True
    x = D[:GEREKEN]
    t = nw_t(x)
    k = {"hukum": karar(t), "aktif_gun": GEREKEN, "ilk_gun": gunler_aktif[0], "son_gun": gunler_aktif[GEREKEN - 1],
         "ort_fark_pct": round(float(np.mean(x)), 5), "nw_t": None if t is None else round(t, 3), "kural_surumu": KURAL_SURUM,
         "on_kayit": onay, "seri": [round(v, 5) for v in x], "yazilma_utc": simdi.strftime("%Y-%m-%dT%H:%M"),
         "not": "Bir kez yazilir; sonraki gunler yalniz izleme."}
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    json.dump(k, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return k, True


def main():
    import aday_tablosu as A
    from arastirma_defteri import durum_onay_tarihi
    kayit = {os.path.basename(f)[:10]: json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(f"{A.CIKTI}/gunluk/*.json"))}
    seri = A.gunluk_seri()
    seri = {g: {k: (v[0], 0.0, 0.0, v[1], v[2]) for k, v in d.items()} for g, d in seri.items()}   # (acilis, -, -, kapanis, hacim)
    yz = A.yayin_zamanlari(sorted(kayit), bul=lambda p: None)
    onay = durum_onay_tarihi(ON_KAYIT)
    bas = onay or A.onay_tarihi()                                      # onaysizken bilgi: aday tablosu baslangicindan
    oran, oran_tarih = nakit_orani()
    sayac = {}
    pf, secim = portfoy(kayit, seri, bas, yz=yz, nakit_yillik=oran, sayac=sayac)
    stres = {m: portfoy(kayit, seri, bas, yz=yz, nakit_yillik=oran, maliyet_tek=m / 2)[0] for m in (0.5, 1.0)}
    aktif = [i for i, x in enumerate(pf["S"]) if x[2]]
    D = [pf["S"][i][1] - pf["Z"][i][1] for i in aktif]
    gun_aktif = [pf["S"][i][0] for i in aktif]
    simdi = dt.datetime.now(dt.timezone.utc)
    resmi, yeni = resmi_hukum(D, gun_aktif, onay, simdi)
    t = nw_t(D)
    try:                                                                # paket195: kontrol kosusu (bilgi)
        import golge_defter as GD
        sk = {}
        pk = portfoy_kontrol(kayit, seri, bas, yz=yz, nakit_bul=GD.repo_faizi(), sayac=sk)
        ak = [i for i, x in enumerate(pk["S"]) if x[2]]
        Dk = [pk["S"][i][1] - pk["Z"][i][1] for i in ak]
        tk = nw_t(Dk)
        kontrol = {"aktif_gun": len(Dk), "ort_fark_S_eksi_Z_pct": round(float(np.mean(Dk)), 5) if Dk else None,
                   "nw_t": None if tk is None else round(tk, 2), "metrik": {ad: metrikler([x for x in pk[ad] if x[2]]) for ad in ("Z", "S")},
                   "sayac": sk, "isaret_ayni": (None if not D or not Dk else (np.mean(D) > 0) == (np.mean(Dk) > 0))}
    except Exception as e:                                             # noqa: BLE001
        kontrol = {"hata": f"{type(e).__name__}: {str(e)[:100]}"}
    z_nakit = [g for g, s in secim.items() if not s["Z"]]
    kacirilan = [g for g in z_nakit if secim[g]["S"]]
    ozet = {"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "on_kayit": onay, "baslangic": bas, "aktif_gun": len(D), "gereken": GEREKEN,
            "ort_fark_S_eksi_Z_pct": round(float(np.mean(D)), 5) if D else None, "nw_t": None if t is None else round(t, 2),
            "hukum": resmi["hukum"] if resmi else ("BILGI (on kayit onaysiz)" if not onay else "BEKLIYOR"),
            "karar_gunu": len(secim), "z_nakit_gun": len(z_nakit), "kacirilan_firsat_gun": len(kacirilan),
            "islem_Z": sum(len(s["Z"]) for s in secim.values()), "islem_S": sum(len(s["S"]) for s in secim.values()),
            "ayni_secim_gun": sum(1 for s in secim.values() if s["Z"] == s["S"] and s["Z"]),
            "nakit_orani_yillik": oran, "nakit_orani_tarih": oran_tarih, "sayac": sayac,
            "metrik": {ad: metrikler([x for x in pf[ad] if x[2]]) for ad in ("Z", "S")},
            "stres_toplam_pct": {f"gidis_donus_{m}": {ad: metrikler([x for x in v[ad] if x[2]]).get("toplam_pct") for ad in ("Z", "S")}
                                 for m, v in stres.items()},
            "kural_surumu": KURAL_SURUM, "kontrol_kosusu": kontrol}
    os.makedirs(KOK, exist_ok=True)
    json.dump({"ozet": ozet, "secim": secim, "resmi": resmi}, open(f"{KOK}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Pine politikasi golge defteri: Z (Pine zorunlu) - S (Pine siralama destegi) (bilgi; tavsiye degildir)", "",
         f"Uretim {ozet['uretim_utc']} UTC | on kayit {onay or 'TASLAK'} | baslangic {bas} | aktif gun {len(D)}/{GEREKEN} | "
         f"ort. S-Z {ozet['ort_fark_S_eksi_Z_pct']} puan/gun | NW t {ozet['nw_t']} | **{ozet['hukum']}**", "",
         f"Karar gunu {len(secim)}: Z nakitte {len(z_nakit)} gun (bunlarin {len(kacirilan)}'inde S yatirim yapti = kacirilan firsat gunu); "
         f"ayni secim {ozet['ayni_secim_gun']} gun. Islem (kohort-hisse): Z {ozet['islem_Z']}, S {ozet['islem_S']}. "
         f"Nakit: TCMB 1 hafta repo %{oran} ({oran_tarih}). Eksik fiyat {sayac.get('eksik_fiyat', 0)}, gec yayin {sayac.get('gec_yayin', 0)}.", "",
         "| Politika | Aktif gun | Net toplam % | Azami dusus % | En kotu 10 gun % | Net toplam, gidis-donus %0,50 | %1,00 |", "|---|---|---|---|---|---|---|"]
    for ad in ("Z", "S"):
        m = ozet["metrik"][ad]
        L.append(f"| {ad} | {m.get('gun', 0)} | {m.get('toplam_pct')} | {m.get('azami_dusus_pct')} | {m.get('en_kotu_10g_pct')} | "
                 f"{ozet['stres_toplam_pct']['gidis_donus_0.5'][ad]} | {ozet['stres_toplam_pct']['gidis_donus_1.0'][ad]} |")
    kk = ozet["kontrol_kosusu"]
    L += ["", "Kontrol kosusu (paket195; yalniz bilgi, hukmu degistirmez: tarih bazli repo, eksik fiyatta islem yapilamadi, gerceklesen devir): "
          + (f"aktif gun {kk.get('aktif_gun')}, ort. S-Z {kk.get('ort_fark_S_eksi_Z_pct')} puan/gun, NW t {kk.get('nw_t')}, "
             f"Z toplam {(kk.get('metrik') or {}).get('Z', {}).get('toplam_pct')} / S toplam {(kk.get('metrik') or {}).get('S', {}).get('toplam_pct')}, "
             f"islem yapilamadi {(kk.get('sayac') or {}).get('islem_yapilamadi', 0)}; ana kosuyla isaret ayni: {kk.get('isaret_ayni')}"
             if "hata" not in kk else f"hata {kk['hata']}")]
    L += ["", "Hukum yalniz on kayit onayliyken, ilk 120 aktif gunde bir kez (iki yonlu, NW t esigi 2). Az gunle sonuc cok oynaktir. "
          "Kohort ici esit agirlik gunluk yeniden dengeleme yaklasimidir; kayma varsayimi icin data/aday_tablosu/kart.md.",
          "", "Gozlem amaclidir, tavsiye degildir."]
    open(f"{KOK}/sonuc.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("Pine politika:", json.dumps({k: ozet[k] for k in ("aktif_gun", "hukum", "z_nakit_gun", "kacirilan_firsat_gun")}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
