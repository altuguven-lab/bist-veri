#!/usr/bin/env python3
"""
YATIRILABILIR STRATEJIK REFERANS (17.12.2026, paket171b; dis degerlendirme 17.12, oneri 3). SALT OLCUM; hukum yok.
Gozlem amaclidir, yatirim tavsiyesi degildir.

Neden: Portfoy kiyasinda nakit, politika faizinden turetilen MODEL serisidir; 2x2'deki pasif kol da endeks (XU030) kullanir. Yatirimcinin
gercekte alabilecegi net getiri ayri bir kiyas olarak gerekli. Burada config/yatirilabilir_referans.yml'deki iki ERISILEBILIR arac
(borsada islem goren BIST 30 hisse BYF'si ve TL likidite BYF'si) gunluk kaydedilir:
  - data/yatirilabilir_referans/gunluk.csv: tarih, iki aracin kapanisi, kullanilan veri sembolu (yalniz ekleme; gecmis satir degismez)
  - Ileri donem (baslangic gununden): hisse araci vs XU030 (takip farki), likidite araci vs model nakit (politika faizi), referans portfoy
    (w hisse + 1-w likidite, ayin ilk gunu dengeleme, tek yon maliyet) brut ve stopaj senaryosuyla net.
  - Bilgi: portfoy kiyasinin ileri donemi (kayit tarihinden) icin ayni karsilastirma (2x2 A kolu ve D=P2a ile yan yana okunabilir).
w = 0,226 deneyin payidir; stratejik agirlik DEGILDIR. Stopaj satirlari vergi danismanligi degildir (teyit alanlari dosyada).
"""
import datetime as dt
import json
import os
import sys

import numpy as np
import pandas as pd
import yaml

KOK = "data/yatirilabilir_referans"
CFG = "config/yatirilabilir_referans.yml"


def cek(adaylar, bas):
    """Ilk veri donen Yahoo sembolu: (kapanis serisi, sembol) ya da (None, hata)."""
    import yfinance as yf
    hata = []
    for s in adaylar:
        try:
            df = yf.Ticker(s).history(start=bas, interval="1d", auto_adjust=False)
            df = df[df["Close"] > 0].dropna(subset=["Close"])
            if len(df):
                df.index = pd.to_datetime(df.index).tz_localize(None).normalize()
                return df["Close"], s
            hata.append(f"{s}: veri yok")
        except Exception as e:                                         # noqa: BLE001
            hata.append(f"{s}: {type(e).__name__}")
    return None, "; ".join(hata)


def gunluk_ekle(yol, satirlar):
    """Yalniz yeni tarihleri ekler; mevcut satirlar degismez. Donus: eklenen satir sayisi."""
    eski = pd.read_csv(yol, dtype=str) if os.path.exists(yol) else pd.DataFrame(columns=list(satirlar.columns))
    yeni = satirlar[~satirlar["tarih"].isin(set(eski["tarih"]))]
    if len(yeni):
        pd.concat([eski, yeni.astype(str)]).sort_values("tarih").to_csv(yol, index=False)
    return len(yeni)


def referans(h, l, w, yon):
    """w hisse + (1-w) likidite; ayin ilk islem gununde w'ya dengeleme (maliyet = tek yon x islem goren tutar). Girdi: ayni indeksli kapanislar."""
    hv, lv, nav = w, 1 - w, [1.0]
    for i in range(1, len(h)):
        if h.index[i].month != h.index[i - 1].month:
            top = hv + lv
            top -= yon * abs(w * top - hv) * 2
            hv, lv = w * top, (1 - w) * top
        hv *= h.iat[i] / h.iat[i - 1]
        lv *= l.iat[i] / l.iat[i - 1]
        nav.append(hv + lv)
    return pd.Series(nav, index=h.index)


def donem(h, l, xu, gf, w, yon, stopaj_l):
    """Donem karsilastirmasi (yuzde). gf: model nakdin gunluk getirisi (portfoy_kiyas.gun_faiz)."""
    if h is None or l is None or len(h) < 2:
        return None
    top = lambda s: round(float(s.iat[-1] / s.iat[0] - 1) * 100, 3)
    l_brut = top(l)
    l_net = round(l_brut * (1 - stopaj_l / 100), 3) if l_brut > 0 else l_brut
    nakit = round(float(np.prod(1 + gf.reindex(h.index).fillna(0).values[:-1]) - 1) * 100, 3) if gf is not None else None
    ref = referans(h, l, w, yon)
    ref_brut = top(ref)
    out = {"bas": str(h.index[0].date()), "son": str(h.index[-1].date()), "seans": len(h) - 1,
           "hisse_araci_pct": top(h), "likidite_araci_brut_pct": l_brut, "likidite_araci_net_senaryo_pct": l_net,
           "model_nakit_pct": nakit, "referans_brut_pct": ref_brut,
           "referans_net_senaryo_pct": round(ref_brut - (1 - w) * (l_brut - l_net), 3)}
    if xu is not None:
        # paket203 (dis inceleme 23.12): endeks ileri TASINMAZ; fark yalniz iki tarafta da gercek fiyat olan ilk-son ortak seans arasinda
        ortak = h.index.intersection(xu.dropna().index)
        tam = len(ortak) >= 2 and ortak[0] == h.index[0]
        out["xu030_pct"] = top(xu.loc[ortak]) if tam else None
        out["hisse_araci_ortak_pct"] = top(h.loc[ortak]) if tam else None
        out["takip_farki_puan"] = round(out["hisse_araci_ortak_pct"] - out["xu030_pct"], 3) if tam else None
        out["takip_son"] = str(ortak[-1].date()) if tam else None
        out["takip_eksik_seans"] = [str(g.date()) for g in h.index if g not in ortak]
    out["likidite_eksi_model_nakit_puan"] = None if nakit is None else round(l_net - nakit, 3)
    return out


def resmi_xu030(yol="data/bist_resmi_gecmis.json"):
    """borsaistanbul.com gun sonu XU030 (Actions okumasi). Yahoo'nun son seansi gecikebildigi icin once bu kullanilir."""
    try:
        d = json.load(open(yol, encoding="utf-8"))
        s = {pd.Timestamp(g): float(v["XU030"]["son"]) for g, v in d.items() if (v.get("XU030") or {}).get("son")}
        return pd.Series(s).sort_index() if s else None
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


def md(sonuc, cfg):
    L = ["# Yatirilabilir stratejik referans (salt olcum; tavsiye degildir)", "",
         f"Uretim {sonuc['uretim_utc']} UTC. Hisse araci: **{cfg['hisse']['kod']}** ({cfg['hisse']['ad']}; veri {sonuc['sembol'].get('hisse')}). "
         f"Likidite araci: **{cfg['likidite']['kod']}** ({cfg['likidite']['ad']}; veri {sonuc['sembol'].get('likidite')}).", "",
         f"Referans portfoy: w = {cfg['w_bilgi']} hisse araci + {round(1 - cfg['w_bilgi'], 3)} likidite araci, ayin ilk islem gunu dengeleme, "
         f"tek yon maliyet %{cfg['tek_yon_maliyet'] * 100:.3f}. **w, 2x2 deneyinin payidir; stratejik agirlik degildir** (vade, likidite ihtiyaci "
         "ve kabul edilebilir dusus ile ayrica belirlenecek).", "",
         "| Donem | Seans | Hisse araci % | XU030 % | XU030 farki (ortak seans) | Likidite brut % | Likidite net (senaryo) % | Model nakit % | "
         "Likidite net - model nakit | Referans brut % | Referans net (senaryo) % |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for ad, d in sonuc["donemler"].items():
        if not d or "yetersiz" in d:
            L.append(f"| {ad} | - | {d.get('yetersiz') if d else 'veri yok'} | | | | | | | | |")
            continue
        L.append(f"| {ad} ({d['bas']} - {d['son']}) | {d['seans']} | {d['hisse_araci_pct']} | {d.get('xu030_pct')} | {d.get('takip_farki_puan')}{' (' + d['takip_son'] + ' kapanisina kadar)' if d.get('takip_son') else ''} | "
                 f"{d['likidite_araci_brut_pct']} | {d['likidite_araci_net_senaryo_pct']} | {d['model_nakit_pct']} | {d['likidite_eksi_model_nakit_puan']} | "
                 f"{d['referans_brut_pct']} | {d['referans_net_senaryo_pct']} |")
    for ad, d in sonuc["donemler"].items():
        if d and d.get("takip_eksik_seans"):
            L += ["", f"⚠ {ad}: XU030 kapanisi olmayan seans {', '.join(d['takip_eksik_seans'])}; fark bu seanslari icermez."]
    L += ["", f"XU030 kaynagi: {sonuc.get('xu030_kaynak')}. Bu sutun portfoy kiyasindaki XU030'a gore farktir; BYF'nin kendi resmi takip endeksi "
          "(fiyat ya da getiri endeksi) teyit edilmedi, bu yuzden fonun takip hatasi diye okunmaz."]
    L += ["", f"Stopaj: hisse araci %{cfg['hisse']['stopaj']} ({cfg['hisse']['stopaj_teyit']}); likidite araci %{cfg['likidite']['stopaj']} "
          f"({cfg['likidite']['stopaj_teyit']}). Net satirlari bu varsayimlara baglidir; vergi danismanligi degildir.",
          "Model nakit: portfoy kiyasinin nakit serisi (TCMB politika faizi, takvim gunu / 365). Likidite araci ile farki, model nakdin "
          "gercekte erisilebilir olup olmadigini gosterir. Gunluk kayit: gunluk.csv (yalniz ekleme).",
          *(["Veri hatasi: " + sonuc["hata"]] if sonuc.get("hata") else []),
          f"Veri ozeti: {json.dumps(sonuc.get('veri_ozet'), ensure_ascii=False)}", "", "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


def main():
    import portfoy_kiyas as pk
    cfg = yaml.safe_load(open(CFG, encoding="utf-8"))
    kt = pk.kayit_tarihi()
    bas_veri = min(x for x in (kt, cfg["baslangic"]) if x)
    h, sh = cek(cfg["hisse"]["yahoo"], bas_veri)
    l, sl = cek(cfg["likidite"]["yahoo"], bas_veri)
    xu, kaynak = resmi_xu030(), "borsaistanbul.com (data/bist_resmi_gecmis.json)"
    if xu is None or not len(xu):
        xu, kaynak = cek(["XU030.IS"], bas_veri)
        kaynak = f"Yahoo {kaynak}"
    simdi = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    sonuc = {"uretim_utc": simdi, "sembol": {"hisse": sh if h is not None else None, "likidite": sl if l is not None else None},
             "xu030_kaynak": kaynak, "donemler": {}, "hata": "; ".join(x for x, s in ((sh, h), (sl, l)) if s is None) or None}
    os.makedirs(KOK, exist_ok=True)
    ozet = lambda x: None if x is None else {"satir": int(len(x)), "ilk": str(x.index[0].date()), "son": str(x.index[-1].date())}
    sonuc["veri_ozet"] = {"hisse": ozet(h), "likidite": ozet(l), "xu030": ozet(xu), "kayit_tarihi": kt, "veri_bas": bas_veri}
    if h is not None and l is not None:
        # 18.12 (paket172): iki BYF'nin gunleri farkli olabilir (islem gormeyen gun); birlesik takvimde son bilinen kapanisla doldurulur,
        # yalniz ikisinin de en az bir kapanisi olan gunlerden itibaren. Doldurulan gun sayisi rapora yazilir.
        tum = h.index.union(l.index)
        hh, ll = h.reindex(tum).ffill(), l.reindex(tum).ffill()
        ortak = tum[(hh.notna() & ll.notna()).values]
        sonuc["veri_ozet"]["ortak"] = int(len(ortak))
        sonuc["veri_ozet"]["doldurulan"] = {"hisse": int((~ortak.isin(h.index)).sum()), "likidite": int((~ortak.isin(l.index)).sum())}
        h, l = hh.reindex(ortak), ll.reindex(ortak)
        g = pd.DataFrame({"tarih": [str(d.date()) for d in ortak], f"{cfg['hisse']['kod']}_kapanis": h.round(4).values,
                          f"{cfg['likidite']['kod']}_kapanis": l.round(4).values, "hisse_sembol": sh, "likidite_sembol": sl,
                          "kayit_utc": simdi})
        sonuc["gunluk_eklenen"] = gunluk_ekle(f"{KOK}/gunluk.csv", g[g["tarih"] >= cfg["baslangic"]])
    # 18.12 (paket173): Yahoo bu iki BYF icin GECMIS VERMIYOR (18.12 kosusu: ikisi de yalniz son gun, 1 satir). Donem hesabi bu yuzden
    # her aksam biriken gunluk.csv'den yapilir; gecmis donem (portfoy kiyasi 03.12'den) olculemez ve raporda boyle yazilir.
    if os.path.exists(f"{KOK}/gunluk.csv"):
        g = pd.read_csv(f"{KOK}/gunluk.csv", dtype=str)
        idx = pd.to_datetime(g["tarih"])
        h = pd.Series(g[f"{cfg['hisse']['kod']}_kapanis"].astype(float).values, index=idx)
        l = pd.Series(g[f"{cfg['likidite']['kod']}_kapanis"].astype(float).values, index=idx)
        kararlar = json.load(open("data/tcmb_ppk.json", encoding="utf-8"))["kararlar"]
        gf = pk.gun_faiz(idx, pk.faiz_serisi(idx, kararlar))
        sonuc["donemler"]["Ileri (gunluk kayit)"] = (donem(h, l, xu, gf, cfg["w_bilgi"], cfg["tek_yon_maliyet"], cfg["likidite"]["stopaj"])
                                                     if len(h) >= 2 else {"yetersiz": f"{len(h)} kayitli gun (en az 2 gerekir)"})
    else:
        sonuc["donemler"]["Ileri (gunluk kayit)"] = {"yetersiz": "henuz kayit yok (ilk kapanis bu aksam)"}
    sonuc["donemler"]["Portfoy kiyasi ileri donemi (bilgi)"] = {"yetersiz": "olculemez: Yahoo bu BYF'ler icin gecmis fiyat vermiyor"}
    json.dump(sonuc, open(f"{KOK}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{KOK}/sonuc.md", "w", encoding="utf-8").write(md(sonuc, cfg))
    print("Yatirilabilir referans:", json.dumps({k: sonuc[k] for k in ("sembol", "hata")}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
