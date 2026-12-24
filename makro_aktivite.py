"""
MAKRO AKTIVITE - BILGI KATMANI (15.12.2026, paket136). SALT OLCUM; sinyal, hukum ya da islem uretmez.
Altug 15.12 onayi: gerceklesen faaliyeti gosteren sik veriler (haftalik kartli harcama, haftalik kredi stoku) + ILK YAYIN arsivi.
Kaynak: TCMB EVDS (birincil); anahtar TCMB_EVDS_API_KEY (GitHub Secret). Seri listesi: config/makro_aktivite.yml.
Ilk yayin (vintage) arsivi: data/arsiv/makro_vintage/YYYY.jsonl - her (seri, donem) icin ILK gorulen deger bir kez yazilir; sonradan
degisen deger ayri bir "revizyon" satiri olarak EKLENIR (ilk satir silinmez). Boylece ileride "o gun bilinen" veriyle test yapilabilir.
Cikti: data/makro_aktivite.json / .md
"""
import os, sys, json, glob, datetime as dt

CIKTI = "data/makro_aktivite"
VINTAGE = "data/arsiv/makro_vintage"


def tarih_coz(s):
    s = str(s)
    for f in ("%d-%m-%Y", "%Y-%m"):
        try:
            return dt.datetime.strptime(s, f).date()
        except ValueError:
            continue
    return None


def yillik_akim(seri, i):
    """Akim serisinde i. gozlemin bir yil onceki ayni haftaya (364 +-3 gun) gore % degisimi."""
    t = seri[i]["t"]
    aday = [x for x in seri[:i] if abs((t - x["t"]).days - 364) <= 3]
    if not aday or not aday[-1]["deger"]:
        return None
    return (seri[i]["deger"] / aday[-1]["deger"] - 1) * 100


def yillik_stok(seri, i, hafta=52):
    t = seri[i]["t"]
    aday = [x for x in seri[:i] if abs((t - x["t"]).days - 7 * hafta) <= 3]
    if not aday or not aday[-1]["deger"]:
        return None
    oran = seri[i]["deger"] / aday[-1]["deger"]
    return ((oran ** (52 / hafta)) - 1) * 100


def tufe_yillik(tufe, gun):
    """gun itibariyla YAYIMLANMIS son ay TUFE yillik % (ay sonundan ~3 gun sonra yayimlanir varsayimi; bilgi)."""
    aylar = [x for x in tufe if x["t"] and (x["t"].replace(day=28) + dt.timedelta(days=7)) <= gun]
    if len(aylar) < 13:
        return None
    son = aylar[-1]
    once = [x for x in aylar if x["t"].year == son["t"].year - 1 and x["t"].month == son["t"].month]
    return (son["deger"] / once[-1]["deger"] - 1) * 100 if once and once[-1]["deger"] else None


def ozet_seri(tanim, ham, tufe):
    seri = [{"t": tarih_coz(x["tarih"]), "deger": x["deger"]} for x in ham]
    seri = [x for x in seri if x["t"]]
    if not seri:
        return {"kod": tanim["kod"], "ad": tanim["ad"], "durum": "VERI_YOK"}
    i = len(seri) - 1
    f = yillik_akim if tanim["tur"] == "akim" else yillik_stok
    son4 = [v for v in (f(seri, j) for j in range(max(0, i - 3), i + 1)) if v is not None]
    once4 = [v for v in (f(seri, j) for j in range(max(0, i - 7), max(0, i - 3))) if v is not None]
    yil = f(seri, i)
    enf = tufe_yillik(tufe, seri[i]["t"]) if tufe and tanim.get("reel", True) else None   # 16.12: USD serilerde reel yok
    ort4 = sum(son4) / len(son4) if son4 else None
    out = {"kod": tanim["kod"], "ad": tanim["ad"], "tur": tanim["tur"], "grup": tanim.get("grup"), "hisseler": tanim.get("hisseler", []),
           "son_donem": seri[i]["t"].isoformat(), "son_deger": seri[i]["deger"],
           "yillik_nominal_pct": None if yil is None else round(yil, 1),
           "yillik_4hafta_ort_pct": None if ort4 is None else round(ort4, 1),
           "ivme_puan": round(ort4 - sum(once4) / len(once4), 1) if son4 and once4 else None,
           "tufe_yillik_pct": None if enf is None else round(enf, 1),
           "yillik_reel_4hafta_pct": round(((1 + ort4 / 100) / (1 + enf / 100) - 1) * 100, 1) if ort4 is not None and enf is not None else None,
           "durum": "OK"}
    if tanim["tur"] == "stok":
        g13 = yillik_stok(seri, i, hafta=13)
        out["buyume_13hafta_yilliklandirilmis_pct"] = None if g13 is None else round(g13, 1)
    return out


def vintage_yaz(kod, ham, simdi, kok=VINTAGE):
    """Her (seri, donem) icin ilk gorulen degeri bir kez yazar; deger sonradan degisirse revizyon satiri ekler. Donus: (yeni, revizyon)."""
    os.makedirs(kok, exist_ok=True)
    bilinen = {}
    for y in sorted(glob.glob(f"{kok}/*.jsonl")):
        for satir in open(y, encoding="utf-8"):
            try:
                r = json.loads(satir)
            except ValueError:
                continue
            if r.get("seri") == kod:
                bilinen[r["donem"]] = r["deger"]                       # en son bilinen (ilk ya da son revizyon)
    yeni = rev = 0
    for x in ham:
        d = x["tarih"]
        if d not in bilinen:
            kayit = {"seri": kod, "donem": d, "deger": x["deger"], "ilk_gorulme_utc": simdi}
            yeni += 1
        elif abs(bilinen[d] - x["deger"]) > 1e-9:
            kayit = {"seri": kod, "donem": d, "deger": x["deger"], "ilk_gorulme_utc": simdi, "revizyon": True, "onceki": bilinen[d]}
            rev += 1
        else:
            continue
        with open(f"{kok}/{simdi[:4]}.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(kayit, ensure_ascii=False) + "\n")
        bilinen[d] = x["deger"]
    return yeni, rev


def md(out):
    L = ["# Makro ruzgar (gerceklesen faaliyet; bilgi katmani)", "",
         f"Uretim {out['uretim_utc'][:16]} UTC. Kaynak TCMB EVDS (birincil). Haftalik veriler Cuma tarihlidir, TCMB'nin Persembe 14:30 "
         "yayiniyla gelir. Gozlem amaclidir, tavsiye degildir; hicbir satir hisse sinyali degildir.", "",
         "Yillik: ayni haftanin bir yil oncesine gore (akim) ya da 52 hafta onceki bakiyeye gore (stok). 4 haftalik ortalama gurultuyu azaltir. "
         "Ivme: son 4 haftanin ortalamasi eksi onceki 4 haftanin (puan). Reel: 4 haftalik nominal / yayimlanmis son TUFE yillik.", "",
         "| Seri | Son donem | Yillik nominal % | 4 hafta ort. % | Ivme (puan) | Reel 4 hafta % | Ilgili hisseler |", "|---|---|---|---|---|---|---|"]
    for r in out["seriler"]:
        if r.get("durum") != "OK":
            L.append(f"| {r['ad']} | {r.get('durum')} | - | - | - | - | - |")
            continue
        ek = f" (13 hafta yilliklandirilmis {r['buyume_13hafta_yilliklandirilmis_pct']})" if r.get("buyume_13hafta_yilliklandirilmis_pct") is not None else ""
        L.append(f"| {r['ad']} | {r['son_donem']} | {r['yillik_nominal_pct']}{ek} | {r['yillik_4hafta_ort_pct']} | {r['ivme_puan']} | "
                 f"{r['yillik_reel_4hafta_pct']} | {', '.join(r['hisseler'])} |")
    v = out.get("vintage") or {}
    L += ["", f"Ilk yayin arsivi: bu calismada {v.get('yeni', 0)} yeni gozlem, {v.get('revizyon', 0)} revizyon (data/arsiv/makro_vintage)."]
    if out.get("hatalar"):
        L += ["", "Cekilemeyen: " + "; ".join(out["hatalar"])]
    return "\n".join(L) + "\n"


def main():
    import yaml
    from makro_akim_reel import cek
    anahtar = os.environ.get("TCMB_EVDS_API_KEY")
    if not anahtar:
        print("HATA: TCMB_EVDS_API_KEY yok", file=sys.stderr)
        return 1
    cfg = yaml.safe_load(open("config/makro_aktivite.yml", encoding="utf-8"))
    bugun = dt.date.today()
    bas = bugun - dt.timedelta(days=800)
    simdi = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    hatalar, vy, vr = [], 0, 0
    try:
        th = cek(cfg["enflasyon"]["kod"], bas, bugun, anahtar)
        tufe = [{"t": tarih_coz(x["tarih"]), "deger": x["deger"]} for x in th]
        a, b = vintage_yaz(cfg["enflasyon"]["kod"], th, simdi)
        vy, vr = vy + a, vr + b
    except Exception as e:                                             # noqa: BLE001
        tufe, _ = [], hatalar.append(f"TUFE: {str(e)[:80]}")
    seriler = []
    for t in cfg["seriler"]:
        try:
            ham = cek(t["kod"], bas, bugun, anahtar)
            a, b = vintage_yaz(t["kod"], ham, simdi)
            vy, vr = vy + a, vr + b
            seriler.append(ozet_seri(t, ham, tufe))
        except Exception as e:                                         # noqa: BLE001
            hatalar.append(f"{t['kod']}: {str(e)[:80]}")
            seriler.append({"kod": t["kod"], "ad": t["ad"], "durum": "HATA"})
    for t in cfg.get("yalniz_arsiv", []):                              # 24.12 paket205: yalniz ilk yayin arsivi; tabloya ve brifinge girmez
        try:
            x, b = vintage_yaz(t["kod"], cek(t["kod"], bas, bugun, anahtar), simdi)
            vy, vr = vy + x, vr + b
        except Exception as e:                                         # noqa: BLE001
            hatalar.append(f"{t['kod']}: {str(e)[:80]}")
    out = {"uretim_utc": simdi, "kaynak": "TCMB EVDS", "seriler": seriler, "hatalar": hatalar, "vintage": {"yeni": vy, "revizyon": vr}}
    json.dump(out, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    open(f"{CIKTI}.md", "w", encoding="utf-8").write(md(out))
    print(f"Makro aktivite: {sum(1 for s in seriler if s.get('durum') == 'OK')}/{len(seriler)} seri; vintage yeni {vy}, revizyon {vr}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
