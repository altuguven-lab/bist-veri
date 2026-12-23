"""
KAP IKINCIL BASLIK TAKIBI (17.12.2026, paket164). KAP'a istek ATILMAZ; KAP bildirimlerini yeniden yayimlayan haber kaynaklarindan
yalniz baslik + baglanti. Etiket: "ikincil - KAP'tan teyit edilmeli". Olcum/hukum verisi degildir. Gozlem amaclidir, tavsiye degildir.
Kaynaklar config/kap_ikincil.yml; robots.txt kurali gorus_akisi ile ayni (YASAK/OKUNAMADI -> istek yok).
Cikti: data/kap_ikincil.json / .md (izlenen hisseler isaretli), arsiv data/arsiv/kap_ikincil/YYYY.jsonl (tekrarsiz).

paket165 (17.12): (a) KOD AYIKLAMA: once basliktaki "/" isaretinden onceki kod(lar) (Haberturk bicimi "BIENY/BIEN YAPI ...");
"/" yoksa yalniz bilinen kodlar (izlenen + config/universe.yml + config/bist100_uyeler.txt), "XXXXX.E" pay kodu ve basligin
sonundaki tek kod. Sirket adindaki SANAYI, DURUM, GENEL gibi kelimeler artik kod sayilmaz. (b) TARIH: basliktaki
"Guncelleme GG.AA.YYYY SS:DD" ya da "GG Ay YYYY SS:DD" okunur; dosyaya en yeni baslik tarihi ve TAZE/BAYAT (2 gun) yazilir.
(d) paket167: "ayristirici: blok" kaynaklarda (CNN Turk) baslik baglantinin ARKASINDAKI bloktan okunur.
(c) Sayfa acilip baslik cikmazsa ayristirma icin ornek data/kesif/kap_ikincil_<kaynak>.txt dosyasina yazilir (ilk 6000 karakter).
paket198 (23.12; ISCTR geri alim bildirimi kacti): (e) ayristirici: haber -> haber sitesi akisi (tur: haberharitasi = news sitemap,
tur: wpjson); kod adresin ilk parcasindan ya da basliktaki "(KOD)"dan; kodsuz ve "haric" desenine uyan haber alinmaz.
(f) izlenenlere takip seti (config/universe.yml) ve model portfoy (data/model_portfoy/mp*.json) hisseleri eklendi.
(g) bilinen kodlar: gunluk fiyat arsivindeki butun BIST kodlari; ISATR/ISBTR -> ISCTR gibi pay grubu esleri tek koda indirilir.
"""
import datetime as dt
import glob
import gzip
import json
import os
import re
import sys

import yaml

import gorus_akisi as ga
from kap_liste import ONEMLI, izlenenler

ARSIV = "data/arsiv/kap_ikincil"
KESIF = "data/kesif"
TAZE_GUN = 2
KOD_ON = re.compile(r"^\s*([A-Z][A-Z0-9]{2,5}(?:\s*,\s*[A-Z][A-Z0-9]{2,5})*)\s*/")
KOD = re.compile(r"\b([A-Z][A-Z0-9]{3,5})\b")
KOD_E = re.compile(r"\b([A-Z][A-Z0-9]{2,5})\.E\b")
KOD_SON = re.compile(r"\b([A-Z][A-Z0-9]{3,5})\s*$")
DISLA = {"KAP", "BIST", "SPK", "TCMB", "ABD", "USD", "EUR", "TL", "TRY", "HABER", "BORSA", "XU100", "XU030", "AS", "A.S",
         "GENEL", "DURUM", "SANAYI", "TICARET", "HOLDING", "ENERJI", "TURIZM", "KURUL", "ACIKLAMA", "BILDIRIM", "OZEL"}
AYLAR = {"ocak": 1, "şubat": 2, "subat": 2, "mart": 3, "nisan": 4, "mayıs": 5, "mayis": 5, "haziran": 6, "temmuz": 7,
         "ağustos": 8, "agustos": 8, "eylül": 9, "eylul": 9, "ekim": 10, "kasım": 11, "kasim": 11, "aralık": 12, "aralik": 12}
T_NOKTA = re.compile(r"(\d{2})\.(\d{2})\.(\d{4})\s+(\d{2}):(\d{2})")
T_AY = re.compile(r"(\d{1,2})\s+([A-Za-zÇĞİÖŞÜçğıöşü]+)\s+(\d{4})\s+(\d{2}):(\d{2})")


ONEMLI_HABER = re.compile(r"geri al|sermaye art|soru[şs]turma|temett|k[âa]r pay|birle[şs]|devr|sat[ıi]n al|s[öo]zle[şs]me|ihale|ceza|"
                          r"endeks|iflas|konkordato|kayyum|kayyım|tedbir|dava|yeni i[şs]|sipari[şs]|onay|reddet", re.I)   # paket200: haber dili
ES_KOD = {"ISATR": "ISCTR", "ISBTR": "ISCTR", "ISKUR": "ISCTR", "KRDMA": "KRDMD", "KRDMB": "KRDMD"}
PARANTEZ = re.compile(r"\(\s*#?([A-Z][A-Z0-9]{2,5}(?:\s*,\s*#?[A-Z][A-Z0-9]{2,5})*)\s*\)")
TR_SAAT = dt.timezone(dt.timedelta(hours=3))


def genis_izlenen(izl):
    """paket198: aday/fon krizi listesine takip seti ve model portfoy hisseleri eklenir (var olan etiket korunur)."""
    out = dict(izl)
    for y in sorted(glob.glob("data/model_portfoy/mp*.json")):
        try:
            d = json.load(open(y, encoding="utf-8"))
            for k in d["agirlik"]:
                out.setdefault(k, f"model portfoy {d['ad']}")
        except Exception:                                              # noqa: BLE001
            continue
    try:
        from universe import yukle_evren
        for k in yukle_evren()[0]:
            out.setdefault(k, "takip seti")
    except Exception:                                                  # noqa: BLE001
        pass
    return out


def bilinen_kodlar(izl):
    out = set(izl)
    arsiv = sorted(glob.glob("data/arsiv/gunluk/*/*/*.json.gz"))
    if arsiv:                                                          # paket198: butun BIST kodlari
        try:
            with gzip.open(arsiv[-1], "rt", encoding="utf-8") as f:
                out |= set(json.load(f)["veri"])
        except Exception:                                              # noqa: BLE001
            pass
    try:
        from universe import yukle_evren
        out |= set(yukle_evren()[0])
    except Exception:                                                  # noqa: BLE001
        pass
    if os.path.exists("config/bist100_uyeler.txt"):
        for s in open("config/bist100_uyeler.txt", encoding="utf-8"):
            k = s.split("#")[0].strip().split()
            if k:
                out.add(k[0])
    return out


def kodlar(baslik, link, izl, bilinen=None):
    """Baslikta gecen pay kodlari. link parametresi geriye uyumluluk icin; kod uretmez."""
    m = KOD_ON.match(baslik or "")
    if m:
        return sorted({k.strip() for k in m.group(1).split(",") if k.strip() not in DISLA})
    bil = set(izl) | (bilinen or set())
    aday = {k for k in KOD.findall(baslik or "") if k in bil}
    aday |= set(KOD_E.findall(baslik or ""))
    s = KOD_SON.search((baslik or "").strip())
    if s and s.group(1) not in DISLA:
        aday.add(s.group(1))
    return sorted(k for k in aday if k not in DISLA)


def baslik_tarihi(baslik):
    """'Guncelleme 15.10.2026 23:51' ya da '17 Aralik 2026 14:57' -> 'YYYY-MM-DDTHH:MM' (yerel saat); yoksa None."""
    b = baslik or ""
    for m in T_NOKTA.finditer(b):
        g, a, y, s, d = map(int, m.groups())
        try:
            return dt.datetime(y, a, g, s, d).strftime("%Y-%m-%dT%H:%M")
        except ValueError:
            continue
    for m in T_AY.finditer(b):
        ay = AYLAR.get(m.group(2).lower())
        if ay:
            try:
                return dt.datetime(int(m.group(3)), ay, int(m.group(1)), int(m.group(4)), int(m.group(5))).strftime("%Y-%m-%dT%H:%M")
            except ValueError:
                continue
    return None


def tazelik(ogeler, simdi):
    tarihler = [o.get("baslik_tarihi") or o.get("tarih") for o in ogeler]
    tarihler = [t for t in tarihler if t]
    if not tarihler:
        return None, "TARIH_YOK"
    en_yeni = max(tarihler)
    gun = (simdi.date() - dt.date.fromisoformat(en_yeni[:10])).days
    return en_yeni, ("TAZE" if gun <= TAZE_GUN else f"BAYAT ({gun} gun)")


KESIF_IPUCU = re.compile(r"kap-haberi|Devre Kesici|[ÖO]zel Durum A[çc][ıi]klamas|Bildirim", re.I)


def kesif_ornegi(metin, boy=12000):
    metin = SVG.sub("<svg/>", metin)                                    # paket167: gomulu base64 gorseller ornegi doldurmasin
    """paket166: sayfanin basi (head) yerine bildirim listesinin oldugu bolum. Govdedeki ilk ipucunun 2000 karakter oncesinden
    baslar; ozet satirinda bagnti sayilari yazilir. Ipucu yoksa <body> baslangici, o da yoksa sayfa sonu."""
    govde = metin.find("<body")
    m = KESIF_IPUCU.search(metin, max(govde, 0))
    bas = max((m.start() if m else (govde if govde >= 0 else max(len(metin) - boy, 0))) - 2000, 0)
    a_sayi = len(re.findall(r"<a\b", metin))
    kh_sayi = len(re.findall(r"kap-haberi", metin))
    ozet = (f"# kesif ornegi (paket166): toplam {len(metin)} karakter, <a> {a_sayi}, 'kap-haberi' {kh_sayi}, "
            f"ipucu {'var @' + str(m.start()) if m else 'YOK (liste JS ile yukleniyor olabilir)'}; bolum {bas}-{bas + boy}\n")
    return ozet + metin[bas:bas + boy]


SVG = re.compile(r"<svg\b.*?</svg>|<script\b.*?</script>|<style\b.*?</style>", re.S | re.I)


def blok_ayristir(metin, taban, desen, en_fazla=25):
    """paket167 (CNN Turk bicimi): baglanti (<a href=desen>) bos, bildirim bilgisi ARKASINDAKI bloklarda (tur, baslik, tarih, kod).
    Her baglantidan bir sonrakine kadar olan bolumun duz metni baslik olur. Detay sayfasi ISTENMEZ; yalniz baglanti saklanir."""
    import html as _html
    import urllib.parse as _up
    eslesme = [m for m in re.finditer(r'<a\b[^>]*href="([^"#]+)"[^>]*>', metin) if re.search(desen, m.group(1))]
    out, gor = [], set()
    for i, m in enumerate(eslesme):
        href = _html.unescape(m.group(1))
        if href in gor:
            continue
        son = eslesme[i + 1].start() if i + 1 < len(eslesme) else min(len(metin), m.end() + 200000)
        parca = SVG.sub(" ", metin[m.end():son])
        parca = re.split(r"</ul>", parca, maxsplit=1)[0]
        parca = re.sub(r"<(?:svg|script|style)\b.*$|<[^>]*$", " ", parca, flags=re.S | re.I)   # paket198: yarim kalan etiket (base64 gorsel)
        duz = re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", " ", parca))).strip()
        if len(duz) < 15:
            continue
        gor.add(href)
        out.append({"baslik": duz[:200], "link": _up.urljoin(taban, href), "tarih": None})
        if len(out) >= en_fazla:
            break
    return out


def _yerel(s):
    """ISO zaman (saat dilimli) -> TSI 'YYYY-MM-DDTHH:MM'; okunamazsa None."""
    try:
        z = dt.datetime.fromisoformat((s or "").strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return (z if z.tzinfo else z.replace(tzinfo=dt.timezone.utc)).astimezone(TR_SAAT).strftime("%Y-%m-%dT%H:%M")


def haber_kodlari(baslik, link, bilinen):
    """Haber sitesi: basliktaki '(KOD)' ya da adresin ilk parcasi ('/pgsus-pay-geri-alim/'). Yalniz bilinen BIST kodlari."""
    aday = {c.strip().lstrip("#") for m in PARANTEZ.findall(baslik or "") for c in m.split(",")}
    yol = [x for x in re.sub(r"^https?://[^/]+", "", link or "").split("?")[0].split("/") if x]
    if yol:
        aday.add(yol[-1].split("-")[0].upper())
    return sorted({ES_KOD.get(c, c) for c in aday if c not in DISLA and (c in bilinen or c in ES_KOD)})


def haber_ayristir(metin, tur, bilinen, haric=None, simdi=None):
    """Haber akisi -> [{baslik, link, baslik_tarihi, kodlar}]; kodsuz, 'haric' ya da TAZE_GUN'den eski haber alinmaz."""
    ham = []
    if tur == "haberharitasi":
        for blok in re.findall(r"<url>(.*?)</url>", metin, re.S):
            al = {a: re.search(rf"<{a}>(.*?)</{a}>", blok, re.S) for a in ("loc", "news:title", "news:publication_date")}
            if all(al.values()):
                b, l, z = (ga.temiz(re.sub(r"<!\[CDATA\[(.*?)\]\]>", r"\1", al[a].group(1), flags=re.S))
                           for a in ("news:title", "loc", "news:publication_date"))
                ham.append((b, l, _yerel(z)))
    elif tur == "wpjson":
        try:
            veri = json.loads(metin)
        except ValueError:
            veri = []
        for p in veri if isinstance(veri, list) else []:
            if isinstance(p, dict) and p.get("link"):
                z = _yerel(p["date_gmt"]) if p.get("date_gmt") else (p.get("date") or "")[:16] or None
                ham.append((ga.temiz((p.get("title") or {}).get("rendered", "")), p["link"], z))
    bugun = (simdi or dt.datetime.now(dt.timezone.utc)).astimezone(TR_SAAT).date()
    out, gor = [], set()
    for b, l, z in ham:
        k = haber_kodlari(b, l, bilinen)
        if not (b and z and k) or l in gor or (haric and re.search(haric, l + " " + b, re.I)):
            continue
        if (bugun - dt.date.fromisoformat(z[:10])).days > TAZE_GUN:
            continue
        gor.add(l)
        out.append({"baslik": b[:200], "link": l, "tarih": None, "baslik_tarihi": z, "kodlar": k})
    return out, len(ham)


def blok_topla(k, bilinen=None):
    """robots.txt kurali gorus_akisi ile ayni; YASAK/OKUNAMADI -> istek yok."""
    durum, aciklama = ga.robots_izin(k["url"])
    kayit = {"ad": k["ad"], "katman": k["katman"], "url": k["url"], "robots": durum, "robots_aciklama": aciklama,
             "sayfa": None, "baslik_sayisi": 0}
    if durum != "IZINLI":
        kayit["sayfa"] = "ISTENMEDI"
        return kayit, [], None
    try:
        metin = ga.getir(k["url"])
    except Exception as e:                                             # noqa: BLE001
        kayit["sayfa"] = f"SAYFA_OKUNAMADI: {type(e).__name__}"
        return kayit, [], None
    if k.get("ayristirici") == "haber":
        o, kayit["ham_haber"] = haber_ayristir(metin, k["tur"], bilinen or set(), k.get("haric"))
        kayit["sayfa"] = "OK" if kayit["ham_haber"] else "BASLIK_YOK"
        kayit["baslik_sayisi"] = len(o)
        return kayit, [dict(x, kaynak=k["ad"], katman=k["katman"]) for x in o], metin
    o = blok_ayristir(metin, k["url"], k.get("desen", "."))
    kayit["sayfa"] = "OK" if o else "BASLIK_YOK"
    kayit["baslik_sayisi"] = len(o)
    return kayit, [dict(x, kaynak=k["ad"], katman=k["katman"]) for x in o], metin


def _ad_dosya(ad):
    return re.sub(r"[^a-z0-9]+", "_", ad.lower().translate(str.maketrans("çğıöşü", "cgiosu"))).strip("_")[:40]


def main():
    cfg = yaml.safe_load(open("config/kap_ikincil.yml", encoding="utf-8"))
    simdi = dt.datetime.now(dt.timezone.utc)
    izl = genis_izlenen(izlenenler())
    bil = bilinen_kodlar(izl)
    durum, ogeler = [], []
    for k in cfg["kaynaklar"]:
        son = {}

        def getirici(url, _son=son):
            _son["metin"] = ga.getir(url)
            return _son["metin"]

        if k.get("ayristirici") in ("blok", "haber") and k.get("aktif") is not False:
            kayit, o, son["metin"] = blok_topla(k, bil)
        else:
            kayit, o = ga.kaynak_topla(k, {}, getirici=getirici)
        if kayit.get("sayfa") == "BASLIK_YOK" and son.get("metin"):
            os.makedirs(KESIF, exist_ok=True)
            open(f"{KESIF}/kap_ikincil_{_ad_dosya(k['ad'])}.txt", "w", encoding="utf-8").write(kesif_ornegi(son["metin"]))
            kayit["kesif"] = f"{KESIF}/kap_ikincil_{_ad_dosya(k['ad'])}.txt"
        kayit["en_yeni"], kayit["tazelik"] = tazelik([{"baslik_tarihi": x.get("baslik_tarihi") or baslik_tarihi(x["baslik"]), "tarih": x.get("tarih")} for x in o], simdi)
        durum.append(kayit)
        for x in o:
            x["teyit"] = "ikincil - KAP'tan teyit edilmeli"
            x["baslik_tarihi"] = x.get("baslik_tarihi") or baslik_tarihi(x["baslik"])
            x["kodlar"] = x.get("kodlar") or kodlar(x["baslik"], x["link"], izl, bil)
            x["izlenen"] = {c: izl[c] for c in x["kodlar"] if c in izl}
            x["onemli"] = bool(ONEMLI.search(x["baslik"]) or (x["izlenen"] and ONEMLI_HABER.search(x["baslik"])))
        ogeler += o
    yeni = len(ga.arsive_ekle(ogeler, simdi.strftime("%Y-%m-%dT%H:%MZ"), kok=ARSIV))
    os.makedirs("data", exist_ok=True)
    en_yeni, taze = tazelik(ogeler, simdi)
    json.dump({"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "en_yeni_baslik": en_yeni, "tazelik": taze, "taze_esik_gun": TAZE_GUN,
               "kaynaklar": durum, "ogeler": ogeler},
              open("data/kap_ikincil.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# KAP ikincil baslik takibi (ikincil - KAP'tan teyit edilmeli; tavsiye degildir)", "",
         f"Uretim {simdi:%Y-%m-%d %H:%M} UTC. KAP'a istek atilmadi (config/kap_erisim.yml). Yeni arsiv kaydi: {yeni}.", "",
         f"**Tazelik: {taze}** — en yeni baslik {en_yeni or '-'} (esik {TAZE_GUN} gun; BAYAT ise brifingde kullanilmaz).", "",
         "| Kaynak | robots | Sayfa | Baslik | En yeni | Tazelik |", "|---|---|---|---|---|---|"]
    L += [f"| {d['ad']} | {d['robots']} | {d['sayfa']} | {d['baslik_sayisi']} | {d.get('en_yeni') or '-'} | {d.get('tazelik', '-')} |"
          for d in durum]
    # paket168: tek tek baslik tazeligi. Bir kaynak taze olsa bile baska kaynagin eski basliklari tabloya GIRMEZ (brifing
    # bayat basligi bugunun bildirimi sanmasin). Tarihsiz baslik da taze sayilmaz.
    for x in ogeler:
        t = x.get("baslik_tarihi") or x.get("tarih")
        x["taze"] = bool(t) and (simdi.date() - dt.date.fromisoformat(t[:10])).days <= TAZE_GUN
    bayat = [x for x in ogeler if not x["taze"]]
    if bayat:
        kay = sorted({x["kaynak"] for x in bayat})
        L += ["", f"Listelenmeyen: {len(bayat)} baslik {TAZE_GUN} gunden eski ya da tarihsiz ({', '.join(kay)}); json'da 'taze': false."]
    sirali = sorted([x for x in ogeler if x["taze"]], key=lambda x: x.get("baslik_tarihi") or x.get("tarih") or "", reverse=True)
    sirali = sorted(sirali, key=lambda x: (not x["izlenen"], not x["onemli"]))                               # kararli
    L += ["", "| Izlenen | Onemli | Kodlar | Tarih | Kaynak | Baslik |", "|---|---|---|---|---|---|"]
    L += [f"| {', '.join(f'{c} ({v})' for c, v in x['izlenen'].items()) or '-'} | {'●' if x['onemli'] else ''} | {', '.join(x['kodlar']) or '-'} | "
          f"{x.get('baslik_tarihi') or x.get('tarih') or '-'} | {x['kaynak']} | [{x['baslik'][:110]}]({x['link']}) |" for x in sirali[:60]]
    try:
        from hak_yahoo import md_bolum
        L += md_bolum()
    except Exception as e:                                             # noqa: BLE001
        print("hak_yahoo bolumu eklenemedi:", type(e).__name__)
    L += ["", "Ikincil kaynaktir: KAP'taki asil bildirimle (elle) teyit edilmeden brifingde kesin bilgi olarak kullanilmaz.",
          "", "Gozlem amaclidir, tavsiye degildir."]
    open("data/kap_ikincil.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("KAP ikincil:", "; ".join(f"{d['ad']} {d['robots']}/{d['sayfa']}/{d['baslik_sayisi']}" for d in durum))
    return 0


if __name__ == "__main__":
    sys.exit(main())
