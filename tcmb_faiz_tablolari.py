"""
TCMB FAIZ TABLOLARI (03.12.2026, paket66) - SALT VERI, TAVSIYE DEGILDIR.

Neden: Brifing kurali politika faizinin TCMB'nin kendi faiz tablolarindan (1 Hafta Repo, Gecelik, Gec Likidite
Penceresi) teyit edilmesini istiyor. Brifing ortaminda bu sayfalar 01-03.12 boyunca acilamadi (PROVENANCE_REQUIRED;
arama motoru bu sayfalari dondurmuyor). GitHub Actions tcmb.gov.tr'ye ulasiyor (tcmb_yayin.py). Bu betik uc tabloyu
Actions'ta okur, son satiri ve son birkac satiri data/tcmb_faiz_tablolari.json'a yazar ve PPK karar gecmisiyle
(data/tcmb_ppk.json) karsilastirir.

Okuma: once urllib (duz HTML); tablo satiri cikmazsa Playwright (chromium) ile sayfa acilip DOM'daki tablolar okunur.
Ham HTML data/tcmb_faiz_ham/ altinda saklanir (ayristirici duzeltmek icin). robots.txt'e uyulur.
"""
import datetime as dt
import html
import json
import os
import re
import sys
import time

import subprocess

import tuik_takvim
from tuik_takvim import getir, izinli

TR = dt.timezone(dt.timedelta(hours=3))
CIKTI = "data/tcmb_faiz_tablolari.json"
HAM = "data/tcmb_faiz_ham"
_K = "https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Temel+Faaliyetler/Para+Politikasi/Merkez+Bankasi+Faiz+Oranlari/"
SAYFALAR = {
    "bir_hafta_repo": _K + "1+Hafta+Repo",
    "gecelik": _K + "faiz-oranlari",
    "gec_likidite_penceresi": _K + "Gec+Likidite+Penceresi+%28LON%29",
}
# 18.12 (paket175): reeskont ve avans faiz oranlari tablosu (brifinglerde 2 gun "teyitsiz" kaldi; brifing ortami bu sayfayi
# acamadi: SERVER_ERROR). Politika faizi durumunu etkilemez (EK_SAYFALAR durum hesabina girmez).
EK_SAYFALAR = {
    "reeskont_avans": "https://www.tcmb.gov.tr/wps/wcm/connect/TR/TCMB+TR/Main+Menu/Temel+Faaliyetler/Para+Politikasi/Reeskont+ve+Avans+Faiz+Oranlari",
}
SON_SATIR = 5


def _hucre(t):
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def tarih_coz(s):
    """'23.10.26', '23.10.2026', '23-10-2026' -> date. Iki haneli yil 2000+ kabul edilir."""
    m = re.search(r"\b(\d{1,2})[./-](\d{1,2})[./-](\d{2}|\d{4})\b", s or "")
    if not m:
        return None
    g, a, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
    y = y + 2000 if y < 100 else y
    try:
        return dt.date(y, a, g)
    except ValueError:
        return None


def oran_coz(s):
    s = (s or "").replace("%", "").strip()
    if not re.fullmatch(r"-?\d{1,3}(?:[.,]\d{1,4})?", s):
        return None
    return float(s.replace(",", "."))


def tablolari_ayikla(ham):
    """HTML'deki tablolardan [{basliklar, satirlar:[{tarih, degerler:{baslik: oran|None}}]}]. Yalniz tarihli satirlar."""
    sonuc = []
    for tb in re.findall(r"(?is)<table[^>]*>(.*?)</table>", ham):
        satirlar = re.findall(r"(?is)<tr[^>]*>(.*?)</tr>", tb)
        basliklar, veri = None, []
        for s in satirlar:
            hucreler = [_hucre(h) for h in re.findall(r"(?is)<t[hd][^>]*>(.*?)</t[hd]>", s)]
            if not hucreler:
                continue
            t = tarih_coz(hucreler[0])
            if t is None:
                # tarihsiz ve oran icermeyen satir baslik satiridir (ilk gorulen alinir)
                if basliklar is None and any(re.search(r"[A-Za-zÇĞİÖŞÜçğıöşü]", h) for h in hucreler):
                    basliklar = hucreler
                continue
            ad = basliklar[1:] if basliklar and len(basliklar) == len(hucreler) else [f"s{i}" for i in range(1, len(hucreler))]
            veri.append({"tarih": t.isoformat(), "degerler": {a: oran_coz(h) for a, h in zip(ad, hucreler[1:])},
                         "ham": hucreler[1:]})
        if veri:
            sonuc.append({"basliklar": basliklar, "satirlar": veri})
    return sonuc


def ozet(tablolar):
    """En cok tarihli satiri olan tablo; satirlar tarihe gore azalan. borc_alma / borc_verme alanlari basliktan."""
    if not tablolar:
        return None
    tb = max(tablolar, key=lambda x: len(x["satirlar"]))
    sat = sorted(tb["satirlar"], key=lambda r: r["tarih"], reverse=True)

    def alan(r, desen):
        for k, v in r["degerler"].items():
            if re.search(desen, k, re.I):
                return v
        return None
    son = []
    for r in sat[:SON_SATIR]:
        son.append({"tarih": r["tarih"], "borc_alma": alan(r, r"alma|borrowing"), "borc_verme": alan(r, r"verme|lending"),
                    "reeskont": alan(r, r"reeskont|iskonto|discount"), "avans": alan(r, r"avans|advance"),
                    "degerler": r["degerler"]})
    return {"basliklar": tb["basliklar"], "satir_sayisi": len(sat), "son": son[0], "son_satirlar": son}


def dom_tablolari(url):
    """Playwright ile sayfayi acar ve DOM'daki tablolari HTML olarak dondurur."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        s = b.new_page(locale="tr-TR")
        s.goto(url, wait_until="networkidle", timeout=90000)
        s.wait_for_timeout(2000)
        h = s.evaluate("() => Array.from(document.querySelectorAll('table')).map(t => t.outerHTML).join('\\n')") or ""
        b.close()
    return h


def ppk_karsilastir(sayfalar, ppk):
    """1 hafta repo ve gecelik son degerleri PPK son karariyla karsilastirir (ayni yururluk donemi varsayimiyla)."""
    ppk = ppk or {}
    kararlar = ppk.get("kararlar") or {}
    kararlar = list(kararlar.values()) if isinstance(kararlar, dict) else list(kararlar)
    sk = ppk.get("son_karar") or (max(kararlar, key=lambda x: x.get("tarih") or "") if kararlar else {})
    if not sk:
        return {"durum": "PPK_KAYDI_YOK"}
    k = {"ppk_tarih": sk.get("tarih"), "ppk_duyuru_no": sk.get("duyuru_no"), "farklar": []}
    hr = ((sayfalar.get("bir_hafta_repo") or {}).get("ozet") or {}).get("son") or {}
    gc = ((sayfalar.get("gecelik") or {}).get("ozet") or {}).get("son") or {}
    k["tablo_son_tarih"] = {"bir_hafta_repo": hr.get("tarih"), "gecelik": gc.get("tarih")}
    if not hr and not gc:
        k["durum"] = "TABLO_YOK"
        return k
    pf = hr.get("borc_verme") if hr.get("borc_verme") is not None else next(
        (v for v in (hr.get("degerler") or {}).values() if v is not None), None)
    for ad, a, b in (("politika_faizi", pf, sk.get("politika_faizi")),
                     ("gecelik_borc_verme", gc.get("borc_verme"), sk.get("gecelik_borc_verme")),
                     ("gecelik_borc_alma", gc.get("borc_alma"), sk.get("gecelik_borc_alma"))):
        if a is None or b is None:
            continue
        if abs(a - b) > 1e-9:
            k["farklar"].append({"alan": ad, "tablo": a, "ppk": b})
    # tablo karar tarihinden eskiyse (yururluk henuz islenmemis) fark celiski degil, zamanlama farkidir
    eski = [t for t in k["tablo_son_tarih"].values() if t and sk.get("tarih") and t < sk["tarih"]]
    k["durum"] = "UYUMLU" if not k["farklar"] else ("TABLO_ESKI" if eski else "FARK_VAR")
    return k


def _robots_neden(url):
    """paket179: izinli() False dondugunde neden: robots.txt okunamadi (ag hatasi, 3 deneme) mi, yol yasak mi."""
    p = tuik_takvim.urllib.parse.urlparse(url)
    kok = f"{p.scheme}://{p.netloc}"
    if tuik_takvim._robots.get(kok) is None:
        return "robots.txt okunamadi: " + tuik_takvim.ROBOTS_HATA.get(kok, "bilinmeyen hata")
    return "robots.txt bu yolu yasakliyor"


def gecmisten_son_basarili(azami=80):
    """paket179: data/tcmb_faiz_tablolari.json'in git gecmisinde her sayfa icin durum OK olan en yeni ozet.
    {sayfa: {"durum": "OK", "ozet", "uretim_utc", "yontem", "commit"}}. git yoksa ya da gecmis sigsa bos sozluk."""
    try:
        hashler = subprocess.run(["git", "log", f"-n{azami}", "--format=%H", "--", CIKTI], capture_output=True,
                                 text=True, timeout=60).stdout.split()
    except Exception:                                                  # noqa: BLE001
        return {}
    bulunan = {}
    for h in hashler:
        try:
            d = json.loads(subprocess.run(["git", "show", f"{h}:{CIKTI}"], capture_output=True, text=True,
                                          timeout=30).stdout or "{}")
        except Exception:                                              # noqa: BLE001
            continue
        for ad, k in (d.get("sayfalar") or {}).items():
            if ad not in bulunan and k.get("durum") == "OK" and k.get("ozet"):
                bulunan[ad] = {"durum": "OK", "ozet": k["ozet"], "uretim_utc": k.get("uretim_utc") or d.get("uretim_utc"),
                               "yontem": k.get("yontem"), "commit": h[:9]}
        if len(bulunan) >= len(SAYFALAR) + len(EK_SAYFALAR):
            break
    return bulunan


def main():
    simdi = dt.datetime.now(dt.timezone.utc)
    os.makedirs(HAM, exist_ok=True)
    out = {"uretim_utc": simdi.isoformat(), "uretim_tr": simdi.astimezone(TR).strftime("%Y-%m-%d %H:%M"),
           "kaynak": "tcmb.gov.tr faiz tablolari (birincil, Actions okumasi)", "sayfalar": {},
           "not": "Salt veri, tavsiye degildir. Politika faizi = 1 Hafta Repo tablosunun son satiri."}
    for ad, url in {**SAYFALAR, **EK_SAYFALAR}.items():
        k = {"url": url}
        try:
            if not izinli(url):
                neden = _robots_neden(url)                             # paket179: yasak mi, okunamadi mi ayri yazilir
                raise RuntimeError(neden)
            durum, _, _, govde = getir(url)
            ham = govde.decode("utf-8", "replace")
            k["http"] = durum
            open(os.path.join(HAM, f"{ad}.html"), "w", encoding="utf-8").write(ham[:600000])
            tablolar = tablolari_ayikla(ham)
            k["yontem"] = "html"
            if not tablolar:
                try:
                    dom = dom_tablolari(url)
                    open(os.path.join(HAM, f"{ad}_dom.html"), "w", encoding="utf-8").write(dom[:600000])
                    tablolar = tablolari_ayikla(dom)
                    k["yontem"] = "playwright"
                except Exception as e:
                    k["playwright_hata"] = str(e)[:160]
            k["ozet"] = ozet(tablolar)
            k["durum"] = "OK" if k["ozet"] else "TABLO_BULUNAMADI"
        except Exception as e:
            k.update({"durum": "HATA", "hata": str(e)[:200]})
        out["sayfalar"][ad] = k
        time.sleep(1)
    # 18.12 (paket176): okunamayan sayfada (robots.txt okunamadi, ag hatasi) son basarili okuma korunur; dosya HATA ile ezilmez.
    try:
        once = json.load(open(CIKTI, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        once = {}
    gecmis = None
    for ad, k in out["sayfalar"].items():
        if k.get("durum") == "OK":
            continue
        ok = (once.get("sayfalar") or {}).get(ad) or {}
        kaynak = ok if ok.get("durum") == "OK" else ok.get("son_basarili")
        if not (kaynak and kaynak.get("ozet")):
            # 18.12 (paket179): onceki dosya da HATA ise (18.12 10:39 calismasi paket176'dan once ezmisti) son basarili
            # okuma depo gecmisinden bulunur. Actions'ta gecmis is akisinda 'git fetch --deepen' ile getirilir.
            if gecmis is None:
                gecmis = gecmisten_son_basarili()
            kaynak = gecmis.get(ad)
        if kaynak and kaynak.get("ozet"):
            k["son_basarili"] = {"durum": "OK", "ozet": kaynak["ozet"],
                                 "uretim_utc": kaynak.get("uretim_utc") or once.get("uretim_utc"), "yontem": kaynak.get("yontem")}
            if kaynak.get("commit"):
                k["son_basarili"]["commit"] = kaynak["commit"]             # paket179: git gecmisinden kurtarildi
            k["ozet"] = kaynak["ozet"]                                 # tuketiciler eski degeri gorur; durum HATA kalir
            k["ozet_kaynagi"] = "son_basarili"
    for ad, k in out["sayfalar"].items():
        if k.get("durum") == "OK":
            k["uretim_utc"] = out["uretim_utc"]
    try:
        ppk = json.load(open("data/tcmb_ppk.json", encoding="utf-8"))
    except Exception:
        ppk = None
    out["ppk_karsilastirma"] = ppk_karsilastir(out["sayfalar"], ppk)
    ok = [a for a, k in out["sayfalar"].items() if k.get("durum") == "OK" and a in SAYFALAR]   # paket175: ek sayfalar durumu etkilemez
    out["durum"] = "OK" if len(ok) == len(SAYFALAR) else ("KISMI" if ok else "HATA")
    # paket179: reeskont_avans ozeti dosyaya yazilmadan once eklenir (paket175'te json.dump'tan sonra ekleniyordu, dosyaya girmiyordu)
    ra = (out["sayfalar"].get("reeskont_avans") or {})
    out["reeskont_avans"] = {"durum": ra.get("durum"), "son": (ra.get("ozet") or {}).get("son"),
                             "ozet_kaynagi": ra.get("ozet_kaynagi", "bu_calisma" if ra.get("durum") == "OK" else None),
                             "not": "TCMB Reeskont ve Avans Faiz Oranlari tablosu (birincil, Actions okumasi); yururluk tarihi tablodaki tarihtir."}
    json.dump(out, open(CIKTI, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"TCMB faiz tablolari: {out['durum']} · PPK karsilastirma {out['ppk_karsilastirma'].get('durum')}")
    for a, k in out["sayfalar"].items():
        print(" ", a, k.get("durum"), (k.get("ozet") or {}).get("son"), k.get("hata", ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
