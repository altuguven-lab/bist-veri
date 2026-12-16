"""
VADELI KURDAN PIYASA FAIZI VE REEL FAIZ (16.12.2026, paket140). BILGI KATMANI; sinyal, hukum ya da islem uretmez.
Altug 16.12: "USD/TRY vadeli fiyatindan reel faiz beklentisine ulasabilir miyiz?"
Yontem (kapsanmis faiz paritesi): F = S x (1 + i_TL x t) / (1 + i_USD x t)  ->  i_TL = ((F/S) x (1 + i_USD x t) - 1) / t   (basit yillik)
  Ex-ante reel faiz = (1 + i_TL) / (1 + 12 ay TUFE beklentisi) - 1, uc beklenti icin ayri (piyasa katilimcilari, reel sektor, hanehalki).
  Vadeli kur BEKLENEN kur DEGILDIR: faiz farkini yansitir. Anket kur beklentisiyle arasindaki fark = TL tasima (carry) primi.
Girdiler (hepsi depoda):
  data/viop_genis/YYYY.json  usdtry.egri (Borsa Istanbul VIOP gunluk bulteni, birincil) ve usdtry.spot (ayni gunun kapanisi)
  data/tcmb_evds_veri.json   spot yedegi (TCMB gosterge alis/satis ortasi)
  data/endeks_intraday.json  ABD_3AY (^IRX, Yahoo; yoksa VARSAYIM %3,75 ve bu acikca yazilir)
  data/makro_beklenti.json   PKA 12 ay TUFE ve 12 ay USD/TRY beklentisi, sektorel 12 ay enflasyon beklentileri (EVDS)
Likidite kurali (veriye bakilmadan konuldu): yalniz hacmi >= 100 milyon TL ve acik pozisyonu >= 50.000 olan vadeler "likit";
  ozet satirlari likit vadelerden, en uzun likit vade "gosterge" olarak alinir. Sig vadeler tabloda isaretli gorunur.
Cikti: data/vadeli_reel_faiz.json / .md ; gunluk satir arsivi data/arsiv/vadeli_reel_faiz/YYYY.jsonl (ayni gun bir kez).
"""
import datetime as dt
import glob
import json
import os
import sys

CIKTI = "data/vadeli_reel_faiz"
ARSIV = "data/arsiv/vadeli_reel_faiz"
MIN_HACIM_TL = 100e6
MIN_AP = 50_000
USD_VARSAYIM = 3.75


def oku(yol):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except (OSError, ValueError):
        return None


def son_viop_gunu():
    for yol in sorted(glob.glob("data/viop_genis/[0-9][0-9][0-9][0-9].json"), reverse=True):
        g = (oku(yol) or {}).get("gunler") or {}
        for gun in sorted(g, reverse=True):
            if (g[gun].get("usdtry") or {}).get("egri"):
                return gun, g[gun]["usdtry"]
    return None, None


def spot_bul(usd, gun):
    if usd.get("spot"):
        return usd["spot"], "VIOP dosyasindaki ayni gun kapanisi (Yahoo USDTRY=X)"
    for r in reversed((oku("data/tcmb_evds_veri.json") or {}).get("doviz_kayitlar") or []):
        try:
            t = dt.datetime.strptime(r["Tarih"], "%d-%m-%Y").date()
        except (KeyError, ValueError):
            continue
        if t <= dt.date.fromisoformat(gun) + dt.timedelta(days=1):      # EVDS'te gun G 15:30 kuru G+1 tarihli
            return (r["USD_alis"] + r["USD_satis"]) / 2, f"TCMB gosterge alis/satis ortasi ({r['Tarih']} kaydi)"
    return None, None


def usd_faizi():
    g = ((oku("data/endeks_intraday.json") or {}).get("gostergeler") or {}).get("ABD_3AY") or {}
    if isinstance(g.get("son"), (int, float)) and 0 < g["son"] < 20:
        return g["son"], f"ABD 13 haftalik hazine bonosu (^IRX, Yahoo, {str(g.get('bar_zamani'))[:16]})"
    return USD_VARSAYIM, f"VARSAYIM %{USD_VARSAYIM} (^IRX okunamadi)"


def beklentiler():
    b = {r["kod"]: r for r in (oku("data/makro_beklenti.json") or {}).get("beklenti") or [] if r.get("durum") == "OK"}
    enf = {}
    for ad, kod in (("piyasa_katilimcilari", "TP.PKAUO.S01.E.U"), ("reel_sektor", "TP.ENFBEK.IYA12ENF"), ("hanehalki", "TP.ENFBEK.HBA12ENF")):
        if kod in b:
            enf[ad] = {"pct": b[kod]["son"], "donem": b[kod]["son_donem"]}
    kur = b.get("TP.PKAUO.S05.C.U")
    return enf, ({"deger": kur["son"], "donem": kur["son_donem"]} if kur else None)


def egri_hesapla(egri, spot, usd_pct):
    out = []
    for e in egri:
        t = max(e["kalan_gun"], 1) / 365
        F = e["uzlasma"]
        if not F or F <= 0:
            continue
        i_tl = ((F / spot) * (1 + usd_pct / 100 * t) - 1) / t
        dep = (F / spot) ** (1 / t) - 1
        out.append({"vade": e["vade"], "kalan_gun": e["kalan_gun"], "uzlasma": F, "ap": e.get("ap"), "hacim_tl": e.get("hacim_tl"),
                    "likit": (e.get("hacim_tl") or 0) >= MIN_HACIM_TL and (e.get("ap") or 0) >= MIN_AP,
                    "ima_tl_faizi_basit_yillik_pct": round(i_tl * 100, 2),
                    "ima_deger_kaybi_yillik_bilesik_pct": round(dep * 100, 2)})
    return out


def reel(i_tl_pct, enf):
    return {ad: round(((1 + i_tl_pct / 100) / (1 + v["pct"] / 100) - 1) * 100, 2) for ad, v in enf.items()}


def hesapla(gun, usd, spot, spot_kaynak, usd_pct, usd_kaynak, enf, kur_bek):
    egri = egri_hesapla(usd["egri"], spot, usd_pct)
    likit = [e for e in egri if e["likit"]]
    gosterge = max(likit, key=lambda e: e["kalan_gun"]) if likit else None
    on_iki = min(egri, key=lambda e: abs(e["kalan_gun"] - 365)) if egri else None
    out = {"gun": gun, "spot": round(spot, 4), "spot_kaynak": spot_kaynak, "usd_faizi_pct": usd_pct, "usd_kaynak": usd_kaynak,
           "egri": egri, "enflasyon_beklentileri": enf, "durum": "OK" if gosterge else "LIKIT_VADE_YOK"}
    if gosterge:
        out["gosterge"] = {"vade": gosterge["vade"], "kalan_gun": gosterge["kalan_gun"],
                           "ima_tl_faizi_pct": gosterge["ima_tl_faizi_basit_yillik_pct"],
                           "reel_faiz_pct": reel(gosterge["ima_tl_faizi_basit_yillik_pct"], enf)}
    if on_iki:
        out["on_iki_ay"] = {"vade": on_iki["vade"], "kalan_gun": on_iki["kalan_gun"], "uzlasma": on_iki["uzlasma"], "likit": on_iki["likit"],
                            "ima_tl_faizi_pct": on_iki["ima_tl_faizi_basit_yillik_pct"],
                            "reel_faiz_pct": reel(on_iki["ima_tl_faizi_basit_yillik_pct"], enf)}
    if gosterge and kur_bek:
        # 16.12: tasima primi LIKIT gosterge vadeden; sig 12 ay sozlesmesi kullanilmaz. Iki taraf da yillik deger kaybi.
        anket = (kur_bek["deger"] / spot - 1) * 100
        vadeli = gosterge["ima_deger_kaybi_yillik_bilesik_pct"]
        out["tasima_primi"] = {"gosterge_vade": gosterge["vade"], "vadeli_ima_yillik_deger_kaybi_pct": vadeli,
                               "anket_12ay_kur": kur_bek["deger"], "anket_donemi": kur_bek["donem"],
                               "anket_ima_deger_kaybi_pct": round(anket, 2), "fark_puan": round(vadeli - anket, 2)}
    return out


def arsive_ekle(out, kok=ARSIV):
    os.makedirs(kok, exist_ok=True)
    yol = f"{kok}/{out['gun'][:4]}.jsonl"
    gunler = set()
    if os.path.exists(yol):
        for s in open(yol, encoding="utf-8"):
            try:
                gunler.add(json.loads(s)["gun"])
            except (ValueError, KeyError):
                continue
    if out["gun"] in gunler or out.get("durum") != "OK":
        return False
    satir = {"gun": out["gun"], "spot": out["spot"], "usd_faizi_pct": out["usd_faizi_pct"], "gosterge": out.get("gosterge"),
             "on_iki_ay": out.get("on_iki_ay"), "tasima_primi": out.get("tasima_primi"),
             "kaydedilme_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")}
    with open(yol, "a", encoding="utf-8") as f:
        f.write(json.dumps(satir, ensure_ascii=False) + "\n")
    return True


def md(out):
    L = ["# Vadeli kurdan piyasa faizi ve reel faiz (bilgi katmanı)", "",
         f"VİOP günü {out['gun']} (Borsa İstanbul bülteni ✅). Spot {out['spot']} ({out['spot_kaynak']}). USD faizi %{out['usd_faizi_pct']} ({out['usd_kaynak']}).",
         "Vadeli kur beklenen kur DEĞİLDİR; faiz farkını yansıtır. Gözlem amaçlıdır, tavsiye değildir.", ""]
    g = out.get("gosterge")
    if g:
        L += [f"**Gösterge (en uzun likit vade {g['vade']}, {g['kalan_gun']} gün):** piyasa TL faizi %{g['ima_tl_faizi_pct']} (basit yıllık). Reel faiz: "
              + ", ".join(f"{k.replace('_', ' ')} beklentisiyle %{v}" for k, v in g["reel_faiz_pct"].items()), ""]
    t = out.get("tasima_primi")
    if t:
        L += [f"**Taşıma primi:** likit vade ({t['gosterge_vade']}) yıllık değer kaybı %{t['vadeli_ima_yillik_deger_kaybi_pct']} vs PKA 12 ay kur beklentisi "
              f"{t['anket_12ay_kur']} ({t['anket_donemi']}; değer kaybı %{t['anket_ima_deger_kaybi_pct']}) → fark {t['fark_puan']} puan. "
              "Fark daralırsa piyasa daha hızlı değer kaybı ya da faiz düşüşü fiyatlıyor.", ""]
    L += ["| Vade | Gün | Uzlaşma | AP | Hacim (mn TL) | Likit | Piyasa TL faizi % | Değer kaybı (yıllık) % |", "|---|---|---|---|---|---|---|---|"]
    for e in out["egri"]:
        L.append(f"| {e['vade']} | {e['kalan_gun']} | {e['uzlasma']} | {e['ap']:,.0f} | {(e['hacim_tl'] or 0) / 1e6:,.0f} | {'evet' if e['likit'] else 'sığ'} | "
                 f"{e['ima_tl_faizi_basit_yillik_pct']} | {e['ima_deger_kaybi_yillik_bilesik_pct']} |")
    enf = out.get("enflasyon_beklentileri") or {}
    L += ["", "Enflasyon beklentileri (12 ay, EVDS ✅): " + ", ".join(f"{k.replace('_', ' ')} %{v['pct']} ({v['donem']})" for k, v in enf.items()),
          f"Likit vade kuralı: hacim ≥ {MIN_HACIM_TL / 1e6:.0f} mn TL ve AP ≥ {MIN_AP:,}."]
    return "\n".join(L) + "\n"


def main():
    gun, usd = son_viop_gunu()
    if not gun:
        print("VIOP USD/TRY egrisi bulunamadi", file=sys.stderr)
        return 1
    spot, spot_kaynak = spot_bul(usd, gun)
    if not spot:
        print("spot bulunamadi", file=sys.stderr)
        return 1
    usd_pct, usd_kaynak = usd_faizi()
    enf, kur_bek = beklentiler()
    out = hesapla(gun, usd, spot, spot_kaynak, usd_pct, usd_kaynak, enf, kur_bek)
    out["uretim_utc"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    yeni = arsive_ekle(out)
    json.dump(out, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}.md", "w", encoding="utf-8").write(md(out))
    g = out.get("gosterge") or {}
    print(f"Vadeli reel faiz {gun}: gosterge {g.get('vade')} TL faizi %{g.get('ima_tl_faizi_pct')}; arsiv {'yeni' if yeni else 'degismedi'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
