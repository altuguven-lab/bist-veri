"""
TUIK HABER BULTENLERI (03.12.2026, paket66) - SALT VERI, TAVSIYE DEGILDIR.

Neden: 03.12 ogle brifinginde Kasim TUFE yalniz haber sitelerinden (◐) verilebildi. Brifing ortami TUIK'e ulasamiyor
(veriportali.tuik.gov.tr: ROBOTS_UNREACHABLE; arama motoru TUIK bultenini nadiren donduruyor). GitHub Actions ise
www.tuik.gov.tr'yi aciyor (tuik_takvim kesfi, 03.12: 200, 432 KB).

Calisma bicimi:
  1) LISTE: www.tuik.gov.tr ana sayfasi sunucu tarafinda olusturulur ve "Haberler/Bultenler" karuselinde son bultenleri
     (ad, donem, veriportali press numarasi) tasir. Bu liste urllib ile okunur ve ayristirilir (birincil, ✅).
  2) ICERIK: veriportali.tuik.gov.tr/tr/press/<no> bir JavaScript uygulamasidir; duz HTML'de metin yoktur. Sayfa
     Playwright (chromium) ile acilir; gorunen metin ve uygulamanin cektigi JSON yanitlari alinir. Metinden TUFE/UFE
     cumleleri ("bir onceki aya gore %x ... yillik %y") ayristirilir. Ham metin data/tuik_ham/bulten_<no>.txt'e,
     ag yanitlarinin ornekleri data/tuik_ham/bulten_<no>_ag.json'a yazilir (ayristirici gelistirmek icin).
  3) robots.txt her alan adi icin okunur ve uyulur (tuik_takvim.izinli). robots okunamazsa o alan adina girilmez ve
     neden yazilir. Istekler arasinda 1 sn beklenir. Erisim korumasi asilmaz.

Cikti: data/tuik_bulten.json ve data/tuik_bulten.md.
"""
import datetime as dt
import html
import json
import os
import re
import sys
import time

from tuik_takvim import getir, izinli, UA

TR = dt.timezone(dt.timedelta(hours=3))
ANA_SAYFA = "https://www.tuik.gov.tr/"
CIKTI = "data/tuik_bulten.json"
CIKTI_MD = "data/tuik_bulten.md"
HAM = "data/tuik_ham"
AZAMI_ICERIK = 4           # bir calismada en fazla bu kadar bultenin icerigi acilir (yeni/eksik olanlar)
ONEMLI = re.compile(r"Tüketici Fiyat|Üretici Fiyat|Gayrisafi|Dış Ticaret|İşgücü|Sanayi Üretim|Perakende|"
                    r"Güven Endeksi|Konut|Hizmet Üretici|Kapasite|İnşaat", re.I)


# ---------------------------------------------------------------- 1) ana sayfa karuseli
def karusel_ayikla(ham_html):
    """Ana sayfadaki bulten karuselinden [{press_no, url, baslik, donem}] (siralama sayfadaki gibi, tekil)."""
    sonuc, gor = [], set()
    for m in re.finditer(r"SliderUrl\('(https://veriportali\.tuik\.gov\.tr/[a-z]{2}/press/(\d+))'", ham_html):
        url, no = m.group(1), m.group(2)
        if no in gor:
            continue
        # ayni karusel ogesindeki ana baslik ve alt baslik (donem) bu eslesmeden sonraki ilk iki div'dedir
        parca = ham_html[m.end(): m.end() + 2500]
        b = re.search(r'class="[^"]*hbranabaslik[^"]*"[^>]*>(.*?)</div>', parca, re.S)
        d = re.search(r'class="[^"]*hbraltbaslik[^"]*"[^>]*>(.*?)</div>', parca, re.S)
        if not b:
            continue
        gor.add(no)
        sonuc.append({"press_no": int(no), "url": url,
                      "baslik": html.unescape(re.sub(r"\s+", " ", b.group(1))).strip(),
                      "donem": html.unescape(re.sub(r"\s+", " ", d.group(1))).strip() if d else None})
    return sonuc


# ---------------------------------------------------------------- 2) bulten metninden degerler
def _sayi(s):
    return float(s.replace(".", "").replace(",", ".")) if s else None


_YUZDE = r"%\s*(-?\d{1,3}(?:,\d{1,2})?)"
DESENLER = {
    # TUIK fiyat endeksi bultenlerinin standart cumlesi:
    # "TÜFE'de (2003=100) 2026 yılı Kasım ayında bir önceki aya göre %1,11, bir önceki yılın Aralık ayına göre %..,
    #  bir önceki yılın aynı ayına göre %30,08 ve on iki aylık ortalamalara göre %.. artış gerçekleşti."
    "aylik_yuzde": r"bir önceki aya göre\s*" + _YUZDE,
    "yil_basina_gore_yuzde": r"bir önceki yılın Aralık ayına göre\s*" + _YUZDE,
    "yillik_yuzde": r"bir önceki yılın aynı ayına göre\s*" + _YUZDE,
    "oniki_ay_ort_yuzde": r"on iki aylık ortalamalara göre\s*" + _YUZDE,
}


def degerleri_ayikla(metin):
    """Bulten metninden ilk endeks cumlesinin degerleri ve (varsa) bulten sayisi/tarihi. Yalniz bulunanlar."""
    t = re.sub(r"\s+", " ", metin or "")
    d = {}
    # ilk endeks cumlesi: "aya göre" ifadesinin gectigi ilk cumle (TUFE bulteninde manset cumlesi)
    m = re.search(r"[^.]*bir önceki aya göre[^.]*(?:\.\d[^.]*)*\.", t)
    cumle = m.group(0) if m else t
    for ad, desen in DESENLER.items():
        x = re.search(desen, cumle, re.I)
        if x:
            d[ad] = _sayi(x.group(1))
    if m:
        d["manset_cumlesi"] = cumle.strip()[:400]
    s = re.search(r"Sayı\s*:\s*(\d{4,6})", t)
    if s:
        d["bulten_sayi"] = s.group(1)
    z = re.search(r"\b(\d{1,2} (?:Ocak|Şubat|Mart|Nisan|Mayıs|Haziran|Temmuz|Ağustos|Eylül|Ekim|Kasım|Aralık) \d{4})"
                  r"(?:\s*,?\s*saat\s*(\d{1,2}[:.]\d{2}))?", t)
    if z:
        d["bulten_tarihi"] = z.group(1)
        if z.group(2):
            d["bulten_saati"] = z.group(2).replace(".", ":")
    return d


def icerik_oku(url, no):
    """Playwright ile press sayfasini acar; (durum, metin, ag_yanitlari)."""
    from playwright.sync_api import sync_playwright
    ag = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        s = b.new_page(locale="tr-TR", user_agent=UA)

        def yanit(r):
            try:
                tur = r.headers.get("content-type") or ""
                if ("json" in tur or "text/plain" in tur) and len(ag) < 25:
                    ag.append({"url": r.url, "durum": r.status, "govde": r.text()[:200000]})
            except Exception as e:
                print("UYARI: yanit okunamadi", r.url, e, file=sys.stderr)
        s.on("response", yanit)
        s.goto(url, wait_until="networkidle", timeout=90000)
        s.wait_for_timeout(3000)
        metin = s.evaluate("() => document.body.innerText") or ""
        b.close()
    os.makedirs(HAM, exist_ok=True)
    open(os.path.join(HAM, f"bulten_{no}.txt"), "w", encoding="utf-8").write(metin[:300000])
    json.dump([{k: v for k, v in a.items() if k != "govde"} | {"ornek": a["govde"][:4000]} for a in ag],
              open(os.path.join(HAM, f"bulten_{no}_ag.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # metin bos ya da JS uyarisi ise ag yanitlarindaki metin alanlari da denenir
    birlesik = metin
    if "aya göre" not in metin:
        for a in ag:
            g = a["govde"]
            if "aya göre" in g or "ayına göre" in g:
                try:
                    birlesik += "\n" + re.sub(r"<[^>]+>", " ", html.unescape(json.dumps(json.loads(g), ensure_ascii=False)))
                except Exception:
                    birlesik += "\n" + re.sub(r"<[^>]+>", " ", html.unescape(g))
    return birlesik, ag


# ---------------------------------------------------------------- cikti
def md_yaz(out):
    L = ["# TÜİK haber bültenleri", "",
         f"Üretim: {out['uretim_tr']} TR · liste: {out['liste_durum']} · içerik: {out['icerik_durum']}", "",
         "Kaynak: www.tuik.gov.tr ana sayfa bülten listesi ve veriportali.tuik.gov.tr bülten sayfaları (birincil). "
         "Salt veri, tavsiye değildir.", "",
         "| Bülten | Dönem | Aylık % | Yıllık % | Yıl başına göre % | 12 ay ort. % | İçerik |", "|---|---|---|---|---|---|---|"]
    for b in out["bultenler"]:
        d = b.get("degerler") or {}
        f = lambda k: "" if d.get(k) is None else f"{d[k]:g}".replace(".", ",")
        L.append(f"| [{b['baslik']}]({b['url']}) | {b.get('donem') or ''} | {f('aylik_yuzde')} | {f('yillik_yuzde')} | "
                 f"{f('yil_basina_gore_yuzde')} | {f('oniki_ay_ort_yuzde')} | {b.get('icerik_durum', '')} |")
    if out.get("notlar"):
        L += ["", "## Notlar", ""] + [f"- {n}" for n in out["notlar"]]
    L += ["", "Gözlem amaçlıdır, tavsiye değildir."]
    open(CIKTI_MD, "w", encoding="utf-8").write("\n".join(L) + "\n")


def onceki():
    try:
        return json.load(open(CIKTI, encoding="utf-8"))
    except Exception:
        return {}


def main():
    simdi = dt.datetime.now(dt.timezone.utc)
    eski = {b["press_no"]: b for b in (onceki().get("bultenler") or [])}
    out = {"uretim_utc": simdi.isoformat(), "uretim_tr": simdi.astimezone(TR).strftime("%Y-%m-%d %H:%M"),
           "liste_durum": None, "icerik_durum": None, "bultenler": [], "notlar": [],
           "not": "TUIK bultenleri (birincil). icerik_durum OK olmayan bultende degerler yoktur; brifing ◐ habere doner."}
    # 1) liste
    try:
        if not izinli(ANA_SAYFA):
            raise RuntimeError("robots.txt izin vermiyor ya da okunamadi")
        durum, _, _, ham = getir(ANA_SAYFA)
        liste = karusel_ayikla(ham.decode("utf-8", "replace"))
        out["liste_durum"] = "OK" if liste else "BOS"
        if not liste:
            out["notlar"].append("Ana sayfa acildi ama bulten karuseli ayristirilamadi (sayfa yapisi degismis olabilir).")
    except Exception as e:
        liste = []
        out["liste_durum"] = "HATA"
        out["notlar"].append(f"Ana sayfa okunamadi: {str(e)[:160]}")
    # 2) icerik (yeni ya da daha once degeri cikmamis onemli bultenler, en fazla AZAMI_ICERIK)
    acilan = 0
    vp_izin = None
    for b in liste:
        e = eski.get(b["press_no"]) or {}
        if e.get("icerik_durum") in ("OK", "METIN_ALINDI"):
            b.update({k: e[k] for k in ("degerler", "icerik_durum", "icerik_zamani_utc") if k in e})
            continue
        if not ONEMLI.search(b["baslik"]) or acilan >= AZAMI_ICERIK:
            b["icerik_durum"] = "ATLANDI" if not ONEMLI.search(b["baslik"]) else "SIRADA"
            continue
        if vp_izin is None:
            vp_izin = izinli(b["url"])
            if not vp_izin:
                out["notlar"].append("veriportali.tuik.gov.tr robots.txt izin vermiyor ya da okunamadi; icerik acilmadi.")
        if not vp_izin:
            b["icerik_durum"] = "ROBOTS"
            continue
        acilan += 1
        try:
            metin, ag = icerik_oku(b["url"], b["press_no"])
            d = degerleri_ayikla(metin)
            b["degerler"] = d
            # fiyat endeksi disindaki bultenlerde (GSYH, isgucu) manset cumlesi farklidir: metin alindiysa ham dosyada
            # durur ve bulten bir daha acilmaz; ayristirici sonraki pakette bu metinlerle genisletilir.
            b["icerik_durum"] = ("OK" if "aylik_yuzde" in d else
                                 "METIN_ALINDI" if len(metin.strip()) > 500 and "Fiyat Endeksi" not in b["baslik"]
                                 else "METIN_AYRISTIRILAMADI")
            b["icerik_zamani_utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
            b["ag_yanit_sayisi"] = len(ag)
        except Exception as ex:
            b["icerik_durum"] = "HATA"
            b["hata"] = str(ex)[:200]
        time.sleep(1)
    # 07.12 (paket84): liste okunamazsa onceki basarili liste KORUNUR ve "ESKI_VERI" diye isaretlenir; dosyanin yeni uretim saati
    # verinin de guncellendigi izlenimini vermesin. son_basarili_liste_utc her zaman yazilir.
    o = onceki()
    if liste:
        out["veri_durumu"], out["son_basarili_liste_utc"] = "GUNCEL", simdi.isoformat()
    elif o.get("bultenler"):
        liste = o["bultenler"]
        out["veri_durumu"] = "ESKI_VERI"
        out["son_basarili_liste_utc"] = o.get("son_basarili_liste_utc") or o.get("uretim_utc")
        out["son_basarisiz_deneme_utc"] = simdi.isoformat()
        out["notlar"].append(f"Liste okunamadi; {out['son_basarili_liste_utc']} tarihli son basarili liste gosteriliyor.")
    else:
        out["veri_durumu"] = "VERI_YOK"
        out["son_basarili_liste_utc"] = o.get("son_basarili_liste_utc")
    out["bultenler"] = liste
    ok = sum(1 for b in liste if b.get("icerik_durum") == "OK")
    out["icerik_durum"] = "OK" if ok else ("YOK" if liste else "LISTE_YOK")
    os.makedirs("data", exist_ok=True)
    json.dump(out, open(CIKTI, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md_yaz(out)
    print(f"TUIK bulten: liste {out['liste_durum']} ({len(liste)}), icerik OK {ok}")
    for b in liste:
        print(" ", b["press_no"], b["baslik"], b.get("donem"), b.get("icerik_durum"), (b.get("degerler") or {}).get("yillik_yuzde"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
