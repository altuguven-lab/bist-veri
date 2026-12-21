#!/usr/bin/env python3
"""
ADAY KARTI VE ISLEM MASASI ALANLARI (18.12.2026, paket183; dis kurul 18.12, madde 5) - SALT BILGI, OLCUME GIRMEZ, TAVSIYE DEGILDIR.

Her ARASTIR adayi icin KARAR ANINDA BILINEN bilgiler tek kartta: gun ve karar kesimi, yayin zamani, F/T/A gerekcesi, RS20 ve evren
sirasi, sektor ve sektor RS20 medyanina gore fark, likidite (20 gun ortalama TL islem hacmi, dilim), gun ici aralik (spread vekili),
dogrulanmis KAP olayi (birincil) ile ikincil basliklarin ayrimi (aday_bilgi.py), veri tazeligi ve tez iptal seviyesi (KURAL ONERISI:
son 20 islem gununun en dusuk kapanisi; olculmedi).
Islem masasi (d+1 ve d+10 verisi geldikce dolar): ilk uygulanabilir islem zamani, karar fiyati (d kapanis) - gerceklesebilir fiyat
(d+1 acilis), acilis boslugu, tavan/taban (%9,5+) nedeniyle gerceklesmeme riski, VARSAYILAN kayma (likidite dilimine gore; gozlenen
alis-satis farki depoda yok) ve maliyet stresi (gidis-donus %0,25 / %0,50 / %1,00 + kayma). Veri yoksa alan bos, nedeni yazili.
Karar ani alanlari data/aday_tablosu/kart_arsiv/YYYY-MM.jsonl'e BIR KEZ yazilir (gun|kod anahtari; sonradan degismez).
aday_tablosu.py bu dosyayi okumaz; skor, secim ve olcum degismez.
Cikti: data/aday_tablosu/kart.json / kart.md, kart_arsiv/
"""
import datetime as dt
import glob
import gzip
import json
import os
import sys

import numpy as np

KOK = "data/aday_tablosu"
ARSIV_FIYAT = "data/arsiv/gunluk"
KART_ARSIV = f"{KOK}/kart_arsiv"
HARITA = "data/arsiv/endeks_agirlik/sektor_resmi/harita.json"
H, GUN_SAYISI = 10, 10
LIKIDITE_DILIM = ((5e8, "yuksek", 0.05), (1e8, "orta", 0.10), (0, "dusuk", 0.25))    # TL; tek yon kayma VARSAYIMI (%)
STRES = (0.25, 0.50, 1.00)                                                            # gidis-donus maliyet (%)
LIMIT = 9.5                                                                           # BIST pay fiyat limiti %10; %9,5+ bosluk


def oku(yol, vars=None):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return vars


def ham_seri(kok=ARSIV_FIYAT):
    """{gun: {kod: (acilis, yuksek, dusuk, kapanis, hacim)}} - BIST gunluk arsiv (aday tablosuyla ayni dosyalar, yuksek/dusuk dahil)."""
    out = {}
    for f in sorted(glob.glob(f"{kok}/*/*/*.json.gz")):
        try:
            d = json.load(gzip.open(f))
            gun = d.get("tarih") or "-".join(f.split("/")[-3:]).replace(".json.gz", "")
            out[gun] = {k: tuple(float(x or 0) for x in v[:5]) for k, v in d["veri"].items() if v and v[3]}
        except Exception:                                              # noqa: BLE001
            continue
    return dict(sorted(out.items()))


def likidite(seri, gunler, i, kod, n=20):
    v = [seri[g][kod][3] * seri[g][kod][4] for g in gunler[max(0, i - n + 1):i + 1] if kod in seri[g]]
    if len(v) < 5:
        return None, None, None
    ort = float(np.mean(v))
    for esik, ad, kayma in LIKIDITE_DILIM:
        if ort >= esik:
            return round(ort / 1e6, 1), ad, kayma
    return round(ort / 1e6, 1), "dusuk", LIKIDITE_DILIM[-1][2]


def aralik(seri, gunler, i, kod, n=20):
    v = [(seri[g][kod][1] - seri[g][kod][2]) / seri[g][kod][3] * 100 for g in gunler[max(0, i - n + 1):i + 1]
         if kod in seri[g] and seri[g][kod][3] > 0 and seri[g][kod][1] > 0]
    return round(float(np.median(v)), 2) if len(v) >= 5 else None


def iptal_seviyesi(seri, gunler, i, kod, n=20):
    v = [seri[g][kod][3] for g in gunler[max(0, i - n + 1):i + 1] if kod in seri[g]]
    return round(min(v), 4) if len(v) >= 5 else None


def karar_alanlari(k, kod, seri, gunler, sektor, yz, bilgi_satir=None):
    """Karar aninda (d kapanisi) bilinenler. Gelecek veri kullanilmaz."""
    gun = k["gun"]
    i = gunler.index(gun) if gun in gunler else None
    sat = {r["kod"]: r for r in k.get("satirlar", [])}
    r = sat.get(kod, {})
    rs = {c: v.get("rs20_puan") for c, v in sat.items() if v.get("rs20_puan") is not None}
    sira = sorted(rs, key=lambda c: -rs[c])
    sek = sektor.get(kod)
    akran = [rs[c] for c in rs if sektor.get(c) == sek and c != kod]
    sek_med = round(float(np.median(akran)), 2) if len(akran) >= 2 else None
    liq, dilim, kayma = likidite(seri, gunler, i, kod) if i is not None else (None, None, None)
    kap = (bilgi_satir or {}).get("kap") or []
    ikincil = (bilgi_satir or {}).get("kap_ikincil") or []
    return {"anahtar": f"{gun}|{kod}", "gun": gun, "kod": kod, "karar_kesim_tr": k.get("karar_kesim_tr"), "veri_kesimi": k.get("veri_kesimi"),
            "yayin": k.get("yayin"), "ilk_commit_utc": (yz or {}).get(gun), "uretim_utc": k.get("uretim_utc"),
            "gerekce": {"kombinasyon": r.get("kombinasyon"), "F": r.get("F"), "T": r.get("T"), "A": r.get("A"), "skor": r.get("skor"),
                        "T_kaynagi": "P3 sepeti ya da H6 G1/G2 (hangisi oldugu gunluk kayitta tutulmuyor)",
                        "A_kaynagi": "canli GIRIS sinyali + AL karari" if r.get("A") else None},
            "rs20_puan": r.get("rs20_puan"), "rs20_sira": (sira.index(kod) + 1) if kod in sira else None, "evren": len(sira),
            "sektor": sek, "sektor_rs20_medyan": sek_med,
            "sektore_gore_fark": None if sek_med is None or r.get("rs20_puan") is None else round(r["rs20_puan"] - sek_med, 2),
            "likidite_20g_mn_tl": liq, "likidite_dilimi": dilim, "kayma_varsayimi_tek_yon_pct": kayma,
            "gun_ici_aralik_medyan_pct": aralik(seri, gunler, i, kod) if i is not None else None,
            "karar_fiyati_d_kapanis": seri[gun][kod][3] if i is not None and kod in seri[gun] else None,
            "tez_iptal_seviyesi": iptal_seviyesi(seri, gunler, i, kod) if i is not None else None,
            "tez_iptal_kurali": "kapanis son 20 islem gunu en dusuk kapanisin altina iner (KURAL ONERISI; olculmedi)",
            "kap_birincil": [f"{b['tarih']} {b.get('konu') or ''}" for b in kap][:5],
            "kap_ikincil": [f"{b['tarih']} {b.get('baslik') or ''}"[:120] for b in ikincil][:5]}


def masa_alanlari(kart, seri, gunler):
    """d+1 ve d+10 verisi geldikce dolar. Yoksa neden yazilir."""
    gun, kod = kart["gun"], kart["kod"]
    if gun not in gunler:
        return {"durum": "fiyat arsivinde gun yok"}
    i = gunler.index(gun)
    zamaninda = kart.get("yayin") != "GEC_YAYIN"
    out = {"ilk_uygulanabilir_islem": "d+1 acilis seansi (09:40-10:00 TR emir toplama)" if zamaninda
           else "d+1 surekli islem (kayit d+1 acilisindan sonra yayimlandi; acilis kacirildi)"}
    if i + 1 >= len(gunler):
        return dict(out, durum="d+1 verisi bekleniyor")
    g1 = gunler[i + 1]
    if kod not in seri[g1] or kod not in seri[gun] or seri[g1][kod][0] <= 0:
        return dict(out, durum="d+1 acilis fiyati yok (islem gerceklesmemis sayilir)", gerceklesmedi=True)
    d_kap, d1_ac = seri[gun][kod][3], seri[g1][kod][0]
    bosluk = (d1_ac / d_kap - 1) * 100
    out.update({"d1_acilis": d1_ac, "acilis_boslugu_pct": round(bosluk, 2),
                "karar_ile_gerceklesebilir_fark_pct": round(bosluk, 2),
                "limit_riski": "tavan acilis: alis gerceklesmeyebilir" if bosluk >= LIMIT else
                ("taban acilis" if bosluk <= -LIMIT else None)})
    if i + H >= len(gunler):
        return dict(out, durum=f"T+10 bekleniyor ({gunler[i + H] if i + H < len(gunler) else 'tarih yok'})")
    gh = gunler[i + H]
    if kod not in seri[gh]:
        return dict(out, durum="d+10 kapanis fiyati yok")
    brut = (seri[gh][kod][3] / d1_ac - 1) * 100
    kayma = 2 * (kart.get("kayma_varsayimi_tek_yon_pct") or LIKIDITE_DILIM[-1][2])
    out.update({"durum": "OLGUN", "d10_kapanis": seri[gh][kod][3], "brut_getiri_pct": round(brut, 2),
                "net_getiri_pct": {f"maliyet_{m}": round(brut - m - kayma, 2) for m in STRES},
                "net_not": f"net = brut - gidis-donus maliyet - kayma varsayimi ({kayma:.2f} puan); kayma gozlenmedi, likidite dilimine gore varsayildi"})
    return out


def arsivle(kartlar, kok=KART_ARSIV):
    """Karar ani alanlari bir kez yazilir (gun|kod)."""
    yeni = 0
    for k in kartlar:
        yol = f"{kok}/{k['gun'][:7]}.jsonl"
        os.makedirs(kok, exist_ok=True)
        var = {json.loads(s)["anahtar"] for s in open(yol, encoding="utf-8") if s.strip()} if os.path.exists(yol) else set()
        if k["anahtar"] in var:
            continue
        with open(yol, "a", encoding="utf-8") as f:
            f.write(json.dumps(k, ensure_ascii=False) + "\n")
        yeni += 1
    return yeni


def kur(gun_sayisi=GUN_SAYISI):
    seri = ham_seri()
    gunler = list(seri)
    sektor = {k: v.get("sektor") for k, v in ((oku(HARITA, {}) or {}).get("harita") or {}).items()}
    yz = oku(f"{KOK}/yayin_zamani.json", {}) or {}
    bilgi = {r["kod"]: r for r in (oku(f"{KOK}/bilgi.json", {}) or {}).get("satirlar") or []}
    kartlar = []
    for f in sorted(glob.glob(f"{KOK}/gunluk/*.json"))[-gun_sayisi:]:
        k = oku(f, {})
        if not k or k.get("durum") == "VERI_EKSIK":
            continue
        son = f == sorted(glob.glob(f"{KOK}/gunluk/*.json"))[-1]
        for kod in k.get("arastir") or []:
            kart = karar_alanlari(k, kod, seri, gunler, sektor, yz, bilgi.get(kod) if son else None)
            kartlar.append(kart)
    return kartlar, seri, gunler


def md(kartlar, masa):
    L = ["# Aday kartlari ve islem masasi (bilgi; olcume girmez; tavsiye degildir)", "",
         "KANIT YOK: aday listesi dogrulanmadi. Kart, karar aninda bilinenleri ve islemin gercekte nasil gerceklesebilecegini gosterir; "
         "alim-satim onerisi degildir. Kayma ve tez iptal kurali VARSAYIMDIR (gozlenmedi/olculmedi).", ""]
    for k in sorted(kartlar, key=lambda x: (x["gun"], x["kod"]), reverse=True):
        m = masa.get(k["anahtar"], {})
        g = k["gerekce"]
        L += [f"## {k['gun']} · {k['kod']} ({g['kombinasyon']}; skor {g['skor']})",
              f"- Karar: kesim {k['karar_kesim_tr']} · yayin {k['yayin']} (ilk commit {k['ilk_commit_utc'] or '-'} UTC) · veri kesimi {k['veri_kesimi']}",
              f"- RS20 {k['rs20_puan']} (evrende {k['rs20_sira']}/{k['evren']}) · sektor {k['sektor'] or '?'} medyani {k['sektor_rs20_medyan']} "
              f"→ fark {k['sektore_gore_fark']}",
              f"- Likidite 20g ort. {k['likidite_20g_mn_tl']} mn TL ({k['likidite_dilimi']}) · gun ici aralik medyani %{k['gun_ici_aralik_medyan_pct']} "
              f"· kayma varsayimi tek yon %{k['kayma_varsayimi_tek_yon_pct']}",
              f"- Karar fiyati (d kapanis) {k['karar_fiyati_d_kapanis']} · tez iptal seviyesi {k['tez_iptal_seviyesi']} ({k['tez_iptal_kurali']})",
              f"- KAP birincil ✅: {'; '.join(k['kap_birincil']) or 'son 5 gunde yok'} · ikincil ◐: {'; '.join(k['kap_ikincil']) or '-'}",
              f"- Masa: {m.get('ilk_uygulanabilir_islem', '-')} · durum {m.get('durum', '-')}"
              + (f" · d+1 acilis {m['d1_acilis']} (bosluk %{m['acilis_boslugu_pct']})" if m.get("d1_acilis") else "")
              + (f" · {m['limit_riski']}" if m.get("limit_riski") else "")
              + (f" · brut %{m['brut_getiri_pct']}, net {m['net_getiri_pct']}" if m.get("brut_getiri_pct") is not None else ""), ""]
    L.append("Gozlem amaclidir, tavsiye degildir.")
    return "\n".join(L) + "\n"


def main():
    kartlar, seri, gunler = kur()
    masa = {k["anahtar"]: masa_alanlari(k, seri, gunler) for k in kartlar}
    yeni = arsivle(kartlar)
    os.makedirs(KOK, exist_ok=True)
    json.dump({"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "kartlar": kartlar, "masa": masa,
               "not": "Salt bilgi; olcume girmez. Kayma ve tez iptal kurali varsayim. Gozlem amaclidir, tavsiye degildir."},
              open(f"{KOK}/kart.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{KOK}/kart.md", "w", encoding="utf-8").write(md(kartlar, masa))
    print(f"Aday kart: {len(kartlar)} kart, arsive yeni {yeni}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
