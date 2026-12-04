#!/usr/bin/env python3
"""ARASTIRMA DEFTERI (deneme gunlugu) - 04.12.2026, paket79. SALT OKUMA + OZET YAZIMI.

Gercek deneme sayisini makine tutar: data/*/deneme_kaydi.json (otomatik) + config/arastirma_aileleri.yaml (tamamlama).
Cikti: data/arastirma_defteri.json ve .md. Diger betikler DSR icin `toplam_deneme()` kullanir.
--kontrol: her ON_KAYIT_*.md bir aileye bagli mi? Degilse cikis 1 (CI kirmizi). Dosya yazmaz.
"""
import glob
import json
import os
import sys

import yaml

YAML = "config/arastirma_aileleri.yaml"
CIKTI = "data/arastirma_defteri"
# deneme_kaydi.json klasoru -> aile kimligi ve on kayit
KLASOR = {"h_testleri": ("H1_H3", "ON_KAYIT_H1_H3.md"), "h4": ("H4", "ON_KAYIT_H4.md"), "h4b": ("H4B", "ON_KAYIT_H4B.md"),
          "h5": ("H5", "ON_KAYIT_H5.md"), "h6": ("H6", "ON_KAYIT_H6.md"), "h7": ("H7", "ON_KAYIT_H7.md"),
          "h8": ("H8", "ON_KAYIT_H8.md"), "h9": ("H9", "ON_KAYIT_H9.md"), "h10": ("H10", "ON_KAYIT_H10.md"),
          "h11": ("H11", "ON_KAYIT_H11.md"), "h12": ("H12", "ON_KAYIT_H12.md"), "risk": ("RISK", "ON_KAYIT_RISK.md"),
          "risk_r3b": ("R3B", "ON_KAYIT_R3B.md"), "risk_r3c": ("R3C", "ON_KAYIT_R3C.md")}
BEKLEYEN_HUKUM = {"ARA_RAPOR", "BEKLIYOR", "BASLATILMADI"}
# data/backtest altinda strateji denemesi OLMAYAN dosyalar (dogrulama/teshis/olcum)
KESIF_DISI = {"pine_python_capraz_dogrulama_sonuc.json", "portfoy_risk_olcumu_sonuc.json", "sagkalim_yanliligi_duyarlilik_sonuc.json",
              "kchol_akbnk_sapma_teshisi_sonuc.json", "volatilite_korelasyon_sonuc.json", "ip2_iskelet_sonuc.json",
              "olay_penceresi_sonuc.json", "sinyal_dogrulama_sonuc.json"}


def kayit_say(denemeler):
    """deneme_kaydi.json 'denemeler' listesi -> (deneme sayisi, son hukum). Ara raporlar deneme sayilmaz."""
    n, son = 0, None
    for x in denemeler or []:
        h = x.get("hukum")
        if isinstance(h, dict):
            gercek = {k: v for k, v in h.items() if v not in BEKLEYEN_HUKUM}
            n += len(gercek)
            son = h
        elif h and h not in BEKLEYEN_HUKUM:
            n += 1
            son = h
        elif h:
            son = son or h
    return n, son


def aileler(kok="."):
    out = {}
    for f in sorted(glob.glob(os.path.join(kok, "data/*/deneme_kaydi.json"))):
        kl = os.path.basename(os.path.dirname(f))
        aid, ok = KLASOR.get(kl, (kl.upper(), None))
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        L = d.get("denemeler") if isinstance(d, dict) else d
        n, son = kayit_say(L)
        out[aid] = {"id": aid, "on_kayit": ok, "kaynak": f"data/{kl}/deneme_kaydi.json", "deneme": n, "bekleyen": 0,
                    "hukum": son, "calisma": len(L or [])}
    # On kayitsiz eski kesif backtest'leri (data/backtest/*.json): her dosya en az bir deneme (ALT SINIR; izgaralar daha fazlasidir)
    bt = [f for f in glob.glob(os.path.join(kok, "data/backtest/*.json")) if os.path.basename(f) not in KESIF_DISI]
    if bt:
        out["ONCEKI_KESIF"] = {"id": "ONCEKI_KESIF", "on_kayit": None, "kaynak": "data/backtest/*.json", "deneme": len(bt),
                               "bekleyen": 0, "hukum": None, "calisma": len(bt),
                               "not": "on kayitsiz eski kesif backtest'leri; dosya basina 1 sayildi (alt sinir, izgaralar dahil degil)"}
    y = yaml.safe_load(open(os.path.join(kok, YAML), encoding="utf-8")) or {}
    for a in y.get("aileler") or []:
        e = out.setdefault(a["id"], {"id": a["id"], "on_kayit": a.get("on_kayit"), "kaynak": YAML, "deneme": 0, "bekleyen": 0,
                                     "hukum": None, "calisma": 0})
        e["on_kayit"] = e.get("on_kayit") or a.get("on_kayit")
        if "ek_deneme" in a:
            e["deneme"] = max(e["deneme"], int(a["ek_deneme"]))
        if "deneme" in a:
            e["deneme"] = int(a["deneme"])
        e["bekleyen"] = int(a.get("bekleyen", e["bekleyen"]))
        for k in ("donem", "not"):
            if a.get(k):
                e[k] = a[k]
    return out


def toplam_deneme(kok="."):
    """DSR icin gecmis veride degerlendirilmis toplam deneme sayisi (bekleyen ileri donem olcumleri haric)."""
    return sum(a["deneme"] for a in aileler(kok).values())


def kontrol(kok="."):
    A = aileler(kok)
    bagli = {a.get("on_kayit") for a in A.values()}
    eksik = sorted(os.path.basename(f) for f in glob.glob(os.path.join(kok, "ON_KAYIT_*.md")) if os.path.basename(f) not in bagli)
    return eksik


def main():
    if "--kontrol" in sys.argv:
        eksik = kontrol()
        print("Deftere bagli olmayan on kayit:", eksik or "yok", "| toplam deneme:", toplam_deneme())
        return 1 if eksik else 0
    A = aileler()
    top, bek = sum(a["deneme"] for a in A.values()), sum(a["bekleyen"] for a in A.values())
    os.makedirs(CIKTI, exist_ok=True)
    json.dump({"toplam_deneme": top, "bekleyen_ileri_donem": bek, "aileler": list(A.values())},
              open(f"{CIKTI}/defter.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    L = ["# Arastirma defteri (deneme gunlugu)", "",
         f"Gecmis veride degerlendirilen toplam deneme: **{top}**. Hukmu bekleyen ileri donem olcumu: {bek}.", "",
         "| Aile | On kayit | Deneme | Bekleyen | Son hukum | Not |", "|---|---|---|---|---|---|"]
    for a in sorted(A.values(), key=lambda x: x["id"]):
        h = json.dumps(a.get("hukum"), ensure_ascii=False) if isinstance(a.get("hukum"), dict) else (a.get("hukum") or "")
        L.append(f"| {a['id']} | {a.get('on_kayit') or ''} | {a['deneme']} | {a['bekleyen']} | {h[:90]} | {a.get('not', '')} |")
    open(f"{CIKTI}/defter.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
