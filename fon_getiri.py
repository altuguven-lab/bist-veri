"""
FON GETIRI ARSIVI VE KALICILIK TESTI (16.12.2026, paket158). Bilgi katmani; fon onerisi degildir. Gozlem amaclidir, tavsiye degildir.
On kayit: ON_KAYIT_FON_KALICILIK.md (ONAYLANDI degilse hukum yazilmaz).

Girdi: TEFAS "Menkul Kiymet Yatirim Fonlari - Tum Veri" Excel ciktisi. Altug ayda bir (her ayin ilk is gunu civari) TEFAS'tan elle indirip
  data/fon_getiri/girdi/ altina yukler (dosya adi serbest). Otomatik istek YOK (TEFAS otomatik istekleri reddediyor; zorlanmaz).
  Disa aktarim tarihi dosyanin ust bilgisinden ('Disa Aktarim Tarihi') okunur.
Arsiv: data/fon_getiri/arsiv/YYYY-MM-DD.json (fon kodu, ad, tur, risk, getiriler %). Bir tarih bir kez yazilir.
Rapor (her yuklemede): aktif BIST hisse fonlari (Hisse Senedi Semsiye; ENDEKS ve yabanci haric) - endeks fonu medyani (BIST 30/100 endeks
  fonlari) karsisinda ortusmeyen donem farklari (son 1 ay, 1-3 ay, 3-6 ay, 6-12 ay), banka fonu etiketi.
Kalicilik testi (on kayit): her olusum tarihinde 6 aylik fark ile ust/alt ucte bir; 3 ay sonraki goruntunun '3 Ay' getirisi ileri getiridir.
Cikti: data/fon_getiri/sonuc.json, sonuc.md
"""
import datetime as dt
import glob
import json
import os
import re
import sys

import numpy as np

KOK = "data/fon_getiri"
GIRDI, ARSIV = f"{KOK}/girdi", f"{KOK}/arsiv"
ON_KAYIT = "ON_KAYIT_FON_KALICILIK.md"
DONEMLER = {"1 Ay (%)": "a1", "3 Ay (%)": "a3", "6 Ay (%)": "a6", "Yılbaşından İtibaren (%)": "ytd", "1 Yıl (%)": "y1", "3 Yıl (%)": "y3", "5 Yıl (%)": "y5"}
BANKA = re.compile(r"^(AK|İŞ|GARANTİ|YAPI KREDİ|ZİRAAT|HALK|VAKIF|QNB|DENİZ|TEB|HSBC|ING|KUVEYT TÜRK|ALBARAKA|ICBC|BURGAN|ODEA|FİBA|ŞEKER|"
                   r"TÜRKİYE FİNANS|EMLAK)\b")
YABANCI = re.compile(r"YABANCI|GLOBAL|ABD|AMERİKA|AVRUPA|ÇİN|TEKNOLOJİLER")
ILERI_GUN, TOLERANS, MIN_OLUSUM, SIM, TOHUM = 91, 10, 9, 10000, 20261216


def onay_tarihi(yol=ON_KAYIT):
    try:
        from arastirma_defteri import durum_onay_tarihi
        return durum_onay_tarihi(yol)
    except Exception:                                                  # noqa: BLE001
        return None


def excel_oku(yol):
    """-> (tarih 'YYYY-MM-DD', [fon]) ; getiriler yuzde (Excel orani x100)."""
    import openpyxl
    wb = openpyxl.load_workbook(yol, read_only=True, data_only=True)
    ws = wb.worksheets[0]
    tarih, baslik, fonlar = None, None, []
    for r in ws.iter_rows(values_only=True):
        if r and r[0] == "Dışa Aktarım Tarihi:" and r[1]:
            g = re.match(r"(\d{2})\.(\d{2})\.(\d{4})", str(r[1]))
            tarih = f"{g.group(3)}-{g.group(2)}-{g.group(1)}" if g else None
            continue
        if r and r[0] == "Fon Kodu":
            baslik = list(r)
            continue
        if baslik and r and r[0]:
            x = dict(zip(baslik, r))
            f = {"kod": str(x["Fon Kodu"]).strip(), "ad": str(x.get("Fon Adı") or "").strip(), "tur": x.get("Şemsiye Fon Türü"),
                 "risk": x.get("Fonun Risk Değeri")}
            for k, v in DONEMLER.items():
                f[v] = None if x.get(k) in (None, "") else round(float(x[k]) * 100, 4)
            fonlar.append(f)
    if not tarih or not fonlar:
        raise ValueError(f"{os.path.basename(yol)}: tarih ya da fon satiri bulunamadi")
    return tarih, fonlar


def siniflandir(f):
    ad = f["ad"]
    f["banka"] = bool(BANKA.search(ad))
    f["endeks"] = "ENDEKS" in ad
    f["bist_endeks"] = f["endeks"] and bool(re.search(r"BIST ?(30|100)\b", ad))
    f["yabanci"] = bool(YABANCI.search(ad)) and not re.search(r"\(TL\)|BIST", ad)
    f["aktif_bist"] = f["tur"] == "Hisse Senedi Şemsiye Fonu" and not f["endeks"] and not f["yabanci"]
    # supheli veri (pay bolunmesi, fiyat hatasi vb.): herhangi bir donemde < -%90 ya da > +%500 -> karsilastirma disi, ayri listelenir
    f["supheli"] = any(f.get(k) is not None and (f[k] < -90 or f[k] > 500) for k in ("a1", "a3", "a6", "y1"))
    if f["supheli"]:
        f["aktif_bist"] = False
    return f


def dilimler(f):
    """Ortusmeyen donemler (%): son 1 ay, 1-3 ay, 3-6 ay, 6-12 ay."""
    if any(f.get(k) is None for k in ("a1", "a3", "a6", "y1")):
        return None
    r1, r3, r6, r12 = (f[k] / 100 for k in ("a1", "a3", "a6", "y1"))
    return [r1 * 100, ((1 + r3) / (1 + r1) - 1) * 100, ((1 + r6) / (1 + r3) - 1) * 100, ((1 + r12) / (1 + r6) - 1) * 100]


def kesit(fonlar):
    F = [siniflandir(dict(f)) for f in fonlar]
    ref_f = [f for f in F if f["bist_endeks"]]
    aktif = [f for f in F if f["aktif_bist"]]
    ref = {k: float(np.median([f[k] for f in ref_f if f.get(k) is not None])) if any(f.get(k) is not None for f in ref_f) else None
           for k in ("a1", "a3", "a6", "y1", "y3")}
    ref_dl = [d for d in (dilimler(f) for f in ref_f) if d]
    ref_d = [float(np.median(v)) for v in zip(*ref_dl)] if ref_dl else None
    for f in aktif:
        d = dilimler(f)
        f["fark"] = {k: round(f[k] - ref[k], 3) for k in ref if f.get(k) is not None and ref[k] is not None}
        f["dilim_fark"] = [round(a - b, 3) for a, b in zip(d, ref_d)] if d and ref_d else None
        f["dilim_gecen"] = sum(1 for x in f["dilim_fark"] if x > 0) if f["dilim_fark"] else None
    return {"supheli": [f["kod"] for f in F if f["supheli"] and f["tur"] == "Hisse Senedi Şemsiye Fonu"],
            "endeks_fonlari": [f["kod"] for f in ref_f], "endeks_medyan": ref, "endeks_dilim_medyan": ref_d, "aktif": aktif}


def arsivle(tarih, fonlar):
    os.makedirs(ARSIV, exist_ok=True)
    yol = f"{ARSIV}/{tarih}.json"
    if os.path.exists(yol):
        return False
    json.dump({"tarih": tarih, "fon_sayisi": len(fonlar), "fonlar": fonlar}, open(yol, "w", encoding="utf-8"), ensure_ascii=False)
    return True


def arsiv_oku():
    return {os.path.basename(y)[:10]: json.load(open(y, encoding="utf-8")) for y in sorted(glob.glob(f"{ARSIV}/*.json"))}


def eslestir(tarihler):
    """Her olusum tarihi icin 91 +/- 10 gun sonraki goruntu."""
    out = []
    d = [dt.date.fromisoformat(t) for t in tarihler]
    for i, t0 in enumerate(d):
        aday = [(abs((t1 - t0).days - ILERI_GUN), t1) for t1 in d[i + 1:] if abs((t1 - t0).days - ILERI_GUN) <= TOLERANS]
        if aday:
            out.append((t0.isoformat(), min(aday)[1].isoformat()))
    return out


def kalicilik(arsiv):
    """On kayitli test: ucte bir ust (6 ay farki) - ucte bir alt; ileri = 3 ay sonraki goruntunun a3'u eksi endeks medyani."""
    satir = []
    for t0, t1 in eslestir(list(arsiv)):
        k0, k1 = kesit(arsiv[t0]["fonlar"]), kesit(arsiv[t1]["fonlar"])
        ileri = {f["kod"]: f["fark"].get("a3") for f in k1["aktif"] if f["fark"].get("a3") is not None}
        olus = [(f["kod"], f["fark"]["a6"]) for f in k0["aktif"] if f["fark"].get("a6") is not None]
        if len(olus) < 30:
            continue
        olus.sort(key=lambda x: x[1])
        n3 = len(olus) // 3
        alt, ust = [k for k, _ in olus[:n3]], [k for k, _ in olus[-n3:]]
        u = [ileri[k] for k in ust if k in ileri]
        a = [ileri[k] for k in alt if k in ileri]
        kayip = {"ust": len(ust) - len(u), "alt": len(alt) - len(a)}
        if len(u) < 10 or len(a) < 10:
            continue
        uygun = [k for k, _ in olus if k in ileri]
        satir.append({"olusum": t0, "olcum": t1, "ust_ileri": round(float(np.mean(u)), 3), "alt_ileri": round(float(np.mean(a)), 3),
                      "fark": round(float(np.mean(u) - np.mean(a)), 3), "n_ust": len(u), "n_alt": len(a), "kayip": kayip,
                      "_u": u, "_a": a, "_uygun": uygun, "_ileri": {k: ileri[k] for k in uygun}})
    return satir


EK1 = "ON_KAYIT_FON_KALICILIK_EK1.md"


def ortusmeyen(satir, ara=85):
    """16.12 (paket159; kurul): en az 85 gun arayla secilen olusumlar (3 aylik ileri pencereler ortusmez)."""
    out, son = [], None
    for s_ in sorted(satir, key=lambda x: x["olusum"]):
        t = dt.date.fromisoformat(s_["olusum"])
        if son is None or (t - son).days >= ara:
            out.append(s_)
            son = t
    return out


def kalici_plasebo(satir, rng, n=SIM):
    """16.12 (paket159; kurul): fonlara TUM olusumlarda ayni rastgele sira verilir (aylar arasi fon duzeyi baglilik korunur);
    her olusumda ust/alt grup bu siraya gore, gercek grup buyuklukleriyle secilir."""
    kodlar = sorted({k for s_ in satir for k in s_["_uygun"]})
    sim = np.empty(n)
    for i in range(n):
        anahtar = dict(zip(kodlar, rng.random(len(kodlar))))
        v = []
        for s_ in satir:
            sira = sorted(s_["_uygun"], key=lambda k: anahtar[k])
            nu, na = len(s_["_u"]), len(s_["_a"])
            v.append(np.mean([s_["_ileri"][k] for k in sira[-nu:]]) - np.mean([s_["_ileri"][k] for k in sira[:na]]))
        sim[i] = np.mean(v)
    return sim


def hukum(satir, onayli):
    if len(satir) < MIN_OLUSUM:
        return {"olusum": len(satir), "gereken": MIN_OLUSUM, "hukum": "BEKLIYOR"}
    farklar = np.array([s["fark"] for s in satir])
    p = float((kalici_plasebo(satir, np.random.default_rng(TOHUM)) >= farklar.mean()).mean())
    ort = ortusmeyen(satir)
    kay_u, kay_a = sum(s_["kayip"]["ust"] for s_ in satir), sum(s_["kayip"]["alt"] for s_ in satir)
    out = {"olusum": len(satir), "ort_fark": round(float(farklar.mean()), 3), "pozitif_olusum": int((farklar > 0).sum()), "plasebo_p": round(p, 4),
           "ortusmeyen_olusum": len(ort), "ortusmeyen_ort_fark": round(float(np.mean([s_["fark"] for s_ in ort])), 3),
           "kayip_fon": {"ust": kay_u, "alt": kay_a}}
    if not onayli:
        out["hukum"] = "BILGI (on kayit ya da ek onaysiz)"
    else:
        out["hukum"] = ("KALICILIK_VAR" if out["ort_fark"] > 0 and p < 0.05 and out["pozitif_olusum"] >= 2 * len(satir) / 3
                        and out["ortusmeyen_ort_fark"] > 0 else "KALICILIK_YOK")
    return out


def md(son, k, test, uyari):
    L = ["# Fon getiri karsilastirmasi ve kalicilik testi (bilgi katmani; fon onerisi degildir)", "",
         f"Son goruntu: TEFAS disa aktarim {son} (Altug'un elle yukledigi dosya). Getiriler gider sonrasi, vergi oncesi.", ""]
    L += [f"⚠ {u}" for u in uyari]
    em = k["endeks_medyan"]
    akt = k["aktif"]
    L += [f"Kiyas: BIST 30/100 endeks fonlari medyani ({', '.join(k['endeks_fonlari'])}): 1 ay %{em['a1']:.1f}, 3 ay %{em['a3']:.1f}, "
          f"6 ay %{em['a6']:.1f}, 1 yil %{em['y1']:.1f}." if em.get("y1") is not None else "Kiyas: endeks fonu bulunamadi.", ""]
    y1 = [f["y1"] for f in akt if f.get("y1") is not None]
    b = [f for f in akt if f["banka"]]
    L += [f"- Aktif BIST hisse fonu: {len(akt)} (banka {len(b)}). 1 yil medyani %{np.median(y1):.1f}; endeks fonu medyanini 1 yilda gecen "
          f"{sum(1 for f in akt if (f['fark'].get('y1') or -1) > 0)}.",
          f"- Ortusmeyen 4 donemin (son 1 ay, 1-3, 3-6, 6-12 ay) hepsinde endeksi gecen: {sum(1 for f in akt if f.get('dilim_gecen') == 4)}; "
          f"en az 3'unde: {sum(1 for f in akt if (f.get('dilim_gecen') or 0) >= 3)}.",
          f"- Supheli veri nedeniyle karsilastirma disi (bir donemde < -%90 ya da > +%500): {', '.join(k['supheli']) or '-'}.", ""]
    L += ["| Fon | Kurucu turu | 1 yil % | Dilim farklari (1A, 1-3A, 3-6A, 6-12A; puan) | Gecen dilim |", "|---|---|---|---|---|"]
    for f in sorted([f for f in akt if (f.get("dilim_gecen") or 0) >= 3], key=lambda f: (-f["dilim_gecen"], -(f.get("y1") or 0))):
        L.append(f"| {f['kod']} {f['ad'][:48]} | {'banka' if f['banka'] else 'diger'} | {f['y1']:.1f} | {', '.join(f'{x:+.1f}' for x in f['dilim_fark'])} | {f['dilim_gecen']} |")
    L += ["", "**Bu liste secim onerisi degildir; kaniti yoktur.** Gecmis getiri sirasinin ileriyi tahmin edip etmedigi asagidaki on kayitli "
          "testle olculur.", "", "## Kalicilik testi (ON_KAYIT_FON_KALICILIK)", "",
          f"Olusum: {test.get('olusum')} / gereken {MIN_OLUSUM}. Hukum: **{test.get('hukum')}**"
          + (f" (ort. fark {test['ort_fark']} puan, pozitif olusum {test['pozitif_olusum']}, plasebo p {test['plasebo_p']}; ortusmeyen "
             f"{test['ortusmeyen_olusum']} olusum ort. {test['ortusmeyen_ort_fark']}; olcumde bulunmayan fon ust {test['kayip_fon']['ust']} / alt "
             f"{test['kayip_fon']['alt']})" if "ort_fark" in test else ""),
          "", "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


def main():
    uyari = []
    for y in sorted(glob.glob(f"{GIRDI}/*.xlsx")):
        try:
            t, fonlar = excel_oku(y)
            if arsivle(t, fonlar):
                print(f"arsive eklendi: {t} ({len(fonlar)} fon) <- {os.path.basename(y)}")
        except Exception as e:                                         # noqa: BLE001
            uyari.append(f"{os.path.basename(y)} okunamadi: {type(e).__name__}: {str(e)[:100]}")
    arsiv = arsiv_oku()
    if not arsiv:
        print("Fon getiri: arsiv bos")
        return 0
    son = max(arsiv)
    gun = (dt.date.today() - dt.date.fromisoformat(son)).days
    if gun > 40:
        uyari.append(f"Son goruntu {gun} gun once; aylik yukleme kacirilmis olabilir.")
    k = kesit(arsiv[son]["fonlar"])
    satir = kalicilik(arsiv)
    test = hukum(satir, bool(onay_tarihi() and onay_tarihi(EK1)))
    os.makedirs(KOK, exist_ok=True)
    json.dump({"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "son_goruntu": son, "goruntu_sayisi": len(arsiv),
               "endeks_medyan": k["endeks_medyan"], "endeks_dilim_medyan": k["endeks_dilim_medyan"],
               "aktif": [{x: f.get(x) for x in ("kod", "ad", "banka", "risk", "a1", "a3", "a6", "y1", "y3", "fark", "dilim_fark", "dilim_gecen")} for f in k["aktif"]],
               "kalicilik": {"olusumlar": [{a: b for a, b in s.items() if not a.startswith("_")} for s in satir], "test": test}, "uyarilar": uyari},
              open(f"{KOK}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{KOK}/sonuc.md", "w", encoding="utf-8").write(md(son, k, test, uyari))
    print(f"Fon getiri: goruntu {len(arsiv)}, son {son}, aktif {len(k['aktif'])}, kalicilik {test.get('hukum')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
