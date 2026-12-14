"""
H6 GOLGE IZLEME (30.10.2026) - SALT OLCUM, Pine'a dokunmaz. TAVSIYE DEGILDIR.
Kurallar: ON_KAYIT_H6_GOLGE.md (+ ON_KAYIT_H6.md). Listeler olusum ayinin son islem gunu kapanisiyla
dondurulur, bir daha degismez.
Cikti : data/h6/golge.json (kalici kayit), data/h6/golge.md
"""
import os, json, math, datetime
import numpy as np
import pandas as pd

from h_testleri import panel_kur, sha256
from h4_bilanco_surprizi import liste_oku
from h6_faktor_siralama import (temel_tablo, faktor_tablosu, siralar, ay_sonlari, MALIYET, DILIM, MIN_SIRALI, MIN_FAKTOR)

ON_KAYIT = "ON_KAYIT_H6_GOLGE.md"
YOL = "data/h6/golge.json"
ILK_AY = "2026-10"
KESIN_SEANS = 5            # 14.12 (Degisiklik 2): bitis gununden 5 islem gunu sonra performans kesinlesir, bir daha hesaplanmaz
# Ekim 2026 olusumunun kesin degeri (Degisiklik 2, onaylanirsa): 07.12 06:11 UTC calismasi (commit 9e908500), yani bitisten (30.11)
# sonraki 5. islem gunundeki ilk deger. G1 brut (1,183) depodaki nokta-zaman gunluk kapanis arsiviyle aynen tutuyor.
EKIM_KESIN = {"bitis": "2026-11-30", "evren_ort": 0.742, "G1": {"brut": 1.183, "net_ew": 0.191, "devir": 1.0},
              "G2": {"brut": 3.119, "net_ew": 2.127, "devir": 1.0}, "G3": {"brut": 2.906, "net_ew": 2.164, "devir": 1.0},
              "G2_G3_brut": 0.213, "G2_G3_net_ayni_maliyet": 0.213,
              "kesin": True, "kesin_kaynak": "commit 9e908500 (07.12.2026 06:11 UTC calismasi); Degisiklik 2"}


def degisiklik2_onayli(yol=ON_KAYIT):
    """ON_KAYIT_H6_GOLGE.md 'Degisiklik 2' satirinda ONAYLANDI GG.AA.YYYY varsa True."""
    import re
    try:
        m = re.search(r"^## Değişiklik 2 — ONAYLANDI \d{2}\.\d{2}\.\d{4}", open(yol, encoding="utf-8").read(), re.M)
    except Exception:                                                  # noqa: BLE001
        return False
    return bool(m)          # 14.12 (paket132): yalniz baslik satirinin BASI; talimat metnindeki ornek sayilmaz


def arsiv_getiri(semboller, g0, g1):
    """Nokta-zaman gunluk kapanis arsivi (data/arsiv/gunluk, ham) ile ortalama getiri (%); bilgi amacli capraz kontrol."""
    import gzip
    try:
        a = json.load(gzip.open(f"data/arsiv/gunluk/{g0[:4]}/{g0[5:7]}/{g0[8:10]}.json.gz"))["veri"]
        b = json.load(gzip.open(f"data/arsiv/gunluk/{g1[:4]}/{g1[5:7]}/{g1[8:10]}.json.gz"))["veri"]
    except Exception:                                                  # noqa: BLE001
        return None
    def kap(v):
        if isinstance(v, dict):
            return v.get("kapanis")
        return v[3] if isinstance(v, list) and len(v) > 3 else None          # alanlar: acilis, yuksek, dusuk, kapanis, hacim
    r = [kap(b[x]) / kap(a[x]) - 1 for x in semboller if x in a and x in b and kap(a[x]) and kap(b[x])]
    return {"ort": round(float(np.mean(r)) * 100, 3), "n": len(r)} if r else None


HUKUM_AYLARI = [f"{y}-{m:02d}" for y, m in [(2026, 10), (2026, 11), (2026, 12)] + [(2027, k) for k in range(1, 10)]]


def aylar_sonu(idx):
    return [pd.Timestamp(t) for t in ay_sonlari(idx)]


def sec(sk, ust=True):
    sk = sk.dropna()
    if len(sk) < MIN_SIRALI:
        return None
    n = max(5, int(math.floor(DILIM * len(sk))))
    return list((sk.nlargest(n) if ust else sk.nsmallest(n)).index)


def main():
    kd = set(liste_oku("config/kapsam_disi.txt"))
    evren = [k for k in liste_oku("config/bist100_uyeler.txt") if os.path.exists(f"data/temel/ham_{k}.json") and k not in kd]
    C, _, _, hata = panel_kur(evren, {})
    C = C[C.index >= pd.Timestamp("2024-06-01")]
    R = C.pct_change()
    temel = {k: temel_tablo(k) for k in C.columns}
    kayit = json.load(open(YOL, encoding="utf-8")) if os.path.exists(YOL) else {"aylar": {}}
    bugun = pd.Timestamp(os.environ.get("H6_BUGUN") or datetime.date.today())   # H6_BUGUN yalniz yerel test
    son_veri = C.index[-1]
    ay_sonu = [t for t in aylar_sonu(C.index) if t.strftime("%Y-%m") >= ILK_AY]
    # ayin son islem gunu: ancak takvim ayi bittiyse kesin (veri o gunden sonra da devam ediyorsa ya da ay bittiyse)
    for t in ay_sonu:
        a = t.strftime("%Y-%m")
        ay_bitti = (t + pd.offsets.MonthEnd(0)) < bugun.normalize() or son_veri > t
        if a in kayit["aylar"] or not ay_bitti:
            continue
        i0 = C.index.get_loc(t)
        r = siralar(faktor_tablosu(C, R, temel, i0))
        bil = r.mean(axis=1).where(r.notna().sum(axis=1) >= MIN_FAKTOR)
        g1, g2, g3 = sec(bil), sec(r["F5_bilanco_surprizi"]), sec(r["F5_bilanco_surprizi"], ust=False)
        if not g1:
            continue
        kayit["aylar"][a] = {"olusum": str(t.date()), "dondurma_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                             "sirali": int(bil.notna().sum()), "evren": list(bil.dropna().index),
                             "G1": g1, "G2": g2, "G3": g3, "skor_G1": {k: round(float(bil[k]), 3) for k in g1}}
    # performans
    ay_sirasi = sorted(kayit["aylar"])
    onceki = {}
    d2 = degisiklik2_onayli()
    for a in ay_sirasi:
        k = kayit["aylar"][a]
        t0 = pd.Timestamp(k["olusum"])
        if d2 and a == "2026-10" and not (k.get("performans") or {}).get("kesin"):
            k["performans"] = dict(EKIM_KESIN)
        if d2 and (k.get("performans") or {}).get("kesin"):
            onceki = {g: k.get(g) for g in ("G1", "G2", "G3")}
            continue                          # 14.12 Degisiklik 2: kesinlesmis performans yeniden hesaplanmaz
        # 11.12b: bitis = olusum AYINDAN SONRAKI takvim ayinin son islem gunu. Onceki surum "t0'dan sonraki ilk ay sonu"
        # aliyordu; Kasim listesi 27.11'de (veri saglayicisi 30.11'i gec verdi) donduruldugu icin bitis 30.11 oldu ve 1 seanslik
        # donem "tamamlanmis ay" sayildi.
        sonraki = [t for t in aylar_sonu(C.index) if t.strftime("%Y-%m") > a]
        if not sonraki or t0 not in C.index:
            k["performans"] = None
            continue
        t1 = sonraki[0]
        if t1 == C.index[-1] and (t1 + pd.offsets.MonthEnd(0)) >= bugun.normalize() and son_veri == t1:
            k["performans"] = None            # sonraki ay bitmedi
            continue
        getiri = C.loc[t1] / C.loc[t0] - 1
        # 11.12.2026: fiyat verisinden dusen semboller (endeksten cikan / islem gormeyen) KeyError veriyordu
        # (YEOTK, TSPOR, TUREX, CLEBI, KONTR). Eksikler olcumden cikarilir ve kayda "eksik_sembol" olarak yazilir.
        eksik = sorted({x for g in ("evren", "G1", "G2", "G3") for x in (k.get(g) or []) if x not in getiri.index})
        ew = float(getiri.reindex(k["evren"]).dropna().mean()) * 100
        perf = {"bitis": str(t1.date()), "evren_ort": round(ew, 3)}
        if eksik:
            perf["eksik_sembol"] = eksik
        for g in ("G1", "G2", "G3"):
            liste = k.get(g) or []
            r_ = getiri.reindex(liste).dropna()
            if r_.empty:
                continue
            brut = float(r_.mean()) * 100
            eski = set(onceki.get(g) or [])
            devir = 1.0 if not eski else len(set(liste) - eski) / len(liste)
            mal = 0.0 if g == "G3" else MALIYET * devir
            perf[g] = {"brut": round(brut, 3), "net_ew": round(brut - mal - ew, 3), "devir": round(devir, 2)}
        # 11.12 (paket120; kurul): karsilastirilabilir ust-alt farki. Bilgi; hukum kurallarina girmez.
        if "G2" in perf and "G3" in perf:
            g3_mal = MALIYET * perf["G3"]["devir"]
            perf["G2_G3_brut"] = round(perf["G2"]["brut"] - perf["G3"]["brut"], 3)
            perf["G2_G3_net_ayni_maliyet"] = round((perf["G2"]["brut"] - MALIYET * perf["G2"]["devir"]) - (perf["G3"]["brut"] - g3_mal), 3)
        # 14.12 (paket129; kurul W50 K4): nokta-zaman gunluk arsivle capraz kontrol (bilgi; hukme girmez)
        perf["arsiv_kontrol"] = {g: arsiv_getiri(k.get(g) or [], str(t0.date()), str(t1.date())) for g in ("evren", "G1", "G2", "G3")}
        if d2 and C.index.get_loc(t1) + KESIN_SEANS <= C.index.get_loc(son_veri):
            perf["kesin"] = True
            perf["kesin_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
            perf["kapanis"] = {x: [round(float(C.at[t0, x]), 4), round(float(C.at[t1, x]), 4)]
                               for x in (k.get("evren") or []) if x in C.columns and pd.notna(C.at[t0, x]) and pd.notna(C.at[t1, x])}
        k["performans"] = perf
        onceki = {g: k.get(g) for g in ("G1", "G2", "G3")}
    # hukum
    p = [kayit["aylar"].get(a, {}).get("performans") for a in HUKUM_AYLARI]
    if all(p):
        out = {}
        for g in ("G1", "G2"):
            v = [x[g]["net_ew"] for x in p]
            out[g] = "ELENDI" if np.mean(v) <= 0 else ("GECTI" if sum(x > 0 for x in v) >= 7 else "ZAYIF")
        v3 = [x["G3"]["net_ew"] for x in p]
        out["G3_kotu_kurali"] = "TEYIT" if np.mean(v3) < 0 and sum(x < 0 for x in v3) >= 7 else "TEYIT_YOK"
        kayit["hukum"] = {"durum": "VERILDI", **out}
    else:
        kayit["hukum"] = {"durum": "BEKLIYOR", "tamamlanan_ay": sum(1 for x in p if x)}
    kayit.update({"guncelleme_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  "on_kayit_sha256": sha256(ON_KAYIT), "fiyat_hatalari": hata})
    os.makedirs("data/h6", exist_ok=True)
    json.dump(kayit, open(YOL, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# H6 Golge Izleme", "", f"Guncelleme {kayit['guncelleme_utc'][:16]} UTC | on kayit `{(kayit['on_kayit_sha256'] or '-')[:16]}`",
         "", "Salt olcum, tavsiye degildir. G1 bilesik ust %20, G2 bilanco surprizi ust %20, G3 bilanco surprizi alt %20.",
         "Degerler: evren esit agirlikli ortalamasina gore aylik net (G3'te maliyet yok).", "",
         f"## Hukum: {kayit['hukum']}", "",
         "| Olusum | Bitis | G1 net | G2 net | G3 net | Evren ort | G2-G3 brut | G2-G3 net (ayni maliyet) |", "|---|---|---|---|---|---|---|---|"]
    for a in ay_sirasi:
        pf = kayit["aylar"][a].get("performans")
        if not pf:
            L.append(f"| {kayit['aylar'][a]['olusum']} | (bekliyor) | - | - | - | - | - | - |")
        else:
            L.append(f"| {kayit['aylar'][a]['olusum']} | {pf['bitis']}{' (kesin)' if pf.get('kesin') else ''} | {pf.get('G1',{}).get('net_ew')} | {pf.get('G2',{}).get('net_ew')} | "
                     f"{pf.get('G3',{}).get('net_ew')} | {pf['evren_ort']} | {pf.get('G2_G3_brut')} | {pf.get('G2_G3_net_ayni_maliyet')} |")
    if ay_sirasi:
        s = kayit["aylar"][ay_sirasi[-1]]
        L += ["", f"## Son dondurulan liste ({s['olusum']})", f"- G1 bilesik: {', '.join(s['G1'])}",
              f"- G2 bilanco surprizi ust: {', '.join(s.get('G2') or [])}", f"- G3 bilanco surprizi alt: {', '.join(s.get('G3') or [])}"]
    open("data/h6/golge.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("H6 golge:", kayit["hukum"], "| aylar:", ay_sirasi)


if __name__ == "__main__":
    main()
