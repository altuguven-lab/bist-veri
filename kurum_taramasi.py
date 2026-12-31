#!/usr/bin/env python3
"""
KURUM TARAMASI (18.11.2026) - SALT VERI TOPLAMA VE ISARETLEME, TAVSIYE DEGILDIR.

Neden: 18.11 brifinginde "Takasbank, TSPB, BIST'te yeni olagandisi duyuru gorulmedi" yazildi; kaynaklar
aslinda acilmamisti. Sonradan bakildiginda Takasbank'in 12.11 VIOP risk parametresi guncellemesi ve
16.11 Pazartesi yayimlanan SPK bulteni 2026/81 atlanmisti. kurum_kumesi.py yalniz >= 5 hisselik kumeleri
yakaladigi icin tekil kurum bildirimleri (SPK bulteni, Takasbank duyurusu) hic listelenmiyordu.

Ilke: brifing "baktim, yok" diyebilmek icin bu dosyadaki ERISIM KAYDINA dayanir. Erisilemeyen ya da
bayat kalan kaynak "yok" sayilmaz; "kontrol edilemedi" olarak raporlanir.

Kaynaklar:
  A) KAP arsivi (data/arsiv/kap/YYYY/MM/DD.json.gz, veri_arsivi.py): SPK, BIST, Takasbank, MKK, KAP,
     portfoy yonetim sirketleri ve tasfiye/tedbir/kayyum iceren TUM bildirimler (kume esigi yok).
  B) Kurumlarin kendi sayfalari (robots.txt'e uyar, adres tahmini yapmaz):
     SPK bulten listesi (+ en son bultenin PDF metninden karar turleri), Takasbank duyurulari,
     TSPB duyurulari, BIST duyurulari.
  C) Izleme listesi (config/kurum_izleme.yml): sirket adlari, konular, hisse kodlari -> KAP arsivinde arar.
  D) Takvim (data/takvim.json): bu ve gelecek haftanin olaylari; kaynagi/teyidi olmayanlar ayrica listelenir.

Cikti: data/kurum_taramasi.json, data/kurum_taramasi.md
"""
import datetime as dt
import glob
import gzip
import html
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.robotparser

TR = dt.timezone(dt.timedelta(hours=3))
CIKTI_JSON = "data/kurum_taramasi.json"
CIKTI_MD = "data/kurum_taramasi.md"
PENCERE_GUN = 7
# 01.12 (paket64): 3 saatlik esik, 2 saatte bir gelen tetikle birlesince 14:43 ve 18:43 taramalarini atliyordu
# (27.11 aksam denetimi). Elle zorlanmis bir kosudan sonraki zamanli kosu da kaybolmasin diye 1,5 saat.
MIN_ARALIK_SAAT = float(os.environ.get("KURUM_MIN_ARALIK_SAAT", "1.5"))   # siteleri yormamak icin
UA_AD = "bist-veri-arastirma"
UA = {"User-Agent": f"Mozilla/5.0 (compatible; {UA_AD}/1.0; kisisel arastirma)",
      "Accept-Language": "tr-TR,tr;q=0.9", "Accept-Encoding": "gzip, deflate"}

AYLAR = {"ocak": 1, "şubat": 2, "subat": 2, "mart": 3, "nisan": 4, "mayıs": 5, "mayis": 5, "haziran": 6,
         "temmuz": 7, "ağustos": 8, "agustos": 8, "eylül": 9, "eylul": 9, "ekim": 10, "kasım": 11,
         "kasim": 11, "aralık": 12, "aralik": 12}
TARIH_RE = re.compile(
    r"(\d{1,2})[./](\d{1,2})[./](\d{4})"                                       # 17.11.2026
    r"|(\d{4})-(\d{2})-(\d{2})"                                                # 2026-11-17
    r"|(\d{1,2})\s+(ocak|şubat|subat|mart|nisan|mayıs|mayis|haziran|temmuz|ağustos|agustos|eylül|eylul"
    r"|ekim|kasım|kasim|aralık|aralik)\s+(\d{4})", re.I)

KRITIK = re.compile(r"temerr|tedbir|işlem yasa|islem yasa|işlem iptal|islem iptal|sırası kapat|sirasi kapat"
                    r"|tasfiye|kayyum|kayyım|tmsf|suç duyuru|suc duyuru|idari para|izin iptal|faaliyet izni"
                    r"|risk parametre|teminat|devre kesici kural|olağanüstü|olaganustu|brüt takas|brut takas"
                    r"|kredili işlem|kredili islem|açığa satış|aciga satis", re.I)
KURUM_KAP = re.compile(r"SERMAYE PİYASASI KURULU|BORSA İSTANBUL A\.Ş|TAKAS VE SAKLAMA|MERKEZİ KAYIT|"
                       r"KAMUYU AYDINLATMA|SERMAYE PİYASASI ARACI KURULUŞLARI|TÜRKİYE SERMAYE PİYASALARI", re.I)
GURULTU = re.compile(r"Devre Kesici Bildirimi|Günlük Bülten|Pay Alım Satım Bildirimi|Hak Kullanımı|"
                     r"Borçlanma Araçlarının / Kira|Varantların veya Sertifikaların|İtfa/Kupon|"
                     r"Şirket Genel Bilgi Formu|Nakit Ödeme", re.I)
PORTFOY = re.compile(r"PORTFÖY YÖNETİMİ|PORTFOY YONETIMI|GİRİŞİM SERMAYESİ PORTFÖY", re.I)

# Kaynak -> sayfadaki en son kaydin yasi bu kadar gunu asarsa BAYAT (sayfa degismis/donmus olabilir)
# 26.11 (paket60): borsaistanbul.com/duyurular sayfasi 04.11'den beri yeni duyuru gostermiyor (sayfa dogru
# ayristiriliyor; gecmiste de 17-25 gunluk sessiz donemler var). Islem/pazar duyurulari KAP'tan izleniyor.
# Bu yuzden bist icin esik 45 gun; daha uzun sessizlik gercekten BAYAT sayilir.
BAYAT_GUN = {"spk_bulten": 10, "takasbank": 21, "tspb": 45, "bist": 45}


# ---------------------------------------------------------------- yardimcilar
def simdi():
    return dt.datetime.now(TR)


def tarih_coz(s):
    m = TARIH_RE.search(s or "")
    if not m:
        return None
    try:
        if m.group(1):
            return dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        if m.group(4):
            return dt.date(int(m.group(4)), int(m.group(5)), int(m.group(6)))
        return dt.date(int(m.group(9)), AYLAR[m.group(8).lower()], int(m.group(7)))
    except (ValueError, KeyError):
        return None


AY_KISA = {"oca": 1, "şub": 2, "sub": 2, "mar": 3, "nis": 4, "may": 5, "haz": 6, "tem": 7, "ağu": 8, "agu": 8,
           "eyl": 9, "eki": 10, "kas": 11, "ara": 12}


def gun_ay_kutulari(sayfa_html, bugun):
    """Takasbank listesi tarihi yilsiz iki kutuda verir: <div class="day">17</div><div class="month">Kas</div>.
    Bunlar 17.11.YYYY bicimine cevrilir; ay bugunden ilerideyse onceki yil kabul edilir."""
    def cevir(m):
        ay = AY_KISA.get(m.group(2).strip().lower()[:3])
        if not ay:
            return m.group(0)
        yil = bugun.year - (1 if ay > bugun.month else 0)
        return f" {int(m.group(1)):02d}.{ay:02d}.{yil} "
    return re.sub(r'<div class="day">\s*(\d{1,2})\s*</div>\s*<div class="month">\s*([^<]{3,10})</div>',
                  cevir, sayfa_html, flags=re.I)


def metin(s):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", t)).split())


_robots = {}


def izinli(url):
    import kap_erisim                           # 17.12 (paket164): KAP kapaliysa izin yok (robots istenmez)
    if kap_erisim.kap_mi(url) and kap_erisim.kapali():
        return False
    import robots_onbellek                      # 21.12 (paket185): ortak RFC 9309 kurali; okunamazsa istek yok
    return robots_onbellek.izin(url, UA["User-Agent"])[0] == "IZINLI"


def getir(url, zaman=30, azami=8 * 1024 * 1024):
    if not izinli(url):
        raise PermissionError("robots.txt izin vermiyor")
    son = None
    for deneme in range(2):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=zaman) as r:
                ham = r.read(azami)
                kod = (r.headers.get("Content-Encoding") or "").lower()
            # 18.11: borsaistanbul.com istenmedigi halde gzip donduruyor; acilmazsa sayfa bozuk okunuyordu
            if "gzip" in kod or ham[:2] == b"\x1f\x8b":
                ham = gzip.decompress(ham)
            elif "deflate" in kod:
                import zlib
                try:
                    ham = zlib.decompress(ham)
                except zlib.error:
                    ham = zlib.decompress(ham, -zlib.MAX_WBITS)
            return ham
        except PermissionError:
            raise
        except Exception as e:
            son = e
            time.sleep(3)
    raise son


def baglanti_kayitlari(sayfa_html, taban_url, filtre=None, bugun=None, baslik_tarihi_once=False, yon="oto"):
    """Sayfadaki <a> baglantilarini yayim tarihiyle birlikte dondurur.
    Her baglanti icin yalniz KENDI bolumune bakilir: onceki aday baglantinin bitisinden bu baglantiya kadar
    ("once" bolumu) ve bu baglantidan bir sonraki aday baglantiya kadar ("sonra" bolumu), en fazla 800 karakter.
    yon: "once"  -> tarih baglantidan once yazilir (Takasbank: tarih kutusu, kategori, baslik);
         "sonra" -> tarih baglantidan ve ozetten sonra, bir sonraki kayittan once yazilir (TSPB);
         "oto"   -> bitisik tarihe gore sayfa basina karar verilir (bilinmeyen sayfalar).
    Basliktaki tarih etkinlik tarihi olabilecegi icin yalniz baslik_tarihi_once=True ise (SPK: "Yayimlanma: ...")
    ya da baska tarih bulunamazsa kullanilir. Yarindan ileri tarih yayim tarihi sayilmaz."""
    bulunan = []
    for m in re.finditer(r"<a\b[^>]*href\s*=\s*[\"']([^\"'#]+)[\"'][^>]*>(.*?)</a>", sayfa_html, flags=re.S | re.I):
        href, ic = m.group(1).strip(), metin(m.group(2))
        if len(ic) < 6 or href.startswith(("javascript:", "mailto:")):
            continue
        url = urllib.parse.urljoin(taban_url, href)
        if filtre and not filtre(url, ic):
            continue
        bulunan.append((m.start(), m.end(), url, ic))
    adaylar = []
    for i, (bas, son, url, ic) in enumerate(bulunan):
        onceki_son = bulunan[i - 1][1] if i else max(0, bas - 800)
        sonraki_bas = bulunan[i + 1][0] if i + 1 < len(bulunan) else son + 800
        once = metin(sayfa_html[max(onceki_son, bas - 800):bas])
        sonra = metin(sayfa_html[son:min(sonraki_bas, son + 800)])
        mo = list(TARIH_RE.finditer(once))
        ms = list(TARIH_RE.finditer(sonra))
        # baglanti metnindeki SON tarih: kart bicimli sayfalarda (TSPB) baglanti tum karti kapsar; ozetteki
        # etkinlik tarihi once, kartin altindaki yayim tarihi en sonda gelir
        ic_tarihler = list(TARIH_RE.finditer(ic))
        adaylar.append({"url": url, "ic": ic, "baslik": tarih_coz(ic_tarihler[-1].group(0)) if ic_tarihler else None,
                        "once": (len(once) - mo[-1].end(), tarih_coz(mo[-1].group(0))) if mo else None,
                        "sonra_ilk": (ms[0].start(), tarih_coz(ms[0].group(0))) if ms else None,
                        "sonra_son": (0, tarih_coz(ms[-1].group(0))) if ms else None})
    if yon == "oto":
        once_say = sum(1 for a in adaylar if a["once"] and a["once"][0] <= 5)
        sonra_say = sum(1 for a in adaylar if a["sonra_ilk"] and a["sonra_ilk"][0] <= 5)
        sira = ("once", "sonra_ilk") if once_say > sonra_say else ("sonra_ilk", "once")
    elif yon == "once":
        sira = ("once",)
    else:
        sira = ("sonra_son",)
    kayitlar, gorulen = [], set()
    yarin = (bugun or simdi().date()) + dt.timedelta(days=1)
    for a in adaylar:
        t_baslik = a["baslik"] if a["baslik"] and a["baslik"] <= yarin else None
        t = t_baslik if baslik_tarihi_once else None
        if not t:
            for taraf in sira:
                aday = a[taraf]
                if aday and aday[1] and aday[1] <= yarin:
                    t = aday[1]
                    break
        t = t or t_baslik
        if not t or (a["url"], a["ic"]) in gorulen:
            continue
        gorulen.add((a["url"], a["ic"]))
        kayitlar.append({"tarih": t.isoformat(), "baslik": a["ic"][:220], "url": a["url"]})
    kayitlar.sort(key=lambda x: x["tarih"], reverse=True)
    return kayitlar


def kaynak_sonucu(ad, url, kayitlar, bugun, hata=None, ek=None):
    son = kayitlar[0]["tarih"] if kayitlar else None
    if hata:
        durum = "ERISILEMEDI"
    elif not kayitlar:
        durum = "KAYIT_BULUNAMADI"         # sayfa geldi ama tarihli kayit cozulemedi (yapi degismis olabilir)
    elif (bugun - dt.date.fromisoformat(son)).days > BAYAT_GUN.get(ad, 21):
        durum = "BAYAT"
    else:
        durum = "OK"
    sinir = (bugun - dt.timedelta(days=PENCERE_GUN)).isoformat()
    r = {"kaynak": ad, "url": url, "durum": durum, "hata": str(hata)[:200] if hata else None,
         "en_son_kayit": son, "kontrol_tr": simdi().strftime("%Y-%m-%d %H:%M"),
         "son_7_gun": [k for k in kayitlar if k["tarih"] >= sinir][:30]}
    if ek:
        r.update(ek)
    return r


# ---------------------------------------------------------------- B) kurum sayfalari
HAM_KLASOR = "data/kurum_taramasi_ham"


def kaydet_ham(ad, s):
    """Ayristirici ayari icin sayfanin ham HTML'i saklanir (her calismada uzerine yazilir, en fazla 1,5 MB).
    Sayfa yapisi degisirse ya da KAYIT_BULUNAMADI cikarsa bu dosyaya bakilarak duzeltilir."""
    try:
        os.makedirs(HAM_KLASOR, exist_ok=True)
        open(f"{HAM_KLASOR}/{ad}.html", "w", encoding="utf-8").write(s[:1_500_000])
    except Exception as e:
        print("ham sayfa yazilamadi:", ad, e, file=sys.stderr)
def spk_bulten(bugun):
    adres = "https://spk.gov.tr/spk-bultenleri/{}-yili-spk-bultenleri"
    url = adres.format(bugun.year)
    try:
        # 31.12 (paket220): Ocak'ta yeni yil sayfasi henuz acilmamis olabilir ve 31 Aralik aksami cikan bulten eski yil
        # sayfasindadir; iki sayfa birlikte okunur. Hicbiri okunamazsa ERISILEMEDI.
        kay, hata = [], None
        for yil in [bugun.year] + ([bugun.year - 1] if bugun.month == 1 else []):
            try:
                s = getir(adres.format(yil)).decode("utf-8", errors="replace")
            except Exception as e:                                     # noqa: BLE001
                hata = hata or e
                continue
            if yil == bugun.year or not kay:
                kaydet_ham("spk_bulten", s)
            kay += baglanti_kayitlari(s, adres.format(yil), lambda u, t: re.search(r"\d{4}\s*/\s*\d+", t) or u.lower().endswith(".pdf"),
                                      bugun=bugun, baslik_tarihi_once=True)
        if hata and not kay:
            raise hata
        # ayni bultene giden birden cok baglantidan numarali olani tut
        tek = {}
        for k in kay:
            no = re.search(r"(\d{4})\s*/\s*(\d+)", k["baslik"]) or re.search(r"(\d{4})-(\d+)\.pdf", k["url"])
            if no:
                anahtar = f"{no.group(1)}/{int(no.group(2))}"
                k["bulten_no"] = anahtar
                tek.setdefault(anahtar, k)
        kay = sorted(tek.values(), key=lambda x: (x["tarih"], [int(n) for n in x["bulten_no"].split("/")]), reverse=True)
        ek = {}
        if kay:
            # 01.12 (paket64): ayni hafta iki bulten cikinca (2026/84 + 2026/85) yalniz sonuncusu ozetleniyordu.
            # Son 7 gundeki her bulten (en fazla 4) ayri ozetlenir; onceki calismanin ozeti varsa PDF yeniden indirilmez.
            onceki = onceki_bulten_ozetleri()
            sinir = (bugun - dt.timedelta(days=7)).isoformat()
            ozetler = {}
            for k in kay[:4]:
                if k is not kay[0] and (k.get("tarih") or "") < sinir:
                    continue
                no = k["bulten_no"]
                oz = onceki.get(no)
                if not oz or oz.get("durum") != "OK":
                    oz = spk_pdf_ozet(k)
                oz = dict(oz, tarih=k.get("tarih"), pdf=k.get("url"))
                ozetler[no] = oz
            ek["son_bulten_ozet"] = ozetler.get(kay[0]["bulten_no"]) or spk_pdf_ozet(kay[0])
            ek["bulten_ozetleri"] = ozetler
        return kaynak_sonucu("spk_bulten", url, kay, bugun, ek=ek)
    except Exception as e:
        return kaynak_sonucu("spk_bulten", url, [], bugun, hata=e)


def onceki_bulten_ozetleri():
    try:
        d = json.load(open(CIKTI_JSON, encoding="utf-8"))
        k = next(x for x in d.get("kaynaklar", []) if x.get("kaynak") == "spk_bulten")
        out = dict(k.get("bulten_ozetleri") or {})
        so = k.get("son_bulten_ozet") or {}
        if so.get("bulten_no") and so.get("durum") == "OK":
            out.setdefault(so["bulten_no"], so)
        return out
    except Exception:
        return {}



KARAR_TURLERI = [("islem_yasagi", r"işlem yasağı|islem yasagi"), ("tedbir", r"tedbir"),
                 ("suc_duyurusu", r"suç duyurusu|suc duyurusu"), ("idari_para_cezasi", r"idari para ceza"),
                 ("izin_iptali", r"izin(?:inin)? iptal|faaliyet izn"), ("tasfiye", r"tasfiye"),
                 ("ilke_karari", r"ilke karar"), ("halka_arz_onayi", r"halka arz|satışa ilişkin|ihraç belgesi"),
                 ("kayyum_tmsf", r"kayyum|kayyım|TMSF")]


def bilinen_kodlar(gun=90):
    """Son ~90 gunun KAP arsivinde stockCodes/relatedStocks olarak gecmis borsa kodlari."""
    kod = set()
    for yol in sorted(glob.glob("data/arsiv/kap/*/*/*.json.gz"))[-gun:]:
        try:
            for b in json.load(gzip.open(yol)).get("bildirimler", []):
                for alan in ("stockCodes", "relatedStocks"):
                    kod |= {k.strip() for k in (b.get(alan) or "").split(",") if k.strip()}
        except Exception:
            continue
    return kod


BASLIK_NUMARA = re.compile(r"^\s*(?:[A-HIİ]\.|[IVX]+\.|\d+(?:\.\d+)*\.?|[a-h]\))\s+")


def karar_kod_eslestir(satirli, kod_re, bilinen):
    """26.11 (paket60, bagimsiz inceleme): Yalniz SATIR BASINDAKI numarali basliklar (ör. "C. İŞLEM YASAKLARI",
    "2. İdari Para Cezalari") ya da tamamen buyuk harfli kisa satirlar bolum baslatir. Baslik birden fazla karar
    turu iceriyorsa (ör. "SUÇ DUYURUSU, İDARİ PARA CEZASI İLE TEDBİR...") bolum BELIRSIZ sayilir ve kod
    atanmaz. Satir ici "(TASFİYE HALİNDE)" gibi ifadeler baslik sayilmaz. Emin olunamayan durumda bos doner."""
    sonuc, aktif = {}, None
    for satir in satirli.splitlines():
        s = satir.strip()
        if not s:
            continue
        numarali = bool(BASLIK_NUMARA.match(s))
        harfler = [c for c in s if c.isalpha()]
        buyuk = harfler and sum(c.isupper() for c in harfler) / len(harfler) > 0.9
        if len(s) <= 110 and (numarali or buyuk) and not re.search(kod_re, s):
            turler = {ad for ad, desen in BOLUM_BASLIKLARI if re.search(desen, s, re.I)}
            if turler or numarali:
                # 26.11 (paket60b): birden fazla karar turu sayan baslik (ör. "Diğer Yaptırım, Tedbir ve İşlem
                # Yasakları") birlesik etiket alir ("islem_yasagi+tedbir"): kod o bolumde gecti, ama hangi ture
                # ait oldugu ayrilamaz. Hicbir ture uymayan numarali baslik bolumu kapatir.
                aktif = "+".join(sorted(turler)) if turler else None
                continue
        if aktif:
            for a, b in re.findall(kod_re, s):
                k = a or b
                if k in bilinen:
                    sonuc.setdefault(aktif, set()).add(k)
    return sonuc


BOLUM_BASLIKLARI = [("islem_yasagi", r"[İIi]şlem yasa[ğgk]|[İI]ŞLEM YASA[ĞGK]"), ("tedbir", r"tedb[iİI]r"),
                    ("suc_duyurusu", r"su[çc] duyuru"), ("idari_para_cezasi", r"[İIi]dar[iİI] para ceza"),
                    ("izin_iptali", r"[İIi]z[iİI]n(?:[iİI]n)? [İIi]ptal|faal[iİI]yet [İIi]zn|l[iİI]sans.{0,40}[İIi]ptal"),
                    ("tasfiye", r"tasf[iİI]ye"), ("ilke_karari", r"[İIi]lke karar"),
                    ("halka_arz_onayi", r"halka arz|[İIi]hra[çc] belge|sat[ıIi][şs]a [İIi]l[iİI][şs]k[iİI]n"),
                    ("kayyum_tmsf", r"kayyum|kayy[ıI]m|TMSF")]


GEREKCE_DESEN = [  # 07.12 (paket82): kodun gectigi paragraftaki yasal gerekce (SPKn maddeleri)
    ("islem_bazli_manipulasyon", r"107\s*/\s*1|107\s*nc[iı] madde\S*\s+(?:1|birinci)|[İIi]şlem baz|yapay p[iİI]yasa|olağandışı f[iİI]yat"),
    ("bilgi_bazli_manipulasyon", r"107\s*/\s*2|107\s*nc[iı] madde\S*\s+(?:2|ikinci)|b[iİI]lg[iİI] baz|yan[ıi]lt[ıi]c[ıi]|söylenti|sosyal medya|tw[iİI]tter|telegram"),
    ("bilgi_suistimali", r"\b106\b|b[iİI]lg[iİI]n[iİI]n kötüye|[İIi]ç(?:sel)? b[iİI]lg[iİI]|b[iİI]lg[iİI] su[iİI][iİI]st[iİI]mal"),
    ("kayyum_tmsf", r"kayyum|kayy[ıI]m|TMSF"),
]
SURE_RE = re.compile(r"(\d{1,2})\s*\(?[^)]{0,12}\)?\s*(ay|y[ıi]l)\s*s[üu]re", re.I)
# 07.12 (paket83): yaziyla yazilan sureler ("altı ay süreyle", "iki yıl boyunca") ve "süreyle/boyunca/süresince" kaliplari.
# paket82 kosusunda 193 anilmada sure okunamamisti; cogu sure tasimayan karar turleri (idari para cezasi, suc duyurusu),
# geri kalaninin bir kismi yaziyla yazilmis sureydi.
SAYI_YAZI = {"bir": 1, "iki": 2, "üç": 3, "uc": 3, "üc": 3, "dört": 4, "dort": 4, "beş": 5, "bes": 5, "altı": 6, "alti": 6,
             "yedi": 7, "sekiz": 8, "dokuz": 9, "on": 10, "on iki": 12, "oniki": 12, "on sekiz": 18, "onsekiz": 18,
             "yirmi dört": 24, "yirmidört": 24, "otuz altı": 36}
_YAZI = "|".join(sorted((re.escape(k) for k in SAYI_YAZI), key=len, reverse=True))
SURE_RE2 = re.compile(
    r"(?:(\d{1,2})\s*(?:\([^)]{0,15}\))?|(" + _YAZI + r")\s*(?:\(\s*(\d{1,2})\s*\))?)\s*(ay|y[ıi]l)\b\s*"
    r"(?:s[üu]re(?:yle|\s*[iİ]le|since)?|boyunca|m[üu]ddet)", re.I)
MADDE_RE = re.compile(r"\b(10[4-7]|115|128)\s*(?:/\s*(\d))?(?:\s*[-–]\s*\(?([a-zçğıöşü])\)?)?|"
                      r"\b(10[4-7]|115|128)\s*['’]?\s*(?:nc[iı]|[iı]nc[iı]|nc[uü]|[uü]nc[uü])\s+madde", re.I)


def sure_oku(par):
    """Paragraftaki ilk tedbir/yasak suresi (ay) ya da None. Rakamla ve yaziyla."""
    for m in SURE_RE2.finditer(par):
        n = int(m.group(1)) if m.group(1) else (int(m.group(3)) if m.group(3) else SAYI_YAZI.get(m.group(2).lower()))
        if n:
            return n * (12 if m.group(4).lower().startswith("y") else 1)
    m = SURE_RE.search(par)
    return (int(m.group(1)) * (12 if m.group(2).lower().startswith("y") else 1)) if m else None


def madde_ipuclari(par):
    """Paragrafta gecen SPKn madde numaralari (104, 106, 107/1, 107/2, 115, 128/1-b ...). Metin saklanmaz."""
    out = set()
    for m in MADDE_RE.finditer(par):
        if m.group(1):
            out.add(m.group(1) + (f"/{m.group(2)}" if m.group(2) else "") + (f"-{m.group(3).lower()}" if m.group(2) and m.group(3) else ""))
        elif m.group(4):
            out.add(m.group(4))
    return sorted(out)


def kod_baglam(satirli, kod_re, bilinen, pencere=10):
    """07.12 (paket82): her kodun gectigi satir + sonraki `pencere` satirlik paragraftan yasal gerekce ve sure (ay).
    Gerekce bulunamazsa 'diger'. Kisi adi ya da metin SAKLANMAZ; yalniz etiket.
    07.12 (paket83): pencere 8 -> 10, yaziyla sure, ve 'maddeler' (yalniz bulunursa) = gecen SPKn madde numaralari."""
    S = satirli.splitlines()
    out = {}
    for i, s in enumerate(S):
        kodlar = {a or b for a, b in re.findall(kod_re, s)} & bilinen
        if not kodlar:
            continue
        par = " ".join(S[i:i + pencere + 1])
        ger = [ad for ad, d in GEREKCE_DESEN if re.search(d, par, re.I)] or ["diger"]
        sure = sure_oku(par)
        mad = madde_ipuclari(par)
        for k in kodlar:
            e = out.setdefault(k, {"gerekce": [], "sure_ay": None})
            e["gerekce"] = sorted(set(e["gerekce"]) | set(ger))
            if sure and (e["sure_ay"] or 0) < sure:
                e["sure_ay"] = sure
            if mad:
                e["maddeler"] = sorted(set(e.get("maddeler") or []) | set(mad))
    for e in out.values():
        if len(e["gerekce"]) > 1 and "diger" in e["gerekce"]:
            e["gerekce"].remove("diger")
    return out


PAY_SATIS_RE = re.compile(r"pay sat[ıi][şs] b[iİI]lg[iİI] form", re.I)


def pay_satis_kodlari(satirli, kod_re, bilinen):
    """04.12 (paket81): 'pay satis bilgi formu' gecen satirlardaki (ve onu izleyen 2 satirdaki) borsa kodlari."""
    out, kalan = set(), 0
    for s in satirli.splitlines():
        if PAY_SATIS_RE.search(s):
            kalan = 3
        if kalan:
            out |= {a or b for a, b in re.findall(kod_re, s)} & bilinen
            kalan -= 1
    return sorted(out)


def spk_pdf_ozet(kayit, bilinen=None):
    """En son bultenin PDF'ini indirip karar turlerini ve gecen borsa kodlarini cikarir (ayrinti yerine sayim).
    04.12 (paket81): bilinen verilirse KAP arsivi yerine o kod kumesi kullanilir (gecmis bulten arsivi icin)."""
    url = kayit["url"]
    if not url.lower().endswith(".pdf"):
        return {"durum": "PDF_BAGLANTISI_YOK"}
    try:
        from pypdf import PdfReader
        ham = getir(url, zaman=60)
        sayfa_sayisi = 0
        adaylar = []
        try:
            rd = PdfReader(io.BytesIO(ham))
            sayfa_sayisi = len(rd.pages)
            adaylar.append("\n".join((p.extract_text() or "") for p in rd.pages))
        except Exception as e:
            print(f"UYARI: SPK pypdf: {e}", file=sys.stderr)
        # 26.11 (paket60): pypdf 2026/84 icin yalniz 1.658 karakter cikardi (tablolar kayboluyor olabilir);
        # pdfplumber da denenir, en uzun metin kullanilir.
        try:
            import pdfplumber
            with pdfplumber.open(io.BytesIO(ham)) as pdf:
                sayfa_sayisi = sayfa_sayisi or len(pdf.pages)
                adaylar.append("\n".join((p.extract_text() or "") for p in pdf.pages))
        except Exception as e:
            print(f"UYARI: SPK pdfplumber: {e}", file=sys.stderr)
        satirli = max(adaylar, key=lambda a: len(a.split()), default="")
        yazi = " ".join(satirli.split())
        turler = {ad: len(re.findall(desen, yazi, flags=re.I)) for ad, desen in KARAR_TURLERI}
        # 26.11 (paket60, bagimsiz inceleme): "(2026)", "(TMSF)", "(BIST)" kod sanilmasin: en az 4 harf ve KAP
        # arsivinde gecmis gercek bir borsa kodu olmali.
        bilinen = bilinen if bilinen is not None else bilinen_kodlar()
        kod_re = r"\(([A-ZÇĞİÖŞÜ]{4,6})\)|\b([A-Z]{4,5})\.E\b"
        kodlar = sorted({a or b for a, b in re.findall(kod_re, yazi)} & bilinen)
        karar_kodlari = karar_kod_eslestir(satirli, kod_re, bilinen)
        try:
            evren_kod = {l.strip() for l in open("config/bist100_uyeler.txt", encoding="utf-8")
                         if l.strip() and not l.startswith("#")}
        except OSError:
            evren_kod = set()
        return {"durum": "OK", "bulten_no": kayit.get("bulten_no"), "sayfa_karakter": len(yazi),
                "sayfa_sayisi": sayfa_sayisi,
                "metin_yetersiz": bool(sayfa_sayisi and len(yazi) / max(sayfa_sayisi, 1) < 400),
                "karar_turleri": {k: v for k, v in turler.items() if v},
                "karar_kodlari": {k: sorted(v)[:40] for k, v in karar_kodlari.items()},
                "bist100_gecen": sorted(set(kodlar) & evren_kod),
                "gecen_kodlar": kodlar[:60],
                "pay_satis_kodlari": pay_satis_kodlari(satirli, kod_re, bilinen),
                "kod_gerekce": {k: v for k, v in kod_baglam(satirli, kod_re, bilinen).items()
                                if any(k in kk for kk in karar_kodlari.values())},
                "not": "Sayimlar metinde gecen ifadelerdir; karar ayrintisi icin PDF okunmalidir. "
                       "Bultende adi gecmek ilgili sirket hakkinda hukum degildir."}
    except Exception as e:
        return {"durum": "PDF_OKUNAMADI", "hata": str(e)[:200]}


def genel_sayfa(ad, url, bugun, filtre=None, yon="oto"):
    try:
        s = getir(url).decode("utf-8", errors="replace")
        kaydet_ham(ad, s)
        s = gun_ay_kutulari(s, bugun)
        return kaynak_sonucu(ad, url, baglanti_kayitlari(s, url, filtre, bugun=bugun, yon=yon), bugun)
    except Exception as e:
        return kaynak_sonucu(ad, url, [], bugun, hata=e)


def onceki_pdf_ozetleri():
    """Onceki calismadaki PDF ozetleri (url -> ozet). Ayni PDF her calismada yeniden indirilmez."""
    try:
        d = json.load(open(CIKTI_JSON, encoding="utf-8"))
        return {x["url"]: x["pdf_ozet"] for k in d.get("kaynaklar", []) for x in k.get("son_7_gun", [])
                if x.get("pdf_ozet") and not x["pdf_ozet"].get("hata")}
    except Exception:
        return {}


def evren_kodlari():
    try:
        out, bolum = [], None
        for l in open("config/universe.yml", encoding="utf-8"):
            if l and not l[0].isspace() and l.strip().endswith(":"):
                bolum = l.strip()[:-1]
            elif bolum == "symbols" and l.strip().startswith("- "):
                out.append(l.strip()[2:].split("#")[0].strip())
        return out
    except Exception:
        return []


def takasbank_pdf_ozet(sonuc, azami=8):
    """19.11: Son 7 gundeki TUM Takasbank PDF duyurulari okunur (once yalniz risk parametresi okunuyordu;
    19.11 'VIOP Sicil Bazinda Pozisyon Limitleri' duyurusu bu yuzden ozetsiz kaldi).
    Cikarilan: konu cumlesi, yururluk cumlesi, degisen bolum (varsa), evrenimizdeki kodlarin gectigi
    tablo satirlari (ornek degerlerle). Ayrinti ve degerler icin PDF esastir."""
    onbellek = onceki_pdf_ozetleri()
    evren = evren_kodlari()
    sayac = 0
    for k in sonuc.get("son_7_gun", []):
        if not k["url"].lower().endswith(".pdf"):
            continue
        if k["url"] in onbellek:
            k["pdf_ozet"] = onbellek[k["url"]]
            continue
        if sayac >= azami:
            k["pdf_ozet"] = {"hata": "bu calismada PDF sinirina ulasildi; sonraki calismada okunacak"}
            continue
        sayac += 1
        try:
            from pypdf import PdfReader
            yazi = " ".join(" ".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(getir(k["url"], 60))).pages).split())
            cumleler = [c.strip() for c in re.split(r"(?<=[.;:])\s+", yazi) if len(c.strip()) > 20]
            konu = next((c for c in cumleler if re.search(r"güncellen|guncellen|belirlen|değiş|degis|yapılacak|"
                                                          r"gerçekleştiril|uygulan|hakkında", c, re.I)), None)
            yururluk = [c for c in cumleler if re.search(r"itibar|geçerli ol|gecerli ol|yürürlü|yururlu", c, re.I)]
            m_deg = re.search(r"DEĞİŞEN R[İI]SK PARAMETRELER[İI](.{0,260})", yazi) or \
                (list(re.finditer(r"değişen risk parametreleri(.{0,260})", yazi, re.I)) or [None])[-1]
            # evren kodu + hemen ardindaki sayi(lar): tablo satiri ornegi ("AKBNK 13.300.000")
            satirlar = {}
            for kod in evren:
                m = re.search(r"\b" + re.escape(kod) + r"\b[^A-ZÇĞİÖŞÜ]{0,40}?([\d][\d.,]{2,})", yazi)
                if m:
                    satirlar[kod] = m.group(1)
            tarihler = sorted({tarih_coz(m.group(0)).isoformat() for m in TARIH_RE.finditer(yazi)
                               if tarih_coz(m.group(0))})
            k["pdf_ozet"] = {"konu": (konu or "")[:300], "yururluk": [c[:300] for c in yururluk[:2]],
                             "degisen_bolum": [m_deg.group(1).strip()] if m_deg else [],
                             "evren_satirlari": satirlar, "metindeki_tarihler": tarihler[-6:],
                             "not": "Otomatik cikarim; ayrinti ve degerler icin PDF okunmalidir. "
                                    "Onceki degerler belgede yoksa degisimin yonu bilinmez."}
        except Exception as e:
            k["pdf_ozet"] = {"hata": str(e)[:200]}


# ---------------------------------------------------------------- A) ve C) KAP arsivi
def kap_bildirimleri(bugun, gun=PENCERE_GUN):
    out = []
    for i in range(gun + 1):
        g = bugun - dt.timedelta(days=i)
        yol = f"data/arsiv/kap/{g:%Y/%m/%d}.json.gz"
        if not os.path.exists(yol):
            continue
        try:
            for x in json.load(gzip.open(yol)).get("bildirimler", []):
                x["_gun"] = g.isoformat()
                out.append(x)
        except Exception as e:
            print("KAP arsivi okunamadi:", yol, e, file=sys.stderr)
    return out


def kap_ozet(x):
    return {"gun": x["_gun"], "zaman": x.get("publishDate"), "kurum": (x.get("kapTitle") or "").strip(),
            "konu": (x.get("subject") or "").strip(), "ozet": (x.get("summary") or "").strip()[:200],
            "kod": x.get("stockCodes") or "", "ilgili": (x.get("relatedStocks") or "")[:200],
            "kritik": bool(KRITIK.search(" ".join([x.get("subject") or "", x.get("summary") or ""]))),
            "url": f"https://www.kap.org.tr/tr/Bildirim/{x.get('disclosureIndex')}"}


def kap_bolumu(bildirimler, bugun):
    kurum, portfoy, kritik_diger = [], [], []
    gurultu_say = {}
    for x in bildirimler:
        baslik = x.get("kapTitle") or ""
        konu = x.get("subject") or ""
        if KURUM_KAP.search(baslik):
            if GURULTU.search(konu):
                gurultu_say[konu] = gurultu_say.get(konu, 0) + 1
                continue
            kurum.append(kap_ozet(x))
        elif PORTFOY.search(baslik):
            if not GURULTU.search(konu):
                portfoy.append(kap_ozet(x))
        elif KRITIK.search(konu + " " + (x.get("summary") or "")) and re.search(
                r"tasfiye|kayyum|kayyım|tmsf|tedbir|işlem yasa|islem yasa|suç duyuru", konu + " " + (x.get("summary") or ""), re.I):
            kritik_diger.append(kap_ozet(x))
    son_gun = max((x["_gun"] for x in bildirimler), default=None)
    return {"arsiv_son_gun": son_gun,
            "arsiv_durum": "OK" if son_gun and (bugun - dt.date.fromisoformat(son_gun)).days <= 3 else "BAYAT_YA_DA_YOK",
            "kurum_bildirimleri": sorted(kurum, key=lambda k: k["zaman"] or "", reverse=True),
            "portfoy_sirketleri": sorted(portfoy, key=lambda k: k["zaman"] or "", reverse=True)[:40],
            "tasfiye_tedbir_diger": sorted(kritik_diger, key=lambda k: k["zaman"] or "", reverse=True)[:40],
            "rutin_sayim": dict(sorted(gurultu_say.items(), key=lambda kv: -kv[1]))}


def izleme_yukle(yol="config/kurum_izleme.yml"):
    terimler, kodlar = [], []
    if not os.path.exists(yol):
        return terimler, kodlar
    try:
        import yaml
        d = yaml.safe_load(open(yol, encoding="utf-8")) or {}
        for k in d.get("terimler", []) or []:
            terimler.append(k if isinstance(k, dict) else {"terim": str(k)})
        kodlar = [str(k).strip().upper() for k in (d.get("kodlar") or []) if str(k).strip()]
    except Exception as e:
        print("izleme listesi okunamadi:", e, file=sys.stderr)
    return terimler, kodlar


def tr_kucuk(s):
    return (s or "").replace("I", "ı").replace("İ", "i").lower()


def izleme_bolumu(bildirimler):
    terimler, kodlar = izleme_yukle()
    eslesme, devre_kesici = [], {}
    for x in bildirimler:
        if "Devre Kesici Bildirimi" in (x.get("subject") or ""):
            # pay bazli devre kesici: tek tek listelenmez, izlenen kod icin gun bazinda sayilir
            for k in set((x.get("relatedStocks") or x.get("stockCodes") or "").replace(" ", "").split(",")) & set(kodlar):
                devre_kesici.setdefault(k, {}).setdefault(x["_gun"], 0)
                devre_kesici[k][x["_gun"]] += 1
            continue
        alan = tr_kucuk(" ".join([x.get("kapTitle") or "", x.get("subject") or "", x.get("summary") or ""]))
        ilgili = set((x.get("stockCodes") or "").replace(" ", "").split(",")) | \
                 set((x.get("relatedStocks") or "").replace(" ", "").split(","))
        bulunan = [t["terim"] for t in terimler if tr_kucuk(t["terim"]) in alan]
        bulunan += [k for k in kodlar if k in ilgili]
        if bulunan:
            o = kap_ozet(x)
            o["eslesen"] = bulunan
            eslesme.append(o)
    return {"terim_sayisi": len(terimler), "kod_sayisi": len(kodlar),
            "eslesmeler": sorted(eslesme, key=lambda k: k["zaman"] or "", reverse=True)[:60],
            "devre_kesici_sayim": {k: dict(sorted(v.items())) for k, v in sorted(devre_kesici.items())},
            "not": "Eslesme yalniz KAP arsivinde gecen ifadedir; ilgili sirket hakkinda hukum degildir."}


# ---------------------------------------------------------------- D) takvim
TEYITLI = ("birincil", "kural")


def kural_olaylari(kurallar, bas, son):
    """19.11: Duzenli yayinlar (haftalik / ayin n. gunu) kurala baglanir, saat yerel saat diliminden TR'ye
    cevrilir (yaz/kis saati farki otomatik). Kuralin kaynagi birincil sayfadir; teyit 'kural'."""
    from zoneinfo import ZoneInfo
    out = []
    g = bas
    while g <= son:
        for k in kurallar:
            uyar = False
            if k.get("tip") == "haftalik" and g.isoweekday() == k["gun"]:
                uyar = True
            elif k.get("tip") == "aylik_nci_gun" and g.isoweekday() == k["gun"] and (g.day - 1) // 7 + 1 == k["n"]:
                uyar = True
            if not uyar:
                continue
            saat_tr = None
            if k.get("saat_yerel") and k.get("tz"):
                hh, mm = map(int, k["saat_yerel"].split(":"))
                yerel = dt.datetime(g.year, g.month, g.day, hh, mm, tzinfo=ZoneInfo(k["tz"]))
                saat_tr = yerel.astimezone(TR).strftime("%H:%M")
            out.append({"tarih": g.isoformat(), "saat_tr": saat_tr, "olay": k["olay"], "teyit": "kural",
                        "kaynak": k.get("kaynak"), "aciklama": k.get("aciklama")})
        g += dt.timedelta(days=1)
    return out


def makro_takvim_olaylari(bas, son):
    """data/makro_takvim.json (TCMB/Fed tarihleri, 16.07 birincil kaynaktan dogrulandi) takvime katilir."""
    try:
        m = json.load(open("data/makro_takvim.json", encoding="utf-8"))
    except Exception:
        return []
    adlar = {"tcmb_ppk_karar": ("TCMB PPK faiz karari", "14:00"), "tcmb_ppk_ozet": ("TCMB PPK toplanti ozeti", None),
             "tcmb_enflasyon_raporu": ("TCMB Enflasyon Raporu", None),
             "tcmb_finansal_istikrar_raporu": ("TCMB Finansal Istikrar Raporu", None),
             "fed_fomc_karar": ("Fed FOMC faiz karari", "21:00")}
    out = []
    for alan, (ad, saat) in adlar.items():
        for t in m.get(alan, []) or []:
            if bas.isoformat() <= t <= son.isoformat():
                out.append({"tarih": t, "saat_tr": saat, "olay": ad, "teyit": "birincil",
                            "kaynak": m.get("kaynak"), "aciklama": f"makro_takvim.json, dogrulama {m.get('dogrulama_tarihi')}"})
    for t in m.get("tuik_enflasyon_tahmini", []) or []:
        if bas.isoformat() <= t <= son.isoformat():
            out.append({"tarih": t, "saat_tr": "10:00", "olay": "TUIK TUFE (tahmini tarih)", "teyit": "bekliyor",
                        "kaynak": None, "aciklama": m.get("tuik_not")})
    return out


def takvim_bolumu(bugun):
    yol = "data/takvim.json"
    if not os.path.exists(yol):
        return {"durum": "DOSYA_YOK", "olaylar": [], "teyitsiz": []}
    try:
        d = json.load(open(yol, encoding="utf-8"))
    except Exception as e:
        return {"durum": f"OKUNAMADI: {e}", "olaylar": [], "teyitsiz": []}
    bas, son = bugun - dt.timedelta(days=1), bugun + dt.timedelta(days=14)
    olaylar = [o for o in d.get("olaylar", []) if bas.isoformat() <= o.get("tarih", "") <= son.isoformat()]
    try:
        olaylar += kural_olaylari(d.get("kurallar", []), bas, son)
    except Exception as e:
        print("takvim kurallari islenemedi:", e, file=sys.stderr)
    olaylar += makro_takvim_olaylari(bas, son)
    # ayni gun + ayni olay adi tekrarini at (elle girilen kayit kuraldan onceliklidir)
    tek, gorulen = [], set()
    for o in olaylar:
        a = (o["tarih"], o["olay"].lower()[:30])
        if a not in gorulen:
            gorulen.add(a)
            tek.append(o)
    tek.sort(key=lambda o: (o["tarih"], o.get("saat_tr") or "99"))
    teyitsiz = [o for o in tek if o.get("teyit") not in TEYITLI or not o.get("kaynak")]
    gelecek_hafta_bos = not any(o["tarih"] > (bugun + dt.timedelta(days=7)).isoformat() and o.get("teyit") != "kural"
                                for o in tek)
    return {"durum": "OK", "dosya_guncelleme": d.get("guncelleme"), "olaylar": tek, "teyitsiz": teyitsiz,
            "uyari": "Gelecek haftanin tek seferlik olaylari girilmemis (yalniz kurallar var)" if gelecek_hafta_bos else None}


# ---------------------------------------------------------------- rapor
def md_yaz(r):
    L = [f"# Kurum taramasi - {r['uretim_tr']}", "",
         "Salt veri toplama; tavsiye degildir. **ERISILEMEDI / BAYAT / KAYIT_BULUNAMADI** olan kaynak icin "
         "brifing \"yok\" demez, \"kontrol edilemedi\" der.", "", "## Kaynak durumu", "",
         "| Kaynak | Durum | En son kayit | Son 7 gun |", "|---|---|---|---|"]
    for k in r["kaynaklar"]:
        L.append(f"| [{k['kaynak']}]({k['url']}) | **{k['durum']}** | {k['en_son_kayit'] or '-'} | {len(k['son_7_gun'])} |")
    kap = r["kap"]
    L.append(f"| KAP arsivi | **{kap['arsiv_durum']}** | {kap['arsiv_son_gun'] or '-'} | {len(kap['kurum_bildirimleri'])} kurum bildirimi |")
    for k in r["kaynaklar"]:
        if not k["son_7_gun"]:
            continue
        L += ["", f"## {k['kaynak']} (son 7 gun)", ""]
        for x in k["son_7_gun"][:15]:
            L.append(f"- {x['tarih']} [{x['baslik']}]({x['url']})")
            po = x.get("pdf_ozet") or {}
            if po.get("konu") or po.get("degisen_bolum") or po.get("yururluk"):
                if po.get("konu"):
                    L.append(f"  - PDF konu: {po['konu'][:220]}")
                if po.get("degisen_bolum"):
                    L.append(f"  - PDF degisen: {po['degisen_bolum'][0][:200]}")
                L.append(f"  - PDF yururluk: {(po.get('yururluk') or ['(yazmiyor)'])[0][:220]}")
                if po.get("evren_satirlari"):
                    L.append("  - Evren kodlari: " + ", ".join(f"{a} {b}" for a, b in list(po["evren_satirlari"].items())[:12]))
            elif po.get("hata"):
                L.append(f"  - PDF okunamadi: {po['hata'][:120]}")
        for no, ob in (k.get("bulten_ozetleri") or {}).items():
            if no == (k.get("son_bulten_ozet") or {}).get("bulten_no") or ob.get("durum") != "OK":
                continue
            L.append(f"- Bulten {no} ({ob.get('tarih')}): karar turleri {ob.get('karar_turleri') or '-'}; "
                     f"gecen kodlar {', '.join(ob.get('gecen_kodlar') or []) or '-'}"
                     + (f"; BIST 100: {', '.join(ob['bist100_gecen'])}" if ob.get("bist100_gecen") else ""))
        oz = k.get("son_bulten_ozet")
        if oz and oz.get("durum") == "OK":
            L.append(f"- Son bulten {oz.get('bulten_no')}: karar turleri {oz['karar_turleri'] or '-'}; "
                     f"gecen kodlar {', '.join(oz['gecen_kodlar']) or '-'}")
            if oz.get("karar_kodlari"):
                L.append("  - Karar turune gore kodlar: " + "; ".join(f"{a}: {', '.join(b)}" for a, b in oz["karar_kodlari"].items()))
            if oz.get("bist100_gecen"):
                L.append(f"  - BIST 100'den gecen: {', '.join(oz['bist100_gecen'])} (adi gecmek hukum degildir)")
            if oz.get("metin_yetersiz"):
                L.append(f"  - UYARI: PDF'ten sayfa basina az metin cikti ({oz['sayfa_karakter']} karakter / {oz.get('sayfa_sayisi')} sayfa); "
                         "tablolar goruntu olabilir")
    L += ["", "## KAP: kurum bildirimleri (SPK, BIST, Takasbank, MKK, KAP)", ""]
    for x in kap["kurum_bildirimleri"][:40]:
        L.append(f"- {'**[KRITIK]** ' if x['kritik'] else ''}{x['zaman']} {x['kurum'][:30]} - "
                 f"[{x['konu']}]({x['url']}) {x['ozet'][:90]}")
    if kap["tasfiye_tedbir_diger"]:
        L += ["", "## KAP: tasfiye / tedbir / kayyum gecen diger bildirimler", ""]
        for x in kap["tasfiye_tedbir_diger"][:20]:
            L.append(f"- {x['zaman']} {x['kurum'][:35]} - [{x['konu']}]({x['url']}) {x['ozet'][:80]}")
    if r["izleme"]["eslesmeler"]:
        L += ["", "## Izleme listesi eslesmeleri", ""]
        for x in r["izleme"]["eslesmeler"][:20]:
            L.append(f"- {x['zaman']} {x['kurum'][:35]} - [{x['konu']}]({x['url']}) eslesen: {', '.join(x['eslesen'])}")
    if r["izleme"].get("devre_kesici_sayim"):
        L += ["", "## Izlenen kodlarda pay bazli devre kesici (gun: adet)", ""]
        for k, v in r["izleme"]["devre_kesici_sayim"].items():
            L.append(f"- {k}: " + ", ".join(f"{g[5:]}: {n}" for g, n in v.items()))
    t = r["takvim"]
    L += ["", "## Takvim (bugun-1 .. +14 gun)", ""]
    for o in t.get("olaylar", []):
        isaret = ({"birincil": "teyitli", "kural": "kurala gore"}.get(o.get("teyit"), "TEYITSIZ")
                  if o.get("kaynak") else "TEYITSIZ")
        L.append(f"- {o['tarih']} {o.get('saat_tr') or 'saat ?'} {o['olay']} ({isaret})")
    if t.get("uyari"):
        L.append(f"- UYARI: {t['uyari']}")
    L += ["", "## Kontrol edilemeyenler", ""]
    for x in r["kontrol_edilemeyenler"] or ["(yok)"]:
        L.append(f"- {x}")
    L += ["", "Gozlem amaclidir, tavsiye degildir."]
    open(CIKTI_MD, "w", encoding="utf-8").write("\n".join(L) + "\n")


def main():
    zorla = "--zorla" in sys.argv
    if os.path.exists(CIKTI_JSON) and not zorla:
        try:
            once = dt.datetime.fromisoformat(json.load(open(CIKTI_JSON, encoding="utf-8"))["uretim_utc"])
            if (dt.datetime.now(dt.timezone.utc) - once).total_seconds() < MIN_ARALIK_SAAT * 3600:
                print(f"Son tarama {MIN_ARALIK_SAAT} saatten yeni; atlandi (--zorla ile calisir).")
                return 0
        except Exception:
            pass
    bugun = simdi().date()
    kaynaklar = [spk_bulten(bugun)]
    tk = genel_sayfa("takasbank", "https://www.takasbank.com.tr/tr/duyurular", bugun,
                     lambda u, t: "Takasbank_Announcement" in u or "/duyuru-detay/" in u.lower(), yon="once")
    takasbank_pdf_ozet(tk)       # 19.11: tum PDF'ler
    kaynaklar.append(tk)
    kaynaklar.append(genel_sayfa("tspb", "https://www.tspb.org.tr/duyurular/", bugun,
                                 lambda u, t: "/bilgi/" in u.lower() or "/duyuru" in u.lower(), yon="sonra"))
    kaynaklar.append(genel_sayfa("bist", "https://www.borsaistanbul.com/duyurular", bugun,
                                 lambda u, t: "/duyuru" in u.lower() or u.lower().endswith(".pdf")))
    bildirimler = kap_bildirimleri(bugun)
    kap = kap_bolumu(bildirimler, bugun)
    izleme = izleme_bolumu(bildirimler)
    takvim = takvim_bolumu(bugun)

    edilemeyen = [f"{k['kaynak']}: {k['durum']}" + (f" ({k['hata']})" if k["hata"] else "")
                  + (f", en son kayit {k['en_son_kayit']}" if k["durum"] == "BAYAT" else "")
                  for k in kaynaklar if k["durum"] != "OK"]
    oz = kaynaklar[0].get("son_bulten_ozet") or {}
    if kaynaklar[0]["durum"] == "OK" and oz.get("durum") != "OK":
        edilemeyen.append(f"spk_bulten: son bultenin PDF'i okunamadi ({oz.get('durum')})")
    if kap["arsiv_durum"] != "OK":
        edilemeyen.append(f"KAP arsivi: {kap['arsiv_durum']} (son gun {kap['arsiv_son_gun']})")
    edilemeyen += [f"takvim: {o['tarih']} {o['olay']} - birincil kaynakla teyit edilmedi" for o in takvim.get("teyitsiz", [])]
    if takvim.get("uyari"):
        edilemeyen.append(f"takvim: {takvim['uyari']}")
    if takvim.get("durum") != "OK":
        edilemeyen.append(f"takvim: {takvim.get('durum')}")

    r = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "uretim_tr": simdi().strftime("%Y-%m-%d %H:%M"),
         "pencere_gun": PENCERE_GUN,
         "not": "Salt veri toplama; tavsiye degildir. Brifing bu dosyayi kurum_kumesi.json ile birlikte okur. "
                "Durumu OK olmayan kaynak icin 'yok' denmez.",
         "kaynaklar": kaynaklar, "kap": kap, "izleme": izleme, "takvim": takvim,
         "kontrol_edilemeyenler": edilemeyen}
    os.makedirs("data", exist_ok=True)
    tmp = CIKTI_JSON + ".tmp"
    json.dump(r, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, CIKTI_JSON)
    md_yaz(r)
    print(json.dumps({"kaynaklar": {k["kaynak"]: k["durum"] for k in kaynaklar}, "kap": kap["arsiv_durum"],
                      "kurum_bildirimi": len(kap["kurum_bildirimleri"]), "izleme_eslesme": len(izleme["eslesmeler"]),
                      "kontrol_edilemeyen": len(edilemeyen)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
