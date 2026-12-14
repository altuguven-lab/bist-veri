#!/usr/bin/env python3
"""ARASTIRMA DEFTERI (deneme gunlugu) - 04.12.2026, paket79. SALT OKUMA + OZET YAZIMI.

Gercek deneme sayisini makine tutar: data/*/deneme_kaydi.json (otomatik) + config/arastirma_aileleri.yaml (tamamlama).
Cikti: data/arastirma_defteri.json ve .md. Diger betikler DSR icin `toplam_deneme()` kullanir.
--kontrol: her ON_KAYIT_*.md bir aileye bagli mi? Degilse cikis 1 (CI kirmizi). Dosya yazmaz.
"""
import glob
import json
import os
import re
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


def durum_onay_tarihi(yol):
    """14.12 (paket132; dis inceleme): on kayit onayi YALNIZ 'Durum' satirindan okunur: satir basi '**Durum: ONAYLANDI GG.AA.YYYY**'
    ya da '**Durum:** ONAYLANDI GG.AA.YYYY'. Belgenin baska yerindeki (ör. onay talimati icindeki) 'ONAYLANDI <tarih>' sayilmaz.
    Donus: 'YYYY-MM-DD' ya da None."""
    import re as _re
    try:
        metin = open(yol, encoding="utf-8").read()
    except Exception:                                                  # noqa: BLE001
        return None
    for satir in metin.splitlines():
        if satir.startswith("**Durum"):
            m = _re.match(r"\*\*Durum:\s*(?:\*\*\s*)?ONAYLANDI\s+(\d{2})\.(\d{2})\.(\d{4})", satir)
            return f"{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else None
    return None


def evren_bilgisi(tur, uyelik_dosyasi="data/arsiv/endeks_uyelik_geri/bist100.json", veri_kesim_tarihi=None):
    """11.12 (paket120; kurul P1, kural 13): deneme kaydina yazilacak evren kimligi.
    tur: PIT | ENDEKS | ILERI (her gun o gunun listesiyle ileri olcum; tanim geregi nokta-zaman) | BUGUNKU_LISTE | SABIT_EVREN. PIT ise uyelik dosyasinin sha256'si (ilk 16) yazilir."""
    import datetime as _dt
    import hashlib
    sha = None
    if tur == "PIT" and uyelik_dosyasi and os.path.exists(uyelik_dosyasi):
        sha = hashlib.sha256(open(uyelik_dosyasi, "rb").read()).hexdigest()[:16]
    return {"evren_turu": tur, "uyelik_dosyasi": uyelik_dosyasi if tur == "PIT" else None, "uyelik_dosyasi_sha": sha,
            "veri_kesim_tarihi": veri_kesim_tarihi or _dt.date.today().isoformat()}


def deneme_ekle(yol, on_kayit, hukum, **ek):
    """10.12 (paket110): deneme_kaydi.json'a YALNIZ EKLEME (kayit_butunluk.py kurali).
    Daha once kesin hukumle kaydedilmis anahtarlar tekrar yazilmaz (deneme iki kez sayilmasin); yalniz yeni anahtarlar ve
    onceden bekleyen statudeki anahtarlarin yeni hukumleri yeni bir kayit olarak eklenir. Yeni bir sey yoksa dosyaya dokunulmaz.
    Donus: eklenen anahtarlar sozlugu (bos ise yazilmadi)."""
    try:
        d = json.load(open(yol, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        d = {"on_kayit": on_kayit, "denemeler": []}
    d.setdefault("denemeler", [])
    kesin = {}
    for x in d["denemeler"]:
        h = x.get("hukum")
        if isinstance(h, dict):
            for k, v in h.items():
                if v not in BEKLEYEN_HUKUM:
                    kesin[k] = v
    yeni = {k: v for k, v in hukum.items() if k not in kesin and v is not None}
    yeni_kesin = {k: v for k, v in yeni.items() if v not in BEKLEYEN_HUKUM}
    onceki_bekleyen = {k: v for x in d["denemeler"] if isinstance(x.get("hukum"), dict) for k, v in x["hukum"].items()
                       if v in BEKLEYEN_HUKUM}
    # bekleyen anahtar ayni bekleyen statude kaldiysa yazma
    yeni = {k: v for k, v in yeni.items() if k in yeni_kesin or onceki_bekleyen.get(k) != v}
    if not yeni:
        return {}
    import hashlib
    kimlik = hashlib.sha256(json.dumps([yol, sorted(yeni.items()), ek.get("guncelleme_utc")], default=str).encode()).hexdigest()[:12]
    d["denemeler"].append(dict({"hukum": yeni, "deneme_id": kimlik}, **ek))
    os.makedirs(os.path.dirname(yol) or ".", exist_ok=True)
    json.dump(d, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return yeni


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


PARAM = re.compile(r"esik|param|pencere|periyot|period|stop|hedef|atr|rsi_|uzunluk|varyant|grid|lookback|carpan|mult|len$|seviye|tutma|ufuk|filtre", re.I)
ISLEM_ANAHTAR = re.compile(r"tarih|date|giris|cikis|sembol", re.I)


def izgara_say(x):
    """Bir sonuc JSON'undaki en buyuk parametre izgarasi (varyant sayisi). Islem/olay listeleri (tarih, giris, sembol
    anahtarli) sayilmaz. Sezgiseldir; 'merkez' senaryosu icindir."""
    best = 0
    if isinstance(x, list):
        if x and all(isinstance(i, dict) for i in x):
            k0 = list(x[0].keys())
            if any(PARAM.search(k) for k in k0) and not any(ISLEM_ANAHTAR.search(k) for k in k0):
                best = len(x)
        for i in x[:50]:
            best = max(best, izgara_say(i))
    elif isinstance(x, dict):
        ks = list(x.keys())
        if len(ks) >= 3 and all(isinstance(v, dict) for v in x.values()) and \
                sum(bool(PARAM.search(k)) or bool(re.search(r"\d", k)) for k in ks) >= 0.6 * len(ks):
            best = len(ks)
        for v in list(x.values())[:50]:
            best = max(best, izgara_say(v))
    return best


def toplam_deneme(kok=".", senaryo="alt"):
    """DSR icin gecmis veride degerlendirilmis deneme sayisi (bekleyen ileri donem olcumleri haric).
    alt   : defter (eski kesif dosyasi basina 1)
    merkez: eski kesif dosyalarinda parametre izgaralari sayilir (izgara_say)
    ust   : merkez x 2 (kayda gecmemis denemeler icin muhafazakar pay)"""
    A = aileler(kok)
    alt = sum(a["deneme"] for a in A.values())
    if senaryo == "alt":
        return alt
    izg = 0
    for f in glob.glob(os.path.join(kok, "data/backtest/*.json")):
        if os.path.basename(f) in KESIF_DISI:
            continue
        try:
            izg += max(1, izgara_say(json.load(open(f, encoding="utf-8"))))
        except Exception:
            izg += 1
    merkez = alt - A.get("ONCEKI_KESIF", {}).get("deneme", 0) + izg
    return merkez if senaryo == "merkez" else 2 * merkez


def senaryolar(kok="."):
    return {k: toplam_deneme(kok, k) for k in ("alt", "merkez", "ust")}


def duzeltilmis_esik(n, alfa=0.05):
    """09.12 (paket97; literatur incelemesi Asama 1): toplam deneme sayisina gore tek yonlu Bonferroni-esdeger z.
    BILGI satiri; hukumler on kayitlarindaki esikle verilir, bu esik onlari degistirmez."""
    from statistics import NormalDist
    return round(NormalDist().inv_cdf(1 - alfa / max(1, n)), 2) if n else None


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
    sen = senaryolar()
    esik = {k: duzeltilmis_esik(v) for k, v in sen.items()}
    json.dump({"toplam_deneme": top, "senaryolar": sen, "duzeltilmis_esik_z": esik, "bekleyen_ileri_donem": bek, "aileler": list(A.values())},
              open(f"{CIKTI}/defter.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    L = ["# Arastirma defteri (deneme gunlugu)", "",
         f"Gecmis veride degerlendirilen toplam deneme: **{top}** (alt sinir). Senaryolar: alt {sen['alt']}, merkez {sen['merkez']} "
         f"(eski kesiflerdeki parametre izgaralari sayildi), ust {sen['ust']} (merkez x 2). Hukmu bekleyen ileri donem olcumu: {bek}.", "",
         f"Coklu test bilgisi (aile bazli %5, tek yonlu Bonferroni-esdeger z): alt {esik['alt']}, merkez {esik['merkez']}, ust {esik['ust']}. "
         "Bir hukmun t'si bu esigin altindaysa 'deneme sayisina gore sansla aciklanabilir' notu duser; hukum degismez.", "",
         "| Aile | On kayit | Deneme | Bekleyen | Son hukum | Not |", "|---|---|---|---|---|---|"]
    for a in sorted(A.values(), key=lambda x: x["id"]):
        h = json.dumps(a.get("hukum"), ensure_ascii=False) if isinstance(a.get("hukum"), dict) else (a.get("hukum") or "")
        L.append(f"| {a['id']} | {a.get('on_kayit') or ''} | {a['deneme']} | {a['bekleyen']} | {h[:90]} | {a.get('not', '')} |")
    open(f"{CIKTI}/defter.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
