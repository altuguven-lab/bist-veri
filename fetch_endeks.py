"""
FETCH_ENDEKS (19.11.2026) - SALT VERI, TAVSIYE DEGILDIR.

Neden: 19.11 ogle brifinginde "BIST 100 ogle seviyesi: kaynak bulunamadi" yazildi. Depoda 32 hissenin
15dk barlari vardi (data/bist_intraday.json) ama endeks ve kur yoktu. Bu betik endeksleri, kuru ve
birkac kuresel gostergeyi ayni 15dk duzeninde ceker; brifing bu dosyadan "depo verisi" olarak okur.

Kaynak: Yahoo Finance (yfinance) - birkac dakika gecikmeli, ANLIK DEGIL. Brifingde "veri akisi (Yahoo,
gecikmeli)" diye yazilir; resmi kapanis icin borsaistanbul.com / TCMB esastir.

Cikti: data/endeks_intraday.json  {guncelleme_zamani_utc, kaynak, gostergeler: {AD: {kod, son, onceki_kapanis,
        degisim_yuzde, gun_yuksek, gun_dusuk, bar_zamani, seri:[{t,k}] }}}
Bos sonuc korumasi: hicbir gosterge cekilemezse mevcut dosya ezilmez.
fetch_bist.py'den AYRI tutuldu: bist_quotes.json'i okuyan betikler (karne, saglik vb.) etkilenmesin.
"""
import json
import math
import datetime
import sys

import yfinance as yf

from json_atomik_yaz import atomik_json_yaz

GOSTERGELER = {
    # ad: (yahoo kodu, yedek kod)
    "XU100": ("XU100.IS", None),
    "XU030": ("XU030.IS", None),
    "XBANK": ("XBANK.IS", None),
    "XHOLD": ("XHOLD.IS", None),
    "XUSIN": ("XUSIN.IS", None),
    "USDTRY": ("USDTRY=X", "TRY=X"),
    "EURTRY": ("EURTRY=X", None),
    "BRENT": ("BZ=F", None),
    "SP500_VADELI": ("ES=F", None),
    "NASDAQ_VADELI": ("NQ=F", None),
    "ABD_10Y": ("^TNX", None),
    # 16.12 (paket140): 13 haftalik ABD hazine bonosu faizi (%); vadeli_reel_faiz.py faiz paritesinde USD faizi olarak kullanir
    "ABD_3AY": ("^IRX", None),
    "DOLAR_ENDEKSI": ("DX-Y.NYB", None),
    "ONS_ALTIN": ("GC=F", None),
    # 19.11 (paket38): kuresel risk istahi ve Turkiye'ye USD bazli yabanci ilgisi
    "VIX": ("^VIX", None),
    "EM_ETF_EEM": ("EEM", None),
    "TURKIYE_ETF_TUR": ("TUR", None),
}


AY_KODU = "FGHJKMNQUVXZ"


def vadeli_yedekler(ad, bugun):
    """31.12 (paket220): 30.12 aksamindan itibaren Yahoo surekli kodlari (BZ=F, ES=F, NQ=F, GC=F) bos donduruyor. Yedek: vadesi belli
    kontratlar (en yakin likit iki vade). Duzey surekli koddan biraz farkli olabilir; bu yuzden 'uyari' yazilir."""
    kok, borsa, aylar, ileri = {"BRENT": ("BZ", "NYM", range(1, 13), 2), "SP500_VADELI": ("ES", "CME", (3, 6, 9, 12), 0),
                                "NASDAQ_VADELI": ("NQ", "CME", (3, 6, 9, 12), 0), "ONS_ALTIN": ("GC", "CMX", (2, 4, 6, 8, 12), 1)}.get(ad, (None,) * 4)
    if not kok:
        return []
    out, n = [], bugun.year * 12 + bugun.month - 1 + ileri
    if ileri == 0 and bugun.day > 14:                       # ceyrek vade ayinin ucuncu cumasi yaklasti: sonraki vadeye gec
        n += 1
    while len(out) < 2:
        y, m = divmod(n, 12)
        if m + 1 in aylar:
            out.append(f"{kok}{AY_KODU[m]}{y % 100:02d}.{borsa}")
        n += 1
    return out


def arsiv_onceki(yahoo_kod, son_bar_tarihi):
    """data/arsiv/gunluk/YYYY/MM/DD.json.gz icinde SON BARIN tarihinden onceki en son kapanis. (deger, tarih, kaynak)
    Bugun yerine son bar tarihi kullanilir: hafta sonu/tatil calismasinda son bar Cuma ise onceki kapanis Persembe olur
    (aksi halde Cuma kapanisi kendisiyle kiyaslanip %0 gorunurdu)."""
    import glob
    import gzip
    import json
    sembol = yahoo_kod.replace(".IS", "")
    sinir = son_bar_tarihi.isoformat()
    for yol in sorted(glob.glob("data/arsiv/gunluk/*/*/*.json.gz"), reverse=True)[:10]:
        try:
            d = json.load(gzip.open(yol))
        except Exception:
            continue
        if d.get("tarih", "9") >= sinir:
            continue
        v = (d.get("veri") or {}).get(sembol)
        if v and v[3]:
            return float(v[3]), datetime.date.fromisoformat(d["tarih"]), "depo_gunluk_arsiv"
    return None, None, None


# 30.11 (paket62): Brent'te sabah ve ogle brifingi ayni "27.11 onceki kapanis" icin 90,24 ve 95,44 yazdi; degisim
# -%7,2 gorundu. Neden: 15 dk serinin 27.11 son bari (90,24) ile gunluk serinin 27.11 kapanisi (95,44) farkli vade
# kontratlarina ait (vade gecisi). Her gostergenin gun sonu son bar degeri (gun_sonlari) saklanir; onceki kapanis
# bir onceki gunun son barindan esikten fazla ayrisirsa uyari yazilir, degisim "guvenilir degil" isaretlenir ve
# son bara gore alternatif degisim de verilir. Brifing bu durumda yuzdeyi tek basina kullanmaz.
SAPMA_ESIGI = {"vadeli": 0.02, "diger": 0.015}
GUN_SONU_SAKLA = 7


def onceki_dosya():
    """29.12 (paket209): bir gosterge tek calismada cekilemezse 'gostergeler'den duser. Gun sonu gecmisi bu yuzden siliniyordu
    (29.12 12:05 XU100; terminalde tum yuzdeler bos kaldi). Gecmis ayrica 'gun_sonlari_yedek' alaninda tasinir."""
    try:
        d = json.load(open("data/endeks_intraday.json", encoding="utf-8"))
    except Exception:
        return {}
    out = dict(d.get("gostergeler") or {})
    for ad, gs in (d.get("gun_sonlari_yedek") or {}).items():
        out.setdefault(ad, {"gun_sonlari": gs})
    return out


def gun_sonu_kontrol(ad, v, eski):
    """v: bu calismanin sonucu (seri, bar_zamani, son, onceki_kapanis). eski: onceki dosyadaki ayni gosterge."""
    gs = dict((eski or {}).get("gun_sonlari") or {})
    if v["seri"]:
        for x in v["seri"]:
            gs[x["t"][:10]] = x["k"]          # her tarihin son bari (seri zaman sirali)
    elif v.get("bar_zamani"):
        gs[v["bar_zamani"][:10]] = v["son"]
    # 29.12 (paket209): onceki gun hic yoksa tarihi bilinen onceki kapanisla tamamla (previous_close'un tarihi kesin degil, kullanilmaz)
    bar_gun, ot = (v.get("bar_zamani") or "")[:10], v.get("onceki_kapanis_tarihi")
    if ot and v.get("onceki_kapanis") and v.get("onceki_kapanis_kaynak") in ("gunluk_seri", "depo_gunluk_arsiv") \
            and ot < bar_gun and not any(t < bar_gun for t in gs):
        gs[ot] = v["onceki_kapanis"]
    gs = dict(sorted(gs.items())[-GUN_SONU_SAKLA:])
    v["gun_sonlari"] = gs
    v["degisim_guvenilir"] = True
    bugun_bar = (v.get("bar_zamani") or "")[:10]
    onceki_gunler = [t for t in gs if t < bugun_bar]
    if not onceki_gunler or not v.get("onceki_kapanis"):
        return v
    t0 = onceki_gunler[-1]
    son_bar = gs[t0]
    v["onceki_gun_son_bar"] = {"tarih": t0, "deger": son_bar}
    # 01.12 (paket63): Pipedream'in son okumasi 18:34 TR (NY 10:34). ABD nakit piyasasinda islem goren gostergelerde
    # (EEM, TUR, VIX, ABD 10Y, dolar endeksi) "son okunan bar" gun ortasidir, kapanis degildir; 27.11 EEM uyarisi
    # boyle yanlis cikti. Kontrol yalniz gun sonu degeri anlamli olanlarda yapilir: vadeliler (=F, ~23 saat islem),
    # Borsa Istanbul endeksleri (.IS, 18:10 kapanis) ve kurlar (=X).
    if not v["kod"].endswith(("=F", ".IS", "=X")):
        return v
    esik = SAPMA_ESIGI["vadeli"] if v["kod"].endswith("=F") else SAPMA_ESIGI["diger"]
    sapma = v["onceki_kapanis"] / son_bar - 1
    if abs(sapma) > esik:
        v["degisim_guvenilir"] = False
        v["degisim_son_bara_gore_yuzde"] = round((v["son"] / son_bar - 1) * 100, 2)
        neden = "vade gecisi olasi (farkli kontrat)" if v["kod"].endswith("=F") else "kapanis/son bar farki"
        ek = (f"onceki kapanis {v['onceki_kapanis']} ({v.get('onceki_kapanis_kaynak')}) ile {t0} son okunan bari {son_bar} "
              f"%{round(sapma * 100, 2)} ayrisiyor: {neden}; degisim_yuzde guvenilir degil, "
              f"son bara gore %{v['degisim_son_bara_gore_yuzde']}")
        v["uyari"] = f"{v['uyari']} | {ek}" if v.get("uyari") else ek
    return v


def cek(ad, kod, yedek):
    for k in [kod] + ([yedek] if yedek else []) + vadeli_yedekler(ad, datetime.datetime.now(datetime.timezone.utc).date()):
        try:
            t = yf.Ticker(k)
            h = t.history(period="1d", interval="15m")
            g = t.history(period="5d", interval="1d")
            if h.empty and g.empty:
                continue
            kaynak = h if not h.empty else g
            son = float(kaynak["Close"].iloc[-1])
            onceki, onceki_tarih, onceki_kaynak, uyari = None, None, None, None
            if len(g) >= 2:
                # gunluk serinin son satiri bugun ise bir onceki kapanis, degilse son satir
                bugun = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).date()
                son_gun = g.index[-1].date()
                i = -2 if son_gun >= bugun else -1
                onceki, onceki_tarih, onceki_kaynak = float(g["Close"].iloc[i]), g.index[i].date(), "gunluk_seri"
            # 24.11 (paket58, ogle brifingi 24.11): sabah ES/NQ/Brent yuzdeleri Cuma kapanisina gore
            # hesaplandi - Yahoo gunluk serisi Pazartesi barini henuz icermiyordu. Yahoo'nun kendi
            # 'previous_close' alani varsa esas alinir; iki deger %0,5'ten fazla ayrisirsa not dusulur.
            try:
                pc = t.fast_info.get("previous_close") or t.fast_info.get("regular_market_previous_close")
                pc = float(pc) if pc and not math.isnan(float(pc)) else None
            except Exception:
                pc = None
            if not pc and not onceki:
                # 26.11 (paket60): XHOLD icin Yahoo ne gunluk seri ne previous_close veriyor; brifing her gun
                # "degisim hesaplanamadi" yaziyordu. Depodaki gunluk veri arsivinin son kapanisi kullanilir.
                ix = kaynak.index[-1]
                son_bar_tr = (ix.tz_convert("Europe/Istanbul") if ix.tzinfo else ix).date()
                onceki, onceki_tarih, onceki_kaynak = arsiv_onceki(k, son_bar_tr)
            if pc:
                if onceki and abs(pc / onceki - 1) > 0.005:
                    uyari = (f"gunluk seri onceki kapanisi ({round(onceki, 4)}, {onceki_tarih}) ile Yahoo "
                             f"previous_close ({round(pc, 4)}) ayrisiyor; previous_close kullanildi")
                onceki, onceki_kaynak = pc, "yahoo_previous_close"
            elif onceki_tarih:
                import numpy as np
                if np.busday_count(onceki_tarih, datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).date()) > 1:
                    uyari = f"onceki kapanis {onceki_tarih}: aradaki is gunu eksik olabilir (bayat)"
            if k != kod and k.endswith((".NYM", ".CME", ".CMX")):
                ek = f"surekli kod {kod} bos; vadeli kontrat {k} kullanildi, duzey biraz farkli olabilir"
                uyari = f"{uyari} | {ek}" if uyari else ek
            return {
                "kod": k,
                "son": round(son, 4),
                "onceki_kapanis": round(onceki, 4) if onceki else None,
                "onceki_kapanis_kaynak": onceki_kaynak,
                "onceki_kapanis_tarihi": str(onceki_tarih) if onceki_tarih else None,
                "uyari": uyari,
                "degisim_yuzde": round((son / onceki - 1) * 100, 2) if onceki else None,
                "gun_yuksek": round(float(kaynak["High"].max()), 4),
                "gun_dusuk": round(float(kaynak["Low"].min()), 4),
                "bar_zamani": str(kaynak.index[-1]),
                "kaynak_tip": "15m" if not h.empty else "gunluk-yedek",
                "seri": [{"t": str(ix), "k": round(float(r["Close"]), 4)} for ix, r in h.iterrows()] if not h.empty else [],
            }
        except Exception as e:
            print(f"UYARI: {ad} ({k}) cekilemedi: {e}", file=sys.stderr)
    return None


def main():
    sonuc = {}
    eski = onceki_dosya()
    for ad, (kod, yedek) in GOSTERGELER.items():
        v = cek(ad, kod, yedek)
        if v:
            try:
                v = gun_sonu_kontrol(ad, v, eski.get(ad))
            except Exception as e:
                print(f"UYARI: {ad} gun sonu kontrolu: {e}", file=sys.stderr)
            sonuc[ad] = v
        else:
            print(f"UYARI: {ad} bos", file=sys.stderr)
    if not sonuc:
        print("HATA: hicbir gosterge cekilemedi - mevcut dosya korundu.", file=sys.stderr)
        sys.exit(1)
    atomik_json_yaz("data/endeks_intraday.json", {
        "guncelleme_zamani_utc": datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).isoformat() + "Z",
        "kaynak": "Yahoo Finance (yfinance) - birkac dakika gecikmeli, ANLIK DEGIL. Resmi kapanis icin borsaistanbul.com/TCMB esastir.",
        "eksik": [a for a in GOSTERGELER if a not in sonuc],
        "gostergeler": sonuc,
        "gun_sonlari_yedek": {a: x["gun_sonlari"] for a, x in {**eski, **sonuc}.items() if x.get("gun_sonlari")},
    })
    print(f"Tamamlandi: {len(sonuc)}/{len(GOSTERGELER)} gosterge. Eksik: {[a for a in GOSTERGELER if a not in sonuc]}")


if __name__ == "__main__":
    main()
