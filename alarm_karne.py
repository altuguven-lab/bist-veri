"""
ALARM KARNESI v1 (27.10.2026) - SALT OLCUM, Pine'a dokunmaz. TAVSIYE DEGILDIR.
Komite doc'u "Seytanin Avukati: sistem denetimi (27.10)" Oncelik A1-A2 (+A3, A4, A5'in ucuz kismi).

Soru: TradingView alarmlarinin HER turu (izleme sinifi dahil) sonraki gunlerde dogru yonu gosterdi mi?

Girdi : data/arsiv/tv_alerts_YYYY_MM.json (tumu) + data/tv_alerts_latest.json
        Fiyat: yfinance gunluk (auto_adjust=False -> fiyat bazli, XU100 fiyat endeksiyle tutarli)
               + ma610_tarama.bolunme_duzelt (Yahoo'nun duzeltmedigi bedelsizler)
Cikti : data/alarm_karne.json, data/alarm_karne.md, data/alarm_karne_olaylar.csv

YONTEM (veri gorulmeden yazildi = on kayit; degisiklik CHANGELOG'a islenir):
  Taban fiyat : alarmin yerel (TR) tarihine denk gelen ya da sonraki ILK islem gununun KAPANISI.
                Alarm fiyati degil: kapanista islem yapilabilir, endeks icin de ayni an kullanilir.
                Alarm fiyati ile kapanis arasindaki fark "giris_kaymasi_pct" olarak ayrica raporlanir.
  28.10 EKI   : "af_net_T" = ALARM FIYATINDAN giris (canlida gerceklesecek dolum). Yalniz seans ici alarmlarda
                (alarm gunu = taban gunu) alarm fiyati kullanilir, digerlerinde kapanis. Endeks getirisi yine
                kapanistan olculur (alarm anindaki endeks seviyesi yok) - yaklasiktir. Hukum kurallari DEGISMEDI;
                hukum hala net_T (kapanis bazli) ile verilir, af_net_T yalniz raporlanir.
  Ufuk        : T+1, T+3, T+5, T+10 islem gunu kapanisi.
  Goreli      : hisse getirisi - XU100 getirisi (ayni pencere), ve
                hisse getirisi - SEKTOR SEPETI (evrendeki ayni sektor hisselerinin esit agirlikli
                ortalamasi, hissenin kendisi haric; sektorde tek hisse varsa yok).
  Yon         : YON tablosu. yon_T = yon-ayarli BRUT goreli (YUKARI: goreli, ASAGI: -goreli).
                net_T = yon_T - MALIYET_PCT (YUKARI turlerde; gidis-donus komisyon+kayma).
                ASAGI turlerde (cikis/risk-off) net = yon_T - MALIYET_PCT/2 (kacinilan goreli getiri; satisin tek yon maliyeti).
                09.12 (paket99, Asama 2 bulgu K1): onceden ASAGI turlerde maliyet yoktu; cikis da bir islemdir (satis + sonra
                yeniden alis). Tek yon %0,125 dusulur. Bu tarihten once yazilan karne satirlari maliyetsizdi.
                TERS hukmu BRUT yon_T ile verilir (yon yanlis mi?), KALITELI hukmu NET ile (maliyeti asiyor mu?).
  Tekillestirme: ayni sembol + ayni tur + ayni taban gunu = 1 olay (ilk alarm).
                Ayni sembolde ayni gun P4 -> P3 zinciri turler arasinda ayrica "zincir_orani" ile raporlanir.
  Istatistik  : KUMELENMIS standart hata. Kume = taban gunu (T+1, T+3) / ISO hafta (T+5, T+10;
                pencereler ust uste bindigi icin daha tutucu). Ayrica kume-blok bootstrap %95 GA.
                Kriz gunlerinde ayni gun 10-15 hisse birlikte alarm verdigi icin naif t sisiktir;
                naif t yalniz karsilastirma icin yazilir.
  Coklu test  : Benjamini-Hochberg, q = 0.10, tum (tur x {T+3, T+5}) testleri birlikte.
  Rejim       : KRIZ_ONCESI tarihinden once / sonra, ve alarmdaki 'rejim' alanina gore kirilim.
  HUKUM (tur basina, net T+3 ve net T+5 uzerinden):
     YETERSIZ_ORNEK : olay sayisi < MIN_N
     TERS           : T+3 ya da T+5 BRUT yon ortalamasi < 0, kumelenmis t < -1.96 ve BH-anlamli
     KALITELI       : T+3 ve T+5 net ortalama > 0, en az birinde kumelenmis t > 1.96 ve BH-anlamli,
                      ve ornegi >= REJIM_MIN_N olan her rejimde T+3 net ortalama > 0
     ADAY           : T+3 ve T+5 net ortalama > 0 ama anlamli degil (ya da rejimlerde isaret tutarsiz)
     KENAR_YOK      : digerleri
  "KENAR_YOK" ile "TERS" farkli iddialardir: birincisi zarar kaniti degildir.
Veri butunlugu (A4): gunluk alarm ve GUNLUK_OZET sayisi (eksik gun tespiti), alan bosluk oranlari,
  eventId tekrarlari, tanimsiz sinyal adlari, schemaVersion dagilimi, carrierLagBars.
Fiyat capraz kontrolu (A5, ucuz kisim): alarm fiyati o gunun Yahoo [dusuk, yuksek] araliginin
  %1 disindaysa "fiyat_uyusmazligi" (bedelsiz/veri hatasi ya da yanlis sembol isareti).
Sinirlar: tek fiyat kaynagi Yahoo; seans ici giris modellenmez; evren 32 sembol; sonuclar gecmis
  davranistir, yon tahmini degildir.
"""
import os, json, glob, math, random, datetime, statistics
from collections import Counter, defaultdict

import pandas as pd

MALIYET_PCT = float(os.environ.get("MALIYET_PCT", "0.25"))
KRIZ = os.environ.get("KRIZ_ONCESI", "2026-09-15")
MIN_N = int(os.environ.get("MIN_N", "30"))
REJIM_MIN_N = int(os.environ.get("REJIM_MIN_N", "10"))
BH_Q = float(os.environ.get("BH_Q", "0.10"))
BOOT_B = int(os.environ.get("BOOT_B", "2000"))
UFUK = (1, 3, 5, 10)
TEST_UFUK = (3, 5)
TR_SAAT = datetime.timedelta(hours=3)

# Yon beklentisi. SEKTOR_ROTASYONU ve P4_HAZIRLIK icin YUKARI bir VARSAYIMDIR (izleme sinifi,
# AL oncusu kabul edildi); Baskan farkli tanimlarsa yalniz bu tablo degisir.
YON = {
    "P1_KALITELI_AL": "YUKARI", "P1_AL": "YUKARI", "P2_ADAY": "YUKARI", "P2_DIP_DONUS": "YUKARI",
    "P2_ERKEN_AL": "YUKARI", "P3_SKOR_AL": "YUKARI", "P3_RADAR": "YUKARI", "P4_HAZIRLIK": "YUKARI",
    "SEKTOR_ROTASYONU": "YUKARI", "CORE_AL": "YUKARI",
    "ACIL_CIK": "ASAGI", "POZ_AZALT": "ASAGI", "STOP_KIRILDI": "ASAGI", "IC_STOP": "ASAGI",
    "CORE_CIKIS": "ASAGI",
    # 11.11 EKI (V163.1 tek alarmla ilk kez veri ureten turler) - yonler VARSAYIMDIR:
    "P2_DESTEK_DONUS": "YUKARI", "P3_HACIM_BEKLE": "YUKARI", "EKLEME_ADAYI": "YUKARI",
    "TASIMA": "YUKARI", "KAR_KORU": "ASAGI",
}
# CHANGELOG_V162 alarm oncelik tablosu (P2_ADAY orada "Islem"; sinyal_arsiv_gunluk.py'de IZLEME -
# celiski raporda belirtilir).
# 03.11 KURUL KARARI (K1-K3): Pine yon icin kullanilmaz. Butun yon alarmlari ve POZ_AZALT (canli karnede
# TERS) "BILGI" sinifina alindi - olcum suruyor, aksiyon cagrisi degil. Eski siniflar SINIF_ESKI'de.
SINIF_ESKI = {
    "STOP_KIRILDI": "KRITIK", "IC_STOP": "KRITIK", "ACIL_CIK": "KRITIK", "POZ_AZALT": "KRITIK",
    "CORE_AL": "ISLEM", "CORE_CIKIS": "ISLEM", "P1_KALITELI_AL": "ISLEM", "P2_ADAY": "ISLEM",
    "P3_SKOR_AL": "ISLEM", "P2_DIP_DONUS": "ISLEM",
    "P3_RADAR": "IZLEME", "P4_HAZIRLIK": "IZLEME", "SEKTOR_ROTASYONU": "IZLEME",
}
SINIF = {k: ("KRITIK" if k in ("STOP_KIRILDI", "IC_STOP", "ACIL_CIK") else "BILGI") for k in set(SINIF_ESKI) | set(YON)}
# 11.11 EKI: seans ve faktor kirilimi (FAKTOR-BT/SEANS-BT Pine panelinden buraya tasindi).
# Kirilim yalniz GIRIS ADAYI turlerinde (yon YUKARI, rotasyon/tasima/ekleme haric) havuzlanir.
GIRIS_TURLERI = {"P1_KALITELI_AL", "P1_AL", "P2_ERKEN_AL", "P2_DIP_DONUS", "P2_DESTEK_DONUS", "P2_ADAY",
                 "P3_SKOR_AL", "P3_RADAR", "P3_HACIM_BEKLE", "P4_HAZIRLIK"}


def seans_dilimi(t_utc):
    """Alarm alis zamani (TR) -> seans dilimi. Alarm bar kapanisindan ~10-30 sn sonra gelir."""
    t = (t_utc + TR_SAAT).time()
    hm = t.hour * 60 + t.minute
    if hm < 10 * 60 + 15:
        return "ACILIS (<10:15)"
    if hm < 12 * 60 + 30:
        return "ANA (10:15-12:30)"
    if hm < 15 * 60 + 45:
        return "OGLE (12:30-15:45)"
    return "KAPANIS (>=15:45)"
HARIC = {"GUNLUK_OZET"}
HARIC_ONEK = ("GERCEK_TEST",)   # kanal test alarmlari
# 28.10 EKI: Pipedream "Test" dugmesiyle yeniden gonderilen eski ornek olay. schemaVersion/eventId
# tasimiyor, fiyati hep 348.50; Pine alarmi degil. (sembol, sinyal, fiyat) imzasiyla disarida tutulur.
TEST_IMZALARI = {("THYAO", "P1_KALITELI_AL", "348.50")}


def haric_mi(tur):
    return bos(tur) or tur in HARIC or str(tur).startswith(HARIC_ONEK)
SEKTOR = {
    "AKBNK": "Banka", "YKBNK": "Banka", "GARAN": "Banka", "ISCTR": "Banka", "HALKB": "Banka", "VAKBN": "Banka",
    "KCHOL": "Holding", "SAHOL": "Holding", "ALARK": "Holding",
    "THYAO": "Ulastirma", "PGSUS": "Ulastirma", "TAVHL": "Ulastirma",
    "TOASO": "Otomotiv", "FROTO": "Otomotiv", "OTKAR": "Otomotiv",
    "EREGL": "Sanayi", "SISE": "Sanayi", "ASELS": "Sanayi", "TUPRS": "Sanayi",
    "ENJSA": "Enerji", "PETKM": "Enerji", "ASTOR": "Enerji",
    "BIMAS": "Perakende", "MGROS": "Perakende", "ULKER": "Perakende",
    "TRMET": "Madencilik", "TRALT": "Madencilik",
    "TTKOM": "Iletisim", "TCELL": "Iletisim", "AEFES": "Icecek", "ENKAI": "Insaat", "EKGYO": "GYO",
}
def rejim_degeri(s):
    """08.12 (paket91): karar bari rejimi (rejim0, V163.3+) varsa o; yoksa eski 1-bar gecikmeli 'rejim'."""
    r0 = s.get("rejim0")
    return r0 if r0 not in (None, "", "NaN") else s.get("rejim")


ALANLAR = ["fiyat", "skor", "kgs", "stop", "rejim", "relvol", "v112n", "v112wr", "p3ozet", "pozsebep",
           "schemaVersion", "eventId", "carrierLagBars"]


# ---------------------------------------------------------------- yardimcilar
def f(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def bos(x):
    return x is None or str(x).strip() in ("", "?", "nan", "None")


def kumelenmis(vals, kume):
    """Ortalama, kumelenmis SE (CR1, G/(G-1) duzeltmesi), t, naif t, kume sayisi."""
    n = len(vals)
    if n < 2:
        return None
    m = sum(vals) / n
    top = defaultdict(float)
    for v, g in zip(vals, kume):
        top[g] += v - m
    G = len(top)
    naif_se = statistics.stdev(vals) / math.sqrt(n)
    if G < 2:
        return {"ort": m, "se": None, "t": None, "naif_t": m / naif_se if naif_se else None, "G": G}
    se = math.sqrt(sum(s * s for s in top.values()) * G / (G - 1)) / n
    return {"ort": m, "se": se, "t": (m / se) if se else None,
            "naif_t": (m / naif_se) if naif_se else None, "G": G}


def bootstrap_ga(vals, kume, B=BOOT_B, tohum=20261027):
    gruplar = defaultdict(list)
    for v, g in zip(vals, kume):
        gruplar[g].append(v)
    anahtar = list(gruplar)
    if len(anahtar) < 5:
        return None
    rnd = random.Random(tohum)
    ortlar = []
    for _ in range(B):
        s = c = 0.0
        for _ in anahtar:
            gv = gruplar[rnd.choice(anahtar)]
            s += sum(gv)
            c += len(gv)
        ortlar.append(s / c)
    ortlar.sort()
    return [round(ortlar[int(0.025 * B)], 3), round(ortlar[int(0.975 * B) - 1], 3)]


def p_iki_yonlu(t):
    return None if t is None else math.erfc(abs(t) / math.sqrt(2))


def bh(pler, q=BH_Q):
    """pler: {anahtar: p}. Donus: {anahtar: anlamli_mi}."""
    gecerli = sorted([(p, k) for k, p in pler.items() if p is not None])
    m = len(gecerli)
    esik_k = 0
    for i, (p, _) in enumerate(gecerli, 1):
        if p <= q * i / m:
            esik_k = i
    anlamli = {k: False for k in pler}
    for i, (_, k) in enumerate(gecerli, 1):
        if i <= esik_k:
            anlamli[k] = True
    return anlamli


# ---------------------------------------------------------------- veri
def alarmlari_oku():
    ham, kaynak = [], Counter()
    for yol in sorted(glob.glob("data/arsiv/tv_alerts_*.json")):
        for s in json.load(open(yol, encoding="utf-8")).get("sinyaller", []):
            ham.append(s)
            kaynak[os.path.basename(yol)] += 1
    if os.path.exists("data/tv_alerts_latest.json"):
        for s in json.load(open("data/tv_alerts_latest.json", encoding="utf-8")).get("sinyal_gecmisi", []):
            ham.append(s)
            kaynak["tv_alerts_latest.json"] += 1
    gorulen, tekil, tekrar = set(), [], 0
    for s in ham:
        k = s.get("eventId") if not bos(s.get("eventId")) else None
        k = k or f'{s.get("sembol")}|{s.get("sinyal")}|{s.get("zaman_utc")}'
        if k in gorulen:
            tekrar += 1
            continue
        gorulen.add(k)
        tekil.append(s)
    for s in tekil:
        t = datetime.datetime.fromisoformat(s["zaman_utc"].replace("Z", "+00:00"))
        s["_t_utc"] = t
        s["_gun"] = (t + TR_SAAT).date()
    tekil.sort(key=lambda s: s["_t_utc"])
    return tekil, dict(kaynak), tekrar


def fiyat_cek(kod, bas):
    """DataFrame[Close, High, Low], index = gun (naive). kod: 'AKBNK' ya da 'XU100'."""
    import yfinance as yf
    from ma610_tarama import bolunme_duzelt
    df = yf.Ticker(kod + ".IS").history(start=str(bas), interval="1d", auto_adjust=False)
    df = df[df["Close"] > 0].dropna(subset=["Close"])
    df.index = pd.to_datetime(df.index).tz_localize(None).normalize()
    ham = df["Close"].copy()
    duz, olay = bolunme_duzelt(ham, kod)   # 07.12 (paket83): KAP dogrulamali kucuk bedelsizler
    if kod == "XU100" and float(ham.pct_change().abs().max()) <= 0.25:
        duz, olay = ham, []
    carpan = duz / ham
    return pd.DataFrame({"Close": duz, "High": df["High"] * carpan, "Low": df["Low"] * carpan,
                         "HamClose": ham, "HamHigh": df["High"], "HamLow": df["Low"]}), olay


ATLANAN_TABAN = {}   # 16.12 (paket144): fiyat serisinde cubugu olmayan islem gunlerindeki alarm sayisi (rapora yazilir)


def _tatiller(yol="config/market_calendar.yml"):
    import re
    try:
        return set(re.findall(r'date:\s*"(\d{4}-\d{2}-\d{2})"', open(yol, encoding="utf-8").read()))
    except OSError:
        return set()


# ---------------------------------------------------------------- olcum
def olaylari_kur(alarmlar, fiyatlar, xu, hk=None):
    """hk: {sembol: [hak kullanim gunu]} (hak_kullanimi.py). 14.12 (paket129; kurul W50 K3): olay, taban gunu ile T+10 arasinda
    hak kullanim gunu iceriyorsa "hk_tarih" ve "hk_ofset" (taban gunune gore islem gunu; 0 = taban gunu) yazilir. Bilgi; hukme girmez."""
    hk = hk or {}
    gunler = list(xu.index)
    gun_poz = {g: i for i, g in enumerate(gunler)}
    kriz = pd.Timestamp(KRIZ)

    tatil = _tatiller()

    def taban_poz(gun):
        # 16.12 (paket144): 16.12 07:47 kosusunda XU100 serisinde 15.12 cubugu yoktu; 15.12'nin 89 alarmi 16.12'ye kaydi
        # (H14/H16 gunlerini bozar). Alarm gunu bir ISLEM GUNU ise ve fiyat serisinde yoksa olay ATLANIR (ileri kaydirilmaz);
        # yalniz islem gunu olmayan gunlerdeki alarmlar (hafta sonu/tatil) bir sonraki islem gunune tasinir.
        g = pd.Timestamp(gun)
        if g.weekday() < 5 and g.date().isoformat() not in tatil and g not in gun_poz:
            ATLANAN_TABAN[g.date().isoformat()] = ATLANAN_TABAN.get(g.date().isoformat(), 0) + 1
            return None
        for i in range(len(gunler)):
            if gunler[i] >= g:
                return i
        return None

    # sektor sepeti icin hizli erisim
    sektor_uyeleri = defaultdict(list)
    for k, s in SEKTOR.items():
        if k in fiyatlar:
            sektor_uyeleri[s].append(k)

    def getiri(df, g0, g1):
        try:
            a, b = df.at[g0, "Close"], df.at[g1, "Close"]
        except KeyError:
            return None
        return (b / a - 1) * 100 if a and b else None

    olaylar, gorulen, uyusmazlik = [], set(), []
    for s in alarmlar:
        tur, kod = s.get("sinyal"), s.get("sembol")
        if haric_mi(tur) or kod not in fiyatlar or (kod, tur, str(s.get("fiyat"))) in TEST_IMZALARI:
            continue
        p0 = taban_poz(s["_gun"])
        if p0 is None:
            continue
        g0 = gunler[p0]
        anahtar = (kod, tur, g0)
        if anahtar in gorulen:
            continue
        gorulen.add(anahtar)
        df = fiyatlar[kod]
        if g0 not in df.index:
            continue
        yon = YON.get(tur, "BELIRSIZ")
        r = {"sembol": kod, "sinyal": tur, "sinif": SINIF.get(tur, "TANIMSIZ"), "yon": yon,
             "zaman_utc": s["zaman_utc"], "taban_gun": str(g0.date()),
             "rejim_alani": rejim_degeri(s), "donem": "KRIZ_SONRASI" if g0 > kriz else "KRIZ_ONCESI",
             "relvol": f(s.get("relvol")), "skor": f(s.get("skor")), "kgs": f(s.get("kgs")),
             # 11.11 EKI: V163.1 alanlari (eski kayitlarda bos) + seans dilimi
             "seans": seans_dilimi(s["_t_utc"]), "schemaVersion": s.get("schemaVersion"),
             "faktor": None if bos(s.get("faktor")) else s.get("faktor"),
             "karar": None if bos(s.get("karar")) else s.get("karar"),
             "skor0": f(s.get("skor0")), "kgs0": f(s.get("kgs0")), "relvol0": f(s.get("relvol0")),
             "manuel_poz": None if bos(s.get("manuel_poz")) else s.get("manuel_poz")}
        afiyat = f(s.get("fiyat"))
        kapanis = float(df.at[g0, "Close"])
        if afiyat:
            r["alarm_fiyat"] = afiyat
            # alarm gunu kapanisina gore giris kaymasi (ham fiyatla kiyas: duzeltme carpani disarida)
            ham_kap = float(df.at[g0, "HamClose"])
            r["giris_kaymasi_pct"] = round((ham_kap / afiyat - 1) * 100, 3)
            # A5: alarm gunu ise (seans ici) fiyat [dusuk, yuksek] icinde olmali
            if pd.Timestamp(s["_gun"]) == g0:
                lo, hi = float(df.at[g0, "HamLow"]), float(df.at[g0, "HamHigh"])
                if afiyat < lo * 0.99 or afiyat > hi * 1.01:
                    uyusmazlik.append({"sembol": kod, "sinyal": tur, "gun": str(g0.date()),
                                       "alarm_fiyat": afiyat, "yahoo_dusuk": round(lo, 4), "yahoo_yuksek": round(hi, 4)})
                    r["fiyat_uyusmazligi"] = True
        r["iso_hafta"] = "%d-W%02d" % g0.isocalendar()[:2]
        son_g = gunler[min(p0 + max(UFUK), len(gunler) - 1)]
        for t_ in hk.get(kod, []):
            tt = pd.Timestamp(t_)
            if g0 <= tt <= son_g:
                r["hk_tarih"] = t_
                r["hk_ofset"] = sum(1 for g in gunler[p0:] if g < tt)
                break
        seans_ici = bool(afiyat) and pd.Timestamp(s["_gun"]) == g0 and not r.get("fiyat_uyusmazligi")
        giris_duz = afiyat * (kapanis / float(df.at[g0, "HamClose"])) if seans_ici else kapanis
        peers = [k for k in sektor_uyeleri.get(SEKTOR.get(kod), []) if k != kod]
        for h in UFUK:
            if p0 + h >= len(gunler):
                r[f"T{h}"] = None
                continue
            g1 = gunler[p0 + h]
            ri = getiri(df, g0, g1)
            rx = getiri(xu, g0, g1)
            r[f"T{h}"] = None if ri is None else round(ri, 3)
            rel = None if ri is None or rx is None else ri - rx
            r[f"rel_T{h}"] = None if rel is None else round(rel, 3)
            ps = [getiri(fiyatlar[k], g0, g1) for k in peers]
            ps = [x for x in ps if x is not None]
            r[f"sek_rel_T{h}"] = round(ri - sum(ps) / len(ps), 3) if ri is not None and ps else None
            try:
                ri_af = (float(df.at[g1, "Close"]) / giris_duz - 1) * 100
            except KeyError:
                ri_af = None
            if ri_af is None or rx is None or yon == "BELIRSIZ":
                r[f"af_net_T{h}"] = None
            else:
                r[f"af_net_T{h}"] = round(ri_af - rx - MALIYET_PCT, 3) if yon == "YUKARI" else round(-(ri_af - rx) - MALIYET_PCT / 2, 3)
            if rel is None or yon == "BELIRSIZ":
                r[f"yon_T{h}"] = r[f"net_T{h}"] = None
            elif yon == "YUKARI":
                r[f"yon_T{h}"] = round(rel, 3)
                r[f"net_T{h}"] = round(rel - MALIYET_PCT, 3)
            else:
                r[f"yon_T{h}"] = round(-rel, 3)
                r[f"net_T{h}"] = round(-rel - MALIYET_PCT / 2, 3)          # 09.12 (paket99) K1: cikis tek yon maliyeti
        olaylar.append(r)
    return olaylar, uyusmazlik


def ozetle(alt, alan, h):
    kume_alan = "taban_gun" if h <= 3 else "iso_hafta"
    pairs = [(o[alan], o[kume_alan]) for o in alt if o.get(alan) is not None]
    if len(pairs) < 2:
        return {"n": len(pairs)}
    vals, kume = [p[0] for p in pairs], [p[1] for p in pairs]
    k = kumelenmis(vals, kume)
    out = {"n": len(vals), "kume": k["G"], "ort": round(k["ort"], 3),
           "t_kume": None if k["t"] is None else round(k["t"], 2),
           "t_naif": None if k["naif_t"] is None else round(k["naif_t"], 2),
           "p": None if k["t"] is None else round(p_iki_yonlu(k["t"]), 4),
           "isabet_pct": round(100 * sum(v > 0 for v in vals) / len(vals), 1),
           "ga95_bootstrap": bootstrap_ga(vals, kume)}
    return out


def kirilim(olaylar, alan):
    """Giris adayi turlerini havuzlayip `alan` degerine gore net T+3 / T+5 ozetler (betimleyici)."""
    alt = [o for o in olaylar if o["sinyal"] in GIRIS_TURLERI and o.get(alan)]
    out = {}
    for deger in sorted({o[alan] for o in alt}):
        g = [o for o in alt if o[alan] == deger]
        out[deger] = {"olay": len(g), "sembol": len({o["sembol"] for o in g}),
                      "net_T3": ozetle(g, "net_T3", 3), "net_T5": ozetle(g, "net_T5", 5)}
    return out


SKOR_BANT = (0, 20, 30, 40, 50, 60, 70, 101)


def skor_kalibrasyonu(olaylar):
    """31.12 (paket216): skor yukseldikce sonraki getiri artiyor mu? Hisse-gun basina ILK giris alarmi; XU100'e gore BRUT getiri.
    Bantlar sabittir, sonuca gore degistirilmez. Betimleyicidir: hukum vermez, esik secmek icin kullanilmaz."""
    from h_testleri import newey_west
    ilk, skorsuz = {}, 0
    for o in sorted((o for o in olaylar if o["sinyal"] in GIRIS_TURLERI), key=lambda o: str(o.get("zaman_utc"))):
        try:
            s = float(o.get("skor"))
        except (TypeError, ValueError):
            s = float("nan")
        if not math.isfinite(s):
            skorsuz += 1
            continue
        ilk.setdefault((o["sembol"], o["taban_gun"]), {**o, "skor": s})
    L, bant, iliski = list(ilk.values()), {}, {}
    for a, b in zip(SKOR_BANT, SKOR_BANT[1:]):
        g = [o for o in L if a <= o["skor"] < b]
        r = {"olay": len(g), "gun": len({o["taban_gun"] for o in g})}
        for h in (5, 10):
            v = [o[f"rel_T{h}"] for o in g if o.get(f"rel_T{h}") is not None]
            r[f"T{h}"] = {"n": len(v)} if not v else {"n": len(v), "ort": round(sum(v) / len(v), 2), "medyan": round(statistics.median(v), 2),
                                                     "isabet_pct": round(100 * sum(x > 0 for x in v) / len(v))}
        bant[f"{a}-{b}" if b <= 100 else f"{a}+"] = r
    for h in (5, 10):
        gunluk = []
        for gun in sorted({o["taban_gun"] for o in L}):
            v = [(o["skor"], o[f"rel_T{h}"]) for o in L if o["taban_gun"] == gun and o.get(f"rel_T{h}") is not None]
            if len(v) >= 5:
                k = pd.DataFrame(v).rank().corr().iat[0, 1]                 # Spearman (scipy gerektirmez)
                if k == k:
                    gunluk.append(k)
        iliski[f"T{h}"] = {"gun": len(gunluk), **(newey_west(gunluk, h) or {})}
    return {"olay": len(L), "skorsuz_alarm": skorsuz, "bant": bant, "gunluk_sira_iliskisi": iliski}


def skor_guvenli(olaylar):
    """Bilgi tablosundaki bir hata karneyi ve H14 resmi kaydini durdurmasin."""
    try:
        return skor_kalibrasyonu(olaylar)
    except Exception as e:                                             # noqa: BLE001
        print(f"::warning::skor kalibrasyonu hesaplanamadi: {type(e).__name__}: {e}")
        return None


def karne(olaylar):
    turler = sorted({o["sinyal"] for o in olaylar})
    sonuc = {}
    for tur in turler:
        alt = [o for o in olaylar if o["sinyal"] == tur]
        r = {"sinif": alt[0]["sinif"], "yon": alt[0]["yon"], "olay": len(alt),
             "sembol_sayisi": len({o["sembol"] for o in alt}),
             "ilk": min(o["taban_gun"] for o in alt), "son": max(o["taban_gun"] for o in alt)}
        for h in UFUK:
            r[f"mutlak_T{h}"] = ozetle(alt, f"T{h}", h)
            r[f"rel_T{h}"] = ozetle(alt, f"rel_T{h}", h)
            r[f"sek_rel_T{h}"] = ozetle(alt, f"sek_rel_T{h}", h)
            r[f"yon_T{h}"] = ozetle(alt, f"yon_T{h}", h)
            r[f"net_T{h}"] = ozetle(alt, f"net_T{h}", h)
            r[f"af_net_T{h}"] = ozetle(alt, f"af_net_T{h}", h)
        r["rejim_donem"] = {d: {f"net_T{h}": ozetle([o for o in alt if o["donem"] == d], f"net_T{h}", h) for h in TEST_UFUK}
                            for d in ("KRIZ_ONCESI", "KRIZ_SONRASI")}
        r["rejim_alani"] = {str(ra): ozetle([o for o in alt if str(o["rejim_alani"]) == str(ra)], "net_T3", 3)
                            for ra in sorted({str(o["rejim_alani"]) for o in alt})}
        # 11.11 (Denetim 1.4): relvol0 (sinyal barinin gecikmesiz degeri, V163.1+) varsa o kullanilir
        def _rv(o):
            return o["relvol0"] if o.get("relvol0") is not None else o.get("relvol")
        hacimli = [o for o in alt if _rv(o) is not None and _rv(o) >= 1]
        hacimsiz = [o for o in alt if _rv(o) is not None and _rv(o) < 1]
        r["hacim_kirilimi"] = {"relvol>=1": ozetle(hacimli, "net_T3", 3), "relvol<1": ozetle(hacimsiz, "net_T3", 3)}
        # 09.12 (paket99, Asama 2 H3): surum kirilimi (bilgi) - farkli Pine surumlerinin olaylari ayni turde karisiyor
        sk = defaultdict(list)
        for o in alt:
            sk[str(o.get("schemaVersion") or "bilinmiyor")[:6]].append(o)
        r["surum_kirilimi"] = {k: ozetle(v, "net_T3", 3) for k, v in sorted(sk.items()) if len(v) >= 5}
        kay = [o["giris_kaymasi_pct"] for o in alt if o.get("giris_kaymasi_pct") is not None]
        r["giris_kaymasi_ort_pct"] = round(sum(kay) / len(kay), 3) if kay else None
        sonuc[tur] = r

    # zincir: ayni sembol + ayni gun birden fazla tur
    gun_sembol = defaultdict(set)
    for o in olaylar:
        gun_sembol[(o["sembol"], o["taban_gun"])].add(o["sinyal"])
    for tur, r in sonuc.items():
        alt = [o for o in olaylar if o["sinyal"] == tur]
        r["zincir_orani_pct"] = round(100 * sum(len(gun_sembol[(o["sembol"], o["taban_gun"])]) > 1 for o in alt) / len(alt), 1)

    # coklu test + hukum
    p_net, p_yon = {}, {}
    for tur, r in sonuc.items():
        if r["yon"] == "BELIRSIZ":
            continue
        for h in TEST_UFUK:
            p_net[(tur, h)] = r[f"net_T{h}"].get("p")
            p_yon[(tur, h)] = r[f"yon_T{h}"].get("p")
    anl_net, anl_yon = bh(p_net), bh(p_yon)
    for tur, r in sonuc.items():
        r["bh_anlamli"] = {f"net_T{h}": anl_net.get((tur, h), False) for h in TEST_UFUK}
        r["bh_anlamli"].update({f"yon_T{h}": anl_yon.get((tur, h), False) for h in TEST_UFUK})
        r["hukum"], r["hukum_gerekce"] = hukum(r, anl_net, anl_yon, tur)
    return sonuc


def hukum(r, anl, anl_yon, tur):
    if r["yon"] == "BELIRSIZ":
        return "YON_TANIMSIZ", "YON tablosunda yok"
    n3 = r["net_T3"].get("n", 0)
    if n3 < MIN_N:
        return "YETERSIZ_ORNEK", f"olay {n3} < {MIN_N}"
    o3, o5 = r["net_T3"].get("ort"), r["net_T5"].get("ort")
    t3, t5 = r["net_T3"].get("t_kume"), r["net_T5"].get("t_kume")
    for h in TEST_UFUK:
        o, t = r[f"yon_T{h}"].get("ort"), r[f"yon_T{h}"].get("t_kume")
        if o is not None and o < 0 and t is not None and t < -1.96 and anl_yon.get((tur, h)):
            return "TERS", f"brut yon T+{h} {o} (t_kume {t}, BH anlamli) - yon yanlis"
    if o3 is None or o5 is None:
        return "YETERSIZ_ORNEK", "T+5 henuz olusmadi"
    if o3 > 0 and o5 > 0:
        anlamli = any(t is not None and t > 1.96 and anl.get((tur, h)) for h, t in ((3, t3), (5, t5)))
        rejim_ok = all((v["net_T3"].get("ort") or 0) > 0 for v in r["rejim_donem"].values()
                       if v["net_T3"].get("n", 0) >= REJIM_MIN_N)
        # 09.12 (paket99, Asama 2 bulgu K2): ARASTIRMA_CERCEVESI kural 3 (ufuk >= 10 islem gunu). KALITELI (-> AKSIYON) icin
        # net T+10 ortalamasi da > 0 olmali; T+10 yoksa ya da <= 0 ise en fazla ADAY. Test ufku (T+3/T+5) degismedi.
        o10 = (r.get("net_T10") or {}).get("ort")
        if anlamli and rejim_ok and (o10 is None or o10 <= 0):
            return "ADAY", f"net T+3 {o3}, T+5 {o5} anlamli; ama net T+10 {o10} (kural 3: >= 10 gun ufukta > 0 olmali)"
        if anlamli and rejim_ok:
            return "KALITELI", f"net T+3 {o3}, T+5 {o5}, T+10 {o10}; anlamli ve rejimlerde tutarli"
        return "ADAY", f"net T+3 {o3}, T+5 {o5}; " + ("anlamli degil" if not anlamli else "rejimlerde isaret tutarsiz")
    return "KENAR_YOK", f"net T+3 {o3} (t_kume {t3}), T+5 {o5} (t_kume {t5})"


def butunluk(alarmlar, islem_gunleri):
    ilk = min(s["_gun"] for s in alarmlar)
    son = max(s["_gun"] for s in alarmlar)
    gunluk = Counter(s["_gun"] for s in alarmlar if not haric_mi(s.get("sinyal")))
    ozet = Counter(s["_gun"] for s in alarmlar if s.get("sinyal") == "GUNLUK_OZET")
    # son gun tamamlanmamis olabilir (seans ici calisma) -> butunluk kontrolune girmez
    gunler = [g.date() for g in islem_gunleri if ilk <= g.date() < son]
    sayilar = [gunluk.get(g, 0) for g in gunler]
    med = statistics.median(sayilar) if sayilar else 0
    oz_med = statistics.median([ozet.get(g, 0) for g in gunler]) if gunler else 0
    eksik = [{"gun": str(g), "alarm": gunluk.get(g, 0), "gunluk_ozet": ozet.get(g, 0)}
             for g in gunler if gunluk.get(g, 0) < 0.5 * med or (oz_med and ozet.get(g, 0) < 0.8 * oz_med)]
    turler = Counter(s.get("sinyal") for s in alarmlar)
    return {
        "aralik": [str(ilk), str(son)], "islem_gunu": len(gunler),
        "gunluk_alarm_medyan": med, "gunluk_ozet_medyan": oz_med,
        "supheli_eksik_gunler": eksik,
        "alan_bosluk_orani_pct": {a: round(100 * sum(bos(s.get(a)) for s in alarmlar) / len(alarmlar), 1) for a in ALANLAR},
        "tanimsiz_sinyal_adlari": {k: v for k, v in turler.items() if k not in YON and k not in HARIC},
        "son_30_gunde_supheli": sum(1 for x in eksik if x["gun"] >= str(son - datetime.timedelta(days=30))),
        "schemaVersion": dict(Counter(s.get("schemaVersion", "?") for s in alarmlar)),
        "carrierLagBars": dict(Counter(str(s.get("carrierLagBars", "?")) for s in alarmlar)),
    }


# ---------------------------------------------------------------- rapor
# 16.11 (V163 incelemesi): AYNI GUN RASTGELE HISSE PLASEBOSU - betimleyici, HUKUM KURALLARINA GIRMEZ.
# Soru: bir turun olaylari, ayni gunlerde evrenden rastgele secilmis BASKA hisselerden daha iyi mi?
# Neden: 09-13.11'de SEKTOR_ROTASYONU T+3 +0,87 -> -2,14'e "dondu"; plasebo ortalamasi gercegin aynisiydi
# (p 0,51). Yani fark sinyalden degil, o gunlerin piyasa/sektor hareketinden geliyordu. Plasebosuz okunan
# her alt donem bu hataya acik. Tohum sabit: sonuc tekrar uretilebilir.
PLASEBO_SIM = int(os.environ.get("PLASEBO_SIM", "2000"))
PLASEBO_MIN_GUN = 20          # bundan az farkli gunde "HUKUM YOK" yazilir
V163_BASLANGIC = "2026-11-09"


def plasebo(olaylar, fiyatlar, xu, filtre=None, ufuklar=(1, 3), tohum=20261116):
    import numpy as np
    rng = np.random.default_rng(tohum)
    gunler = list(xu.index)
    poz = {str(g.date()): i for i, g in enumerate(gunler)}
    evren = sorted(fiyatlar)
    onbellek = {}

    def rel(kod, g0s, h):
        k = (kod, g0s, h)
        if k not in onbellek:
            i = poz.get(g0s)
            v = None
            if i is not None and i + h < len(gunler):
                g0, g1 = gunler[i], gunler[i + h]
                df = fiyatlar[kod]
                try:
                    a, b = float(df.at[g0, "Close"]), float(df.at[g1, "Close"])
                    xa, xb = float(xu.at[g0, "Close"]), float(xu.at[g1, "Close"])
                    if a and b and xa and xb:
                        v = ((b / a - 1) - (xb / xa - 1)) * 100
                except KeyError:
                    pass
            onbellek[k] = v
        return onbellek[k]

    out = {}
    for tur in sorted({o["sinyal"] for o in olaylar}):
        for h in ufuklar:
            alt = [o for o in olaylar if o["sinyal"] == tur and o.get(f"yon_T{h}") is not None
                   and o["yon"] in ("YUKARI", "ASAGI") and (filtre is None or filtre(o))]
            if len(alt) < 5:
                continue
            isaret = 1 if alt[0]["yon"] == "YUKARI" else -1
            gercek = sum(o[f"yon_T{h}"] for o in alt) / len(alt)
            adaylar = [[k for k in evren if k != o["sembol"] and rel(k, o["taban_gun"], h) is not None] for o in alt]
            if any(not a for a in adaylar):
                continue
            sims = np.empty(PLASEBO_SIM)
            for j in range(PLASEBO_SIM):
                sims[j] = np.mean([isaret * rel(a[rng.integers(len(a))], o["taban_gun"], h) for a, o in zip(adaylar, alt)])
            gun = len({o["taban_gun"] for o in alt})
            out.setdefault(tur, {})[f"T{h}"] = {
                "olay": len(alt), "farkli_gun": gun, "gercek_yon_ort": round(gercek, 3),
                "plasebo_ort": round(float(sims.mean()), 3), "fark": round(gercek - float(sims.mean()), 3),
                "p_tek_yonlu": round(float((sims >= gercek).mean()), 3),
                "durum": "HUKUM YOK (<%d gun)" % PLASEBO_MIN_GUN if gun < PLASEBO_MIN_GUN else "OLCULEBILIR"}
    return out


# 16.11 H14 HAFTALIK ARA BAKIS (ON_KAYIT_H14.md, grup-ardisik tasarim).
# Her hafta bir RESMI bakis (Cuma/Cumartesi kosumu, ISO hafta basina bir kez data/h14/ara_bakis.json'a eklenir).
# Erken karar esikleri, tekrarli bakisin yanilma riskini sinirlamak icin SIKI tutulur:
#   ERKEN_GECTI  : >= 10 farkli gun, ort > 0, kumelenmis t > 2.6 ve plasebo p < 0.01
#   ERKEN_DURDUR : >= 10 farkli gun, ort < 0, kumelenmis t < -2.6 ve plasebo p > 0.99 (rastgeleden belirgin KOTU)
#   aksi halde   : DEVAM (bir sonraki hafta yeniden bakilir)
H14_GIRIS = ["P1_KALITELI_AL", "P1_AL", "P2_ERKEN_AL", "P2_DIP_DONUS", "P2_DESTEK_DONUS", "P2_ADAY", "P3_SKOR_AL"]
H14_CIKIS = ["ACIL_CIK", "POZ_AZALT", "IC_STOP"]
H14_MIN_GUN, H14_T, H14_P = 10, 2.6, 0.01


def t_dagilim_p(t, df):
    """09.12 (paket99): Student t (df serbestlik) icin tek yonlu ust kuyruk p = P(T > |t|). Az kumede (G ~ 11) normal kritik
    degerler fazla iyimserdir (t(10) %5 iki yonlu ~ 2,23; %1 tek yonlu ~ 2,76). Sayisal integral; scipy gerekmez."""
    import math
    if df is None or df < 1 or t is None:
        return None
    x = abs(float(t))
    c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
    f = lambda u: c * (1 + u * u / df) ** (-(df + 1) / 2)          # noqa: E731
    n, ust = 4000, x + 200.0
    h = (ust - x) / n
    toplam = f(x) + f(ust) + sum((4 if i % 2 else 2) * f(x + i * h) for i in range(1, n))
    return round(min(0.5, max(0.0, toplam * h / 3)), 4)


def h14_ara_bakis(olaylar, fiyatlar, xu, sim=2000):
    import numpy as np
    v163 = [o for o in olaylar if str(o.get("schemaVersion") or "").startswith("v163") and o["taban_gun"] >= V163_BASLANGIC]

    def grup_plasebo(turler, alan):
        # turleri tek grup gibi ele almak icin gecici ortak etiket
        alt = [dict(o, sinyal="GRUP") for o in v163 if o["sinyal"] in turler and o.get(alan) is not None]
        if not alt:
            return None, alt
        h = int(alan[-1])
        # plasebo() tek yonlu gruplar ister; giris grubu YUKARI, cikis grubu ASAGI -> ayni yon garantili
        pv = plasebo(alt, fiyatlar, xu, ufuklar=(h,), tohum=20261116)
        return (pv.get("GRUP") or {}).get(f"T{h}"), alt

    def karar(ozet, pv, gun):
        if ozet is None or pv is None or gun < H14_MIN_GUN or ozet.get("t") is None:
            return "DEVAM (%d/%d gun)" % (gun, H14_MIN_GUN)
        if ozet["ort"] > 0 and ozet["t"] > H14_T and pv["p_tek_yonlu"] < H14_P:
            return "ERKEN_GECTI"
        if ozet["ort"] < 0 and ozet["t"] < -H14_T and pv["p_tek_yonlu"] > 1 - H14_P:
            return "ERKEN_DURDUR"
        return "DEVAM"

    sonuc = {}
    for ad, turler, alan in (("H14a_giris_netT3", H14_GIRIS, "net_T3"), ("H14c_cikis_yonT3", H14_CIKIS, "yon_T3")):
        pv, alt = grup_plasebo(turler, alan)
        oz = kumelenmis([o[alan] for o in alt], [o["taban_gun"] for o in alt]) if len(alt) >= 2 else None
        gun = len({o["taban_gun"] for o in alt})
        sonuc[ad] = {"olay": len(alt), "farkli_gun": gun,
                     "ort": None if oz is None else round(oz["ort"], 3), "t_kume": None if not oz or oz["t"] is None else round(oz["t"], 2),
                     "plasebo_ort": None if pv is None else pv["plasebo_ort"], "plasebo_p": None if pv is None else pv["p_tek_yonlu"],
                     "durum": karar(oz, pv, gun),
                     # 09.12 (paket99, Asama 2 H1): kume sayisi G ve t(G-1) ile tek yonlu p - BILGI, karar kurali degismez.
                     "G": None if oz is None else oz.get("G"),
                     "p_t_G1_tek_yonlu": None if not oz or oz.get("t") is None or not oz.get("G") else t_dagilim_p(oz["t"], oz["G"] - 1)}
    # H14b: ayni gunlerde P3_SKOR_AL - P3_HACIM_BEKLE farki, gun ici etiket permutasyonu
    a = [o for o in v163 if o["sinyal"] in ("P3_SKOR_AL", "P3_HACIM_BEKLE") and o.get("yon_T3") is not None]
    gunler = sorted({o["taban_gun"] for o in a if o["sinyal"] == "P3_SKOR_AL"} & {o["taban_gun"] for o in a if o["sinyal"] == "P3_HACIM_BEKLE"})
    a = [o for o in a if o["taban_gun"] in gunler]
    if len(gunler) >= 2:
        def fark(etiket):
            x = [o["yon_T3"] for o, e in zip(a, etiket) if e]
            y = [o["yon_T3"] for o, e in zip(a, etiket) if not e]
            return (sum(x) / len(x) - sum(y) / len(y)) if x and y else 0.0
        gercek_et = [o["sinyal"] == "P3_SKOR_AL" for o in a]
        g = fark(gercek_et)
        rng = np.random.default_rng(20261116)
        idx = defaultdict(list)
        for i, o in enumerate(a):
            idx[o["taban_gun"]].append(i)
        say = 0
        for _ in range(sim):
            et = list(gercek_et)
            for ii in idx.values():
                v = [gercek_et[i] for i in ii]
                rng.shuffle(v)
                for i, e in zip(ii, v):
                    et[i] = e
            say += fark(et) >= g
        p = say / sim
        durum = ("DEVAM (%d/%d gun)" % (len(gunler), H14_MIN_GUN) if len(gunler) < H14_MIN_GUN else
                 "ERKEN_GECTI" if g > 0 and p < H14_P else "ERKEN_DURDUR" if g < 0 and p > 1 - H14_P else "DEVAM")
        sonuc["H14b_hacim_tetigi"] = {"olay": len(a), "farkli_gun": len(gunler), "fark_yonT3": round(g, 3), "perm_p": round(p, 3), "durum": durum}
    else:
        sonuc["H14b_hacim_tetigi"] = {"olay": len(a), "farkli_gun": len(gunler), "durum": "DEVAM (%d/%d gun)" % (len(gunler), H14_MIN_GUN)}
    return sonuc


def h14_resmi_kayit(sonuc):
    """Cuma/Cumartesi kosumunda ISO hafta basina BIR resmi bakis kaydi (sonradan degistirilmez)."""
    simdi = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3)))
    # 14.12 (paket129; kurul W50 K5): resmi bakis Cuma SEANS SONRASI (19:00 TR ve sonrasi; hafta ici karne 19:40 TR) ya da
    # Cumartesi. W47-W50 kayitlari Cuma 01:49 / 03:49 / 19:41 / 11:14'te alinmisti; Cuma seansini kimi icerdi kimi icermedi.
    if not ((simdi.weekday() == 4 and simdi.hour >= 19) or simdi.weekday() == 5):
        return None
    hafta = "%d-W%02d" % simdi.isocalendar()[:2]
    yol = "data/h14/ara_bakis.json"
    os.makedirs("data/h14", exist_ok=True)
    d = json.load(open(yol, encoding="utf-8")) if os.path.exists(yol) else {"on_kayit": "ON_KAYIT_H14.md", "bakislar": []}
    if any(b["hafta"] == hafta for b in d["bakislar"]):
        return hafta
    d["bakislar"].append({"hafta": hafta, "zaman_tr": simdi.strftime("%Y-%m-%d %H:%M"), "sonuc": sonuc})
    json.dump(d, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return hafta


def md_rapor(out):
    L = ["# Alarm Karnesi", "",
         f"Uretim: {out['uretim_utc'][:16]} UTC | maliyet {MALIYET_PCT}% (gidis-donus) | kriz esigi {KRIZ} | "
         f"BH q={BH_Q} | MIN_N={MIN_N}", "",
         "Salt olcum, tavsiye degildir. Net = yon-ayarli XU100-goreli getiri (YUKARI turlerde maliyet dusulu). "
         "t_kume = gun/hafta kumelenmis t; t_naif yalniz karsilastirma icindir.", "",
         "## Tur karnesi (net, XU100'e gore)", "",
         "| Tur | Sinif | Yon | Olay | Brut yon T+3 (t_kume) | Net T+1 | Net T+3 (t_kume / t_naif) | Alarm fiyatindan net T+3 (t_kume) | Net T+5 (t_kume) | Net T+10 | Isabet T+3 | Sektore gore T+3 (ham: hisse - sektor) | Hukum |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    sira = {"KALITELI": 0, "ADAY": 1, "KENAR_YOK": 2, "TERS": 3, "YETERSIZ_ORNEK": 4, "YON_TANIMSIZ": 5}
    for tur, r in sorted(out["turler"].items(), key=lambda kv: (sira.get(kv[1]["hukum"], 9), -kv[1]["olay"])):
        g = lambda k, a="ort": r[k].get(a)
        L.append(f"| {tur} | {r['sinif']} | {r['yon']} | {r['olay']} | {g('yon_T3')} ({g('yon_T3','t_kume')}) | {g('net_T1')} | "
                 f"{g('net_T3')} ({g('net_T3','t_kume')} / {g('net_T3','t_naif')}) | {g('af_net_T3')} ({g('af_net_T3','t_kume')}) | "
                 f"{g('net_T5')} ({g('net_T5','t_kume')}) | "
                 f"{g('net_T10')} | {g('net_T3','isabet_pct')} | {g('sek_rel_T3')} | **{r['hukum']}** |")
    # 07.12 (paket83): cikis turleri uc kiyas olcutuyle (YON-AYARLI; + = cikis dogru, dusus/goreli kayip onlendi). Betimleyici.
    # Portfoy modellerinde (P3, P5-P8) cikistan sonra para nakitte bekler -> ilgili olcut MUTLAK (nakit getirisi ayrica eklenir).
    cik = [(t, r) for t, r in out["turler"].items() if r["yon"] == "ASAGI"]
    if cik:
        L += ["", "## Cikis turleri: uc kiyas olcutu (T+3, yon-ayarli; + = cikis dogru)", "",
              "| Tur | Olay | Mutlak (t_kume) | XU100'e gore (t_kume) | Sektore gore (t_kume) |", "|---|---|---|---|---|"]
        for tur, r in sorted(cik, key=lambda kv: -kv[1]["olay"]):
            def y(k, r=r):
                v, t = r.get(k, {}).get("ort"), r.get(k, {}).get("t_kume")
                return "-" if v is None else f"{round(-v, 3)} ({None if t is None else round(-t, 2)})"
            L.append(f"| {tur} | {r['olay']} | {y('mutlak_T3')} | {y('rel_T3')} | {y('sek_rel_T3')} |")
        L += ["", "Mutlak olcute o 3 gunun nakit getirisi eklenmez (politika faizi / 365 x takvim gunu kadar cikis lehine)."]
    L += ["", "## Rejim kirilimi (net T+3)", "", "| Tur | Kriz oncesi n / ort | Kriz sonrasi n / ort | relvol>=1 n / ort | relvol<1 n / ort | Zincir % |",
          "|---|---|---|---|---|---|"]
    for tur, r in out["turler"].items():
        a, b = r["rejim_donem"]["KRIZ_ONCESI"]["net_T3"], r["rejim_donem"]["KRIZ_SONRASI"]["net_T3"]
        c, d = r["hacim_kirilimi"]["relvol>=1"], r["hacim_kirilimi"]["relvol<1"]
        L.append(f"| {tur} | {a.get('n')} / {a.get('ort')} | {b.get('n')} / {b.get('ort')} | {c.get('n')} / {c.get('ort')} | "
                 f"{d.get('n')} / {d.get('ort')} | {r['zincir_orani_pct']} |")
    if out.get("h14_ara_bakis"):
        H = out["h14_ara_bakis"]
        L += ["", "## H14 haftalik ara bakis (V163, ON_KAYIT_H14.md)", "",
              f"Erken karar: en az {H14_MIN_GUN} farkli gun, kumelenmis |t| > {H14_T} ve plasebo p < {H14_P} (ya da > {1 - H14_P}). "
              "Gunluk deger bilgi icindir; RESMI bakis haftada bir (Cuma/Cumartesi) data/h14/ara_bakis.json'a yazilir."
              + (f" Bu hafta ({H['resmi_kayit_haftasi']}) resmi bakis kaydedildi." if H.get("resmi_kayit_haftasi") else ""), "",
              "| Iddia | Olay | Gun | Ort / fark % | t / perm p | Plasebo ort % | Plasebo p | Durum |", "|---|---|---|---|---|---|---|---|"]
        for ad, v in H["sonuc"].items():
            L.append(f"| {ad} | {v.get('olay')} | {v.get('farkli_gun')} | {v.get('ort', v.get('fark_yonT3'))} | {v.get('t_kume', v.get('perm_p'))} | "
                     f"{v.get('plasebo_ort', '-')} | {v.get('plasebo_p', '-')} | **{v['durum']}** |")
    if out.get("plasebo"):
        P = out["plasebo"]
        L += ["", "## Plasebo karsilastirmasi (ayni gun, rastgele baska hisse)", "",
              "Soru: tur, ayni gunlerde evrenden rastgele secilen baska hisselerden daha iyi mi? Gercek ile plasebo yakinsa "
              "sonuc sinyalden degil o gunlerin piyasa/sektor hareketinden gelir. p = plasebonun gercege esit ya da daha iyi "
              f"cikma orani (kucuk = sinyal lehine). {P['tanim']}. Betimleyicidir; hukum kurallarina girmez. "
              f"{PLASEBO_MIN_GUN} farkli gunden azsa yorumlanmaz."]
        for baslik, anahtar in ((f"Tum donem", "tum_donem"), (f"V163 sonrasi ({P['v163_baslangic']}+)", "v163_sonrasi")):
            L += ["", f"### {baslik}", "", "| Tur | Ufuk | Olay | Gun | Gercek yon ort % | Plasebo ort % | Fark | p | Durum |", "|---|---|---|---|---|---|---|---|---|"]
            for tur, ufk in sorted(P[anahtar].items()):
                for h, v in ufk.items():
                    L.append(f"| {tur} | {h} | {v['olay']} | {v['farkli_gun']} | {v['gercek_yon_ort']} | {v['plasebo_ort']} | {v['fark']} | {v['p_tek_yonlu']} | {v['durum']} |")
    if out.get("tam_gun_duyarliligi"):
        L += ["", "## Tam gunler duyarliligi (net T+3)", "",
              "Supheli eksik gunlerde taban alan olaylar cikarilinca sonuc degisiyor mu? Betimleyicidir; hukum kurallarina girmez. "
              "Isaret degisiyorsa ya da t belirgin kayiyorsa o turun hukmu eksik veriden etkileniyor olabilir.", "",
              "| Tur | Olay (tum / tam gun) | Net T+3 tum (t_kume) | Net T+3 tam gun (t_kume) | Brut yon T+3 tam gun (t_kume) | Isaret |", "|---|---|---|---|---|---|"]
        for tur, d in out["tam_gun_duyarliligi"].items():
            a, b, c = d["net_T3_tum"], d["net_T3_tam_gun"], d["yon_T3_tam_gun"]
            isaret = "-" if a.get("ort") is None or b.get("ort") is None else ("AYNI" if (a["ort"] > 0) == (b["ort"] > 0) else "**DEGISTI**")
            L.append(f"| {tur} | {d['olay_tum']} / {d['olay_tam_gun']} | {a.get('ort')} ({a.get('t_kume')}) | {b.get('ort')} ({b.get('t_kume')}) | "
                     f"{c.get('ort')} ({c.get('t_kume')}) | {isaret} |")
    for baslik, anahtar, notu in [
            ("Seans kirilimi", "seans_kirilimi", "Alarm alis saatine gore; tum gecmis alarmlar."),
            ("Faktor kirilimi", "faktor_kirilimi", "Sinyal barinda baskin skor bileseni; yalniz V163.1 (10.11.2026+) alarmlari tasir.")]:
        L += ["", f"## {baslik} (giris adayi turleri havuzlu, net T+3 / T+5)", "", notu + " Betimleyicidir, hukum vermez.", "",
              "| Dilim | Olay | Sembol | Net T+3 ort (t_kume) | Isabet T+3 | Net T+5 ort (t_kume) |", "|---|---|---|---|---|---|"]
        for k, r in out.get(anahtar, {}).items():
            a, b = r["net_T3"], r["net_T5"]
            L.append(f"| {k} | {r['olay']} | {r['sembol']} | {a.get('ort')} ({a.get('t_kume')}) | {a.get('isabet_pct')} | {b.get('ort')} ({b.get('t_kume')}) |")
    sk = out.get("skor_kalibrasyonu")
    if sk:
        L += ["", "## Skor kalibrasyonu (hisse-gun basina ilk giris alarmi, XU100'e gore, maliyet oncesi %)", "",
              "Skor yukseldikce sonuc iyilesmiyorsa skor yalniz gorsel bir puandir. Betimleyicidir, hukum vermez; esik secmek icin kullanilmaz.", "",
              "| Skor | Alarm | Gun | T+5 ort | T+5 medyan | T+5 isabet % | T+10 ort | T+10 medyan | T+10 isabet % |", "|---|---|---|---|---|---|---|---|---|"]
        for k, r in sk["bant"].items():
            a, b = r["T5"], r["T10"]
            L.append(f"| {k} | {r['olay']} | {r['gun']} | {a.get('ort')} | {a.get('medyan')} | {a.get('isabet_pct')} | {b.get('ort')} | {b.get('medyan')} | {b.get('isabet_pct')} |")
        for h, v in sk["gunluk_sira_iliskisi"].items():
            L.append(f"{chr(10) if h == 'T5' else ''}- Gun ici skor-getiri sira iliskisi {h}: {v.get('ort')} (t {v.get('t')}, {v['gun']} gun; 0 = iliski yok, 1 = tam)")
    hko = out.get("hak_kullanimi")
    if hko:
        L += ["", "## Hak kullanimi bayragi (temettu/bedelsiz gunu; kurul W50 K3)", "",
              "Fiyatlar temettu duzeltmesiz (XU100 fiyat endeksiyle tutarli); hak kullanim gunu hissede sahte dusus gosterir. "
              "Betimleyicidir: hukum kurallarina ve H14 resmi kaydina girmez. Kaynak: " + hko["kaynak"] + ".", "",
              f"- Bayrakli olay (T+10 penceresinde): {hko['bayrakli_olay']}; V163 olaylarindan T+3 penceresinde: {hko['bayrakli_v163_T3']}",
              "- Son bayraklilar: " + (", ".join(f"{x['sembol']} {x['sinyal']} {x['taban_gun']} (hk {x['hk_tarih']}, +{x['hk_ofset']})"
                                                for x in hko["son_10"]) or "yok"), "",
              "| Tur | Olay / T+3 bayrakli | Net T+3 tum (t_kume) | Net T+3 bayraksiz (t_kume) |", "|---|---|---|---|"]
        for tur, d in hko["tur_duyarliligi"].items():
            a_, b_ = d["net_T3_tum"], d["net_T3_bayraksiz"]
            L.append(f"| {tur} | {d['olay_tum']} / {d['bayrakli_T3']} | {a_.get('ort')} ({a_.get('t_kume')}) | {b_.get('ort')} ({b_.get('t_kume')}) |")
    v = out["veri_butunlugu"]
    L += ["", "## Veri butunlugu", "",
          f"- Aralik {v['aralik'][0]} - {v['aralik'][1]}, {v['islem_gunu']} islem gunu; gunluk alarm medyani {v['gunluk_alarm_medyan']}, "
          f"GUNLUK_OZET medyani {v['gunluk_ozet_medyan']}.",
          f"- Ham kayit {out['kaynak_ozet']['ham']}, eventId tekrari {out['kaynak_ozet']['tekrar']}, tekil {out['kaynak_ozet']['tekil']}.",
          f"- Supheli eksik gun (alarm < medyanin yarisi ya da GUNLUK_OZET < medyanin %80'i): toplam {len(v['supheli_eksik_gunler'])}, "
          f"son 30 gunde {v['son_30_gunde_supheli']}. En yeni 15 (alarm/ozet): "
          + ", ".join(f"{x['gun']} ({x['alarm']}/{x['gunluk_ozet']})" for x in v["supheli_eksik_gunler"][::-1][:15]),
          "- Tamamen bos alanlar: " + (", ".join(k for k, x in v["alan_bosluk_orani_pct"].items() if x >= 99) or "yok"),
          f"- Tanimsiz sinyal adlari: {v['tanimsiz_sinyal_adlari'] or 'yok'}",
          f"- Fiyat uyusmazligi (alarm fiyati Yahoo gun araliginin %1 disinda): {len(out['fiyat_uyusmazligi'])}",
          f"- Fiyati cekilemeyen: {out['fiyat_hatalari'] or 'yok'}; bedelsiz duzeltmesi: {out['bolunme_olaylari'] or 'yok'}"]
    L += ["", "## Hukum kurallari (on kayit)", "",
          f"KALITELI: net T+3 ve T+5 > 0, en az birinde t_kume > 1.96 ve BH-anlamli, ornegi >= {REJIM_MIN_N} olan her donemde net T+3 > 0. "
          "TERS: BRUT yon T+3 ya da T+5 < 0, t_kume < -1.96 ve BH-anlamli (maliyetten bagimsiz: yon yanlis). ADAY: ikisi de > 0 ama anlamli/tutarli degil. "
          f"KENAR_YOK: digerleri. YETERSIZ_ORNEK: olay < {MIN_N}. KENAR_YOK zarar kaniti degildir."]
    return "\n".join(L) + "\n"


def main():
    alarmlar, kaynak, tekrar = alarmlari_oku()
    semboller = sorted({s["sembol"] for s in alarmlar if s.get("sembol") in SEKTOR})
    bas = min(s["_gun"] for s in alarmlar) - datetime.timedelta(days=10)
    xu, _ = fiyat_cek("XU100", bas)
    fiyatlar, hatalar, bolunme = {}, {}, {}
    for k in semboller:
        try:
            df, olay = fiyat_cek(k, bas)
            if len(df) < 5:
                raise ValueError("az veri")
            fiyatlar[k] = df
            if olay:
                bolunme[k] = olay
        except Exception as e:
            hatalar[k] = str(e)[:120]
    try:
        from hak_kullanimi import hak_kullanim_gunleri
        hk = hak_kullanim_gunleri()
    except Exception as e:                                             # noqa: BLE001
        print("UYARI: hak kullanimi gunleri okunamadi:", e)
        hk = {}
    olaylar, uyusmazlik = olaylari_kur(alarmlar, fiyatlar, xu, hk)
    turler = karne(olaylar)
    plasebo_tum = plasebo(olaylar, fiyatlar, xu)
    plasebo_v163 = plasebo(olaylar, fiyatlar, xu, filtre=lambda o: o["taban_gun"] >= V163_BASLANGIC)
    h14 = h14_ara_bakis(olaylar, fiyatlar, xu)
    h14_hafta = h14_resmi_kayit(h14)
    # 11.11 (Denetim 1.4): TAM GUNLER DUYARLILIGI - betimleyici, HUKUM KURALLARINA GIRMEZ.
    # Supheli eksik gunlerde (butunluk()) taban alan olaylar cikarilinca ortalama ne oluyor?
    vb = butunluk(alarmlar, xu.index)
    eksik_gun = {x["gun"] for x in vb["supheli_eksik_gunler"]}
    duyarlilik = {}
    for tur in turler:
        alt = [o for o in olaylar if o["sinyal"] == tur]
        tam = [o for o in alt if o["taban_gun"] not in eksik_gun]
        duyarlilik[tur] = {"olay_tum": len(alt), "olay_tam_gun": len(tam),
                           "net_T3_tum": ozetle(alt, "net_T3", 3), "net_T3_tam_gun": ozetle(tam, "net_T3", 3),
                           "yon_T3_tam_gun": ozetle(tam, "yon_T3", 3)}
    # 14.12 (paket129; kurul W50 K3): HAK KULLANIMI DUYARLILIGI - betimleyici, HUKUM KURALLARINA ve H14 resmi kaydina GIRMEZ.
    # T+3 penceresinde (ofset <= 3) hak kullanim gunu olan olaylar cikarilinca tur ortalamasi ne oluyor?
    hk_duy = {}
    for tur in turler:
        alt = [o for o in olaylar if o["sinyal"] == tur]
        temiz = [o for o in alt if not (o.get("hk_ofset") is not None and o["hk_ofset"] <= 3)]
        if len(temiz) != len(alt):
            hk_duy[tur] = {"olay_tum": len(alt), "bayrakli_T3": len(alt) - len(temiz),
                           "net_T3_tum": ozetle(alt, "net_T3", 3), "net_T3_bayraksiz": ozetle(temiz, "net_T3", 3)}
    v163 = [o for o in olaylar if str(o.get("schemaVersion") or "").startswith("v163") and o["taban_gun"] >= V163_BASLANGIC]
    try:                                                               # 21.12 (paket184; kurul K2): kapsam disi gunler sayilir
        from hak_kullanimi import kapsam
        hk_gunler, hk_son = kapsam()
    except Exception:                                                  # noqa: BLE001
        hk_gunler, hk_son = set(), None
    kapsam_disi = sorted({o["taban_gun"] for o in olaylar if o.get("taban_gun") and o["taban_gun"] >= "2026-12-17"
                          and o["taban_gun"] not in hk_gunler})
    hk_ozet = {"kaynak": "data/arsiv/kap (17.12'ye kadar) + data/kap_liste/arsiv (istege bagli KAP listesi) + data/hak_yahoo.json (17.12 sonrasi, ikincil) - Borsa Istanbul "
                         "'Hak Kullanimi' bildirimleri; bildirim gunu = hak kullanim gunu",
               "kapsam_son_gun": hk_son,
               "kapsam_disi_olay_gunleri": kapsam_disi,
               "kapsam_notu": "KAP listesi ya da Yahoo okumasi olmayan gunlerde 'hak kullanimi yok' denemez; bedelli artirim Yahoo'da gorunmeyebilir; bu gunlerin olaylari bayraksiz gorunebilir.",
               "bayrakli_olay": sum(1 for o in olaylar if o.get("hk_tarih")),
               "bayrakli_v163_T3": sum(1 for o in v163 if o.get("hk_ofset") is not None and o["hk_ofset"] <= 3),
               "son_10": [{k: o.get(k) for k in ("sembol", "sinyal", "taban_gun", "hk_tarih", "hk_ofset", "net_T1", "net_T3")}
                          for o in sorted((o for o in olaylar if o.get("hk_tarih")), key=lambda o: o["taban_gun"])[-10:]],
               "tur_duyarliligi": hk_duy}
    out = {"uretim_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "surum": "v1",
           "hak_kullanimi": hk_ozet,
           "parametreler": {"MALIYET_PCT": MALIYET_PCT, "KRIZ_ONCESI": KRIZ, "MIN_N": MIN_N, "REJIM_MIN_N": REJIM_MIN_N,
                            "BH_Q": BH_Q, "BOOT_B": BOOT_B, "UFUK": UFUK, "YON": YON},
           "kaynak_ozet": {"dosya": kaynak, "ham": sum(kaynak.values()), "tekrar": tekrar, "tekil": len(alarmlar)},
           "xu100_son_gun": str(xu.index[-1].date()),
           "turler": turler, "veri_butunlugu": vb, "tam_gun_duyarliligi": duyarlilik,
           "plasebo": {"tanim": "ayni gun, evrenden rastgele BASKA hisse, ayni yon ve ufuk; %d simulasyon, tohum sabit" % PLASEBO_SIM,
                       "tum_donem": plasebo_tum, "v163_sonrasi": plasebo_v163, "v163_baslangic": V163_BASLANGIC},
           "h14_ara_bakis": {"sonuc": h14, "resmi_kayit_haftasi": h14_hafta},
           "seans_kirilimi": kirilim(olaylar, "seans"), "faktor_kirilimi": kirilim(olaylar, "faktor"),
           "skor_kalibrasyonu": skor_guvenli(olaylar),
           "fiyat_uyusmazligi": uyusmazlik, "fiyat_hatalari": hatalar, "bolunme_olaylari": bolunme,
           "taban_fiyati_olmayan_gun_alarmlari": ATLANAN_TABAN,
           "notlar": ["P2_ADAY CHANGELOG'da ISLEM, sinyal_arsiv_gunluk.py'de IZLEME siniflanmis; burada ISLEM.",
                      "P4_HAZIRLIK ve SEKTOR_ROTASYONU icin yon YUKARI varsayimdir.",
                      "11.11: P2_DESTEK_DONUS, P3_HACIM_BEKLE, EKLEME_ADAYI, TASIMA (YUKARI) ve KAR_KORU (ASAGI) yonleri varsayimdir.",
                      "T+5/T+10 kume = ISO hafta (ust uste binen pencereler); yine de tutucu bir yaklasiktir.",
                      "Tek fiyat kaynagi Yahoo; seans ici giris modellenmez (taban = alarm gunu kapanisi)."]}
    os.makedirs("data", exist_ok=True)
    json.dump(out, open("data/alarm_karne.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    open("data/alarm_karne.md", "w", encoding="utf-8").write(md_rapor(out))
    pd.DataFrame(olaylar).to_csv("data/alarm_karne_olaylar.csv", index=False)
    print(f"{len(alarmlar)} tekil alarm, {len(olaylar)} olay, {len(turler)} tur")
    for tur, r in turler.items():
        print(f"{tur:18s} olay {r['olay']:4d}  netT3 {r['net_T3'].get('ort')}  t_kume {r['net_T3'].get('t_kume')}  "
              f"t_naif {r['net_T3'].get('t_naif')}  -> {r['hukum']}")


if __name__ == "__main__":
    main()
