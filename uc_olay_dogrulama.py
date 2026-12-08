#!/usr/bin/env python3
"""H10D UC OLAY FIYAT DOGRULAMASI (08.12.2026, paket87). SALT VERI KONTROLU; H10D hukmunu degistirmez, yeni deneme degildir.

Girdi: data/h10d/duyarlilik.json 'uc_getiri' (10 gunluk getirisi |%50|'yi asan olaylar; getiri = giris acilisi -> 10. gun kapanisi).
Her olay icin (tek tek):
  1) Fiyat yolu (FIYAT_SAGLAYICI=yfinance, Actions; ham OHLC + Stock Splits): penceredeki gunluk kapanis degisimleri.
     - tavan/taban gunu: |gunluk degisim| >= %9,5;  marj_disi: |degisim| > %10,5 (BIST fiyat marjinin disi; aciklama ister)
     - bolunme: Yahoo Stock Splits kaydi pencerede (ters bolunme < 1 yapay yukselis uretebilir)
     - getiri yeniden hesabi: Yahoo ile (giris acilisi -> 10. gun kapanisi); olaylar.csv'deki getiriyle farki
     - resmi capraz kontrol: Borsa Istanbul endeks agirlik dosyasindaki pay fiyati, tarihi pencereye dusuyorsa
  2) Birincil kaynak kanitlari (yerel, depoda):
     - KAP arsivi (data/arsiv/kap): pencerede (giris -5 .. +14 takvim gunu) o koda ait bildirim KONULARI ve sayilari
       (metin kopyalanmaz); anahtar konular: tedbir/brut takas/devre kesici, sermaye artirimi/bedelsiz/bolunme, yeni is/sozlesme
     - SPK bulten arsivi (data/spk_tedbir/arsiv.json): pencerede ve oncesi 30 gunde koda iliskin karar turleri ve gerekce
     - config/fon_krizi_baglantili.txt uyeligi
Siniflandirma (sirali):
  VERI_SUPHELI      : marj disi gun (bolunme/bedelsiz/ilk islem ile aciklanamayan) ya da Yahoo getirisi olaylar.csv'den > 5 puan farkli
  YAPAY_BOLUNME     : pencerede Yahoo bolunme kaydi var ve getiri onunla aciklaniyor
  FON_KRIZI_COKUSU  : dusus; fon krizi listesinde ya da pencerede/oncesinde SPK suc duyurusu / manipulasyon gerekceli tedbir
  TABAN_SERISI      : dusus; >= 5 taban gunu, fiyat yolu marj icinde (gercek cokus; fon krizi kaniti yok)
  TAVAN_SERISI      : yukselis; >= 5 tavan gunu, fiyat yolu marj icinde (gercek ralli)
  GERCEK_HAREKET    : marj icinde, seri kosulu yok
  FIYAT_YOK         : fiyat yolu alinamadi (yerel kosuda; Actions'ta yfinance ile yeniden)
Bolumler (episod): ayni kodda pencereleri cakisan olaylar tek bolum sayilir.
Cikti: data/fiyat_kontrol/uc_olay/sonuc.json, sonuc.md
"""
import datetime as dt
import glob
import gzip
import json
import os
import re

import pandas as pd

CIKTI = "data/fiyat_kontrol/uc_olay"
TAVAN = 9.5
MARJ = 10.5
SERI = 5
FARK_PUAN = 5.0
KAP_ONCE, KAP_SONRA = 5, 14
SPK_ONCE = 30
ANAHTAR = [("tedbir_brut_takas", r"tedbir|br[uü]t takas|devre kesici|kredili i[sş]lem|a[cç][iı]ga sat"),
           ("sermaye_bedelsiz_bolunme", r"sermaye art|bedelsiz|b[oö]l[uü]nme|birle[sş]me|pay alma hakk"),
           ("is_sozlesme_ihale", r"yeni i[sş] ili[sş]kisi|s[oö]zle[sş]me|ihale|sipari[sş]"),
           ("pay_alim_satim", r"pay al[iı]m|pay sat[iı]m|geri al[iı]m|ortakl[iı]k yap[iı]s"),
           ("ozel_durum", r"[oö]zel durum")]


def bolumler(olaylar):
    """[{kod, olaylar:[...], bas, son}] - ayni kodda 14 takvim gunu icindeki olaylar ayni bolum."""
    out = []
    for x in sorted(olaylar, key=lambda r: (r["kod"], r["tarih"])):
        if out and out[-1]["kod"] == x["kod"] and (pd.Timestamp(x["tarih"]) - pd.Timestamp(out[-1]["son"])).days <= 14:
            out[-1]["olaylar"].append(x)
            out[-1]["son"] = x["tarih"]
        else:
            out.append({"kod": x["kod"], "olaylar": [x], "bas": x["tarih"], "son": x["tarih"]})
    return out


def kap_kanit(kod, bas, son, kok="data/arsiv/kap"):
    """Pencere [bas-5, son+14] icinde koda ait KAP bildirim konulari (sayim) ve anahtar kategoriler."""
    b0 = pd.Timestamp(bas) - pd.Timedelta(days=KAP_ONCE)
    b1 = pd.Timestamp(son) + pd.Timedelta(days=KAP_SONRA)
    konu, kat = {}, {}
    for d in pd.date_range(b0, b1):
        yol = f"{kok}/{d.year}/{d.month:02d}/{d.day:02d}.json.gz"
        if not os.path.exists(yol):
            continue
        try:
            J = json.load(gzip.open(yol))
        except Exception:
            continue
        for x in J.get("bildirimler") or []:
            kodlar = (x.get("stockCodes") or "").replace(" ", "").split(",")
            if kod not in kodlar:
                continue
            s = (x.get("subject") or "").strip()
            konu[s] = konu.get(s, 0) + 1
            t = f"{s} {x.get('summary') or ''}"
            for ad, rx in ANAHTAR:
                if re.search(rx, t, re.I):
                    kat[ad] = kat.get(ad, 0) + 1
    return {"konular": dict(sorted(konu.items(), key=lambda kv: -kv[1])[:8]), "kategori": kat, "bildirim": sum(konu.values())}


def spk_kanit(kod, bas, son, arsiv):
    b0 = (pd.Timestamp(bas) - pd.Timedelta(days=SPK_ONCE)).date().isoformat()
    b1 = (pd.Timestamp(son) + pd.Timedelta(days=KAP_SONRA)).date().isoformat()
    out = []
    for no, b in (arsiv or {}).items():
        if not (b0 <= (b.get("tarih") or "") <= b1):
            continue
        for tur, kodlar in (b.get("karar_kodlari") or {}).items():
            if kod in kodlar:
                g = (b.get("kod_gerekce") or {}).get(kod) or {}
                out.append({"bulten": no, "tarih": b.get("tarih"), "tur": tur, "gerekce": g.get("gerekce"), "sure_ay": g.get("sure_ay")})
    return sorted(out, key=lambda x: x["tarih"])


def fiyat_yolu(kod, bas, son):
    """Yahoo gunluk ham OHLC + splits; pencere [bas-5, son+20]. Donus (DataFrame, splits dict) ya da (None, {})."""
    if os.environ.get("FIYAT_SAGLAYICI", "yerel") != "yfinance":
        return None, {}
    import yfinance as yf
    try:
        h = yf.Ticker(kod + ".IS").history(start=(pd.Timestamp(bas) - pd.Timedelta(days=10)).date().isoformat(),
                                           end=(pd.Timestamp(son) + pd.Timedelta(days=30)).date().isoformat(),
                                           interval="1d", auto_adjust=False, actions=True)
        h.index = pd.to_datetime(h.index).tz_localize(None).normalize()
        sp = h["Stock Splits"] if "Stock Splits" in h else pd.Series(dtype=float)
        return h[["Open", "High", "Low", "Close", "Volume"]], {d.date().isoformat(): float(v) for d, v in sp[sp > 0].items()}
    except Exception:
        return None, {}


def resmi_fiyat():
    """Borsa Istanbul endeks agirlik dosyasindaki pay fiyatlari: {(kod, tarih): fiyat}."""
    out = {}
    for yol in sorted(glob.glob("data/arsiv/endeks_agirlik/*.csv.gz")):
        for s in gzip.open(yol, "rb").read().decode("utf-8", errors="replace").splitlines()[2:]:
            r = s.split(";")
            if len(r) > 13:
                try:
                    t = dt.datetime.strptime(r[0], "%d/%m/%Y").date().isoformat()
                    out[(r[9].split(".")[0], t)] = float(r[13])
                except ValueError:
                    pass
    return out


def olay_fiyat(x, P, sp, resmi):
    """Tek olay: giris = olay tarihinden sonraki ilk islem gunu acilisi (h10: rapor gunu kurali yaklasik), 10 gun."""
    if P is None or P.empty:
        return {"fiyat": "yok"}
    c = P["Close"]
    i = int(P.index.searchsorted(pd.Timestamp(x["tarih"]), side="left"))
    # olaylar.csv'deki getiriye en yakin giris gununu (olay gunu ya da ertesi) sec: rapor yayim saati bilinmiyor
    aday = []
    for j in (i, i + 1):
        if j + 9 < len(P):
            aday.append((abs((c.iat[j + 9] / P["Open"].iat[j] - 1) * 100 - x["getiri"]), j))
    if not aday:
        return {"fiyat": "pencere_kisa"}
    _, j = min(aday)
    w = P.iloc[j - 1: j + 10] if j > 0 else P.iloc[j: j + 10]
    deg = (w["Close"] / w["Close"].shift(1) - 1).dropna() * 100
    g = round((c.iat[j + 9] / P["Open"].iat[j] - 1) * 100, 3)
    spl = [d for d in sp if str(w.index[0].date()) <= d <= str(w.index[-1].date())]
    rk = [(d, p, round(float(c[pd.Timestamp(d)]) / p * 100 - 100, 2)) for (k, d), p in resmi.items()
          if k == x["kod"] and pd.Timestamp(d) in w.index]
    return {"fiyat": "ok", "giris": str(P.index[j].date()), "yahoo_getiri": g, "fark_puan": round(g - x["getiri"], 2),
            "tavan_gun": int((deg >= TAVAN).sum()), "taban_gun": int((deg <= -TAVAN).sum()),
            "marj_disi": [(str(d.date()), round(v, 2)) for d, v in deg.items() if abs(v) > MARJ],
            "sifir_hacim_gun": int((w["Volume"] == 0).sum()), "bolunme": {d: sp[d] for d in spl},
            "resmi_capraz": rk, "en_buyuk_gun": round(float(deg.abs().max()), 2) if len(deg) else None}


def siniflandir(x, f, fon, spk):
    asagi = x["getiri"] < 0
    agir = any(("suc_duyurusu" in s["tur"]) or (set(s.get("gerekce") or []) & {"islem_bazli_manipulasyon", "bilgi_bazli_manipulasyon",
               "bilgi_suistimali"}) for s in spk)
    if f.get("fiyat") != "ok":
        if asagi and (fon or agir):
            return "FON_KRIZI_COKUSU (fiyat yolu bekleniyor)"
        return "FIYAT_YOK"
    if f["bolunme"]:
        return "YAPAY_BOLUNME"
    if f["marj_disi"] or abs(f["fark_puan"]) > FARK_PUAN:
        return "VERI_SUPHELI"
    if asagi and (fon or agir):
        return "FON_KRIZI_COKUSU"
    if asagi:
        return "TABAN_SERISI" if f["taban_gun"] >= SERI else "GERCEK_HAREKET"
    return "TAVAN_SERISI" if f["tavan_gun"] >= SERI else "GERCEK_HAREKET"


def main():
    U = json.load(open("data/h10d/duyarlilik.json", encoding="utf-8"))["uc_getiri"]
    fon = {l.split("#")[0].strip() for l in open("config/fon_krizi_baglantili.txt", encoding="utf-8") if l.split("#")[0].strip()}
    arsiv = json.load(open("data/spk_tedbir/arsiv.json", encoding="utf-8"))
    resmi = resmi_fiyat()
    B = bolumler(U)
    satir = []
    for b in B:
        P, sp = fiyat_yolu(b["kod"], b["bas"], b["son"])
        kap = kap_kanit(b["kod"], b["bas"], b["son"])
        spk = spk_kanit(b["kod"], b["bas"], b["son"], arsiv)
        for x in b["olaylar"]:
            f = olay_fiyat(x, P, sp, resmi)
            satir.append({**x, "bolum": f"{b['kod']} {b['bas']}", "fon_krizi_listesi": b["kod"] in fon, **f,
                          "sinif": siniflandir(x, f, b["kod"] in fon, spk)})
        b["kap"], b["spk"] = kap, spk
    from collections import Counter
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "saglayici": os.environ.get("FIYAT_SAGLAYICI", "yerel"),
           "olay": len(U), "bolum": len(B), "dusus_olay": sum(x["getiri"] < 0 for x in U), "yukselis_olay": sum(x["getiri"] > 0 for x in U),
           "sinif_olay": dict(Counter(r["sinif"] for r in satir)),
           "bolumler": [{"kod": b["kod"], "bas": b["bas"], "son": b["son"], "olay": len(b["olaylar"]),
                         "yon": "DUSUS" if b["olaylar"][0]["getiri"] < 0 else "YUKSELIS",
                         "siniflar": sorted({r["sinif"] for r in satir if r["bolum"] == f"{b['kod']} {b['bas']}"}),
                         "fon_krizi_listesi": b["kod"] in fon, "kap": b["kap"], "spk": b["spk"]} for b in B],
           "olaylar": satir,
           "not": "KAP konulari yalniz konu basligi ve sayidir; metin kopyalanmaz. Yerel kosuda fiyat yolu yoktur (FIYAT_YOK)."}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(out, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    L = ["# H10d uc olaylar: tek tek fiyat dogrulamasi", "",
         f"Saglayici: {out['saglayici']} · {out['olay']} olay = {out['bolum']} bolum · dusus {out['dusus_olay']} olay, yukselis {out['yukselis_olay']} olay",
         f"Olay siniflari: {out['sinif_olay']}", "",
         "| Bolum | Yon | Olay | Sinif | Fon krizi listesi | SPK (pencere) | KAP bildirim / anahtar kategoriler |", "|---|---|---|---|---|---|---|"]
    for b in out["bolumler"]:
        spk = "; ".join(f"{s['bulten']} {s['tur']} {'/'.join(s.get('gerekce') or [])}" for s in b["spk"]) or "-"
        L.append(f"| {b['kod']} {b['bas']}..{b['son']} | {b['yon']} | {b['olay']} | {', '.join(b['siniflar'])} | "
                 f"{'evet' if b['fon_krizi_listesi'] else '-'} | {spk} | {b['kap']['bildirim']} / {b['kap']['kategori'] or '-'} |")
    L += ["", "## Olay ayrintisi (fiyat yolu)", "",
          "| Olay | Getiri (csv) | Yahoo getiri | Fark | Tavan/taban gunu | Marj disi gun | Bolunme | Resmi capraz | Sinif |", "|---|---|---|---|---|---|---|---|---|"]
    for r in satir:
        L.append(f"| {r['tarih']} {r['kod']} | {r['getiri']} | {r.get('yahoo_getiri', '-')} | {r.get('fark_puan', '-')} | "
                 f"{r.get('tavan_gun', '-')}/{r.get('taban_gun', '-')} | {r.get('marj_disi', '-')} | {r.get('bolunme', '-')} | "
                 f"{r.get('resmi_capraz', '-')} | {r['sinif']} |")
    L += ["", out["not"], "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L[:40]))


if __name__ == "__main__":
    main()
