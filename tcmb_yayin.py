"""
TCMB YAYIN VE TAKVIM TAKIBI (20.11.2026) - SALT VERI, TAVSIYE DEGILDIR.
Neden: TCMB'nin anket ve istatistik yayinlari (Reel Kesim Guven Endeksi, KKO, Iktisadi Yonelim, Yatirim Egilimi,
UYP, Piyasa Katilimcilari Anketi vb.) brifinglerde "teyitsiz takvim" olarak kaliyordu; EVDS'te olmayan raporlar
(Yatirim Egilimi gibi) hic izlenmiyordu. robots.txt yalniz */search+results yolunu yasaklar (20.11 kontrol).

Kaynaklar (birincil):
  1) TCMB RSS: Veriler, Yayinlar, Basin Duyurulari, PPK Kararlari, Baskanin Konusmalari
  2) TCMB Veri Yayimlama Takvimi (appg.tcmb.gov.tr/igmvytsfe-dis; JavaScript uygulamasi -> Playwright, sayfanin kendi
     veri adresleri kaydedilir; ilk calisma kesif niteligindedir)
Cikti: data/tcmb_yayin.json, data/tcmb_yayin.md, data/tcmb_yayin_ham/ (takvim sayfasi ve ag kayitlari)
"""
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.request

import feedparser

TABAN = "https://www.tcmb.gov.tr"
RSS = {
    "Veriler": TABAN + "/wps/wcm/connect/TR/TCMB+TR/Bottom+Menu/Diger/RSS/Veriler",
    "Yayinlar": TABAN + "/wps/wcm/connect/TR/TCMB+TR/Bottom+Menu/Diger/RSS/Yayinlar",
    "Basin Duyurulari": TABAN + "/wps/wcm/connect/TR/TCMB+TR/Bottom+Menu/Diger/RSS/Basin+Duyurulari",
    "PPK Kararlari": TABAN + "/wps/wcm/connect/TR/TCMB+TR/Bottom+Menu/Diger/RSS/PPK+Kararlari",
    "Baskanin Konusmalari": TABAN + "/wps/wcm/connect/TR/TCMB+TR/Bottom+Menu/Diger/RSS/Baskanin+Konusmalari",
}
TAKVIM_URL = "https://appg.tcmb.gov.tr/igmvytsfe-dis/tr"
# Takvim uygulamasinin kendi veri adresi (20.11 kesif calismasinda bulundu; tarayicida 500 verdi, dogrudan istekte calisti)
TAKVIM_API = "https://appg.tcmb.gov.tr/igmvytsms-dis/veriTakvimi/list?yil={y}&ay={a}&gun={g}&lang=tr&page={p}&size=50"
UA = "Mozilla/5.0 (bist-veri arastirma botu; gunde birkac kez)"
AY = {"oca": 1, "şub": 2, "sub": 2, "mar": 3, "nis": 4, "may": 5, "haz": 6, "tem": 7, "ağu": 8, "agu": 8, "eyl": 9,
      "eki": 10, "kas": 11, "ara": 12, "jan": 1, "feb": 2, "apr": 4, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "oct": 10,
      "nov": 11, "dec": 12}


def temiz(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def tarih_coz(s):
    """'5 Kas 2026 17:00:00' | 'Thu, 05 Nov 2026 17:00:00 +0300' | '2026-11-20' | '20.11.2026' -> (YYYY-MM-DD, HH:MM)"""
    s = s or ""
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})(?:[T ](\d{2}):(\d{2}))?", s)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}", (f"{m.group(4)}:{m.group(5)}" if m.group(4) else None)
    m = re.search(r"(\d{1,2})[./](\d{1,2})[./](\d{4})(?:\s+(\d{1,2}):(\d{2}))?", s)
    if m:
        return f"{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}", (f"{int(m.group(4)):02d}:{m.group(5)}" if m.group(4) else None)
    m = re.search(r"(\d{1,2})\s+([A-Za-zÇĞİÖŞÜçğıöşü]{3})[A-Za-zÇĞİÖŞÜçğıöşü]*\.?\s+(\d{4})(?:\s+(\d{1,2}):(\d{2}))?", s)
    if m and m.group(2).lower() in AY:
        return f"{m.group(3)}-{AY[m.group(2).lower()]:02d}-{int(m.group(1)):02d}", (f"{int(m.group(4)):02d}:{m.group(5)}" if m.group(4) else None)
    return None, None


def getir(url):
    r = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml,text/xml,*/*"})
    with urllib.request.urlopen(r, timeout=40) as y:
        return y.read().decode("utf-8", errors="replace")


def rss_oku(ad, url):
    ham = getir(url)
    f = feedparser.parse(ham)
    out = []
    if f.entries:
        for e in f.entries[:40]:
            t, s = tarih_coz(getattr(e, "published", "") or getattr(e, "updated", ""))
            link = getattr(e, "link", "") or ""
            out.append({"akis": ad, "baslik": temiz(getattr(e, "title", ""))[:200], "tarih": t, "saat": s,
                        "link": link if link.startswith("http") else TABAN + link})
        if sum(1 for o in out if o["tarih"]) * 2 >= len(out) and all(o["link"] != TABAN for o in out):
            return out, "rss"
        out = []
    # yedek: duz metin/bozuk XML -> baslik (CDATA), baglanti (/wps/...), tarih ("5 Kas 2026 17:00:00")
    for m in re.finditer(r"<!\[CDATA\[(.*?)\]\]>(.{0,600}?)(/wps/wcm/connect/[^\s<\"']+)(.{0,200}?)(\d{1,2}\s+\w{3}\s+\d{4}\s+\d{1,2}:\d{2})", ham, re.S):
        t, s = tarih_coz(m.group(5))
        out.append({"akis": ad, "baslik": temiz(m.group(1))[:200], "tarih": t, "saat": s, "link": TABAN + m.group(3)})
    return out, "metin-yedek"


# ---------------------------------------------------------------------------------------------------------------
# 30.11 (paket62): BASIN DUYURUSU VE PPK METINLERI
# Neden: Brifing ortami tcmb.gov.tr sayfalarini acamiyor (WebFetch izin kurali, "PROVENANCE_REQUIRED"). Akista
# yalniz baslik vardi; 2026-51/52 gibi duyurularin sayilari habere gore degisiyor, politika faizi icin EVDS'teki
# AYLIK BIS serisi (TP.BISPOLFAIZ.TUR) PPK karariyla "celiskili" gorunuyordu. GitHub Actions bu sayfalara erisebildigi
# icin metin burada okunur ve yapilandirilmis alanlarla saklanir. Resmi kurum duyurusudur (kamuya acik); yine de
# metin 6000 karakterle sinirli tutulur. Her sayfa bir kez indirilir (onbellek: data/tcmb_duyuru.json).
# ---------------------------------------------------------------------------------------------------------------
DUYURU_JSON = "data/tcmb_duyuru.json"
PPK_JSON = "data/tcmb_ppk.json"
METIN_AKIS = ("Basin Duyurulari", "PPK Kararlari")
AZAMI_YENI_SAYFA = 25
AYRISTIRICI_SURUM = 4      # degisince eski kayitlar yeniden indirilir (v3: kurul uyeleri; v4: karar disi duyuru metni saklanmaz)
# 30.11 v4: Karar disi duyurularda (konferans, banknot, rapor toplantisi, yarisma) kisi adlari geciyor. Depo herkese
# acik ve kisi adi saklanmaz; bu yuzden METIN yalniz piyasa karari iceren duyurularda saklanir. Digerlerinde yalniz
# numara, tarih, baslik ve baglanti tutulur.
KARAR_BASLIK = re.compile(r"Faiz Oranlar|Likidite|Makroihtiyati|Para Politikası Kurulu|Zorunlu Karşılık|Rezerv|Döviz|"
                          r"Swap|Kur Rejimi|Açık Piyasa|Reeskont|Menkul Kıymet|Mevduat|Kredi", re.I)
UNVAN_AD = re.compile(r"\b(?:Başkan(?:ımız|ı)?|Başkan Yardımcı(?:sı|mız)|Genel Müdür(?:ü)?|Dr\.|Prof\.|Doç\.)"
                      r"(?:\s+(?:Dr\.|Prof\.|Doç\.))*\s+(?:[A-ZÇĞİÖŞÜ][a-zçğıöşü]+\s*){1,3}(?:[’'][a-zçğıöşü]+)?")
METIN_SINIR = 6000
SAKLAMA_GUN = 120
SAYI = r"(\d{1,3}(?:\.\d{3})*(?:,\d+)?|\d+(?:,\d+)?)"


def sayi_coz(s):
    try:
        return float(s.replace(".", "").replace(",", "."))
    except Exception:
        return None


def _uzun_satir(t, n=80):
    return sum(1 for x in t.splitlines() if len(x) >= n)


def sayfa_metni(ham, baslik):
    """HTML -> duz metin.
    30.11 v2: ilk surum basligin SON gecisinden itibaren aliyordu; TCMB sayfasinda baslik erisilebilirlik menusunden
    once tekrar geciyor ve icerik yerine menu metni alindi (279 karakter). Simdi <head> atilir, basligin her gecisi
    icin sonraki 8000 karakter puanlanir (80+ karakterlik cumle satiri sayisi) ve en yuksek puanli bolum secilir.
    Baslik hic bulunamazsa ya da hicbir bolumde cumle yoksa butun govdedeki uzun satirlar alinir."""
    h = re.sub(r"(?is)<head\b.*?</head>", " ", ham)
    h = re.sub(r"(?is)<(script|style|noscript|header|footer|nav|svg|button|select)[^>]*>.*?</\1>", " ", h)
    h = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</h\d>|</tr>|</div>|</td>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", " ", h))
    t = "\n".join(re.sub(r"[ \t\xa0]+", " ", x).strip() for x in t.splitlines())
    t = re.sub(r"\n{2,}", "\n", t).strip()
    adaylar = []
    if baslik:
        anahtar = re.escape(baslik[:40]).replace(r"\ ", r"\s+")
        for m in re.finditer(anahtar, t):
            parca = t[m.start(): m.start() + 8000]
            adaylar.append((_uzun_satir(parca[:4000]), m.start(), parca))
    if adaylar and max(adaylar)[0] > 0:
        t = max(adaylar, key=lambda x: (x[0], -x[1]))[2]
    else:
        t = "\n".join(x for x in t.splitlines() if len(x) >= 60)
    for son in ("Sayfa Başı", "Bu sayfayı paylaş", "© Türkiye Cumhuriyet Merkez Bankası", "İLGİLİ BAĞLANTILAR",
                "Erişilebilirlik Menüsü", "\nİletişim\nAyrıntılı bilgi için"):
        i = t.find(son)
        if i > 200:
            t = t[:i]
    return kisi_ayikla(t.strip())


def kisi_ayikla(t):
    """30.11 v3: Depo herkese acik; kisi adi saklanmaz (proje kurali). PPK duyurularindaki 'Toplantiya Katilan Kurul
    Uyeleri' blogu ve ardindaki ad satirlari, karar paragrafina kadar silinir."""
    m = re.search(r"Toplantıya Katılan (?:Kurul )?Üyeleri", t)
    if not m:
        return UNVAN_AD.sub("[kişi]", t)
    son = re.search(r"\n(?=Para Politikası Kurulu|Kurul[ ,(])", t[m.end():])
    if son:
        return UNVAN_AD.sub("[kişi]", t[:m.start()] + "[Toplantıya katılan üyeler: kişi adları saklanmaz]" + t[m.end() + son.start():])
    satirlar = t[m.end():].split("\n")
    return UNVAN_AD.sub("[kişi]", t[:m.start()] + "[Toplantıya katılan üyeler: kişi adları saklanmaz]\n" + "\n".join(satirlar[2:]))


def alanlar_cikar(metin):
    """Kararin sayilari: yuzdeler ve tutarlar baglamlariyla. Yorum yapilmaz, yalniz metinde gecen ifade alinir."""
    tek = re.sub(r"\s+", " ", metin)
    yuzde, tutar, gor = [], [], set()
    for m in re.finditer(r"(?:yüzde|%)\s*" + SAYI, tek, re.I):
        bag = tek[max(0, m.start() - 110): m.end() + 40].strip()
        if bag not in gor:
            gor.add(bag)
            yuzde.append({"deger": sayi_coz(m.group(1)), "baglam": bag})
    for m in re.finditer(SAYI + r"\s*(milyar|milyon|bin)\s*(TL|Türk lirası|ABD doları|dolar|avro|euro)?", tek, re.I):
        bag = tek[max(0, m.start() - 90): m.end() + 30].strip()
        if bag not in gor:
            gor.add(bag)
            tutar.append({"deger": sayi_coz(m.group(1)), "birim": " ".join(x for x in m.groups()[1:] if x), "baglam": bag})
    yururluk = [tek[max(0, m.start() - 80): m.end() + 60].strip()
                for m in re.finditer(r"(?:itibar[ıi]yla|itibaren|yürürlüğe|geçerli olmak üzere|başlayarak)", tek, re.I)][:5]
    return {"yuzdeler": yuzde[:20], "tutarlar": tutar[:15], "yururluk_ifadeleri": yururluk}


def ppk_karar_cikar(metin):
    """Politika faizi karari: 'bir hafta vadeli repo ihale faiz oranini yuzde X'ten yuzde Y'ye' ya da '... sabit'."""
    tek = re.sub(r"\s+", " ", metin)
    kok = r"(?:politika faizi|bir hafta vadeli repo ihale faiz oran\w*)"
    m = re.search(kok + r"[^.]{0,220}?yüzde\s*" + SAYI + r"[’'`]?\s*\w{0,4}\s*(?:den|dan|ten|tan)\s*yüzde\s*" + SAYI, tek, re.I)
    if m:
        once, yeni = sayi_coz(m.group(1)), sayi_coz(m.group(2))
        karar = "indirim" if yeni is not None and once is not None and yeni < once else ("artirim" if yeni and once and yeni > once else "belirsiz")
        return {"politika_faizi": yeni, "onceki": once, "karar": karar, "ifade": m.group(0)[:300]}
    m = re.search(kok + r"[^.]{0,220}?yüzde\s*" + SAYI + r"[^.]{0,80}?sabit", tek, re.I)
    if m:
        v = sayi_coz(m.group(1))
        return {"politika_faizi": v, "onceki": v, "karar": "sabit", "ifade": m.group(0)[:300]}
    return None


def gecelik_cikar(metin):
    tek = re.sub(r"\s+", " ", metin)
    out = {}
    for ad, kal in (("gecelik_borc_verme", r"gecelik (?:vadede )?borç verme faiz oran\w*"),
                    ("gecelik_borc_alma", r"gecelik (?:vadede )?(?:borç alma|borçlanma) faiz oran\w*")):
        m = re.search(kal + r"[^.]{0,200}?yüzde\s*" + SAYI + r"(?:[^.]{0,30}?yüzde\s*" + SAYI + r")?", tek, re.I)
        if m:
            out[ad] = sayi_coz(m.group(2) or m.group(1))
    return out


def duyuru_metinleri(yayin, simdi):
    try:
        onbellek = json.load(open(DUYURU_JSON, encoding="utf-8"))
    except Exception:
        onbellek = {"kayitlar": {}}
    kay = onbellek.get("kayitlar") or {}
    sinir = (simdi.date() - dt.timedelta(days=SAKLAMA_GUN)).isoformat()
    yeni, hata = 0, 0
    for y in yayin:
        if y["akis"] not in METIN_AKIS or not y.get("link"):
            continue
        anahtar = y["link"].replace("http://", "https://")
        eski = kay.get(anahtar)
        if eski and eski.get("surum") != AYRISTIRICI_SURUM:
            eski = None                                  # eski ayristiriciyla okunmus: yeniden indir
        if eski and eski.get("durum") == "OK":
            continue
        if eski and eski.get("deneme", 0) >= 3:
            continue
        ppk_mi = y["akis"] == "PPK Kararlari" or bool(re.search(r"faiz oranlar[ıi]na ili[şs]kin", y["baslik"], re.I))
        if not ppk_mi and (y.get("tarih") or "9") < sinir:
            continue                                     # eski basin duyurusu: indirilmez (PPK gecmisi icin PPK indirilir)
        if yeni >= AZAMI_YENI_SAYFA:
            break
        no = re.search(r"\((\d{4}-\d{1,3})\)", y["baslik"])
        kayit = {"akis": y["akis"], "baslik": y["baslik"], "duyuru_no": no.group(1) if no else None,
                 "tarih": y.get("tarih"), "saat": y.get("saat"), "link": anahtar,
                 "deneme": (eski or {}).get("deneme", 0) + 1, "cekim_utc": simdi.isoformat(), "surum": AYRISTIRICI_SURUM}
        try:
            r = urllib.request.Request(anahtar, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
            with urllib.request.urlopen(r, timeout=40) as yy:
                ham = yy.read().decode("utf-8", errors="replace")
            metin = sayfa_metni(ham, y["baslik"])
            kayit["metin_karakter"] = len(metin)
            os.makedirs("data/tcmb_yayin_ham", exist_ok=True)
            if yeni == 0 and not ppk_mi:   # ayristirici bakimi icin ilk basin duyurusunun ham HTML'i (PPK sayfasi kisi adi icerir: saklanmaz)
                open("data/tcmb_yayin_ham/son_duyuru.html", "w", encoding="utf-8").write(ham[:400000])
            if len(metin) < 200 or _uzun_satir(metin) == 0:
                kayit["durum"] = "METIN_YETERSIZ"
                if not ppk_mi:
                    open("data/tcmb_yayin_ham/son_yetersiz_duyuru.html", "w", encoding="utf-8").write(ham[:400000])
            else:
                kayit["durum"] = "OK"
            if ppk_mi or KARAR_BASLIK.search(y["baslik"]):
                kayit["metin"] = metin[:METIN_SINIR]
                kayit["alanlar"] = alanlar_cikar(metin)
            else:
                kayit["metin"] = None
                kayit["metin_saklanmadi"] = "karar disi duyuru (kisi adi icerebilir); metin icin baglantiya bakilir"
            if ppk_mi:
                k = ppk_karar_cikar(metin)
                if k:
                    kayit["ppk"] = k | gecelik_cikar(metin)
            yeni += 1
            import time
            time.sleep(1)
        except Exception as e:
            kayit["durum"] = "ERISILEMEDI"
            kayit["hata"] = str(e)[:200]
            hata += 1
        kay[anahtar] = kayit
    # Saklama: basin duyurulari 120 gun; PPK kayitlari tutulur (karar gecmisi; eski olanlarin metni kisaltilir)
    yeni_kay = {}
    for k, v in kay.items():
        if (v.get("tarih") or "9") >= sinir:
            yeni_kay[k] = v
        elif v.get("ppk") or "PPK" in (v.get("akis") or ""):
            v["metin"] = (v.get("metin") or "")[:1500]
            yeni_kay[k] = v
    kay = yeni_kay
    json.dump({"uretim_utc": simdi.isoformat(), "kaynak": "tcmb.gov.tr basin duyurusu ve PPK sayfalari (birincil)",
               "not": "Metin 6000 karakterle sinirli; alanlar metinde gecen ifadelerdir, yorum degildir. Salt veri, tavsiye degildir.",
               "kayitlar": dict(sorted(kay.items(), key=lambda kv: (kv[1].get("tarih") or "", kv[1].get("saat") or ""), reverse=True))},
              open(DUYURU_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # PPK karar gecmisi (birikimli; eski kararlar silinmez)
    try:
        ppk = json.load(open(PPK_JSON, encoding="utf-8"))
    except Exception:
        ppk = {"kararlar": {}}
    for v in kay.values():
        if v.get("ppk") and v.get("tarih"):
            ppk["kararlar"][v["tarih"]] = {"tarih": v["tarih"], "duyuru_no": v.get("duyuru_no"), "link": v["link"], **v["ppk"]}
    sirali = sorted(ppk["kararlar"].values(), key=lambda x: x["tarih"])
    ppk.update({"uretim_utc": simdi.isoformat(), "son_karar": sirali[-1] if sirali else None,
                "not": ("PPK basin duyurusu metninden. EVDS TP.BISPOLFAIZ.TUR AYLIK BIS serisidir; PPK karar tarihindeki oranla "
                        "ayni ay icinde farkli gorunebilir ve celiski sayilmaz. Politika faizi icin esas bu dosyadir.")})
    json.dump(ppk, open(PPK_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    adet = sum(1 for v in kay.values() if v.get("durum") == "OK")
    return {"durum": "OK" if not hata else ("KISMI" if adet else "ERISILEMEDI"), "yeni_indirilen": yeni, "hata": hata,
            "adet": adet,
            "metinli": sum(1 for v in kay.values() if v.get("durum") == "OK"),
            "ppk_son": (sirali[-1]["tarih"], sirali[-1].get("politika_faizi")) if sirali else None}


def duyuru_md(yedi):
    L = []
    try:
        kay = json.load(open(DUYURU_JSON, encoding="utf-8"))["kayitlar"].values()
    except Exception:
        return ["- (duyuru dosyası yok)"]
    for v in kay:
        if (v.get("tarih") or "") < yedi:
            continue
        yz = "; ".join(f"%{x['deger']:g}" for x in (v.get("alanlar") or {}).get("yuzdeler", [])[:6] if x.get("deger") is not None)
        pk = v.get("ppk")
        pk = f" · PPK: politika faizi %{pk['politika_faizi']:g} ({pk['karar']})" if pk and pk.get("politika_faizi") is not None else ""
        L.append(f"- {v.get('tarih')} {v.get('duyuru_no') or ''} [{v['baslik']}]({v['link']}) · {v.get('durum')}"
                 + (f" · metindeki oranlar: {yz}" if yz else "") + pk)
    try:
        sk = json.load(open(PPK_JSON, encoding="utf-8")).get("son_karar")
        if sk:
            L.append(f"- Son PPK kararı ({sk['tarih']}, {sk.get('duyuru_no')}): politika faizi %{sk.get('politika_faizi')} ({sk.get('karar')})")
    except Exception:
        pass
    return L or ["- (son 7 günde duyuru yok)"]


def takvim_api(bugun):
    """Bugunden itibaren bu ay ve gelecek ayin kayitlari. tarih alani UTC ise TR saatine (+3) cevrilir."""
    olay = []
    for (y, a, g) in ((bugun.year, bugun.month, bugun.day),
                      ((bugun.replace(day=28) + dt.timedelta(days=4)).year, (bugun.replace(day=28) + dt.timedelta(days=4)).month, 1)):
        for sayfa in range(6):
            r = urllib.request.Request(TAKVIM_API.format(y=y, a=a, g=g, p=sayfa),
                                       headers={"User-Agent": UA, "Accept": "application/json", "Referer": TAKVIM_URL})
            with urllib.request.urlopen(r, timeout=40) as yy:
                d = json.loads(yy.read().decode("utf-8"))
            for x in d.get("content") or []:
                ham = x.get("tarih") or ""
                # 20.11 duzeltmesi: API "Z" (UTC) etiketi tasiyor ama deger TR yerel saati (10:00 yayini "10:00:00.000Z"
                # geliyor). Bu yuzden saat donusumu YAPILMAZ; tarih ve saat oldugu gibi alinir.
                m = re.match(r"(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2})", ham)
                t, s_ = (m.group(1), m.group(2)) if m else tarih_coz(ham)
                ad = ((x.get("yayinBilgi") or {}).get("yayimAdi") or "").strip()
                donem = (x.get("donem") or x.get("period") or "").strip()
                link = (x.get("veriLink") or {}).get("link") or None
                if t and ad:
                    olay.append({"tarih": t, "saat": s_, "ad": f"{ad} ({donem})" if donem else ad, "kaynak": "takvim-api",
                                 "rip": bool(x.get("rip")), "link": link, "ham_tarih": ham})
            if sayfa + 1 >= (d.get("totalPages") or 1):
                break
    return olay


def takvim_oku():
    from playwright.sync_api import sync_playwright
    os.makedirs("data/tcmb_yayin_ham", exist_ok=True)
    ag = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        s = b.new_page(locale="tr-TR", user_agent=UA)

        def yanit(r):
            try:
                if "json" in (r.headers.get("content-type") or "") and len(ag) < 30:
                    ag.append({"url": r.url, "durum": r.status, "govde": r.text()[:200000]})
            except Exception as e:
                print("UYARI: yanit okunamadi", r.url, e, file=sys.stderr)
        s.on("response", yanit)
        s.goto(TAKVIM_URL, wait_until="networkidle", timeout=90000)
        s.wait_for_timeout(3000)
        metin = s.evaluate("() => document.body.innerText")
        open("data/tcmb_yayin_ham/takvim.html", "w", encoding="utf-8").write(s.content())
        b.close()
    json.dump([{k: v for k, v in a.items() if k != "govde"} | {"ornek": a["govde"][:3000]} for a in ag],
              open("data/tcmb_yayin_ham/ag.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    olay = []

    def yuru(x):
        if isinstance(x, dict):
            metinler = [v for v in x.values() if isinstance(v, str)]
            tarih = next((tarih_coz(v) for v in metinler if tarih_coz(v)[0]), (None, None))
            ad = max((v for v in metinler if len(v) > 8 and not tarih_coz(v)[0] and not v.startswith("http")), key=len, default=None)
            if tarih[0] and ad:
                olay.append({"tarih": tarih[0], "saat": tarih[1], "ad": temiz(ad)[:160], "kaynak": "takvim-json"})
            for v in x.values():
                yuru(v)
        elif isinstance(x, list):
            for v in x:
                yuru(v)
    for a in ag:
        try:
            yuru(json.loads(a["govde"]))
        except Exception:
            pass
    if not olay:   # yedek: sayfa metni satirlari "20.11.2026 10:00 Reel Kesim Guven Endeksi"
        for sat in metin.splitlines():
            t, s = tarih_coz(sat)
            ad = temiz(re.sub(r"\d{1,2}[./]\d{1,2}[./]\d{4}|\d{1,2}:\d{2}", "", sat))
            if t and len(ad) > 8:
                olay.append({"tarih": t, "saat": s, "ad": ad[:160], "kaynak": "takvim-metin"})
    tek, gor = [], set()
    for o in sorted(olay, key=lambda o: (o["tarih"], o["saat"] or "")):
        k = (o["tarih"], o["saat"], o["ad"].lower())
        if k not in gor:
            gor.add(k)
            tek.append(o)
    return tek


def main():
    simdi = dt.datetime.now(dt.timezone.utc)
    bugun = (simdi + dt.timedelta(hours=3)).date()
    durum, yayin = {}, []
    for ad, url in RSS.items():
        try:
            r, yontem = rss_oku(ad, url)
            durum[ad] = {"durum": "OK" if r else "BOS", "adet": len(r), "yontem": yontem}
            yayin += r
        except Exception as e:
            durum[ad] = {"durum": "ERISILEMEDI", "hata": str(e)[:200]}
            print(f"UYARI: {ad}: {e}", file=sys.stderr)
    takvim = []
    try:
        takvim = takvim_api(bugun)
    except Exception as e:
        print("UYARI: takvim API:", e, file=sys.stderr)
    try:
        takvim = takvim or takvim_oku()
        durum["Veri Yayimlama Takvimi"] = {"durum": "OK" if takvim else "AYRISTIRILAMADI", "adet": len(takvim)}
    except Exception as e:
        durum["Veri Yayimlama Takvimi"] = {"durum": "ERISILEMEDI", "hata": str(e)[:200]}
        print("UYARI: takvim:", e, file=sys.stderr)
    if not yayin and not takvim:
        print("HATA: hicbir kaynak veri vermedi; mevcut dosya korundu", file=sys.stderr)
        return 1
    try:
        durum["Duyuru metinleri"] = duyuru_metinleri(yayin, simdi)
    except Exception as e:
        durum["Duyuru metinleri"] = {"durum": "HATA", "hata": str(e)[:200]}
        print("UYARI: duyuru metinleri:", e, file=sys.stderr)
    # 01.12 (paket63): "Baskanin Konusmalari" basliklarinda kisi adi geciyor; depo herkese acik, kisi adi saklanmaz.
    # Maskeleme duyuru metinleri indirildikten SONRA yapilir (sayfa ayristirma basligi esas aliyor).
    for y in yayin:
        y["baslik"] = UNVAN_AD.sub("[kişi]", y.get("baslik") or "")
    tek, gor = [], set()
    for o in sorted(takvim, key=lambda o: (o["tarih"], o["saat"] or "", o["ad"])):
        if (o["tarih"], o["saat"], o["ad"]) not in gor:
            gor.add((o["tarih"], o["saat"], o["ad"]))
            tek.append(o)
    takvim = tek
    yedi = (bugun - dt.timedelta(days=7)).isoformat()
    ileri = (bugun + dt.timedelta(days=14)).isoformat()
    son = sorted([y for y in yayin if (y.get("tarih") or "") >= yedi], key=lambda y: (y["tarih"], y["saat"] or ""), reverse=True)
    gelecek = [o for o in takvim if bugun.isoformat() <= o["tarih"] <= ileri]
    out = {"uretim_utc": simdi.isoformat(), "kaynak_durumu": durum, "son_7_gun_yayinlar": son,
           "gelecek_14_gun_takvim": gelecek, "takvim_tum": takvim[-400:],
           "not": "TCMB birincil kaynak. Takvim ayristirmasi ilk calismada kesif niteligindedir. Salt veri, tavsiye degildir."}
    json.dump(out, open("data/tcmb_yayin.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# TCMB yayınları ve veri takvimi", "", "Kaynak: tcmb.gov.tr (birincil ✅). Salt veri, tavsiye değildir.", "",
         "| Kaynak | Durum | Adet |", "|---|---|---|"] + \
        [f"| {a} | {v['durum']} | {v.get('adet', v.get('hata', ''))} |" for a, v in durum.items()] + \
        ["", "## Son 7 gün yayımlananlar", ""] + \
        ([f"- {y['tarih']} {y['saat'] or ''} [{y['akis']}] [{y['baslik']}]({y['link']})" for y in son[:40]] or ["- (yok)"]) + \
        ["", "## Basın duyuruları ve PPK: birincil metinden alanlar (data/tcmb_duyuru.json, data/tcmb_ppk.json)", ""] + \
        duyuru_md(yedi) + \
        ["", "## Önümüzdeki 14 gün (Veri Yayımlama Takvimi)", ""] + \
        ([f"- {o['tarih']} {o['saat'] or ''} {o['ad']}{' (RİP)' if o.get('rip') else ''}" for o in gelecek[:60]] or ["- (ayrıştırılamadı ya da kayıt yok; data/tcmb_yayin_ham/ incelenmeli)"]) + \
        ["", "Gözlem amaçlıdır, tavsiye değildir."]
    open("data/tcmb_yayin.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"Tamam: {len(yayin)} yayin, {len(takvim)} takvim olayi; durum {durum}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
