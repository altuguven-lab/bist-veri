"""HAK KULLANIMI GUNLERI - YAHOO (23.12.2026, paket200) - SALT VERI. Sinyal ya da hukum uretmez; tavsiye degildir.
Neden: KAP okuyuculari 17.12'de durdu; temettu/bedelsiz gunleri yalniz elle yuklenen KAP listesinden geliyordu. Altug 23.12:
liste istege bagli olsun. Bu betik temettu ve bolunme (bedelsiz) gunlerini Yahoo'dan (yfinance, .IS) otomatik okur.
Sinirlar: ikincil kaynaktir; BEDELLI artirim Yahoo'da cogu zaman gorunmez; olay Yahoo'ya gun icinde ya da ertesi gun dusebilir.
Dogrulama: KAP'in bilindigi donemde (2024-01-01 .. 2026-12-16) Yahoo'nun KAP "Hak Kullanimi" gunlerini yakalama orani her kosuda yazilir.
Kapsam: hisselerin en az %90'i okunduysa, seans kapandiysa bugune, kapanmadiysa onceki gune kadar 'kapsandi' sayilir.
Cikti: data/hak_yahoo.json (kap_ikincil.md'ye ozet olarak girer; hak_kullanimi.py 17.12 sonrasi gunler icin okur).
"""
import datetime as dt
import json
import os
import sys

BAS = "2024-01-01"
KAP_SON = "2026-12-16"                      # KAP arsivinin tam oldugu son gun
YENI_BAS = "2026-12-17"
MIN_BASARI = 0.90
CIKTI = "data/hak_yahoo.json"
TR = dt.timezone(dt.timedelta(hours=3))


def evren():
    from kap_ikincil import genis_izlenen
    from kap_liste import izlenenler
    izl = genis_izlenen(izlenenler())
    genis = set(izl)
    try:
        for s in open("config/bist100_uyeler.txt", encoding="utf-8"):
            k = s.split("#")[0].strip().split()
            if k:
                genis.add(k[0])
    except FileNotFoundError:
        pass
    return sorted(genis), izl


def yahoo_olaylar(kod):
    """[{gun, tur, deger}]; fiyat gecmisi bos donerse ValueError (basarisiz sayilir, 'olay yok' denmez)."""
    import yfinance as yf
    h = yf.Ticker(kod + ".IS").history(start=BAS, interval="1d", auto_adjust=False, actions=True)
    if h is None or not len(h):
        raise ValueError("bos")
    out = []
    for i, r in h.iterrows():
        g = str(i)[:10]
        if float(r.get("Dividends") or 0) > 0:
            out.append({"gun": g, "tur": "temettu", "deger": round(float(r["Dividends"]), 4)})
        if float(r.get("Stock Splits") or 0) > 0:
            out.append({"gun": g, "tur": "bedelsiz/bolunme", "deger": round(float(r["Stock Splits"]), 4)})
    return out


def yahoo_takvim(kod):
    """Yahoo'nun bildirdigi ex-temettu gunu (gelecek olabilir) ya da None."""
    import yfinance as yf
    t = (yf.Ticker(kod + ".IS").calendar or {}).get("Ex-Dividend Date")
    return str(t)[:10] if t else None


def dogrula(olaylar, kap, son=KAP_SON, tolerans=1):
    """KAP gunlerinin kaci Yahoo'da (+/-1 gun) var; Yahoo olaylarinin kaci KAP'ta var. Yalniz okunabilen hisseler."""
    d = dt.date.fromisoformat
    say = {"kap_gun": 0, "kap_yakalanan": 0, "yahoo_gun": 0, "yahoo_kapta": 0}
    kacan = []
    for k, ol in olaylar.items():
        y = {d(o["gun"]) for o in ol if BAS <= o["gun"] <= son}
        r = {d(g) for g in kap.get(k, []) if BAS <= g <= son}
        yakin = lambda a, B: any(abs((a - b).days) <= tolerans for b in B)  # noqa: E731
        say["kap_gun"] += len(r)
        say["yahoo_gun"] += len(y)
        say["yahoo_kapta"] += sum(yakin(a, r) for a in y)
        for a in r:
            if yakin(a, y):
                say["kap_yakalanan"] += 1
            else:
                kacan.append(f"{k} {a}")
    say["yakalama_pct"] = round(100 * say["kap_yakalanan"] / say["kap_gun"], 1) if say["kap_gun"] else None
    say["yahoo_kapta_pct"] = round(100 * say["yahoo_kapta"] / say["yahoo_gun"], 1) if say["yahoo_gun"] else None
    say["kacan_son_15"] = sorted(kacan, key=lambda x: x.split()[-1])[-15:]
    return say


def uret(kodlar, izl, kap, simdi=None, olay=yahoo_olaylar, takvim=yahoo_takvim):
    simdi = (simdi or dt.datetime.now(dt.timezone.utc)).astimezone(TR)
    bugun = simdi.date()
    olaylar, hatali, yaklasan = {}, [], []
    for k in kodlar:
        try:
            olaylar[k] = olay(k)
        except Exception:                                              # noqa: BLE001
            hatali.append(k)
            continue
        if k in izl:
            try:
                g = takvim(k)
                if g and bugun.isoformat() <= g <= (bugun + dt.timedelta(days=21)).isoformat():
                    yaklasan.append({"gun": g, "kod": k, "neden": izl[k]})
            except Exception:                                          # noqa: BLE001
                pass
    oran = len(olaylar) / len(kodlar) if kodlar else 0
    son = bugun if simdi.hour * 60 + simdi.minute >= 18 * 60 + 15 else bugun - dt.timedelta(days=1)
    return {"uretim_utc": simdi.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "kaynak": "Yahoo Finance (yfinance; ikincil)",
            "hisse": len(kodlar), "okunan": len(olaylar), "hatali": hatali, "durum": "OK" if oran >= MIN_BASARI else "EKSIK",
            "kapsam_son": son.isoformat() if oran >= MIN_BASARI else None,
            "yaklasan": sorted(yaklasan, key=lambda x: (x["gun"], x["kod"])), "dogrulama": dogrula(olaylar, kap),
            "olaylar": {k: v for k, v in sorted(olaylar.items()) if v}}


def md_bolum(yol=CIKTI, bugun=None):
    """kap_ikincil.md icine girecek satirlar; dosya yoksa bos liste."""
    try:
        d = json.load(open(yol, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return []
    bugun = bugun or dt.datetime.now(TR).date()
    sinir = (bugun - dt.timedelta(days=7)).isoformat()
    son = sorted([(o["gun"], k, o) for k, ol in d["olaylar"].items() for o in ol if o["gun"] >= sinir], key=lambda x: (x[0], x[1]), reverse=True)
    v = d.get("dogrulama") or {}
    L = ["", "## Hak kullanimi gunleri (temettu, bedelsiz) - Yahoo, ikincil", "",
         f"Uretim {d['uretim_utc']} UTC; {d['okunan']}/{d['hisse']} hisse okundu ({d['durum']}). Gecmiste KAP gunlerinin %{v.get('yakalama_pct', '-')} kadarini yakaladi. "
         "Bedelli artirim cogu zaman gorunmez. O gun hissedeki dusus ve cikis alarmi 'fiyat duzeltmesi kaynakli olabilir' notuyla okunur.", ""]
    L += [f"- Yaklasan: {x['gun']} {x['kod']} ({x['neden']})" for x in d["yaklasan"]] or ["- Yaklasan (21 gun, izlenen hisseler): Yahoo'da kayit yok"]
    L += [f"- Son 7 gun: {g} {k} {o['tur']} {o['deger']}" + (" TL/pay" if o["tur"] == "temettu" else " kat") for g, k, o in son[:20]] or ["- Son 7 gun: kayit yok"]
    return L


def main():
    from hak_kullanimi import hak_kullanim_gunleri
    kodlar, izl = evren()
    d = uret(kodlar, izl, hak_kullanim_gunleri())
    if d["durum"] != "OK" and os.path.exists(CIKTI):
        print(f"Hak Yahoo: EKSIK ({d['okunan']}/{d['hisse']}); onceki dosya korundu")
        return 0
    json.dump(d, open(CIKTI, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v = d["dogrulama"]
    print(f"Hak Yahoo: {d['okunan']}/{d['hisse']} {d['durum']} | KAP yakalama %{v['yakalama_pct']} ({v['kap_yakalanan']}/{v['kap_gun']}) | yaklasan {len(d['yaklasan'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
