#!/usr/bin/env python3
"""
ADAY TABLOSU - BILGI KATMANI: SON 5 GUN KAP / RESMI GAZETE (18.12.2026, paket181) - SALT BILGI, OLCUME GIRMEZ.

Altug 18.12: "aday listesi icin daha iyi karar verme noktasina yaklastik mi" -> on kayitli olcum (aday_tablosu.py, ON_KAYIT_*)
DEGISMEDEN, son aday listesindeki ARASTIR + IZLE hisseleri icin son 5 takvim gunundeki olaylar yan yana konur:
  - KAP birincil: data/kap_liste/arsiv (elle yuklenen KAP listesi; devre kesici bildirimleri haric)
  - KAP ikincil: data/kap_ikincil.json (haber sitelerinin KAP basliklari; teyit KAP'tan)
  - Resmi Gazete: data/resmi_gazete.json 'onemli' kalemler, config/rg_sektor.yml ile KABA sektor eslesmesi
Bu dosya skor, durum, ARASTIR/IZLE secimi ya da herhangi bir olcum alanini DEGISTIRMEZ; aday_tablosu.py bu dosyayi okumaz.
Cikti: data/aday_tablosu/bilgi.json / bilgi.md. Gozlem amaclidir, tavsiye degildir.
"""
import datetime as dt
import glob
import json
import os
import re
import sys

TR = dt.timezone(dt.timedelta(hours=3))
GUN = 5
HARITA = "data/arsiv/endeks_agirlik/sektor_resmi/harita.json"
CIKTI = "data/aday_tablosu/bilgi"
DEVRE = re.compile(r"Devre Kesici", re.I)


def oku(yol, vars=None):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return vars


def rg_kurallari(yol="config/rg_sektor.yml"):
    try:
        import yaml
        return [(re.compile(k["desen"], re.I), k["sektorler"]) for k in yaml.safe_load(open(yol, encoding="utf-8")) or []]
    except Exception:                                                  # noqa: BLE001
        return []


def son_aday(kok="data/aday_tablosu/gunluk"):
    g = sorted(glob.glob(f"{kok}/*.json"))
    d = oku(g[-1], {}) if g else {}
    hisse = {k: "ARASTIR" for k in d.get("arastir") or []}
    for k in d.get("izle") or []:
        hisse.setdefault(k, "IZLE")
    return d.get("gun"), hisse


def kap_birincil(kodlar, sinir, kok="data/kap_liste/arsiv"):
    out = {k: [] for k in kodlar}
    for y in sorted(glob.glob(f"{kok}/*.jsonl"))[-2:]:
        for s in open(y, encoding="utf-8"):
            if not s.strip():
                continue
            b = json.loads(s)
            if (b.get("tarih") or "")[:10] < sinir or DEVRE.search(b.get("konu") or ""):
                continue
            for k in [x.strip() for x in (b.get("kod") or "").split(",")]:
                if k in out:
                    out[k].append({"tarih": b["tarih"], "tip": b.get("tip"), "konu": b.get("konu"), "ozet": (b.get("ozet") or "")[:140],
                                   "teyit": "✅ KAP listesi (birincil)"})
    return out


def kap_ikincil(kodlar, sinir, yol="data/kap_ikincil.json"):
    out = {k: [] for k in kodlar}
    for o in (oku(yol, {}) or {}).get("ogeler") or []:
        t = o.get("baslik_tarihi") or o.get("tarih") or ""
        if t[:10] < sinir or DEVRE.search(o.get("baslik") or ""):
            continue
        for k in o.get("kodlar") or []:
            if k in out:
                out[k].append({"tarih": t, "baslik": (o.get("baslik") or "")[:140], "link": o.get("link"),
                               "teyit": "◐ ikincil (KAP'tan teyit edilmeli)"})
    return out


def rg_sektor(kodlar, sektor, sinir, kurallar, yol="data/resmi_gazete.json"):
    out = {k: [] for k in kodlar}
    for g in (oku(yol, {}) or {}).get("gunler") or []:
        if g.get("gun", "") < sinir:
            continue
        for o in g.get("ogeler") or []:
            if not o.get("onemli"):
                continue
            metin = f"{o.get('baslik', '')} {o.get('kurum') or ''}"
            hedef = {s for d, ss in kurallar if d.search(metin) for s in ss}
            for k in kodlar:
                if sektor.get(k) in hedef:
                    out[k].append({"gun": g["gun"], "baslik": o["baslik"].lstrip("– ").strip()[:140], "link": o["link"],
                                   "sektor": sektor[k], "teyit": "✅ Resmi Gazete (baslik) · sektor eslesmesi kaba ◐"})
    return out


def kur(bugun=None):
    bugun = bugun or dt.datetime.now(TR).date()
    sinir = (bugun - dt.timedelta(days=GUN - 1)).isoformat()
    gun, hisse = son_aday()
    sektor = {k: v.get("sektor") for k, v in ((oku(HARITA, {}) or {}).get("harita") or {}).items()}
    kodlar = list(hisse)
    kb, ki, rg = kap_birincil(kodlar, sinir), kap_ikincil(kodlar, sinir), rg_sektor(kodlar, sektor, sinir, rg_kurallari())
    satirlar = [{"kod": k, "durum": hisse[k], "sektor": sektor.get(k), "kap": kb[k], "kap_ikincil": ki[k], "resmi_gazete": rg[k]}
                for k in kodlar]
    kap_tarih = max((b["tarih"] for v in kb.values() for b in v), default=None)
    return {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "aday_gunu": gun, "pencere_bas": sinir,
            "kap_liste_son_kayit": kap_tarih, "satirlar": satirlar,
            "not": "Salt bilgi; aday_tablosu olcumune, skora ve ARASTIR/IZLE secimine girmez. Gozlem amaclidir, tavsiye degildir."}


def md(d):
    L = [f"# Aday tablosu - bilgi katmani: son {GUN} gun KAP / Resmi Gazete (olcume girmez; tavsiye degildir)", "",
         f"Uretim {d['uretim_utc']} UTC | aday gunu {d['aday_gunu']} | pencere {d['pencere_bas']} → bugun | "
         f"KAP listesi son kayit {d['kap_liste_son_kayit'] or '-'}", "",
         "KANIT YOK: aday listesi dogrulanmadi. Bu katman yalniz 'bu hisseyle ilgili bilinmesi gereken bir gelisme var mi' kontrolu icindir.", ""]
    for r in d["satirlar"]:
        n = len(r["kap"]) + len(r["kap_ikincil"]) + len(r["resmi_gazete"])
        L.append(f"## {r['kod']} ({r['durum']}, {r['sektor'] or 'sektor ?'}) — {n} kayit" if n else
                 f"## {r['kod']} ({r['durum']}, {r['sektor'] or 'sektor ?'}) — son {GUN} gunde kayit yok")
        for b in sorted(r["kap"], key=lambda x: x["tarih"], reverse=True)[:6]:
            L.append(f"- {b['tarih']} · KAP {b.get('tip') or ''} · {b.get('konu') or ''}" + (f" — {b['ozet']}" if b.get("ozet") else "") + f" ({b['teyit']})")
        for b in sorted(r["kap_ikincil"], key=lambda x: x["tarih"], reverse=True)[:4]:
            L.append(f"- {b['tarih']} · [{b['baslik']}]({b['link']}) ({b['teyit']})")
        for b in r["resmi_gazete"][:4]:
            L.append(f"- {b['gun']} · RG ({b['sektor']}): [{b['baslik']}]({b['link']}) ({b['teyit']})")
        L.append("")
    L.append("Gozlem amaclidir, tavsiye degildir.")
    return "\n".join(L) + "\n"


def main():
    d = kur()
    os.makedirs(os.path.dirname(CIKTI), exist_ok=True)
    json.dump(d, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}.md", "w", encoding="utf-8").write(md(d))
    print(f"Aday bilgi: {len(d['satirlar'])} hisse, " + ", ".join(
        f"{r['kod']}:{len(r['kap'])}/{len(r['kap_ikincil'])}/{len(r['resmi_gazete'])}" for r in d["satirlar"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
