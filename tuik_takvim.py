"""
TUIK VERI YAYIMLAMA TAKVIMI (01.12.2026, paket63) - SALT VERI, TAVSIYE DEGILDIR.

Neden: Brifinglerde her gun "teyitsiz" kalan maddelerin cogu TUIK takvimi (TUFE 03.12 butun hafta, 01.12 GSYH saati).
Brifing ortami tuik.gov.tr'yi acamiyor; e-Devlet takvim sayfasi oturum/JavaScript istiyor. 30.11 yoklamasinda GitHub
Actions'tan data.tuik.gov.tr 302 (yanit veriyor), www.tuik.gov.tr/robots.txt 404 (yasaklayan robots yok) dondu.

Calisma bicimi (iki asamali, TCMB takviminde oldugu gibi):
  1) KESIF: aday sayfalar acilir; durum, boyut, yonlendirme adresi ve sayfadaki "takvim/bulten/calendar" baglantilari
     data/tuik_ham/kesif.json dosyasina yazilir; her sayfanin ham hali data/tuik_ham/ altinda saklanir (kamuya acik).
  2) AYRISTIRMA: Acilan her sayfada (HTML ya da JSON) "tarih + (saat) + bulten adi" satirlari aranir. Bulunan olaylar
     data/tuik_takvim.json'a yazilir (bugunden itibaren 21 gun). Hic olay bulunamazsa durum "KESIF" kalir ve ham
     sayfalar bir sonraki pakette ayristiriciyi kesinlestirmek icin kullanilir.
robots.txt her alan adi icin okunur ve uyulur (urllib.robotparser). Istekler arasinda 1 sn beklenir.
"""
import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser

UA = "Mozilla/5.0 (compatible; bist-veri-arastirma/1.0; +https://github.com/altuguven-lab/bist-veri)"
TR = dt.timezone(dt.timedelta(hours=3))
CIKTI = "data/tuik_takvim.json"
HAM = "data/tuik_ham"
ADAYLAR = [
    # 01.12 yoklamasi: veriportali.tuik.gov.tr 200, data.tuik.gov.tr zaman asimi (30.11'de tersi). Ikisi de denenir.
    "https://veriportali.tuik.gov.tr/",
    "https://data.tuik.gov.tr/",
    "https://www.tuik.gov.tr/",
    "https://data.tuik.gov.tr/Takvim",
    "https://data.tuik.gov.tr/Takvim/Index",
    "https://data.tuik.gov.tr/Bulten/Takvim",
]
ANAHTAR = re.compile(r"takvim|calendar|yay[ıi]mlama|yayin|bulten|bülten", re.I)
AZAMI_SAYFA = 12
AYLAR = {"ocak": 1, "şubat": 2, "subat": 2, "mart": 3, "nisan": 4, "mayıs": 5, "mayis": 5, "haziran": 6, "temmuz": 7,
         "ağustos": 8, "agustos": 8, "eylül": 9, "eylul": 9, "ekim": 10, "kasım": 11, "kasim": 11, "aralık": 12, "aralik": 12}
ONEMLI = re.compile(r"Tüketici Fiyat|Üretici Fiyat|Yurt İçi Üretici|Gayrisafi|GSYH|Dış Ticaret|İşgücü|İşsizlik|"
                    r"Sanayi Üretim|Perakende|Tüketici Güven|Ekonomik Güven|Konut Satış|Hizmet Üretici|"
                    r"Kapasite|İnşaat|Ödemeler", re.I)

_robots = {}
ROBOTS_BEKLEME = (5, 15)          # paket179: robots.txt ag hatasinda yeniden deneme beklemeleri (sn)
ROBOTS_HATA = {}                  # kok -> son robots okuma hatasi (cikti dosyalarina neden olarak yazilir)


def izinli(url):
    p = urllib.parse.urlparse(url)
    kok = f"{p.scheme}://{p.netloc}"
    if kok not in _robots:
        # 18.12 (paket179): ag hatasinda (zaman asimi, baglanti kopmasi) robots.txt 3 kez denenir (5 ve 15 sn arayla).
        # 18.12 10:39 calismasinda tcmb.gov.tr robots.txt'i tek seferlik bir hatayla okunamadi; 4 faiz tablosu HATA oldu.
        # Kural degismedi: uc denemede de okunamazsa ihtiyatla izin yok.
        rp = None
        for deneme, bekle in enumerate(ROBOTS_BEKLEME + (None,)):
            rp = urllib.robotparser.RobotFileParser()
            try:
                r = urllib.request.Request(kok + "/robots.txt", headers={"User-Agent": UA})
                with urllib.request.urlopen(r, timeout=20) as y:
                    rp.parse(y.read().decode("utf-8", "replace").splitlines())
                break
            except urllib.error.HTTPError as e:
                if 400 <= e.code < 500:
                    rp.allow_all = True                               # 21.12 (paket185): 4xx (401/403 dahil) -> RFC 9309: kural yok
                    break
                rp = None                                             # 5xx: ulasilamaz -> ihtiyatla izin yok
                ROBOTS_HATA[kok] = f"HTTP {e.code} ({deneme + 1}. deneme)"
                if bekle is None:
                    break
                time.sleep(bekle)
            except Exception as e:                                    # noqa: BLE001
                rp = None                                             # robots okunamadi: ihtiyatla izin yok
                ROBOTS_HATA[kok] = f"{type(e).__name__}: {str(e)[:100]} ({deneme + 1}. deneme)"
                if bekle is None:
                    break
                time.sleep(bekle)
        _robots[kok] = rp
    rp = _robots[kok]
    return bool(rp) and rp.can_fetch(UA, url)


def getir(url):
    r = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/json,*/*",
                                             "Accept-Language": "tr-TR,tr;q=0.9"})
    with urllib.request.urlopen(r, timeout=40) as y:
        return y.status, y.geturl(), y.headers.get("Content-Type", ""), y.read()


def duz_metin(ham):
    h = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", ham)
    h = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</tr>|</div>|</td>|</th>|</h\d>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", " ", h))
    t = "\n".join(re.sub(r"[ \t\xa0]+", " ", x).strip() for x in t.splitlines())
    return re.sub(r"\n{2,}", "\n", t)


def tarih_coz(s, bugun):
    m = re.search(r"\b(\d{1,2})[./-](\d{1,2})[./-](\d{4})\b", s)
    if m:
        try:
            return dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        except ValueError:
            return None
    m = re.search(r"\b(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        try:
            return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            return None
    m = re.search(r"\b(\d{1,2})\s+(" + "|".join(AYLAR) + r")\s+(\d{4})?", s, re.I)
    if m:
        yil = int(m.group(3)) if m.group(3) else bugun.year
        try:
            return dt.date(yil, AYLAR[m.group(2).lower()], int(m.group(1)))
        except ValueError:
            return None
    return None


def satir_olaylari(metin, bugun, kaynak):
    """Satir ya da komsu satirlarda tarih + bulten adi. Saat (HH:MM) varsa alinir."""
    olay, satirlar = [], [x for x in metin.splitlines() if x.strip()]
    for i, s in enumerate(satirlar):
        t = tarih_coz(s, bugun)
        if not t:
            continue
        # ad ve saat yalniz bu satirdan ve bir sonraki tarih satirina kadar olan en fazla 2 satirdan alinir
        grup = [s]
        for x in satirlar[i + 1: i + 3]:
            if tarih_coz(x, bugun):
                break
            grup.append(x)
        ad = None
        for aday in grup:
            temiz = re.sub(r"\b\d{1,2}[./-]\d{1,2}[./-]\d{4}\b|(?<!\d)\d{1,2}:\d{2}(?!\d)", "", aday).strip(" -|:")
            if ONEMLI.search(temiz) and len(temiz) >= 8:
                ad = temiz[:160]
                break
        if not ad:
            continue
        pencere = re.sub(r"\b\d{1,2}[./-]\d{1,2}[./-]\d{4}\b", " ", " | ".join(grup))
        saat = re.search(r"(?<![\d.:])([01]\d|2[0-3]):([0-5]\d)(?![\d])", pencere)
        olay.append({"tarih": t.isoformat(), "saat": f"{saat.group(1)}:{saat.group(2)}" if saat else None,
                     "ad": ad, "kaynak": kaynak})
    return olay


def json_olaylari(veri, bugun, kaynak):
    """JSON icinde tarih ve ad alanlari olan nesneler."""
    olay = []

    def gez(x):
        if isinstance(x, dict):
            metin = " ".join(str(v) for v in x.values() if isinstance(v, (str, int, float)))
            t = tarih_coz(metin, bugun)
            if t and ONEMLI.search(metin):
                ad = next((str(v) for v in x.values() if isinstance(v, str) and ONEMLI.search(v)), metin)[:160]
                saat = re.search(r"(?<![\d.:])([01]\d|2[0-3]):([0-5]\d)(?!\d)", metin)
                if saat and saat.group(0) == "00:00":
                    saat = None                                       # ISO tarihindeki gece yarisi saat degildir
                olay.append({"tarih": t.isoformat(), "saat": f"{saat.group(1)}:{saat.group(2)}" if saat else None,
                             "ad": ad, "kaynak": kaynak})
            for v in x.values():
                gez(v)
        elif isinstance(x, list):
            for v in x:
                gez(v)
    gez(veri)
    return olay


# 03.12 (paket66): TUIK takvim sayfalari JavaScript uygulamasi (veriportali /Takvim ve takvim.tuik.gov.tr duz HTML'de
# yalniz "JavaScript Gerekli" donuyor; data/tuik_ham kaydi). Duz okumada olay cikmazsa bu sayfalar Playwright ile
# acilir; uygulamanin cektigi JSON yanitlari ve gorunen metin mevcut ayristiricilardan gecirilir.
# Yalniz kesifte gorulmus adresler: data.tuik.gov.tr/Takvim (-> veriportali /Takvim), ana sayfadaki "VERI YAYIMLAMA
# TAKVIMI" baglantisi ve o sayfanin kaynagindaki takvim.tuik.gov.tr/tr/ ("saved from url" notu).
JS_ADAYLAR = [
    "https://data.tuik.gov.tr/Takvim",
    "https://www.tuik.gov.tr/Kurumsal/Veri_Takvimi",
    "https://takvim.tuik.gov.tr/tr/",
]


def js_takvim(bugun, kesif):
    """Playwright ile JS takvim sayfalari. Bulunan olaylari dondurur; her denemeyi kesif listesine yazar."""
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:
        kesif.append({"url": "playwright", "durum": "HATA", "hata": f"playwright yok: {str(e)[:100]}"})
        return []
    olay = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for url in JS_ADAYLAR:
            k = {"url": url, "yontem": "playwright"}
            if not izinli(url):
                k["durum"] = "ROBOTS_YASAK_YA_DA_OKUNAMADI"
                kesif.append(k)
                continue
            ag = []
            s = b.new_page(locale="tr-TR", user_agent=UA)

            def yanit(r, ag=ag):
                try:
                    if "json" in (r.headers.get("content-type") or "") and len(ag) < 30:
                        ag.append({"url": r.url, "durum": r.status, "govde": r.text()[:300000]})
                except Exception:
                    pass
            s.on("response", yanit)
            try:
                s.goto(url, wait_until="networkidle", timeout=90000)
                s.wait_for_timeout(3000)
                metin = s.evaluate("() => document.body.innerText") or ""
                k.update({"durum": "ACILDI", "son_url": s.url, "metin_karakter": len(metin), "json_yanit": len(ag),
                          "json_adresleri": [a["url"][:200] for a in ag][:15]})
                ad = guvenli_ad(s.url) + "_js"
                open(os.path.join(HAM, ad + ".txt"), "w", encoding="utf-8").write(metin[:300000])
                json.dump([{x: v for x, v in a.items() if x != "govde"} | {"ornek": a["govde"][:4000]} for a in ag],
                          open(os.path.join(HAM, ad + "_ag.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
                once = len(olay)
                for a in ag:
                    try:
                        olay += json_olaylari(json.loads(a["govde"]), bugun, a["url"])
                    except Exception:
                        pass
                olay += satir_olaylari(metin, bugun, s.url)
                k["olay"] = len(olay) - once
            except Exception as e:
                k.update({"durum": "HATA", "hata": str(e)[:160]})
            finally:
                s.close()
            kesif.append(k)
            time.sleep(1)
        b.close()
    return olay


# 18.12 (paket175): www.tuik.gov.tr/Kurumsal/Veri_Takvimi sayfasinin kendi verisi duz JSON uc noktasindan gelir (Playwright
# kesfinde goruldu): GetYillikHaberBulteniListesi?yil=YYYY. Ulusal Veri Yayimlama Takvimi'dir (TUIK + TCMB, BDDK, SPK ...).
# Alanlar: adi, donemi, gTarih (yayim zamani), sorumluKisaAd, link. Icindeki her liste (yayinda olanlar ve varsa yayimlanacaklar)
# okunur; anahtar adlari kesif.json'a yazilir (gelecek listesi yoksa bu gorunur).
YILLIK = "https://www.tuik.gov.tr/Kurumsal/GetYillikHaberBulteniListesi?yil={yil}"


def yillik_liste_olaylari(veri, kaynak):
    """{liste_adi: [ {adi, donemi, gTarih, sorumluKisaAd, link}, ... ]} -> olaylar (tarih filtresi cagirana birakilir)."""
    olay = []
    for liste, ogeler in (veri or {}).items():
        if not isinstance(ogeler, list):
            continue
        for x in ogeler:
            if not isinstance(x, dict) or not x.get("gTarih") or not x.get("adi"):
                continue
            g = str(x["gTarih"])
            saat = g[11:16] if len(g) >= 16 and g[11:16] != "00:00" else None
            ad = re.sub(r"\s+", " ", str(x["adi"])).strip()
            if x.get("donemi"):
                ad += f" ({x['donemi']})"
            olay.append({"tarih": g[:10], "saat": saat, "ad": ad[:160], "kurum": x.get("sorumluKisaAd"),
                         "link": x.get("link"), "liste": liste, "kaynak": kaynak})
    return olay


def yillik_takvim(bugun, kesif):
    olay = []
    for yil in sorted({bugun.year, (bugun + dt.timedelta(days=21)).year}):
        url = YILLIK.format(yil=yil)
        k = {"url": url, "yontem": "json"}
        if not izinli(url):
            k["durum"] = "ROBOTS_YASAK_YA_DA_OKUNAMADI"
            kesif.append(k)
            continue
        try:
            durum, son_url, tur, govde = getir(url)
            veri = json.loads(govde.decode("utf-8", "replace"))
            open(os.path.join(HAM, f"yillik_{yil}.json"), "w", encoding="utf-8").write(json.dumps(veri, ensure_ascii=False)[:2000000])
            o = yillik_liste_olaylari(veri, url)
            k.update({"durum": durum, "listeler": {a: len(v) for a, v in veri.items() if isinstance(v, list)}, "olay": len(o),
                      "gelecek": sum(1 for x in o if x["tarih"] >= bugun.isoformat())})
            olay += o
        except urllib.error.HTTPError as e:
            k.update({"durum": e.code, "hata": str(e)[:120]})
        except Exception as e:
            k.update({"durum": "HATA", "hata": str(e)[:160]})
        kesif.append(k)
        time.sleep(1)
    return olay


def guvenli_ad(url):
    return re.sub(r"[^A-Za-z0-9]+", "_", url)[:80].strip("_") or "sayfa"


def main():
    simdi = dt.datetime.now(dt.timezone.utc)
    bugun = simdi.astimezone(TR).date()
    os.makedirs(HAM, exist_ok=True)
    kuyruk, gorulen, kesif, olaylar = list(ADAYLAR), set(), [], []
    try:
        olaylar += yillik_takvim(bugun, kesif)                         # paket175: once dogrudan JSON (en guvenilir)
    except Exception as e:                                             # noqa: BLE001
        kesif.append({"url": YILLIK, "durum": "HATA", "hata": str(e)[:160]})
    while kuyruk and len(gorulen) < AZAMI_SAYFA:
        url = kuyruk.pop(0)
        if url in gorulen:
            continue
        gorulen.add(url)
        k = {"url": url}
        if not izinli(url):
            k["durum"] = "ROBOTS_YASAK_YA_DA_OKUNAMADI"
            kesif.append(k)
            continue
        try:
            durum, son_url, tur, govde = getir(url)
            k.update({"durum": durum, "son_url": son_url, "tur": tur.split(";")[0], "boyut": len(govde)})
            metin_ham = govde.decode("utf-8", "replace")
            open(os.path.join(HAM, guvenli_ad(son_url) + (".json" if "json" in tur else ".html")), "w",
                 encoding="utf-8").write(metin_ham[:500000])
            if "json" in tur:
                try:
                    olaylar += json_olaylari(json.loads(metin_ham), bugun, son_url)
                except Exception as e:
                    k["json_hata"] = str(e)[:120]
            else:
                olaylar += satir_olaylari(duz_metin(metin_ham), bugun, son_url)
                linkler = []
                for m in re.finditer(r'href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', metin_ham, re.I | re.S):
                    hedef = urllib.parse.urljoin(son_url, html.unescape(m.group(1)))
                    yazi = re.sub(r"<[^>]+>|\s+", " ", m.group(2)).strip()
                    if "tuik.gov.tr" in urllib.parse.urlparse(hedef).netloc and ANAHTAR.search(hedef + " " + yazi):
                        linkler.append({"url": hedef, "yazi": yazi[:80]})
                k["baglantilar"] = linkler[:40]
                for l in linkler:
                    if ANAHTAR.search(l["url"]) and re.search(r"takvim|calendar", l["url"] + l["yazi"], re.I):
                        kuyruk.append(l["url"])
        except urllib.error.HTTPError as e:
            k.update({"durum": e.code, "hata": str(e)[:120]})
        except Exception as e:
            k.update({"durum": "HATA", "hata": str(e)[:160]})
        kesif.append(k)
        time.sleep(1)

    sinir = (bugun + dt.timedelta(days=21)).isoformat()
    if not [o for o in olaylar if bugun.isoformat() <= o["tarih"] <= sinir]:
        try:
            olaylar += js_takvim(bugun, kesif)
        except Exception as e:
            kesif.append({"url": "playwright", "durum": "HATA", "hata": str(e)[:160]})
    tekil = {}
    for o in olaylar:
        if bugun.isoformat() <= o["tarih"] <= sinir:
            tekil.setdefault((o["tarih"], o["ad"][:60]), o)              # ilk (yillik JSON) kaydi korunur
    son = sorted(tekil.values(), key=lambda o: (o["tarih"], o["saat"] or "99"))
    json.dump({"tarih": simdi.isoformat(), "kesif": kesif}, open(os.path.join(HAM, "kesif.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    out = {"uretim_utc": simdi.isoformat(), "durum": "OK" if son else "KESIF",
           "acilan_sayfa": sum(1 for k in kesif if k.get("durum") == 200), "denenen_sayfa": len(kesif),
           "olaylar": son,
           "not": ("TUIK sayfalarindan ayiklanan yayim tarihleri (birincil). durum KESIF ise henuz olay ayristirilamadi; "
                   "data/tuik_ham/kesif.json'a bakilir. Salt veri, tavsiye degildir.")}
    json.dump(out, open(CIKTI, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"TUIK takvim: {out['durum']} · {len(son)} olay · {out['acilan_sayfa']}/{out['denenen_sayfa']} sayfa acildi")
    for k in kesif:
        print(" ", k.get("durum"), k["url"], "->", k.get("son_url", ""), k.get("boyut", ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
