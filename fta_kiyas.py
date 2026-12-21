#!/usr/bin/env python3
"""
F+T ve F+T+A SEPET KARSILASTIRMASI (17.12.2026, paket171; dis degerlendirme 17.12). On kayit ON_KAYIT_FTA.md (ONAYLANDI 17.12.2026)
ve ON_KAYIT_FTA_EK1.md (18.12.2026, paket182). Gozlem amaclidir, tavsiye degildir; alim-satim onerisi degildir.

Soru: Pine giris bileseni (A: canli GIRIS sinyali + AL karari) F (20 seanslik goreli guc ust %20) ve T (P3 sepeti / H6 G1-G2) uzerine
EK DEGER katiyor mu?
Tasarim: aday tablosunun gunluk kaydi (kayit d kapanisinda yazilir, sonradan degismez). Uygun havuz = SPK ve celiski vetosu olmayan uyeler.
  FTA = F=1, T=1, A=1 hisseler; FT = F=1, T=1, A=0 hisseler. Ikisi de varsa k = min(|FTA|, |FT|, 3); her gruptan RS20'ye gore ilk k
  (esitlikte kod alfabetik). Getiri: d+1 acilis -> d+10 kapanis, gidis-donus %0,25 maliyet. Gun farki = ort(FTA) - ort(FT).
  Gec yayin (d+1 acilisindan sonra yayimlanan) gun olcume girmez (aday tablosunun yayin_durumu kurali, ayni kaynak).

18.12.2026 (paket182; dis kurul degerlendirmesi 18.12) - ON_KAYIT_FTA_EK1 ile:
  1. RESMI KUME KILIDI: hukum yalniz ILK 60 olculen gunden, bir kez verilir ve data/fta_kiyas/resmi_hukum.json'a yazilir (bir kez yazilir,
     sonra degismez; 61. gun ya da sonradan tamamlanan veri ilk hukmu degistirmez). Kayitta gunler, fiili k, gun farklari, veri kesimi,
     kural surumu, tohum, girdi parmak izi (gunluk kayit dosyalarinin sha256'si) ve olcum parmak izi bulunur. Sonraki gunler 'izleme'.
  2. PLASEBO: ayni gunun uygun F+T havuzunda YALNIZ A etiketi yeniden dagitilir (|FTA| kadar hisse A olur, grup boylari ayni); her
     permutasyonda gercek deneyle AYNI secim kurali uygulanir (her gruptan RS20'ye gore ilk k). Eski plasebo RS20 sirasini da karistiriyordu.
     Uygulama: her gun icin butun etiket dagilimlari (C(m, |FTA|) <= 10) sayilir; permutasyon her gun icin birini esit olasilikla secer
     (tohumlu Monte Carlo, 2000 tekrar) - on kayittaki rastgele karistirma ile ayni dagilim.
  3. EKSIK FIYAT (ortak kural): secilen hisselerden herhangi birinin d+1 acilis ya da d+10 kapanis fiyati yoksa GUN iki kol icin birlikte
     dislanir ('fiyat_eksik'); fiili adetler her zaman k = k. Plasebo ayni kurali uygular (o permutasyonda o gun dislanir).
  4. BASLANGIC: on kayit 'aday tablosu on kaydinin onay tarihi'. FTA on kaydi bu tarihten SONRA (17.12) onaylandi; onay oncesi aday
     gunleri (secim listeleri goruldu, olculmus gun 0 idi) resmi kumeye girer ve sayilari ayrica raporlanir.
  5. 18 ay icinde 60 olculen gune ulasilamazsa OLCULEMEDI (bir kez yazilir).
EK1 onaysizken (TASLAK) kural kodda uygulanir ama resmi hukum YAZILMAZ ('BEKLIYOR (EK1 onaysiz)').
Cikti: data/fta_kiyas/sonuc.json, sonuc.md, resmi_hukum.json (bir kez)
"""
import datetime as dt
import glob
import hashlib
import itertools
import json
import os
import sys

import numpy as np

import aday_tablosu as A

KOK = "data/fta_kiyas"
ON_KAYIT = "ON_KAYIT_FTA.md"
EK1 = "ON_KAYIT_FTA_EK1.md"
RESMI = f"{KOK}/resmi_hukum.json"
K_MAKS, SIM, TOHUM, GEREKEN_GUN, SURE_AY = 3, 2000, 20261218, 60, 18
KURAL_SURUM = "ON_KAYIT_FTA + EK1 (18.12.2026, paket182)"


def uygun(r):
    return "SPK" not in r.get("neden", []) and not r.get("C")


def _sira(r):
    return (-(r.get("rs20_puan") or 0), r.get("kod", ""))              # EK1: esitlikte kod alfabetik


def gun_satiri(k):
    s = [r for r in k.get("satirlar", []) if uygun(r) and r.get("F") and r.get("T")]
    return sorted([r for r in s if r.get("A")], key=_sira), sorted([r for r in s if not r.get("A")], key=_sira)


def getiri_pct(seri, gunler, i, kod):
    r = A.getiri(seri, gunler, i, kod, True)
    return None if r is None else r * 100 - A.MALIYET


def sec_fark(havuz, a_kume, getiri):
    """havuz: [(kod, rs20)]; a_kume: A etiketli kodlar. Gercek deneyle ayni kural: her gruptan RS20'ye gore ilk k (k = min(|A|,|B|,3)).
    Donus (fark, k) ya da (None, k): secilenlerden birinin fiyati yoksa None (EK1 madde 3)."""
    ga = sorted([h for h in havuz if h[0] in a_kume], key=lambda h: (-h[1], h[0]))
    gb = sorted([h for h in havuz if h[0] not in a_kume], key=lambda h: (-h[1], h[0]))
    k = min(len(ga), len(gb), K_MAKS)
    if k == 0:
        return None, 0
    ra, rb = [getiri.get(h[0]) for h in ga[:k]], [getiri.get(h[0]) for h in gb[:k]]
    if any(x is None for x in ra + rb):
        return None, k
    return float(np.mean(ra) - np.mean(rb)), k


def olasi_farklar(havuz, n_a, getiri):
    """Gunun butun A-etiketi dagilimlari icin farklar (None = o dagilimda fiyat eksik). Plasebo bunlardan esit olasilikla ceker."""
    kodlar = [h[0] for h in havuz]
    return [sec_fark(havuz, set(c), getiri)[0] for c in itertools.combinations(kodlar, n_a)]


def olc(kayit, seri, bas=None, yz=None, sayac=None):
    gunler = list(seri)
    sayac = sayac if sayac is not None else {}
    out = []
    for gun, k in sorted(kayit.items()):
        if gun not in seri or k.get("durum") == "VERI_EKSIK" or (bas and gun < bas):
            continue
        fta, ft = gun_satiri(k)
        if not fta:
            sayac["fta_yok"] = sayac.get("fta_yok", 0) + 1
            continue
        if not ft:
            sayac["ft_yok"] = sayac.get("ft_yok", 0) + 1
            continue
        yd = A.yayin_kaniti(k, yz)                                    # paket195: ortak yayin kaydi (uretim saati kanit degil)
        if yd != "ZAMANINDA":
            anahtar = "gec_yayin" if yd == "GEC_YAYIN" else "yayin_kaniti_yok"
            sayac[anahtar] = sayac.get(anahtar, 0) + 1
            continue
        i = gunler.index(gun)
        if i + A.H >= len(gunler):
            sayac["bekleyen"] = sayac.get("bekleyen", 0) + 1
            continue
        havuz = [(r["kod"], float(r.get("rs20_puan") or 0)) for r in fta + ft]
        getiri = {h[0]: getiri_pct(seri, gunler, i, h[0]) for h in havuz}
        a_kume = {r["kod"] for r in fta}
        fark, kk = sec_fark(havuz, a_kume, getiri)
        if fark is None:
            sayac["fiyat_eksik"] = sayac.get("fiyat_eksik", 0) + 1
            continue
        ga = sorted([h for h in havuz if h[0] in a_kume], key=lambda h: (-h[1], h[0]))[:kk]
        gb = sorted([h for h in havuz if h[0] not in a_kume], key=lambda h: (-h[1], h[0]))[:kk]
        out.append({"gun": gun, "k": kk, "k_fta_fiili": len(ga), "k_ft_fiili": len(gb), "havuz_fta": len(fta), "havuz_ft": len(ft),
                    "fta": [h[0] for h in ga], "ft": [h[0] for h in gb],
                    "fta_ort": round(float(np.mean([getiri[h[0]] for h in ga])), 3), "ft_ort": round(float(np.mean([getiri[h[0]] for h in gb])), 3),
                    "fark": round(fark, 3), "yayin": yd, "veri_kesimi": k.get("veri_kesimi"),
                    "_i": i, "_havuz": havuz, "_n_fta": len(fta), "_getiri": getiri})
    return out


def plasebo(satir, seri, gercek, n=SIM, tohum=TOHUM):
    """EK1: yalniz A etiketi yeniden dagitilir, RS20 secim kurali korunur; eksik fiyatli dagilim o permutasyonda o gunu dislar."""
    if not satir or gercek is None:
        return None
    gunler = list(seri)
    tablolar = []
    for s in satir:
        getiri = s.get("_getiri") or {h[0]: getiri_pct(seri, gunler, s["_i"], h[0]) for h in s["_havuz"]}
        v = np.array([np.nan if x is None else x for x in olasi_farklar(s["_havuz"], s["_n_fta"], getiri)], float)
        tablolar.append(v)
    rng = np.random.default_rng(tohum)
    M = np.full((n, len(tablolar)), np.nan)
    for j, v in enumerate(tablolar):
        M[:, j] = v[rng.integers(0, len(v), n)]
    with np.errstate(all="ignore"):
        sim = np.nanmean(M, axis=1)
    sim = sim[np.isfinite(sim)]
    return round(float((sim >= gercek - 1e-12).mean()), 4) if len(sim) else None


def parmak(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def girdi_parmak(gunler_listesi, kok=None):
    kok = kok or f"{A.CIKTI}/gunluk"
    h = hashlib.sha256()
    for g in sorted(gunler_listesi):
        try:
            h.update(g.encode() + open(f"{kok}/{g}.json", "rb").read())
        except OSError:
            h.update(g.encode() + b"YOK")
    return h.hexdigest()[:16]


def istatistik(s, seri, n=SIM):
    x = [r["fark"] for r in s]
    ort = float(np.mean(x)) if x else None
    t = A.nw_t(x, lag=A.H - 1) if len(x) >= A.H + 4 else None
    p = plasebo(s, seri, ort, n=n) if len(s) >= 10 else None
    return ort, t, p


def karar(ort, t, p):
    return "A_EK_DEGER_VAR" if ort is not None and ort > 0 and (t or 0) >= 2 and p is not None and p < 0.05 else "A_EK_DEGER_YOK"


def resmi_hukum(s, seri, onay_fta, onay_ek1, bas, simdi, yol=None, kok_gunluk=None, n=SIM):
    """Bir kez yazilir. Varsa okunur ve DEGISTIRILMEZ. Ilk 60 olculen gun (tarih sirasiyla)."""
    yol = yol or RESMI
    try:
        return json.load(open(yol, encoding="utf-8")), False
    except Exception:                                                  # noqa: BLE001
        pass
    if not onay_fta or not onay_ek1:
        return None, False
    kume = sorted(s, key=lambda r: r["gun"])[:GEREKEN_GUN]
    if len(kume) < GEREKEN_GUN:
        bitis = dt.date.fromisoformat(bas) + dt.timedelta(days=round(SURE_AY * 30.44)) if bas else None
        if bitis and simdi.date() > bitis:
            k = {"hukum": "OLCULEMEDI", "olculen_gun": len(kume), "baslangic": bas, "son_tarih": bitis.isoformat(),
                 "yazilma_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "kural_surumu": KURAL_SURUM}
        else:
            return None, False
    else:
        ort, t, p = istatistik(kume, seri, n=n)
        temiz = [{kk: v for kk, v in r.items() if not kk.startswith("_")} for r in kume]
        k = {"hukum": karar(ort, t, p), "olculen_gun": len(kume), "ilk_gun": kume[0]["gun"], "son_gun": kume[-1]["gun"],
             "ort_fark_pct": round(ort, 4), "nw_t": None if t is None else round(t, 3), "plasebo_p": p, "plasebo_tekrar": n,
             "tohum": TOHUM, "kural_surumu": KURAL_SURUM, "baslangic": bas, "fta_onay": onay_fta, "ek1_onay": onay_ek1,
             "fta_onayindan_once_gun": sum(1 for r in kume if r["gun"] < onay_fta),
             "k_dagilimi": {str(v): sum(1 for r in kume if r["k"] == v) for v in sorted({r["k"] for r in kume})},
             "veri_kesimi_son": max((r.get("veri_kesimi") or "") for r in kume) or None,
             "girdi_parmak_izi": girdi_parmak([r["gun"] for r in kume], kok_gunluk), "olcum_parmak_izi": parmak(temiz),
             "gunler": temiz, "yazilma_utc": simdi.strftime("%Y-%m-%dT%H:%M"),
             "not": "Bir kez yazilir; sonraki gunler ve sonradan tamamlanan veri bu kaydi degistirmez (ON_KAYIT_FTA_EK1 madde 1)."}
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    json.dump(k, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return k, True


def main():
    kayit = {os.path.basename(f)[:10]: json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(f"{A.CIKTI}/gunluk/*.json"))}
    seri = A.gunluk_seri()
    yz = A.yayin_zamanlari(sorted(kayit), bul=lambda p: None)
    sayac = {}
    bas = A.onay_tarihi()
    s = olc(kayit, seri, bas=bas, yz=yz, sayac=sayac)
    from arastirma_defteri import durum_onay_tarihi
    onay, onay_ek1 = durum_onay_tarihi(ON_KAYIT), durum_onay_tarihi(EK1)
    simdi = dt.datetime.now(dt.timezone.utc)
    resmi, yeni = resmi_hukum(s, seri, onay, onay_ek1, bas, simdi)
    ort, t, p = istatistik(s, seri)
    if resmi:
        hk = resmi["hukum"]
    elif not onay:
        hk = "BILGI (on kayit onaysiz)"
    elif not onay_ek1:
        hk = "BEKLIYOR (EK1 onaysiz)" if len(s) < GEREKEN_GUN else "HUKUM YAZILMADI (EK1 onaysiz)"
    else:
        hk = "BEKLIYOR"
    izleme = [r for r in s if not resmi or r["gun"] > resmi.get("son_gun", "9999")]
    ozet = {"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "olculen_gun": len(s), "gereken_gun": GEREKEN_GUN,
            "ort_fark_pct": None if ort is None else round(ort, 3), "nw_t": None if t is None else round(t, 2), "plasebo_p": p,
            "hukum": hk, "resmi_hukum_yeni_yazildi": yeni, "sayac": sayac, "on_kayit": onay, "ek1": onay_ek1, "baslangic": bas,
            "fta_onayindan_once_olculen": sum(1 for r in s if onay and r["gun"] < onay), "kural_surumu": KURAL_SURUM,
            "izleme_gun": len(izleme) if resmi else 0}
    os.makedirs(KOK, exist_ok=True)
    json.dump({"ozet": ozet, "olcum": [{k: v for k, v in r.items() if not k.startswith("_")} for r in s]},
              open(f"{KOK}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# F+T ve F+T+A sepet karsilastirmasi (bilgi; tavsiye degildir)", "",
         f"Uretim {ozet['uretim_utc']} UTC | olculen gun {len(s)}/{GEREKEN_GUN} | ort. fark (FTA - FT) {ozet['ort_fark_pct']} puan | NW t {ozet['nw_t']} | "
         f"plasebo p {p} | **{hk}**", "",
         f"Kural surumu: {KURAL_SURUM}. On kayit {onay or 'TASLAK'}, EK1 {onay_ek1 or 'TASLAK (onaylanana kadar resmi hukum yazilmaz)'}. "
         f"Baslangic (aday tablosu on kaydi onayi): {bas}; FTA onayindan once olculen gun: {ozet['fta_onayindan_once_olculen']}.", "",
         f"Gun sayaci: FTA yok {sayac.get('fta_yok', 0)}, FT yok {sayac.get('ft_yok', 0)}, gec yayin {sayac.get('gec_yayin', 0)}, "
         f"T+10 bekleyen {sayac.get('bekleyen', 0)}, fiyat eksik (iki kol birlikte dislandi) {sayac.get('fiyat_eksik', 0)}.", ""]
    if resmi:
        L += [f"RESMI HUKUM (bir kez yazildi {resmi.get('yazilma_utc')}): **{resmi['hukum']}** | gunler {resmi.get('ilk_gun')} - {resmi.get('son_gun')} | "
              f"ort {resmi.get('ort_fark_pct')} | NW t {resmi.get('nw_t')} | plasebo p {resmi.get('plasebo_p')} | girdi izi {resmi.get('girdi_parmak_izi')}. "
              f"Sonraki {ozet['izleme_gun']} gun yalniz izlemedir.", ""]
    L += ["Ayni gun, ayni aday sayisi (k = en fazla 3), RS20 sirasi (esitlikte kod); d+1 acilis -> d+10 kapanis, maliyet %0,25. "
          "Plasebo: yalniz A etiketi yeniden dagitilir, secim kurali ayni (EK1).",
          "Az gunle sonuc cok oynaktir; hukum yalniz ilk 60 olculen gunde bir kez verilir.", "",
          "| Gun | k | FTA | FT | FTA ort. % | FT ort. % | Fark | Havuz (A/B) |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['gun']} | {r['k']} | {', '.join(r['fta'])} | {', '.join(r['ft'])} | {r['fta_ort']} | {r['ft_ort']} | {r['fark']} | "
          f"{r['havuz_fta']}/{r['havuz_ft']} |" for r in s[-30:]]
    L += ["", "Gozlem amaclidir, tavsiye degildir."]
    open(f"{KOK}/sonuc.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("FTA kiyas:", json.dumps(ozet, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
