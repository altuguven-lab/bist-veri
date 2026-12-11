#!/usr/bin/env python3
"""
GUNLUK ADAY TABLOSU - GOLGE OLCUM (11.12.2026, paket124; dis kurul onerisi). ON KAYIT: ON_KAYIT_ADAY_TABLOSU.md
(ONAYLANDI degilse calismaz). SALT OLCUM: emir, Telegram, AKSIYON, Pine yok. Brifinge baglanmasi ayri karara bagli (kural 7).
TAVSIYE DEGILDIR.

Her is gunu kapanistan sonra, o gunun BIST 100 uyeleri icin uc BAGIMSIZ bilesen (ayni fiyat hareketinden turetilen olculer TEK oy):
  F (fiyat)  : 20 seanslik getiri, evren esit agirlikli getirisine gore ust %20'de (RS20; RS, KGS, kirilim ayri oy SAYILMAZ)
  T (temel)  : P3 faktor sepetinde (data/faktor_portfoy/secim.json "secilen") YA DA H6 son dondurulmus G1/G2 listesinde
  A (alarm)  : o gun canli V163 akisinda giris karari (ADAY AL / AL / TEYITLI AL / ERKEN AL)
  C (celiski): o gun canli akista risk/cikis sinyali (IC_STOP, ACIL_CIK, POZ_AZALT, CIK) -> ARASTIR olamaz
  SPK        : data/spk_tedbir/suzgec.json gercek_para_haric listesinde -> ELENDI
Durum: ARASTIR = F+T+A >= 2 ve C yok ve SPK temiz; ilk 3 (skor, sonra RS20). IZLE = skor >= 2 ama C var ya da ilk 3 disi.
       ELENDI = digerleri (neden kodlu). Bos aday listesi gecerli ciktidir.
Kayit: data/aday_tablosu/gunluk/<gun>.json DEGISMEZ (varsa yeniden yazilmaz). Fiyat: data/arsiv/gunluk (BIST resmi gunluk arsivi).
Olcum (T+10): ARASTIR adaylarinin gun d kapanisindan d+10 kapanisina getirisi - maliyet %0,25 - ESLESMIS KONTROL
       (ayni sektor, aday olmayan, 20 gunluk ortalama TL hacmi en yakin uye). Ayrica en kotu ara getiri (olumsuz hareket).
Plasebo: her gun aday sayisi kadar rastgele uye (1000 tekrar, tohum 20261211); p = plasebo ortalamasi >= gercek orani.
Hukum: ON_KAYIT'ta.
"""
import datetime as dt
import glob
import gzip
import json
import os
import re
import sys

import numpy as np

ON_KAYIT = "ON_KAYIT_ADAY_TABLOSU.md"
UYELIK = "data/arsiv/endeks_uyelik_geri/bist100.json"
ARSIV = "data/arsiv/gunluk"
HARITA = "data/arsiv/endeks_agirlik/sektor_resmi/harita.json"
CIKTI = "data/aday_tablosu"
GIRIS = {"ADAY AL", "AL", "TEYITLI AL", "ERKEN AL"}
RISK = {"IC_STOP", "ACIL_CIK", "POZ_AZALT", "CIK"}
RS_GUN, H, MALIYET, ILK_N, DILIM = 20, 10, 0.25, 3, 0.20
SIM, TOHUM = 1000, 20261211
MIN_GUN_HUKUM = 60


def onayli(yol=None):
    yol = yol or ON_KAYIT
    return os.path.exists(yol) and re.search(r"ONAYLANDI\s+\d{2}\.\d{2}\.\d{4}", open(yol, encoding="utf-8").read()) is not None


def ceyrek(g):
    return f"{g[:4]}Q{(int(g[5:7]) - 1) // 3 + 1}"


def gunluk_seri(son_n=None):
    """{gun: {kod: (kapanis, hacim)}} - BIST resmi gunluk arsiv (acilis, yuksek, dusuk, kapanis, hacim)."""
    out = {}
    for f in sorted(glob.glob(f"{ARSIV}/*/*/*.json.gz"))[-(son_n or 10 ** 6):]:
        try:
            d = json.load(gzip.open(f))
            out[d.get("tarih") or "-".join(f.split("/")[-3:]).replace(".json.gz", "")] = \
                {k: (float(v[3]), float(v[4])) for k, v in d["veri"].items() if v and v[3]}
        except Exception:                                              # noqa: BLE001
            continue
    return dict(sorted(out.items()))


def canli_gun(gun, yollar=("data/tv_alerts_latest.json",)):
    giris, risk = set(), set()
    for y in yollar:
        try:
            for x in json.load(open(y, encoding="utf-8")).get("sinyal_gecmisi", []):
                if str(x.get("zaman_utc", ""))[:10] != gun:
                    continue
                if x.get("sinyal") in RISK:
                    risk.add(x.get("sembol"))
                elif x.get("karar") in GIRIS:
                    giris.add(x.get("sembol"))
        except Exception:                                              # noqa: BLE001
            continue
    return giris, risk


def temel_kume():
    t = set()
    try:
        t |= set(json.load(open("data/faktor_portfoy/secim.json", encoding="utf-8")).get("secilen") or [])
    except Exception:                                                  # noqa: BLE001
        pass
    try:
        h = json.load(open("data/h6/golge.json", encoding="utf-8"))
        a = h["aylar"][sorted(h["aylar"])[-1]]
        t |= set(a.get("G1") or []) | set(a.get("G2") or [])
    except Exception:                                                  # noqa: BLE001
        pass
    return t


def spk_haric():
    try:
        return set(json.load(open("data/spk_tedbir/suzgec.json", encoding="utf-8")).get("gercek_para_haric") or [])
    except Exception:                                                  # noqa: BLE001
        return set()


def tablo(gun, seri, uyeler, temel, giris, risk, spk):
    gunler = list(seri)
    if gun not in seri or gunler.index(gun) < RS_GUN:
        return None
    once = seri[gunler[gunler.index(gun) - RS_GUN]]
    bugun = seri[gun]
    rs = {k: bugun[k][0] / once[k][0] - 1 for k in uyeler if k in bugun and k in once and once[k][0] > 0}
    if len(rs) < 30:
        return None
    ev = float(np.mean(list(rs.values())))
    sira = sorted(rs, key=lambda k: -rs[k])
    ust = set(sira[:max(1, int(round(len(sira) * DILIM)))])
    satir = []
    for k in sira:
        F, T, A, C = int(k in ust), int(k in temel), int(k in giris), int(k in risk)
        skor = F + T + A
        neden = []
        if k in spk:
            neden.append("SPK")
        if skor < 2:
            neden.append("SKOR<2")
        if C:
            neden.append("CELISKI")
        satir.append({"kod": k, "F": F, "T": T, "A": A, "C": C, "skor": skor, "rs20_puan": round((rs[k] - ev) * 100, 2),
                      "neden": neden})
    uygun = [r for r in satir if not r["neden"]]
    uygun.sort(key=lambda r: (-r["skor"], -r["rs20_puan"]))
    arastir = {r["kod"] for r in uygun[:ILK_N]}
    for r in satir:
        r["durum"] = "ARASTIR" if r["kod"] in arastir else ("IZLE" if r["skor"] >= 2 and "SPK" not in r["neden"] else "ELENDI")
        if r["durum"] == "IZLE" and not r["neden"]:
            r["neden"] = ["ILK3_DISI"]
    return {"gun": gun, "veri_kesimi": gun, "uye": len(rs), "arastir": [r["kod"] for r in uygun[:ILK_N]],
            "izle": [r["kod"] for r in satir if r["durum"] == "IZLE"],
            "satirlar": [r for r in satir if r["durum"] != "ELENDI" or r["skor"] >= 2 or r["C"]]}


def eslesmis(kod, gun, seri, uyeler, sektor, haric):
    gunler = list(seri)
    i = gunler.index(gun)
    pencere = gunler[max(0, i - 19):i + 1]

    def adv(k):
        x = [seri[g][k][0] * seri[g][k][1] for g in pencere if k in seri[g]]
        return float(np.mean(x)) if x else None
    a = adv(kod)
    if a is None:
        return None
    aday = [k for k in uyeler if k not in haric and sektor.get(k) == sektor.get(kod) and adv(k)] or \
           [k for k in uyeler if k not in haric and adv(k)]
    return min(aday, key=lambda k: abs(np.log(adv(k) / a))) if aday else None


def onay_tarihi(yol=None):
    m = re.search(r"ONAYLANDI\s+(\d{2})\.(\d{2})\.(\d{4})", open(yol or ON_KAYIT, encoding="utf-8").read()) if os.path.exists(yol or ON_KAYIT) else None
    return f"{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else None


def olc(kayitlar, seri, uyeler_gun, sektor, rng=None, bas=None):
    """bas: ileri donem baslangici (onay gunu). Onaydan ONCEKI seans kayitlari hukme girmez (ilk kosu 10.12'yi yazdi)."""
    gunler = list(seri)
    satir = []
    for gun, k in sorted(kayitlar.items()):
        if gun not in seri or not k.get("arastir") or (bas and gun < bas):
            continue
        i = gunler.index(gun)
        if i + H >= len(gunler):
            continue
        son = gunler[i + H]
        uy = uyeler_gun(gun)
        farklar, kotu = [], []
        for kod in k["arastir"]:
            kon = eslesmis(kod, gun, seri, uy, sektor, set(k["arastir"]))
            if not kon or kod not in seri[son] or kon not in seri[son]:
                continue
            r = seri[son][kod][0] / seri[gun][kod][0] - 1
            rk = seri[son][kon][0] / seri[gun][kon][0] - 1
            farklar.append((r - rk) * 100 - MALIYET)
            yol = [seri[g][kod][0] / seri[gun][kod][0] - 1 for g in gunler[i + 1:i + H + 1] if kod in seri[g]]
            kotu.append(min(yol) * 100 if yol else None)
        if farklar:
            satir.append({"gun": gun, "fark_pct": float(np.mean(farklar)), "aday": len(farklar),
                          "en_kotu_ara_pct": float(np.nanmin([x for x in kotu if x is not None])) if any(x is not None for x in kotu) else None})
    return satir


def plasebo(satir, kayitlar, seri, uyeler_gun, sektor, gercek, n=SIM):
    if not satir or gercek is None:
        return None
    rng = np.random.default_rng(TOHUM)
    gunler = list(seri)
    say = 0
    for _ in range(n):
        top = []
        for s in satir:
            gun = s["gun"]
            i = gunler.index(gun)
            son = gunler[i + H]
            uy = [k for k in uyeler_gun(gun) if k in seri[gun] and k in seri[son]]
            sec = list(rng.choice(uy, size=min(s["aday"], len(uy)), replace=False))
            fk = []
            for kod in sec:
                kon = eslesmis(kod, gun, seri, uy, sektor, set(sec))
                if kon and kon in seri[son]:
                    fk.append((seri[son][kod][0] / seri[gun][kod][0] - seri[son][kon][0] / seri[gun][kon][0]) * 100 - MALIYET)
            if fk:
                top.append(np.mean(fk))
        say += float(np.mean(top)) >= gercek if top else 0
    return round(say / n, 4)


def main():
    if not onayli():
        print("Aday tablosu: ON_KAYIT_ADAY_TABLOSU.md ONAYLANDI degil; calismadi.")
        return 0
    u = json.load(open(UYELIK, encoding="utf-8"))
    sektor = {k: v["sektor"] for k, v in json.load(open(HARITA, encoding="utf-8"))["harita"].items()}

    def uyeler_gun(g):
        return u["donemler"].get(ceyrek(g), {}).get("uyeler", [])
    seri = gunluk_seri(son_n=260)
    os.makedirs(f"{CIKTI}/gunluk", exist_ok=True)
    simdi = dt.datetime.now(dt.timezone.utc)
    # yalniz TAMAMLANMIS seans: bugunun arsivi 15:30 UTC (18:30 TSI) oncesi gun ici olabilir
    tamam = [g for g in seri if g < simdi.date().isoformat() or simdi.hour * 60 + simdi.minute >= 15 * 60 + 30]
    gun = max(tamam) if tamam else None
    if gun:
        yol = f"{CIKTI}/gunluk/{gun}.json"
        if not os.path.exists(yol):                                    # DEGISMEZ: bir gun bir kez yazilir
            giris, risk = canli_gun(gun)
            t = tablo(gun, seri, uyeler_gun(gun), temel_kume(), giris, risk, spk_haric())
            if t:
                t["uretim_utc"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
                json.dump(t, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    kayit = {os.path.basename(f)[:10]: json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(f"{CIKTI}/gunluk/*.json"))}
    s = olc(kayit, seri, uyeler_gun, sektor, bas=onay_tarihi())
    x = np.array([r["fark_pct"] for r in s])
    ort = float(x.mean()) if len(x) else None
    t_ = float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))) if len(x) > 2 and x.std(ddof=1) > 0 else None
    p = plasebo(s, kayit, seri, uyeler_gun, sektor, ort) if len(s) >= 10 else None
    hk = "BEKLIYOR" if len(s) < MIN_GUN_HUKUM else ("GECTI" if (t_ or 0) >= 2 and p is not None and p < 0.05 else
                                                   "TERS" if (t_ or 0) <= -2 else "KENAR_YOK")
    bos = sum(1 for g, k in kayit.items() if not k.get("arastir") and g >= (onay_tarihi() or ""))
    alt = np.array([r["fark_pct"] for r in s[::H]])                  # ortusmeyen alt orneklem (bilgi)
    alt_t = float(alt.mean() / (alt.std(ddof=1) / np.sqrt(len(alt)))) if len(alt) > 2 and alt.std(ddof=1) > 0 else None
    ozet = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "kayit_gunu": len(kayit), "bos_liste_gunu": bos,
            "olculen_gun": len(s), "gereken_gun": MIN_GUN_HUKUM, "ort_fark_pct": round(ort, 3) if ort is not None else None,
            "t": round(t_, 2) if t_ is not None else None, "plasebo_p": p, "hukum": hk,
            "ortusmeyen_n": int(len(alt)), "ortusmeyen_t": round(alt_t, 2) if alt_t is not None else None,
            "en_kotu_ara_medyan_pct": round(float(np.median([r["en_kotu_ara_pct"] for r in s if r["en_kotu_ara_pct"] is not None])), 2) if s else None}
    json.dump({"ozet": ozet, "olcum": s}, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    son = kayit.get(gun) if gun else None
    L = ["# Gunluk aday tablosu (golge olcum; tavsiye degildir)", "",
         f"Uretim {ozet['uretim_utc']} UTC | kayit {len(kayit)} gun (bos liste {bos}) | olculen {len(s)}/{MIN_GUN_HUKUM} | "
         f"ort. fark {ozet['ort_fark_pct']} | t {ozet['t']} | plasebo p {p} | **{hk}**", ""]
    if son:
        L += [f"## {son['gun']} (veri kesimi {son['veri_kesimi']}, {son['uye']} uye)", "",
              f"- ARASTIR: {', '.join(son['arastir']) or '(bos)'}", f"- IZLE: {', '.join(son['izle']) or '-'}", "",
              "| Kod | Durum | F | T | A | Celiski | Skor | RS20 (puan) | Neden |", "|---|---|---|---|---|---|---|---|---|"]
        for r in sorted(son["satirlar"], key=lambda r: ({"ARASTIR": 0, "IZLE": 1, "ELENDI": 2}[r["durum"]], -r["skor"], -r["rs20_puan"]))[:25]:
            L.append(f"| {r['kod']} | {r['durum']} | {r['F']} | {r['T']} | {r['A']} | {r['C']} | {r['skor']} | {r['rs20_puan']} | {', '.join(r['neden']) or '-'} |")
    L += ["", "F: 20 seanslik goreli guc ust %20 (fiyat turevleri tek oy). T: P3 sepeti ya da H6 G1/G2. A: canli giris karari. "
          "Celiski: ayni gun risk/cikis sinyali. ARASTIR bir alim onerisi DEGILDIR; T+10'da eslesmis kontrolle olculur.", "",
          "Gozlem amaclidir, tavsiye degildir."]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    from arastirma_defteri import deneme_ekle, evren_bilgisi
    deneme_ekle(f"{CIKTI}/deneme_kaydi.json", ON_KAYIT, {"ADAY_TABLOSU": hk}, guncelleme_utc=ozet["uretim_utc"], **evren_bilgisi("ILERI"))
    print(f"Aday tablosu: {gun} ARASTIR {son.get('arastir') if son else None} | {hk} ({len(s)}/{MIN_GUN_HUKUM})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
