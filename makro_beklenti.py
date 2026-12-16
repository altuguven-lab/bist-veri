"""
MAKRO BEKLENTI VE GENIS GERCEKLESEN - BILGI KATMANI (16.12.2026, paket137). SALT OLCUM; sinyal, hukum ya da islem uretmez.
Altug 15.12 istegi: gorus yelpazesini genisletmek. Katman A = sayisal beklentiler (yuzlerce katilimcinin gorusu tek sayida),
beklenti-gerceklesme farki (surpriz) ve kapsami genisletilmis aylik gerceklesen veri.
Kaynak: TCMB EVDS (birincil ✅); anahtar TCMB_EVDS_API_KEY (GitHub Secret). Seri listesi: config/makro_beklenti.yml.
Ilk yayin arsivi makro_aktivite.vintage_yaz ile ayni yere yazilir (data/arsiv/makro_vintage).
Cikti: data/makro_beklenti.json / .md. Bir seri gelmezse digerleri yazilir.
"""
import os, sys, json, datetime as dt

CIKTI = "data/makro_beklenti"


def tarih_coz(s):
    s = str(s).strip()
    if "-Q" in s:                                                      # ucaylik: 2026-Q3
        y, q = s.split("-Q")
        return dt.date(int(y), 3 * int(q) - 2, 1)
    for f in ("%Y-%m", "%d-%m-%Y", "%Y-%m-%d"):
        try:
            d = dt.datetime.strptime(s, f).date()
            return d.replace(day=1) if f == "%Y-%m" else d
        except ValueError:
            continue
    return None


def seri(ham):
    out = [{"t": tarih_coz(x["tarih"]), "deger": x["deger"]} for x in ham]
    return sorted([x for x in out if x["t"]], key=lambda x: x["t"])


def ay_once(s, t, n):
    """t tarihinden n ay onceki gozlem (aylik/ucaylik seriler)."""
    y, m = t.year, t.month - n
    while m <= 0:
        y, m = y - 1, m + 12
    for x in s:
        if x["t"].year == y and x["t"].month == m:
            return x
    return None


def r1(v):
    return None if v is None else round(v, 2)


def ozet_beklenti(tanim, s):
    if not s:
        return {"kod": tanim["kod"], "ad": tanim["ad"], "durum": "VERI_YOK"}
    son = s[-1]
    onc = s[-2] if len(s) > 1 else None
    yil = ay_once(s, son["t"], 12)
    return {"kod": tanim["kod"], "ad": tanim["ad"], "konu": tanim.get("konu"), "son_donem": son["t"].isoformat()[:7],
            "son": son["deger"], "onceki": onc and onc["deger"], "revizyon": r1(son["deger"] - onc["deger"]) if onc else None,
            "yil_once": yil and yil["deger"], "durum": "OK"}


def ozet_dagilim(kodlar, alt, veriler):
    """Hanehalki beklenti dagilimi: son donemde medyan aralik, %50 ve ustu bekleyen pay, %30 alti bekleyen pay."""
    donemler = [set(x["t"] for x in veriler.get(k, [])) for k in kodlar]
    ortak = sorted(set.intersection(*donemler)) if donemler and all(donemler) else []
    if not ortak:
        return {"durum": "VERI_YOK"}
    son = ortak[-1]
    paylar = [next(x["deger"] for x in veriler[k] if x["t"] == son) for k in kodlar]
    top = sum(paylar) or 1.0
    kum, medyan = 0.0, None
    for a, p in zip(alt, paylar):
        kum += p / top
        if kum >= 0.5:
            medyan = a
            break
    ust = sum(p for a, p in zip(alt, paylar) if a >= 50) / top * 100
    alt30 = sum(p for a, p in zip(alt, paylar) if a < 30) / top * 100
    return {"son_donem": son.isoformat()[:7], "medyan_aralik": f"{medyan}-{medyan + 9.99:g}" if medyan is not None and medyan < 100 else ">=100",
            "pay_50_ve_ustu": round(ust, 1), "pay_30_alti": round(alt30, 1), "durum": "OK"}


def ozet_gerceklesen(tanim, s):
    if not s:
        return {"kod": tanim["kod"], "ad": tanim["ad"], "durum": "VERI_YOK"}
    son = s[-1]
    out = {"kod": tanim["kod"], "ad": tanim["ad"], "tur": tanim["tur"], "grup": tanim.get("grup"), "hisseler": tanim.get("hisseler", []),
           "son_donem": son["t"].isoformat()[:7], "son": son["deger"], "durum": "OK"}
    y = ay_once(s, son["t"], 12)
    if tanim["tur"] == "endeks":
        m1 = ay_once(s, son["t"], 1)
        m3 = ay_once(s, son["t"], 3)
        out["yillik_pct"] = r1((son["deger"] / y["deger"] - 1) * 100) if y and y["deger"] else None
        out["aylik_pct"] = r1((son["deger"] / m1["deger"] - 1) * 100) if m1 and m1["deger"] else None
        out["uc_ay_yilliklandirilmis_pct"] = r1(((son["deger"] / m3["deger"]) ** 4 - 1) * 100) if m3 and m3["deger"] else None
    elif tanim["tur"] == "akim":
        out["yillik_pct"] = r1((son["deger"] / y["deger"] - 1) * 100) if y and y["deger"] and y["deger"] > 0 and son["deger"] > 0 else None
        son12 = [x for x in s if 0 <= (son["t"].year - x["t"].year) * 12 + son["t"].month - x["t"].month < 12]
        once12 = [x for x in s if 12 <= (son["t"].year - x["t"].year) * 12 + son["t"].month - x["t"].month < 24]
        out["toplam_12ay"] = r1(sum(x["deger"] for x in son12)) if len(son12) == 12 else None
        t0 = sum(x["deger"] for x in once12) if len(once12) == 12 else None
        out["toplam_12ay_onceki"] = r1(t0)
    elif tanim["tur"] == "oran":
        out["fark_12ay_puan"] = r1(son["deger"] - y["deger"]) if y else None
        m1 = ay_once(s, son["t"], 1)
        out["fark_1ay_puan"] = r1(son["deger"] - m1["deger"]) if m1 else None
    return out


def surprizler(beklenti, endeks, n=12):
    """Ayin PKA cari ay aylik TUFE beklentisi ile o ayin gerceklesen aylik TUFE'si. surpriz = gerceklesen - beklenti (puan)."""
    out = []
    for b in beklenti[-n:]:
        g, g0 = ay_once(endeks, b["t"], 0), ay_once(endeks, b["t"], 1)
        if not g or not g0 or not g0["deger"]:
            continue
        ger = (g["deger"] / g0["deger"] - 1) * 100
        out.append({"ay": b["t"].isoformat()[:7], "beklenti": b["deger"], "gerceklesen": r1(ger), "surpriz_puan": r1(ger - b["deger"])})
    return out


def politika_faizi(yol="data/tcmb_ppk.json"):
    """16.12 (paket140): son PPK kararindaki politika faizi (1 hafta repo) - data/tcmb_ppk.json (tcmb.gov.tr duyurusundan, birincil)."""
    try:
        k = json.load(open(yol, encoding="utf-8")).get("kararlar") or {}
        son = max(k)
        return {"tarih": son, "politika_faizi": k[son].get("politika_faizi"), "duyuru_no": k[son].get("duyuru_no")}
    except (OSError, ValueError, TypeError):
        return None


def ima_faiz(beklenti, guncel, politika=None):
    """16.12 (paket140) duzeltme: beklenen degisim = PKA ilk toplanti beklentisi - GUNCEL POLITIKA FAIZI (onceden fonlama maliyetiyle
    kiyaslaniyordu; TCMB fonlamayi koridor ustunden yaptiginda bu fark 'indirim bekleniyor' gibi yanlis okunuyordu).
    Fonlama - politika farki ayrica 'fiili sikilastirma' olarak verilir."""
    if not beklenti:
        return None
    b = beklenti[-1]
    out = {"anket_donemi": b["t"].isoformat()[:7], "ilk_toplanti_beklenti_pct": b["deger"]}
    if guncel:
        out.update({"fonlama_pct": guncel[-1]["deger"], "fonlama_tarihi": guncel[-1]["t"].isoformat()})
    if politika and politika.get("politika_faizi") is not None:
        pf = politika["politika_faizi"]
        out.update({"politika_faizi_pct": pf, "politika_karar_tarihi": politika["tarih"],
                    "beklenen_degisim_bp": round((b["deger"] - pf) * 100)})
        if guncel:
            out["fonlama_politika_farki_bp"] = round((guncel[-1]["deger"] - pf) * 100)
    return out


def md(out):
    L = ["# Beklentiler, sürprizler ve geniş gerçekleşen veri (bilgi katmanı)", "",
         f"Üretim {out['uretim_utc'][:16]} UTC. Kaynak TCMB EVDS (birincil ✅). Gözlem amaçlıdır, tavsiye değildir; hiçbir satır hisse sinyali değildir.", "",
         "## Beklentiler (anket)", "", "| Seri | Dönem | Son | Önceki | Revizyon | 12 ay önce |", "|---|---|---|---|---|---|"]
    for r in out["beklenti"]:
        L.append(f"| {r['ad']} | {r.get('son_donem', '-')} | {r.get('son', r.get('durum'))} | {r.get('onceki')} | {r.get('revizyon')} | {r.get('yil_once')} |")
    d = out.get("dagilim") or {}
    if d.get("durum") == "OK":
        L += ["", f"Hanehalkı dağılımı ({d['son_donem']}): medyan aralık %{d['medyan_aralik']}, %50 ve üstü bekleyen pay %{d['pay_50_ve_ustu']}, "
              f"%30 altı bekleyen pay %{d['pay_30_alti']}."]
    im = out.get("ima_faiz")
    if im:
        L += ["", f"Piyasa katılımcılarının ilk PPK beklentisi %{im['ilk_toplanti_beklenti_pct']} ({im['anket_donemi']} anketi); politika faizi "
              f"%{im.get('politika_faizi_pct')} ({im.get('politika_karar_tarihi')} kararı) → beklenen değişim {im.get('beklenen_degisim_bp')} baz puan. "
              f"Fiili fonlama %{im.get('fonlama_pct')} ({im.get('fonlama_tarihi')}); fonlama − politika farkı {im.get('fonlama_politika_farki_bp')} baz puan."]
    if out.get("surpriz"):
        L += ["", "## Enflasyon sürprizi (aylık TÜFE, gerçekleşen − PKA beklentisi)", "", "| Ay | Beklenti % | Gerçekleşen % | Sürpriz (puan) |", "|---|---|---|---|"]
        L += [f"| {s['ay']} | {s['beklenti']} | {s['gerceklesen']} | {s['surpriz_puan']} |" for s in out["surpriz"]]
    L += ["", "## Banka kredileri eğilim anketi (net %; + = sıkılaşma / talep artışı)", "", "| Seri | Dönem | Son | Önceki |", "|---|---|---|---|"]
    L += [f"| {r['ad']} | {r.get('son_donem', '-')} | {r.get('son', r.get('durum'))} | {r.get('onceki')} |" for r in out["kredi_anketi"]]
    L += ["", "## Geniş gerçekleşen veri (aylık)", "", "| Seri | Dönem | Son | Yıllık % | Aylık % / 1 ay farkı | 3 ay yıllıklandırılmış % | 12 ay toplam (önceki) / 12 ay farkı | İlgili hisseler |",
          "|---|---|---|---|---|---|---|---|"]
    for r in out["gerceklesen"]:
        if r.get("durum") != "OK":
            L.append(f"| {r['ad']} | {r.get('durum')} | - | - | - | - | - | - |")
            continue
        ay = r.get("aylik_pct", r.get("fark_1ay_puan"))
        on2 = f"{r.get('toplam_12ay')} ({r.get('toplam_12ay_onceki')})" if r["tur"] == "akim" else r.get("fark_12ay_puan", "-")
        L.append(f"| {r['ad']} | {r['son_donem']} | {r['son']} | {r.get('yillik_pct', '-')} | {ay if ay is not None else '-'} | "
                 f"{r.get('uc_ay_yilliklandirilmis_pct', '-')} | {on2 if on2 is not None else '-'} | {', '.join(r.get('hisseler') or [])} |")
    v = out.get("vintage") or {}
    L += ["", f"İlk yayın arşivi: {v.get('yeni', 0)} yeni gözlem, {v.get('revizyon', 0)} revizyon.",
          "Not: DİBS'ten enflasyon telafisi hesaplanmadı (⛔ EVDS'te getiri eğrisi yok, yalnız ISIN bazlı kupon oranı var)."]
    if out.get("hatalar"):
        L += ["", "Çekilemeyen: " + "; ".join(out["hatalar"])]
    return "\n".join(L) + "\n"


def main():
    import yaml
    from makro_akim_reel import cek
    from makro_aktivite import vintage_yaz
    anahtar = os.environ.get("TCMB_EVDS_API_KEY")
    if not anahtar:
        print("HATA: TCMB_EVDS_API_KEY yok", file=sys.stderr)
        return 1
    cfg = yaml.safe_load(open("config/makro_beklenti.yml", encoding="utf-8"))
    bugun = dt.date.today()
    bas = bugun - dt.timedelta(days=1200)
    simdi = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    hatalar, veriler, vy, vr = [], {}, 0, 0

    def al(kod, bas_=bas):
        nonlocal vy, vr
        if kod in veriler:
            return veriler[kod]
        try:
            ham = cek(kod, bas_, bugun, anahtar)
            a, b = vintage_yaz(kod, ham, simdi)
            vy, vr = vy + a, vr + b
            veriler[kod] = seri(ham)
        except Exception as e:                                         # noqa: BLE001
            hatalar.append(f"{kod}: {str(e)[:80]}")
            veriler[kod] = []
        return veriler[kod]

    bek = [ozet_beklenti(t, al(t["kod"])) for t in cfg["beklenti"]]
    for k in cfg["dagilim"]["kodlar"]:
        al(k)
    dag = ozet_dagilim(cfg["dagilim"]["kodlar"], cfg["dagilim"]["alt_sinir"], veriler)
    kre = [ozet_beklenti(t, al(t["kod"])) for t in cfg["kredi_anketi"]]
    ger = [ozet_gerceklesen(t, al(t["kod"])) for t in cfg["gerceklesen"]]
    sp = surprizler(al(cfg["surpriz"]["beklenti"]), al(cfg["surpriz"]["gerceklesen_endeks"]))
    try:
        fon = seri(cek(cfg["ima_faiz"]["guncel"], bugun - dt.timedelta(days=20), bugun, anahtar))
    except Exception as e:                                             # noqa: BLE001
        fon, _ = [], hatalar.append(f"fonlama: {str(e)[:80]}")
    im = ima_faiz(al(cfg["ima_faiz"]["beklenti"]), fon, politika_faizi())
    out = {"uretim_utc": simdi, "kaynak": "TCMB EVDS", "beklenti": bek, "dagilim": dag, "kredi_anketi": kre, "gerceklesen": ger,
           "surpriz": sp, "ima_faiz": im, "hatalar": hatalar, "vintage": {"yeni": vy, "revizyon": vr}}
    tamam = sum(1 for r in bek + kre + ger if r.get("durum") == "OK")
    if tamam == 0 and os.path.exists(f"{CIKTI}.json"):
        print("Hicbir seri gelmedi; mevcut dosya korunuyor", file=sys.stderr)
        return 1
    json.dump(out, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    open(f"{CIKTI}.md", "w", encoding="utf-8").write(md(out))
    print(f"Makro beklenti: {tamam}/{len(bek) + len(kre) + len(ger)} seri; surpriz {len(sp)} ay; vintage yeni {vy}, revizyon {vr}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
