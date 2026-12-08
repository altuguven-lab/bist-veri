#!/usr/bin/env python3
"""FIYAT DUZELTME KONTROLU (07.12.2026, paket83). SALT VERI KONTROLU; olcum kurallarini degistirmez.

Soru: Geriye testlerde ve karnede kullanilan Yahoo fiyat serisi bedelsiz sermaye artirimlarini dogru duzeltiyor mu?
  Depodaki duzeltme (ma610_tarama.bolunme_duzelt) yalniz tek gunde kapanis orani < 0,85 olan sicramalari bedelsiz sayar;
  %17'den kucuk bedelsizler (oran > 0,85) bu esikten KACAR ve seride gercek bir dusus gibi kalir.
Birincil kaynak: KAP arsivi (data/arsiv/kap) - "bedelsiz" + hak kullanim/pay alma hakki/dagitim baslangici bildirimleri.
Kontrol, her KAP bedelsiz dagitim bildirimi icin, bildirimden 3 islem gunu once ile 15 islem gunu sonra arasindaki pencerede:
  YAHOO_DUZELTMIS : Yahoo'nun 'Stock Splits' kaydi var (yalniz yfinance saglayicisinda bilinir)
  ESIK_YAKALAR    : ham seride tek gunde kapanis orani < 0,85 (bolunme_duzelt duzeltir)
  ESIK_KACIRIR    : en buyuk tek gun dususu 0,85 <= oran < 0,97 ve XU100'e gore en az 3 puan (bedelsiz olabilir; duzeltilmez)
  IZ_YOK          : pencerede belirgin sicrama yok (dagitim pencere disinda ya da oran cok kucuk)
Ayrica resmi kapanis capraz kontrolu: Borsa Istanbul endeks agirlik dosyasindaki pay fiyati (veri tarihinde) ile serinin
o gunku kapanisi; fark > %1 ise bayrak.
Saglayici: FIYAT_SAGLAYICI=yfinance (Actions; ham Close + Stock Splits) ya da yerel (depo arsivi; split bilgisi yok).
Ek duzeltme (KAP_PDF=1, Actions): ESIK_KACIRIR satirlarinda KAP BildirimPdf'inden bedelsiz orani okunur (kap_pdf_ozet.alanlar);
  gozlenen XU100-goreli tek gun orani teorik orana (1 / (1 + oran)) en fazla 0,03 yakinsa data/fiyat_kontrol/bedelsiz_ek.json'a
  yazilir ve ma610_tarama.bolunme_duzelt(c, kod) bu duzeltmeyi uygular (h_testleri ve alarm_karne fiyat cekimi).
Cikti: data/fiyat_kontrol/sonuc.json, sonuc.md
"""
import datetime as dt
import glob
import gzip
import json
import os
import re

import pandas as pd

CIKTI = "data/fiyat_kontrol"
ESIK = 0.85
KUCUK = 0.97
GORELI_PUAN = 3.0
ONCE, SONRA = 3, 15
DAGITIM_RE = re.compile(r"hak kullan|pay alma hakk|da[gğ][iı]t[iı]m|ba[sş]lang[iı][cç]", re.I)


def kap_bedelsiz(kok="data/arsiv/kap"):
    """[(kod, yayin_tarihi)] bedelsiz dagitim bildirimleri (kod basina gun tekil; ayni kodda 10 gun icindeki tekrar atilir)."""
    ham = kap_bedelsiz_kayit(kok)
    out, son = [], {}
    for k, g, _, _ in ham:
        if k in son and (pd.Timestamp(g) - pd.Timestamp(son[k])).days <= 10:
            continue
        son[k] = g
        out.append((k, g))
    return out


def kap_bedelsiz_kayit(kok="data/arsiv/kap"):
    """[(kod, yayin_tarihi, disclosureIndex, kod_sayisi)] bedelsiz dagitim bildirimleri, tarih sirali."""
    out = set()
    for yol in sorted(glob.glob(f"{kok}/*/*/*.json.gz")):
        try:
            d = json.load(gzip.open(yol))
        except Exception:
            continue
        for b in d.get("bildirimler") or []:
            t = f"{b.get('subject') or ''} | {b.get('summary') or ''}"
            if "bedelsiz" not in t.lower() or not DAGITIM_RE.search(t):
                continue
            m = re.match(r"(\d{2})\.(\d{2})\.(\d{4})", b.get("publishDate") or "")
            if not m:
                continue
            g = f"{m.group(3)}-{m.group(2)}-{m.group(1)}"
            kodlar = [k for k in (b.get("stockCodes") or "").replace(" ", "").split(",") if k]
            for k in kodlar:
                out.add((k, g, b.get("disclosureIndex"), len(kodlar)))
    return sorted(out, key=lambda x: (x[1], x[0]))


EK_DOSYA = "data/fiyat_kontrol/bedelsiz_ek.json"
TUTARLILIK = 0.03


def kap_oran(kap_id):
    """KAP BildirimPdf -> bedelsiz oran (% sermaye) ya da None. robots.txt'e uyulur (kurum_taramasi.getir)."""
    import kap_pdf_ozet as kpo
    import kurum_taramasi as kt
    try:
        yazi = kpo.pdf_metin(kt.getir(kpo.PDF_URL.format(kap_id), zaman=60))
        v = kpo.alanlar(yazi).get("bedelsiz_oran_yuzde")
        x = float(str(v).replace(".", "").replace(",", ".")) if v else None
        return x if x and 0 < x <= 2000 else None
    except Exception:
        return None


def ek_duzeltmeler(satir, kayitlar):
    """ESIK_KACIRIR satirlari icin KAP PDF'inden bedelsiz orani; gozlenen piyasa-goreli oranla tutarliysa ek duzeltme.
    Donus: {kod: [{gun, carpan, oran_yuzde, kap_id, gozlenen}]}. Tek kodlu bildirimler kullanilir."""
    out = {}
    for r in satir:
        if r["sinif"] != "ESIK_KACIRIR":
            continue
        adaylar = [x for x in kayitlar if x[0] == r["kod"] and x[3] == 1 and abs((pd.Timestamp(x[1]) - pd.Timestamp(r["kap_tarihi"])).days) <= 30]
        for _, g, kid, _ in adaylar:
            x = kap_oran(kid)
            if not x:
                continue
            teorik = 1 / (1 + x / 100)
            gozlenen = r["oran"] / (r.get("xu100_oran") or 1.0)
            r["kap_oran_yuzde"], r["teorik_oran"] = x, round(teorik, 4)
            if abs(gozlenen - teorik) <= TUTARLILIK:
                r["ek_duzeltme"] = True
                out.setdefault(r["kod"], []).append({"gun": r["gun"], "carpan": round(1 + x / 100, 6), "oran_yuzde": x, "kap_id": kid,
                                                     "gozlenen_goreli_oran": round(gozlenen, 4)})
                break
    return out


def seri_yfinance(kodlar, bas):
    import yfinance as yf
    C, S = {}, {}
    for k in kodlar:
        try:
            h = yf.Ticker(k + ".IS").history(start=bas, interval="1d", auto_adjust=False, actions=True)
            h.index = pd.to_datetime(h.index).tz_localize(None).normalize()
            C[k] = h["Close"][h["Close"] > 0]
            if "Stock Splits" in h:
                s = h["Stock Splits"]
                S[k] = {d.date().isoformat(): float(v) for d, v in s[s > 0].items()}
        except Exception:
            continue
    return pd.DataFrame(C).sort_index(), S


def seri_yerel(kodlar):
    import fiyat_yerel
    return fiyat_yerel.panel(list(kodlar)), {}


def siniflandir(c, xu, g, splits):
    """c: hisse kapanis Series, xu: XU100 Series, g: KAP yayin tarihi (str). Donus: (sinif, ayrinti)."""
    if c is None or c.dropna().empty:
        return "FIYAT_YOK", {}
    c = c.dropna()
    t = pd.Timestamp(g)
    i = c.index.searchsorted(t)
    if i >= len(c) or i == 0:
        return "PENCERE_DISI", {}
    lo, hi = max(1, i - ONCE), min(len(c) - 1, i + SONRA)
    w = c.iloc[lo - 1: hi + 1]
    oran = (w / w.shift(1)).dropna()
    if oran.empty:
        return "PENCERE_DISI", {}
    gun = oran.idxmin()
    o = float(oran.min())
    sp = [d for d in splits if (c.index[lo - 1].date().isoformat() <= d <= c.index[hi].date().isoformat())]
    if sp:
        return "YAHOO_DUZELTMIS", {"split_gunu": sp, "oran": [splits[d] for d in sp]}
    if o < ESIK:
        return "ESIK_YAKALAR", {"gun": gun.date().isoformat(), "oran": round(o, 4)}
    xo = None
    if xu is not None and gun in xu.index:
        j = xu.index.get_loc(gun)
        if j > 0:
            xo = float(xu.iloc[j] / xu.iloc[j - 1])
    goreli = (o - (xo or 1.0)) * 100
    if o < KUCUK and goreli <= -GORELI_PUAN:
        return "ESIK_KACIRIR", {"gun": gun.date().isoformat(), "oran": round(o, 4), "xu100_oran": None if xo is None else round(xo, 4),
                                "goreli_puan": round(goreli, 2)}
    return "IZ_YOK", {"en_buyuk_dusus_oran": round(o, 4)}


def resmi_kapanis_kontrol(C):
    """Endeks agirlik dosyasindaki PAY FIYATI (veri tarihi) ile serinin o gunku kapanisi."""
    try:
        import sektor_resmi
        yol = sektor_resmi.son_dosya()
        acici = gzip.open if yol.endswith(".gz") else open
        metin = acici(yol, "rb").read().decode("utf-8", errors="replace").splitlines()
    except Exception:
        return {"durum": "dosya yok"}
    fiyat, tarih = {}, None
    for s in metin[2:]:
        r = s.split(";")
        if len(r) > 13 and r[1] == "XU100":
            try:
                fiyat[r[9].split(".")[0]] = float(r[13])
                tarih = tarih or r[0]
            except ValueError:
                pass
    if not tarih:
        return {"durum": "fiyat yok"}
    g = pd.Timestamp(dt.datetime.strptime(tarih, "%d/%m/%Y").date())
    if g not in C.index:
        return {"durum": f"seride {g.date()} yok", "veri_tarihi": str(g.date())}
    fark = {}
    for k, p in fiyat.items():
        if k in C.columns and pd.notna(C.at[g, k]) and p:
            fark[k] = round((float(C.at[g, k]) / p - 1) * 100, 3)
    bay = {k: v for k, v in fark.items() if abs(v) > 1.0}
    return {"durum": "OK", "veri_tarihi": str(g.date()), "karsilastirilan": len(fark), "fark_gt_1pct": dict(sorted(bay.items())),
            "medyan_mutlak_fark_pct": round(float(pd.Series(fark).abs().median()), 3) if fark else None}


def main():
    sag = os.environ.get("FIYAT_SAGLAYICI", "yerel")
    olaylar = kap_bedelsiz()
    try:
        evren = {l.split("#")[0].strip().upper() for l in open("config/bist100_uyeler.txt", encoding="utf-8") if l.split("#")[0].strip()}
    except OSError:
        evren = set()
    olaylar = [(k, g) for k, g in olaylar if not evren or k in evren]
    kodlar = sorted({k for k, _ in olaylar}) + ["XU100"]
    bas = min((g for _, g in olaylar), default="2021-01-01")
    C, S = seri_yfinance(kodlar, bas) if sag == "yfinance" else seri_yerel(kodlar)
    xu = C["XU100"] if "XU100" in C else None
    satir = []
    for k, g in olaylar:
        sinif, ay = siniflandir(C[k] if k in C else None, xu, g, S.get(k, {}))
        satir.append({"kod": k, "kap_tarihi": g, "sinif": sinif, **ay})
    from collections import Counter
    say = Counter(r["sinif"] for r in satir)
    rk = resmi_kapanis_kontrol(C)
    ek = None
    if os.environ.get("KAP_PDF", "0") == "1":
        ek = ek_duzeltmeler(satir, kap_bedelsiz_kayit())
        os.makedirs(CIKTI, exist_ok=True)
        json.dump({"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "tutarlilik": TUTARLILIK,
                   "kural": "KAP PDF'indeki bedelsiz orani ile gozlenen (XU100'e gore) tek gun orani en fazla 0,03 farkliysa eklenir",
                   "duzeltmeler": ek}, open(EK_DOSYA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "saglayici": sag, "esik": ESIK, "kucuk_esik": KUCUK,
           "kap_olay": len(satir), "sayim": dict(say), "kacirilan": [r for r in satir if r["sinif"] == "ESIK_KACIRIR"],
           "resmi_kapanis": rk, "ek_duzeltme": ek, "tablo": satir,
           "not": "ESIK_KACIRIR bedelsiz kaniti degildir; KAP bildirimindeki oranla elle karsilastirilmalidir. Yerel saglayicida split bilgisi yoktur."}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(out, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Fiyat duzeltme kontrolu (KAP bedelsiz bildirimleri <-> fiyat serisi)", "",
         f"Saglayici: {sag} · KAP bedelsiz dagitim bildirimi (BIST100 evreni): {len(satir)} · sayim: {dict(say)}", "",
         f"Resmi kapanis capraz kontrolu: {rk}", "", "## Esigin kacirdigi olasi bedelsizler", "",
         "| Kod | KAP tarihi | Gun | Kapanis orani | XU100 orani | Goreli puan | KAP bedelsiz % | Ek duzeltme |", "|---|---|---|---|---|---|---|---|"] + \
        [f"| {r['kod']} | {r['kap_tarihi']} | {r.get('gun')} | {r.get('oran')} | {r.get('xu100_oran')} | {r.get('goreli_puan')} | "
         f"{r.get('kap_oran_yuzde', '-')} | {'evet' if r.get('ek_duzeltme') else '-'} |" for r in out["kacirilan"]] + \
        ["", out["not"], "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
    # 08.12 (paket87): H10d uc olaylarin tek tek fiyat dogrulamasi (ayni saglayici; cikti data/fiyat_kontrol/uc_olay)
    try:
        import uc_olay_dogrulama
        uc_olay_dogrulama.main()
    except Exception as e:
        print(f"UYARI: uc olay dogrulama: {e}")
