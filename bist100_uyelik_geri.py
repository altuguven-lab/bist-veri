#!/usr/bin/env python3
"""
BIST 100 GECMIS UYELIK (geriye kurulum) (09.12.2026, paket102; Asama 2 bulgu V1) - SALT VERI. Pine'a dokunmaz, hukum uretmez.
Amac: Geriye donuk testlerdeki hayatta kalma yanliligini gidermek icin BIST 100'un her uc aylik donemdeki uyelerini kurmak.
Kaynak: Borsa Istanbul'un KAMUYA ACIK donemsel degisiklik duyurulari (endeksler/endeks-duyurulari listesi; 2013'ten beri).
  KAP'a yonlendirilen son donem duyurularinin borsaistanbul.com kopyalari aday ID listesinden denenir (BIST_ADAY).
Yontem: Capa = Borsa Istanbul endeks agirlik dosyasindaki XU100 uyeleri (data/arsiv/endeks_agirlik; veri tarihi = o dosyanin
  donemi). Geriye: M(q-1) = M(q) - alinan(q) + cikarilan(q). Ileriye (capadan sonra): M(q+1) = M(q) - cikarilan + alinan.
  Donem ici degisiklikler (yakin izleme, birlesme, halka arz) BU SURUMDE ISLENMEZ; tutarsizlik kontrolleri bunlari isaretler:
    - geriye adimda "alinan" pay M(q)'da yoksa ya da "cikarilan" pay M(q)'da varsa UYARI
    - donem boyutu 100 degilse UYARI
  Ayrica capadan ileri kurulan son donem config/bist100_uyeler.txt ile karsilastirilir.
Kurallar: robots.txt'e uyar; istekler arasi 3 sn; ham sayfalar onbellekte (data/arsiv/bist_duyuru/ham/) tutulur, tekrar indirilmez.
  403/WAF/giris asilmaz; hata raporlanir.
Cikti: data/arsiv/endeks_uyelik_geri/bist100.json, bist100.md
"""
import csv
import datetime as dt
import glob
import gzip
import io
import json
import os
import re
import sys
import time
import urllib.request
from html.parser import HTMLParser

LISTE_URL = "https://www.borsaistanbul.com/endeksler/endeks-duyurulari"
HAM = "data/arsiv/bist_duyuru/ham"
CIKTI = "data/arsiv/endeks_uyelik_geri"
CEYREK = {"birinci": 1, "ikinci": 2, "üçüncü": 3, "ucuncu": 3, "dördüncü": 4, "dorduncu": 4}
# KAP'a yonlendirilen donemlerin borsaistanbul.com kopyalari (web aramasiyla bulundu; bazilari "Dosya Bulunamadi" -> sirayla denenir)
BIST_ADAY = {"2024Q3": [14682, 14810], "2024Q4": [14707, 14906], "2025Q1": [13287, 14899], "2025Q2": [14784, 14925],
             "2025Q4": [15220, 15218], "2026Q1": [15293, 15291], "2026Q2": [15391], "2026Q3": [15483, 15484],
             "2026Q4": [15598, 15596]}
KOD = re.compile(r"^[A-Z0-9]{3,6}$")


# ------------------------------------------------------------------ ag
def indir(url, ad, bekle=3.0):
    """Onbellekte varsa oradan; yoksa robots'a uyarak indirir. (html, hata)"""
    yol = os.path.join(HAM, ad + ".html.gz")
    if os.path.exists(yol):
        return gzip.open(yol).read().decode("utf-8", "replace"), None
    from veri_arsivi import TARAYICI, izinli
    if not izinli(url):
        return None, "ROBOTS_YASAK"
    try:
        time.sleep(bekle)
        with urllib.request.urlopen(urllib.request.Request(url, headers=TARAYICI), timeout=40) as r:
            ham = r.read()
    except Exception as e:                                             # noqa: BLE001
        return None, f"{type(e).__name__} {getattr(e, 'code', '')}".strip()
    os.makedirs(HAM, exist_ok=True)
    with gzip.open(yol, "wb") as f:
        f.write(ham)
    return ham.decode("utf-8", "replace"), None


# ------------------------------------------------------------------ liste
def liste_ayristir(html):
    rows = re.findall(r'<td headers="view-field-announcement-date-table-column">([\d.]+)</td><td headers="view-title-table-column">'
                      r'<a href="([^"]+)">([^<]+)</a></td><td headers="view-field-announcement-type-id-table-column">([^<]*)</td>', html)
    return [{"tarih": dt.datetime.strptime(t, "%d.%m.%Y").date().isoformat(), "url": u, "baslik": b.strip(), "tur": tr.strip()}
            for t, u, b, tr in rows]


def ceyrek_bul(d):
    """Pay endeksi donemsel duyurusu ise etkin oldugu ceyrek ('2026Q4'); degilse None."""
    b = d["baslik"]
    if "Dönemsel" not in d["tur"]:
        return None
    m = re.search(r"(\d{4}) (?:yılı )?(birinci|ikinci|üçüncü|dördüncü) üç aylık dönemi için BIST Pay [Ee]ndeksleri", b)
    if m:
        return f"{m.group(1)}Q{CEYREK[m.group(2)]}"
    if b.strip() == "BIST Pay Endeksleri Dönemsel Değişiklikleri":    # 2026 sonrasi baslik: duyuru tarihinden sonraki ceyrek
        t = dt.date.fromisoformat(d["tarih"])
        q = (t.month - 1) // 3 + 2
        y = t.year + (1 if q == 5 else 0)
        return f"{y}Q{1 if q == 5 else q}"
    return None


SIRA_AD = {1: "birinci", 2: "ikinci", 3: "ucuncu", 4: "dorduncu"}


def aday_sluglar(q):
    return [f"{q[:4]}-yili-{SIRA_AD[int(q[-1])]}-uc-aylik-donemi-icin-bist-pay-endeksleri-kapsaminda-yer-alacak-paylar-belirlenmistir",
            "bist-pay-endeksleri-donemsel-degisiklikleri"]


def ceyrek_bas(q):
    y, n = int(q[:4]), int(q[-1])
    return dt.date(y, 3 * (n - 1) + 1, 1)


def onceki(q):
    y, n = int(q[:4]), int(q[-1])
    return f"{y - 1}Q4" if n == 1 else f"{y}Q{n - 1}"


def sonraki(q):
    y, n = int(q[:4]), int(q[-1])
    return f"{y + 1}Q1" if n == 4 else f"{y}Q{n + 1}"


# ------------------------------------------------------------------ duyuru ayristirma
class Satirlar(HTMLParser):
    """Belgeyi sirali olaylara cevirir: ('metin', str) tablo disi metin; ('satir', [hucre...]) her <tr> (ic ice tablolar dahil).
    colspan kadar bos hucre eklenir (sutun konumu korunur)."""

    def __init__(self):
        super().__init__()
        self.olay, self.yigin, self.hucre, self.kapsam = [], [], None, 1

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.yigin.append([])
        elif tag in ("td", "th") and self.yigin:
            self.hucre = []
            try:
                self.kapsam = max(1, int(dict(attrs).get("colspan") or 1))
            except ValueError:
                self.kapsam = 1

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.hucre is not None and self.yigin:
            self.yigin[-1].append(" ".join("".join(self.hucre).split()))
            self.yigin[-1].extend([""] * (self.kapsam - 1))
            self.hucre = None
        elif tag == "tr" and self.yigin:
            r = self.yigin.pop()
            if any(r):
                self.olay.append(("satir", r))

    def handle_data(self, data):
        if self.hucre is not None:
            if _baslik(data):                              # hucre icindeki endeks basligi (ic ice tablo duzeni, 2021-22)
                self.olay.append(("metin", " ".join(data.split())))
                return
            self.hucre.append(data)
        elif not self.yigin and data.strip():
            self.olay.append(("metin", " ".join(data.split())))


BASLIK = re.compile(r"^BIST[ A-Z0-9ÇĞİÖŞÜ]*ENDEKS[İI]$")


def _baslik(x):
    x = " ".join(x.upper().replace("İ", "I").split())
    return x if BASLIK.match(x) else None


def bist100_ayrinti(html):
    """{'al': set, 'cik': set, 'yedek': [sirali], 'adlar': {kod: ad}} ya da None. 'BIST 100 ENDEKSI' basligi (tablo disi metin
    ya da tablo satiri) altindaki satirlar; kodlar baslik satirindaki ALINACAK/CIKARILACAK/YEDEK sutun etiketlerine gore gruplanir."""
    p = Satirlar()
    p.feed(html)
    aktif, konum, bulundu, donem_metni, ilk_baslik_gorulmedi = None, None, False, False, True
    al, cik, yed, adlar = set(), set(), [], {}
    for tur, x in p.olay:
        hucreler = [x] if tur == "metin" else x
        dolu = [h for h in hucreler if h]
        if tur == "metin" and "DÖNEMİ DEĞİŞİKLİKLERİ" in x.upper().replace("i", "İ"):
            donem_metni = True
        b = _baslik(dolu[0]) if len(dolu) == 1 else None
        if b and b != "BIST PAY ENDEKSLERI":
            if bulundu and aktif == "BIST 100 ENDEKSI" and b != aktif:
                break                                                  # BIST 100 bolumu bitti
            aktif, konum, ilk_baslik_gorulmedi = b, None, False
            continue
        if tur != "satir":
            continue
        if any("ALINACAK" in h.upper() or "IKARILACAK" in h.upper() for h in x):
            if bulundu and aktif == "BIST 100 ENDEKSI":
                break                          # ic ice duzende sonraki endeksin basligi yok; ikinci baslik satiri = yeni bolum
            # 2019-2020 duzeni: ilk tablo basliksiz ve giris metni "BIST 100, BIST 50 ve BIST 30" sirasini veriyor -> BIST 100 varsayilir
            if aktif is None and ilk_baslik_gorulmedi and donem_metni:
                aktif = "BIST 100 ENDEKSI"
                VARSAYIM.append("ilk basliksiz tablo BIST 100 sayildi")
            konum = [(k, 0 if "ALINACAK" in h.upper() else 1 if "IKARILACAK" in h.upper() else 2)
                     for k, h in enumerate(x) if any(w in h.upper() for w in ("ALINACAK", "IKARILACAK", "YEDEK"))]
            continue
        if aktif != "BIST 100 ENDEKSI" or not konum:
            continue
        kon = konum
        if [k for k, _ in kon] == list(range(len(kon))) and len(x) >= 3 * len(kon):
            kon = [(3 * n, g) for n, (_, g) in enumerate(kon)]           # colspan'siz baslik satiri: her grup 3 sutun
        onceki_dolu, son_kod = None, None
        for k, h in enumerate(x):
            if h and re.fullmatch(r"[A-Z0-9]+(?:\.[A-Z0-9]+)+\.?", h):
                h = h.replace(".", "")                                   # "A.V.O.D" -> AVOD (2019Q3)
            if h and KOD.match(h) and not h.isdigit() and onceki_dolu is not None and re.fullmatch(r"\d+\.?", onceki_dolu):
                g = max(((kk, gg) for kk, gg in kon if kk <= k), default=(None, None))[1]
                if g is not None:
                    if g == 2:
                        if h not in yed:
                            yed.append(h)
                    else:
                        (al, cik)[g].add(h)
                    bulundu = True
                    son_kod = h
                    onceki_dolu = h
                    continue
            if h and son_kod and not re.fullmatch(r"\d+\.?", h):
                adlar.setdefault(son_kod, h)                            # kodun ardindaki ilk dolu hucre = sirket adi
                son_kod = None
            if h:
                onceki_dolu = h
    return {"al": al, "cik": cik, "yedek": yed, "adlar": adlar} if bulundu else None


def bist100_degisiklik(html):
    """Geri uyumluluk: (alinan, cikarilan, yedek kumesi) ya da None."""
    a = bist100_ayrinti(html)
    return (a["al"], a["cik"], set(a["yedek"])) if a else None


VARSAYIM = []
CAPA_ADLAR = {}


def capa(kok="data/arsiv/endeks_agirlik"):
    """(veri tarihi, XU100 uyeleri) - en eski arsiv dosyasindan (veri tarihi dosyanin ilk satirlarinda)."""
    dosyalar = sorted(glob.glob(f"{kok}/*.csv.gz"))
    if not dosyalar:
        return None, set()
    ham = gzip.open(dosyalar[-1]).read().decode("utf-8-sig", errors="replace")   # 09.12 paket104: en YENI dosya capa
    satir = list(csv.reader(io.StringIO(ham), delimiter=";"))
    uy, tarih, sonrasi = set(), None, False
    for s in satir[1:]:
        if len(s) > 10 and s[9].strip():
            CAPA_ADLAR.setdefault(s[9].split(".")[0].strip(), s[10].strip())
        if len(s) > 9 and s[1].strip() == "XU100":
            uy.add(s[9].split(".")[0].strip())
            if not tarih and s[0].strip():
                tarih = s[0].strip()
                sonrasi = "AFTER ADJUSTMENT" in s[6].upper()
    return (tarih, sonrasi), uy


def _norm(ad):
    ad = ad.upper().replace("İ", "I").replace("&#039;", "'")
    return " ".join(re.sub(r"[^A-Z0-9ÇĞÖŞÜ ]", " ", ad).split())


CIKIS_BASLIK = ("Yakın İzleme", "Alt Pazar", "Kapalılık", "Piyasa Öncesi", "Pay Endeksleri Kapsamından Çıkarılması",
                "Pay Endeksleri kapsamından çıkarılması")


def donem_ici_olaylar(duyurular, adlar):
    """Liste basliklarindan BIST pay endekslerinden CIKIS olaylari: [(tarih, kod, baslik)]. Sirket adi -> kod: duyuru
    tablolarindaki ve agirlik dosyasindaki adlar (normalize; bas eslesmesi). Eslesmeyen baslik raporlanir."""
    ters = {_norm(v): k for k, v in adlar.items() if v}
    out, eslesmeyen = [], []
    for d in duyurular:
        if "Dönem İçi" not in d["tur"] or d["tarih"] < "2015-07-01":
            continue
        bas = d["baslik"].replace("&#039;", "'")
        if not any(w.lower() in bas.lower() for w in CIKIS_BASLIK):
            continue
        if any(w in bas for w in ("Kurumsal Yönetim", "Katılım", "Temettü", "Sürdürülebilirlik", "Holding ve Yatırım")):
            continue
        m = re.split(r"\s+(?:[Pp]aylarının|'(?:in|ın|nin|nın|un|ün))\b", bas)
        parcalar = [_norm(x) for x in re.split(r",| ve ", m[0]) if x.strip()]
        for ad in parcalar:
            kod = ters.get(ad) or next((k for n, k in ters.items() if n.startswith(ad) or ad.startswith(n)), None)
            if kod:
                out.append((d["tarih"], kod, bas[:90]))
            else:
                eslesmeyen.append(f"{d['tarih']} {ad}")
    return sorted(out), eslesmeyen


def ceyrek_of(tarih):
    t = dt.date.fromisoformat(tarih)
    return f"{t.year}Q{(t.month - 1) // 3 + 1}"


def kur(degisiklik, capa_q, capa_uye, yedekler=None, olaylar=None):
    """degisiklik: {q: (alinan, cikarilan)}; M[q] = q basindaki (donemsel degisiklik SONRASI) uyeler; capa_q icin M = capa_uye.
    Geriye: M_son(q-1) = M[q] - alinan(q) + cikarilan(q); sonra (q-1) icindeki donem ici olaylar geri alinir.
    Donem ici olaylar (09.12 paket104):
      (a) baslik olaylari: bir BIST 100 payi donem icinde cikti (yakin izleme vb.) -> geri alirken pay eklenir, yerine giren
          (o ceyregin ilk siradaki, M'de bulunan yedegi) cikarilir.
      (b) cikarim: q'da alinan pay M[q]'da yoksa donem icinde cikmistir -> pay eklenir, q'nun ilk M'deki yedegi cikarilir.
    Ileriye (capadan sonra) yalniz donemsel degisiklikler. Uyarilar ve yapilan cikarimlar raporlanir."""
    yedekler, olaylar = yedekler or {}, olaylar or []
    KUR_CIKARIM.clear()
    gecmis = set(capa_uye).union(*[a | c for a, c in degisiklik.values()]) if degisiklik else set(capa_uye)
    M, uyari, not_ = {capa_q: set(capa_uye)}, {}, {}

    def yedek_sec(q, kume, haric):
        return next((y for y in yedekler.get(q, []) if y in kume and y not in haric), None)

    q = capa_q
    while q in degisiklik:
        al, cik = degisiklik[q]
        cur = set(M[q])
        for a in sorted(al - cur):                                       # (b) cikarim
            y, yq = yedek_sec(q, cur, al), q
            sq = q
            while not y and sq < capa_q:                                 # cikis sonraki bir ceyrekte olmus olabilir
                sq = sonraki(sq)
                y, yq = yedek_sec(sq, cur, al), sq
            if y:
                cur = (cur - {y}) | {a}
                not_.setdefault(q, []).append(f"cikarim: {a} donem ici cikti, yerine {y}" + ("" if yq == q else f" ({yq} yedegi)"))
                KUR_CIKARIM.append((q, yq, a, y))
            else:
                uyari.setdefault(q, []).append(f"alinan {a} M'de yok (yedek bulunamadi)")
        M[q] = cur
        for c in sorted(cik & cur):
            uyari.setdefault(q, []).append(f"cikarilan {c} M'de var")
        p = onceki(q)
        prev = (cur - al) | cik
        for t, kod, bas in sorted([o for o in olaylar if ceyrek_of(o[0]) == p], reverse=True):   # (a) baslik olaylari
            if kod in gecmis and kod not in prev:
                y = yedek_sec(p, prev, set())
                if y:
                    prev = (prev - {y}) | {kod}
                    not_.setdefault(p, []).append(f"{t}: {kod} donem ici cikti, yerine {y}")
                    KUR_CIKARIM.append((p, p, kod, y))
        M[p] = prev
        q = p
    q = capa_q
    while sonraki(q) in degisiklik:
        al, cik = degisiklik[sonraki(q)]
        u = [f"cikarilan {s} onceki M'de yok" for s in sorted(cik - M[q])] + [f"alinan {s} onceki M'de var" for s in sorted(al & M[q])]
        if u:
            uyari.setdefault(sonraki(q), []).extend(u)
        M[sonraki(q)] = (M[q] - cik) | al
        q = sonraki(q)
    for k, v in M.items():
        if len(v) != 100:
            uyari.setdefault(k, []).append(f"boyut {len(v)}")
    KUR_NOT.clear()
    KUR_NOT.update(not_)
    return M, uyari


KUR_NOT = {}
KUR_CIKARIM = []        # (ceyrek, yedegin geldigi ceyrek, cikan, yerine giren)


def kesinlik(q):
    """Ceyregin uyeligi donem ici cikarimdan etkileniyor mu: cikarim penceresi [olay ceyregi, yedek ceyregi] q'yu kapsiyorsa
    ve yedek baska bir ceyrekten geldiyse 'YAKLASIK'; ayni ceyregin yedegiyse 'CIKARIM'; hic yoksa 'DUYURU'."""
    etk = [(a, b) for a, b, _, _ in KUR_CIKARIM if a <= q <= b]
    if not etk:
        return "DUYURU"
    return "YAKLASIK" if any(a != b for a, b in etk) else "CIKARIM"


def capa_ceyregi(veri_tarihi, duzeltme_sonrasi=False):
    """'30/09/2026' -> '2026Q3'. Ceyrek sonundaki "DUZELTME SONRASI" dosyasi ertesi donemin (01.10'dan gecerli) uyelerini verir
    (09.12 kontrolu: 30.09.2026 dosyasinda 2026Q4'te alinan AGHOL var, cikarilan BALSU yok) -> '2026Q4'."""
    try:
        t = dt.datetime.strptime(veri_tarihi, "%d/%m/%Y").date()
    except (TypeError, ValueError):
        return None
    q = f"{t.year}Q{(t.month - 1) // 3 + 1}"
    ceyrek_sonu = (t + dt.timedelta(days=1)).month in (1, 4, 7, 10) and (t + dt.timedelta(days=1)).day == 1
    return sonraki(q) if duzeltme_sonrasi and ceyrek_sonu else q


def kap_pdf_karsilastir(degisiklik, yedekler, yol="data/endeks_uyelik/donemsel.json"):
    """Bagimsiz teyit: 02.11'de KAP PDF'lerinden ayri bir ayristiriciyla cikarilan donemsel degisikliklerle karsilastirma."""
    try:
        d = json.load(open(yol, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return {"durum": "KAP PDF kaydi yok"}
    kap = {ceyrek_of(x["donem_bas"]): x["XU100"] for x in d.get("duyurular") or [] if x.get("XU100")}
    ortak = sorted(set(kap) & set(degisiklik))
    fark = [q for q in ortak if degisiklik[q][0] != set(kap[q]["al"]) or degisiklik[q][1] != set(kap[q]["cik"])]
    yedek = [q for q in ortak if yedekler.get(q) != kap[q].get("yedek")]
    return {"kaynak": "KAP PDF (data/endeks_uyelik/donemsel.json)", "karsilastirilan_ceyrek": len(ortak),
            "alinan_cikarilan_farkli": fark, "yedek_sirasi_farkli": yedek, "gecti": bool(ortak) and not fark}


def md(s):
    L = ["# BIST 100 gecmis uyelik (geriye kurulum)", "",
         f"Uretim {s['uretim_utc']} UTC. Kaynak: Borsa Istanbul donemsel degisiklik duyurulari; capa {s['capa']}.",
         "Donem ici degisiklikler bu surumde islenmez; uyarilar onlari ve ayristirma hatalarini isaretler.", "",
         f"Kapsanan donem: {s['ilk']} .. {s['son']} ({len(s['donemler'])} ceyrek). Ayristirilamayan duyuru: {len(s['hatalar'])}.",
         f"Son donem config/bist100_uyeler.txt ile: {s['config_karsilastirma']}",
         f"Bagimsiz teyit (KAP PDF ayristirmasi): {s.get('bagimsiz_teyit')}", "",
         "Kesinlik: DUYURU = yalniz resmi duyurulardan; CIKARIM = ayni ceyregin resmi yedek sirasiyla donem ici degisim; "
         "YAKLASIK = yerine giren yedek baska ceyrekten secildi (dogrulanamadi).", "",
         "| Ceyrek | Boyut | Kesinlik | Alinan | Cikarilan | Kaynak | Donem ici (geri alinan) | Uyari |", "|---|---|---|---|---|---|---|---|"]
    for q in sorted(s["donemler"], reverse=True):
        d = s["donemler"][q]
        L.append(f"| {q} | {d['boyut']} | {d.get('kesinlik', '')} | {d.get('alinan_sayi', '')} | {d.get('cikarilan_sayi', '')} | {d.get('kaynak_id', '')} | "
                 f"{'; '.join(d.get('donem_ici', []))[:140]} | {'; '.join(d.get('uyari', []))[:120]} |")
    if s["hatalar"]:
        L += ["", "## Ayristirilamayanlar", ""] + [f"- {h}" for h in s["hatalar"]]
    return "\n".join(L) + "\n"


def main():
    html, hata = indir(LISTE_URL, f"liste_{dt.date.today().isoformat()}", bekle=0)
    if not html:
        print(f"Liste indirilemedi: {hata}")
        return 1
    duyurular = liste_ayristir(html)
    ceyrekler = {}
    for d in sorted(duyurular, key=lambda x: x["tarih"]):
        q = ceyrek_bul(d)
        if q:
            ceyrekler[q] = d                                           # ayni ceyrege birden cok duyuru: en son tarihli
    degisiklik, kaynak, hatalar, varsayim, yedekler, adlar = {}, {}, [], {}, {}, {}
    for q, d in sorted(ceyrekler.items()):
        adaylar = []
        m = re.search(r"/duyuru/(\d+)/", d["url"])
        if "borsaistanbul.com" in d["url"] and m:
            adaylar.append((int(m.group(1)), d["url"].replace("http://", "https://")))
        for i in BIST_ADAY.get(q, []):
            for slug in aday_sluglar(q):                                 # slugsuz adres 404 veriyor (09.12 ilk kosu)
                adaylar.append((i, f"https://www.borsaistanbul.com/duyuru/{i}/{slug}"))
        sonuc = None
        denemeler = []
        for n, (i, u) in enumerate(adaylar):
            h, e = indir(u, f"duyuru_{i}" if n == 0 and "borsaistanbul.com" in d["url"] else f"duyuru_{i}_{u.rsplit('/', 1)[-1][:12]}")
            denemeler.append(f"{i}:{'ok' if h else e}")
            if h:
                VARSAYIM.clear()
                sonuc = bist100_ayrinti(h)
                if sonuc and VARSAYIM:
                    varsayim[q] = list(VARSAYIM)
                if sonuc:
                    kaynak[q] = i
                    break
        if not sonuc:
            hatalar.append(f"{q} ({d['tarih']}, {d['url'][:80]}): BIST 100 tablosu bulunamadi [{', '.join(denemeler)}]")
            continue
        degisiklik[q] = (sonuc["al"], sonuc["cik"])
        yedekler[q] = sonuc["yedek"]
        for k, v in sonuc["adlar"].items():
            adlar.setdefault(k, v)
    (vt, ds), cu = capa()
    cq = capa_ceyregi(vt, ds)
    if not cu or not cq:
        print("Capa (endeks agirlik arsivi) okunamadi")
        return 1
    for k, v in CAPA_ADLAR.items():
        adlar.setdefault(k, v)
    olaylar, eslesmeyen = donem_ici_olaylar(duyurular, adlar)
    M, uyari = kur(degisiklik, cq, cu, yedekler, olaylar)
    try:
        cfg = {l.strip() for l in open("config/bist100_uyeler.txt", encoding="utf-8") if l.strip() and not l.startswith("#")}
    except FileNotFoundError:
        cfg = set()
    son = max(M)
    kars = {"donem": son, "eksik": sorted(cfg - M[son]), "fazla": sorted(M[son] - cfg)} if cfg else "config yok"
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "capa": f"XU100 agirlik dosyasi veri tarihi {vt} -> {cq}",
         "ilk": min(M), "son": son, "hatalar": hatalar, "config_karsilastirma": kars,
         "donem_ici_baslik_olaylari": [list(o) for o in olaylar], "eslesmeyen_basliklar": eslesmeyen,
         "donemler": {q: {"bas": ceyrek_bas(q).isoformat(), "boyut": len(v), "uyeler": sorted(v), "kaynak_id": kaynak.get(q),
                          "alinan_sayi": len(degisiklik[q][0]) if q in degisiklik else None,
                          "cikarilan_sayi": len(degisiklik[q][1]) if q in degisiklik else None,
                          "uyari": uyari.get(q, []) + varsayim.get(q, []), "donem_ici": KUR_NOT.get(q, []),
                          "yedekler": yedekler.get(q, []), "kesinlik": kesinlik(q)}
                      for q, v in M.items()}}
    s["bagimsiz_teyit"] = kap_pdf_karsilastir(degisiklik, yedekler)
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(s, open(f"{CIKTI}/bist100.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}/bist100.md", "w", encoding="utf-8").write(md(s))
    print(f"BIST 100 geri: {s['ilk']}..{s['son']} | {len(hatalar)} hata | uyarili ceyrek {len(uyari)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
