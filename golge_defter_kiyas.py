#!/usr/bin/env python3
"""
GOLGE DEFTER KIYASI - KURAL ve CLAUDE yan yana (23.12.2026, paket196). SANAL PARA; SALT OLCUM. Tavsiye degildir.
Kural degistirmez, depoya kayit yazmaz (cikti yalniz --cikti ile verilen dosyaya). Haftalik kurulda calistirilir:
  python3 golge_defter_kiyas.py --kararlar kararlar.json --cikti kiyas.md
kararlar.json: "Kararlar" sayfasinin readCells cevabi (value ya da rows; hucreler oldugu gibi) ya da ayni sutunlu .csv.
Yontem: CLAUDE satirlari golge_defter.gun_isle ile, yani KURAL defterinin motoruyla islenir (ayni acilis dolumu, bosluk/tavan siniri,
  kayma, komisyon, nakit faizi, pasif ikiz, d+10 kapanisi). Farklar GOLGE_DEFTER_KURALLARI.md geregi: agirligi satir verir; iptal
  seviyesi otomatik cikis degildir; CIK satiri ertesi acilista satar. "Yazilma (TR)" d+1 09:40'tan sonraysa ya da okunamiyorsa satir uygulanmaz.
Denetim: aday kaydi TAMAM olup hic zamaninda satir yazilmamis gun KARAR_YOK sayilir (gorev sessiz kalmis); geriye doldurulmaz.
Bilgi satiri (kural degil): "ayni pencere sepeti" = her islemin maliyeti kadar BIST 100 esit agirlik, ayni giris acilisindan. Pasif ikiz bir
  onceki kapanisin hisse payini kullandigi icin giris gununun acilis-kapanis hareketini gormez; bu satir o farki ayirir.
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys
import tempfile

import aday_kart as K
import golge_defter as G

SUTUN = ["Karar günü", "Yazılma (TR)", "Hisse", "Karar", "Ağırlık %", "Karar fiyatı", "Tez iptal", "Gerekçe", "KURAL'dan farkı",
         "Liste durumu", "Not"]
KARARLAR = {"AL", "ALMA", "TUT", "ÇIK"}
HUKUM_ISLEM = 20


def hucre(x):
    """Sheets hucresi -> duz deger. Yuzde bicimli sayi (0,135 -> '%13,5') yuzde birimine cevrilir."""
    if isinstance(x, dict):
        if "formula" in x or "spilledFrom" in x:
            return hucre(x.get("value"))
        if "number" in x:
            return x["number"] * 100 if "%" in str(x.get("shown", "")) else x["number"]
        for a in ("dateTime", "date", "time", "markdown"):
            if a in x:
                return x[a]
        return None
    return x


def sayi(x):
    x = hucre(x)
    if x is None or x == "" or isinstance(x, bool):
        return None
    if isinstance(x, (int, float)):
        return float(x)
    s = str(x).replace("%", "").replace(" ", "")
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def zaman(x):
    s = str(hucre(x) or "").strip().replace("T", " ")
    for b in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%d.%m.%Y %H:%M"):
        try:
            return dt.datetime.strptime(s, b)
        except ValueError:
            continue
    return None


def satir_oku(yol):
    if yol.endswith(".csv"):
        ham = list(csv.reader(open(yol, encoding="utf-8-sig")))
    else:
        d = json.load(open(yol, encoding="utf-8"))
        d = d.get("value", d) if isinstance(d, dict) else d
        d = d.get("rows", d) if isinstance(d, dict) else d
        ham = [d[k] for k in sorted(d, key=int)] if isinstance(d, dict) else d
    if not ham:
        raise ValueError("Kararlar sayfasi bos: baslik satiri bile yok")
    bas = [str(hucre(x) or "").strip() for x in ham[0]]
    eksik = [s for s in SUTUN[:5] if s not in bas]
    if eksik:
        raise ValueError(f"baslikta eksik sutun: {eksik}")
    out = []
    for n, r in enumerate(ham[1:], 2):
        o = {s: (r[bas.index(s)] if s in bas and bas.index(s) < len(r) else None) for s in SUTUN}
        if all(hucre(v) in (None, "") for v in o.values()):
            continue
        gun = str(hucre(o["Karar günü"]) or "")[:10]
        out.append({"satir": n, "gun": gun, "yazilma": zaman(o["Yazılma (TR)"]), "kod": str(hucre(o["Hisse"]) or "").strip().upper(),
                    "karar": str(hucre(o["Karar"]) or "").strip(), "agirlik": sayi(o["Ağırlık %"]), "fiyat": sayi(o["Karar fiyatı"])})
    return out


def ertesi_islem(g, gunler, tatil=()):
    if g in gunler and gunler.index(g) + 1 < len(gunler):
        return gunler[gunler.index(g) + 1]
    x = dt.date.fromisoformat(g) + dt.timedelta(days=1)
    while x.weekday() >= 5 or x.isoformat() in tatil:
        x += dt.timedelta(days=1)
    return x.isoformat()


def son_an(g, gunler, tatil=()):
    return dt.datetime.fromisoformat(f"{ertesi_islem(g, gunler, tatil)}T09:40")


def ele(satirlar, gunler, tatil=()):
    """(gun -> {kod: satir}, uygulanmayanlar). Ayni gun ve hissede zamanindaki SON satir gecerlidir (duzeltme yeni satirdir)."""
    iyi, red = {}, []
    for s in satirlar:
        neden = None
        if s["gun"] not in gunler:
            neden = "ISLEM_GUNU_DEGIL_YA_DA_FIYAT_YOK"
        elif s["gun"] < G.BASLANGIC_KARAR:
            neden = "BASLANGICTAN_ONCE"
        elif s["karar"] not in KARARLAR or not s["kod"]:
            neden = "SATIR_OKUNAMADI"
        elif s["yazilma"] is None:
            neden = "YAZILMA_SAATI_YOK"
        elif s["yazilma"].date().isoformat() < s["gun"]:
            neden = "YAZILMA_KARARDAN_ONCE"
        elif s["yazilma"] >= son_an(s["gun"], gunler, tatil):
            neden = "GEC_YAZILDI"
        if neden:
            red.append(dict(s, neden=neden))
        else:
            iyi.setdefault(s["gun"], {}).pop(s["kod"], None)
            iyi[s["gun"]][s["kod"]] = s
    return iyi, red


def claude_isle(iyi, seri, gunler, sektor, kok, aday_oku, faiz_bul, uyelik):
    G._BAGLAM.update(uyelik=uyelik, seri=seri, gunler=gunler, yayin_bul=None)      # yayin saati ele() ile satirda kontrol edildi
    d, ihlal = G.bos_durum(), []
    for i, g in enumerate(gunler):
        if g < G.BASLANGIC_KARAR:
            continue
        G.gun_isle(d, g, seri, gunler, sektor, kok, dt.datetime(2000, 1, 1, tzinfo=dt.timezone.utc), lambda _g: None, faiz_bul)
        bugun = list(iyi.get(g, {}).values())
        for s in bugun:
            if s["karar"] == "ÇIK":
                if s["kod"] in d["pozisyonlar"]:
                    d["bekleyen_cikis"][s["kod"]] = "CIK"
                else:
                    ihlal.append((g, s["kod"], "CIK_AMA_ELDE_YOK"))
        kayit = aday_oku(g) or {}
        arastir, izle = set(kayit.get("arastir") or []), set(kayit.get("izle") or [])
        oz = G.ozsermaye(d, seri, g)
        acik = len(set(d["pozisyonlar"]) - set(d["bekleyen_cikis"]))
        emir, izle_say = [], 0
        for s in bugun:
            if s["karar"] != "AL":
                continue
            kod, w = s["kod"], s["agirlik"]
            neden = None
            if w is None or not 0 < w <= G.AZAMI_AGIRLIK * 100:
                neden = f"AGIRLIK_GECERSIZ ({w})"
            elif kod in d["pozisyonlar"]:
                neden = "ELDE"
            elif kod not in arastir | izle:
                neden = "LISTEDE_YOK"
            elif kod not in arastir and izle_say >= 1:
                neden = "IZLE_SINIRI"
            elif acik + len(emir) >= G.AZAMI_POZ:
                neden = "AZAMI_POZISYON"
            elif kod not in seri[g]:
                neden = "FIYAT_YOK"
            if neden:
                ihlal.append((g, kod, neden))
                continue
            izle_say += kod not in arastir
            kap = seri[g][kod][3]
            if s["fiyat"] and abs(s["fiyat"] / kap - 1) > 0.005:
                ihlal.append((g, kod, f"KARAR_FIYATI_FARKLI (satir {s['fiyat']}, arsiv {kap}; arsiv kullanildi)"))
            emir.append({"kod": kod, "karar_fiyati": kap, "iptal": 0, "hedef_tl": round(oz * w / 100, 2),
                         "kayma_pct": round(G.kayma(seri, gunler, i, kod) * 100, 2)})
        if emir:
            G.yaz(f"{kok}/plan/{g}.json", {"karar_gun": g, "uretim_utc": "2000-01-01T00:00", "emirler": emir})
    return d, ihlal


def islemler(kok):
    y = f"{kok}/islemler.jsonl"
    return [json.loads(x) for x in open(y, encoding="utf-8") if x.strip()] if os.path.exists(y) else []


def sepet_farki(d, isl):
    """Bilgi: her islem - ayni pencerede ayni tutarda BIST 100 esit agirlik (TL). Kiyas kurulamayan islem sayisi ayrica doner."""
    top, eksik = 0.0, 0
    for p in d["pozisyonlar"].values():
        kz = G.kiyas_getiri(p["giris_gun"], d["son_islenen_gun"], False)
        if kz is None:
            eksik += 1
            continue
        top += p["adet"] * p["son_fiyat"] - p["maliyet_tl"] * (1 + kz / 100)
    for x in isl:
        if x["tur"] == "SAT":
            if x.get("fazla_pct") is None:
                eksik += 1
            else:
                top += x["kar_tl"] / x["getiri_pct"] * x["fazla_pct"] if x["getiri_pct"] else -x["kiyas_pct"] / 100 * x["adet"] * x["fiyat"]
    return top, eksik


def ozet(d, isl):
    son = d["deger"][-1]
    kapanan = [x for x in isl if x["tur"] == "SAT"]
    faz = [x["fazla_pct"] for x in kapanan if x.get("fazla_pct") is not None]
    sf, eksik = sepet_farki(d, isl)
    return {"gun": son["gun"], "ozsermaye": son["ozsermaye"], "getiri": son["getiri_pct"], "faiz": son["faiz_tl"], "pay": son["hisse_payi_pct"],
            "acik": ", ".join(sorted(d["pozisyonlar"])) or "yok", "al": sum(x["tur"] == "AL" for x in isl), "kapanan": len(kapanan),
            "atlanan": sum(x["tur"] in ("ATLANDI", "PLAN_GEC", "PLAN_KANIT_YOK") for x in isl),
            "fazla": sum(faz) / len(faz) if faz else None, "ikiz": son["ozsermaye"] - son["ikiz_ozsermaye"], "sepet": sf, "sepet_eksik": eksik}


def karar_yok(iyi, gunler, aday_oku, simdi, tatil=()):
    """Aday kaydi TAMAM gunler: (beklenen, karar yok, suresi dolmamis)."""
    bek, yok, acik = [], [], []
    for g in gunler:
        if g < G.BASLANGIC_KARAR or (aday_oku(g) or {}).get("durum") != "TAMAM":
            continue
        bek.append(g)
        if not iyi.get(g):
            (yok if simdi >= son_an(g, gunler, tatil) else acik).append(g)
    return bek, yok, acik


def md(k, c, iyi, red, ihlal, bek, yok, acik, simdi):
    def tl(x):
        return f"{x:,.0f}".replace(",", ".")

    def f(x):
        return "-" if x is None else f"{x:+.2f}"
    L = ["# Gölge defter kıyası — KURAL ve CLAUDE (sanal para; KANIT YOK)", "",
         f"Üretim {simdi:%Y-%m-%d %H:%M} TR, golge_defter_kiyas.py (paket196). KURAL son gün {k['gun']}, CLAUDE son gün {c['gun']}.", ""]
    if yok:
        L += [f"**⚠ CLAUDE defteri eksik:** {len(bek)} karar gününün {len(yok)} tanesinde zamanında yazılmış satır yok ({', '.join(yok)}). "
              "Görev o akşam sonuç üretmemiş. Bu günler geriye doldurulmaz.", ""]
    if acik:
        L += [f"Süresi dolmamış, henüz satırı olmayan gün: {', '.join(acik)} (son an ertesi işlem günü 09:40 TR).", ""]
    if not iyi:
        L += ["**İki defter kıyaslanamaz:** CLAUDE defterinde geçerli karar yok; aşağıdaki CLAUDE sütunu yalnız faiz işleyen nakittir.", ""]
    elif yok:
        L += [f"İlk geçerli CLAUDE kararı {min(iyi)}. İki defterin fark tutarı eksik günlerden etkilenir; seçim farkı diye okunmaz.", ""]
    if k["gun"] != c["gun"]:
        L += ["**⚠ Son günler farklı:** satırlar aynı güne ait değil.", ""]
    L += ["| | KURAL | CLAUDE |", "|---|---|---|"]
    for ad, a, b in (("Özsermaye (TL)", tl(k["ozsermaye"]), tl(c["ozsermaye"])), ("Getiri %", f(k["getiri"]), f(c["getiri"])),
                     ("Nakit faizi (TL)", tl(k["faiz"]), tl(c["faiz"])), ("Hisse payı %", f"{k['pay']:.1f}", f"{c['pay']:.1f}"),
                     ("Açık pozisyon", k["acik"], c["acik"]), ("Alım / kapanan / atlanan", f"{k['al']} / {k['kapanan']} / {k['atlanan']}",
                                                               f"{c['al']} / {c['kapanan']} / {c['atlanan']}"),
                     ("Kapanan işlemde ort. fazla %", f(k["fazla"]), f(c["fazla"])),
                     ("Defter − pasif ikiz (TL; sürüm 1.2 ölçüsü)", tl(k["ikiz"]), tl(c["ikiz"])),
                     ("İşlemler − aynı pencere sepeti (TL; bilgi)", tl(k["sepet"]), tl(c["sepet"]))):
        L.append(f"| {ad} | {a} | {b} |")
    if k["sepet_eksik"] or c["sepet_eksik"]:
        L += ["", f"Aynı pencere kıyası kurulamayan işlem: KURAL {k['sepet_eksik']}, CLAUDE {c['sepet_eksik']}."]
    L += ["", "Pasif ikiz önceki kapanışın hisse payını kullanır; yeni alımların giriş günündeki açılış–kapanış hareketi ikize yansımaz. "
          "Aynı pencere sepeti girişle aynı açılıştan başlar, ikisi arasındaki fark bu zamanlamadır.", ""]
    n = min(k["kapanan"], c["kapanan"])
    if n < HUKUM_ISLEM:
        L += [f"**Performans hükmü değildir; uygulanabilirlik raporudur** (kapanan işlem KURAL {k['kapanan']}, CLAUDE {c['kapanan']}; "
              f"eşik {HUKUM_ISLEM}).", ""]
    L += ["## CLAUDE defterinde uygulanmayan satırlar", ""]
    L += [f"- satır {r['satir']}: {r['gun']} {r['kod']} {r['karar']} — {r['neden']}" for r in red]
    L += [f"- {g} {kod}: {ne}" for g, kod, ne in ihlal]
    if not red and not ihlal:
        L.append("- (yok)")
    return "\n".join(L) + "\n\nGözlem amaçlıdır, tavsiye değildir.\n"


def tatiller(yol="config/market_calendar.yml"):
    import re
    try:
        return set(re.findall(r'date:\s*"?(\d{4}-\d{2}-\d{2})', open(yol, encoding="utf-8").read()))
    except OSError:
        return set()


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--kararlar", required=True)
    p.add_argument("--cikti")
    a = p.parse_args(argv)
    seri = K.ham_seri()
    gunler = list(seri)
    sektor = {k: v.get("sektor") for k, v in ((G.oku(K.HARITA, {}) or {}).get("harita") or {}).items()}
    uyelik = (G.oku("data/arsiv/endeks_uyelik_geri/bist100.json", {}) or {}).get("donemler")
    simdi = dt.datetime.now(G.TR).replace(tzinfo=None)

    def aday_oku(g):
        return G.oku(f"{G.ADAY}/{g}.json")
    kd = G.oku(f"{G.KOK}/durum.json")
    if not kd or not kd.get("deger"):
        print("HATA: KURAL defteri okunamadi (data/golge_defter/kural/durum.json)")
        return 1
    # iki defter ayni gune kadar: fiyat arsivi KURAL defterinden ilerideyse fazlasi islenmez
    seri = {g: v for g, v in seri.items() if g <= kd["son_islenen_gun"]}
    tum, gunler, tatil = gunler, list(seri), tatiller()
    iyi, red = ele(satir_oku(a.kararlar), tum, tatil)
    with tempfile.TemporaryDirectory() as kok:
        cd, ihlal = claude_isle(iyi, seri, gunler, sektor, kok, aday_oku, G.repo_faizi(), uyelik)
        metin = md(ozet(kd, islemler(G.KOK)), ozet(cd, islemler(kok)), iyi, red, ihlal, *karar_yok(iyi, gunler, aday_oku, simdi, tatil), simdi)
    if a.cikti:
        open(a.cikti, "w", encoding="utf-8").write(metin)
    print(metin)
    return 0


if __name__ == "__main__":
    sys.exit(main())
