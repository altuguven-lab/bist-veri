#!/usr/bin/env python3
"""
S1 - YABANCI AKIMI ADAYLARI (10.12.2026, paket109). ON KAYIT: ON_KAYIT_S1_YABANCI.md (ONAYLANDI degilse calismaz).
ADAY ailesi (yuva 3, kural 7 09.12 istisnasi): tarihsel en fazla TARIHSEL_TEYIT, gecerse yalniz golge. TAVSIYE DEGILDIR.

Kollar (parametreler ON KAYITTA sabit):
  S1A  aylik: Borsa Istanbul'un KAP'a yukledigi "Yabanci Yatirimci Islemleri" PDF'i (pay bazinda alis/satis ABD$).
       Skor = (alis$ - satis$) / (alis$ + satis$). Giris: KAP yayim gununden SONRAKI ilk seans kapanisi.
       Evren: giris gunu ceyreginin gercek BIST 100 uyeleri; yabanci brut islemi evrenin alt %10'unda olanlar dislanir.
       Q5 (en yuksek %20) - evren esit agirlik - %0,25. h=10 birincil, h=20 ikincil. Ek kol: Q5 ve veri ayi getirisi <= medyan.
  S1H  haftalik: TCMB EVDS TP.MKNETHAR.M7 (yurt disi yerlesiklerin haftalik hisse net alimi, toplam; yayim gecikmesi 8 gun).
       Her pay icin akim duyarliligi beta: haftalik (pay - evren EW) getirisi ~ z(akim), son 104 hafta, yalniz bilinen haftalar.
       Her 10 seansta bir: bilinen son akim z > +0,5 ise beta Q5, z < -0,5 ise beta Q1 alinir; arada pozisyon yok. h=10, %0,25.
Kontroller: plasebo (S1A: skorlar aylar arasinda karistirilir, 100 permutasyon; S1H: akim serisi dairesel kaydirilir, 50 kaydirma;
  her biri tam yeniden hesap, tohum 20261210)
  ve eslesmis kontrol (ayni sektor, en yakin 21g getiri + 63g oynaklik). Nakit: EVDS TP.APIFON4 (bilgi).
VERI POLITIKASI (10.12): BIST telif metni yazili izin olmadan "kopya edilemez, uygulamaya konulamaz, dagitilamaz". Bu nedenle
  ham PDF diske/depoya YAZILMAZ (yalniz bellekte ayristirilir); pay bazinda deger, secilen pay listesi ve skor DEPOYA YAZILMAZ.
  Depoya yalniz toplu istatistik (donem ortalamasi, t, plasebo p, hukum) ve donem bazinda tek sayi (portfoy fazla getirisi) yazilir.
  Altug BIST'ten yazili izin alirsa ya da depo ozele alinirsa S1_PAY_YAZ=1 ile pay bazinda cikti acilir.
Tarihsel kesif BIR KEZ yapilir (data/s1_yabanci/tarihsel.json varsa tekrar edilmez). Ileri donem: ON KAYIT onay tarihinden sonraki yayimlar.
"""
import datetime as dt
import io
import json
import os
import re
import sys
import time

import numpy as np
import pandas as pd

import endeks_kap_topla as ekt
from sagkalim_pit_duyarlilik import fiyatlar, uyelik_maskesi, yeni_kod_haritasi

ON_KAYIT = "ON_KAYIT_S1_YABANCI.md"
UYELIK = "data/arsiv/endeks_uyelik_geri/bist100.json"
HARITA = "data/arsiv/endeks_agirlik/sektor_resmi/harita.json"
KAP_LISTE = "data/endeks_kap/liste.json"
CIKTI = "data/s1_yabanci"
KONU = "Yabancı Yatırımcı İşlemleri"
MALIYET = 0.25
H_BIRINCIL, H_IKINCIL = 10, 20
DILIM, BRUT_ALT = 0.20, 0.10
HAFTA_BETA, Z_ESIK, AKIM_GECIKME = 104, 0.5, 8
PERM_A, KAYDIR_H, TOHUM = 100, 50, 20261210
ILERI_MIN = {"S1A": 12, "S1H": 24}
AYLAR = {"OCAK": 1, "ŞUBAT": 2, "SUBAT": 2, "MART": 3, "NİSAN": 4, "NISAN": 4, "MAYIS": 5, "HAZİRAN": 6, "HAZIRAN": 6,
         "TEMMUZ": 7, "AĞUSTOS": 8, "AGUSTOS": 8, "EYLÜL": 9, "EYLUL": 9, "EKİM": 10, "EKIM": 10, "KASIM": 11, "ARALIK": 12}
PAY_YAZ = os.environ.get("S1_PAY_YAZ") == "1"
DISLA = {"TOPLAM", "DIGER", "DİĞER", "VARANT", "YILDIZ", "PAZAR", "ANA", "ALT", "YAKIN", "BYF", "STOCK", "TOTAL", "OTHER"}
AYRISTIRICI_SURUM = 5      # onbellek bu surumle isaretlenir; surum degisince yeniden ayristirilir
S1A_TAM = os.environ.get("S1A_TAM") == "1"
TAM_MIN_AY = 100            # tamamlama kosusu yalniz okunan ay >= 100 ise (118 bildirimin buyuk kismi)


# ---------------------------------------------------------------- ON KAYIT
def onay_tarihi(yol=ON_KAYIT):
    if not os.path.exists(yol):
        return None
    m = re.search(r"ONAYLANDI\s+(\d{2})\.(\d{2})\.(\d{4})", open(yol, encoding="utf-8").read())
    return dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1))) if m else None


# ---------------------------------------------------------------- S1A veri (KAP PDF, bellekte)
def tr_sayi(s):
    """10.12f: binlik ayirici donemine gore "." (TR) ya da "," (2016-09 ve 2021-11 sonrasi PDF'ler). Uc haneli gruplar ayiricidir."""
    if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+", s):
        return float(re.sub(r"[.,]", "", s))
    return float(s.replace(".", "").replace(",", "."))


def pdf_ayristir(metin, yedek_donem=None):
    """Donus: (yil, ay), {kod: (alis_usd, satis_usd)}. Satir: KOD.E <ad> 6 sayi (nominal/TL/$ alis, nominal/TL/$ satis).
    10.12c: donem basligi bulunamazsa yedek_donem (KAP yayim ayindan bir onceki ay) kullanilir; kod jetonu satirin
    herhangi bir yerinde olabilir ve 'KOD .E' bicimi de kabul edilir."""
    ust = metin.upper()
    m = re.search(r"(\d{4})\s*YILI\s*([A-ZÇĞİÖŞÜI ]+?)\s*AYI", ust)
    donem = None
    if m:
        ay = AYLAR.get(m.group(2).replace(" ", ""))
        donem = (int(m.group(1)), ay) if ay else None
    donem = donem or yedek_donem
    out = {}
    for satir in metin.splitlines():
        r = satir_coz(satir)
        if r:
            out[r[0]] = (r[1], r[2])
    if len(out) < 50:                                    # satir sonlari kaybolmussa: tum metinde KOD.E + 6 sayi kalibi
        N = r"(\d{1,3}(?:[.,]\d{3})+|\d+(?:,\d+)?)"
        for m in re.finditer(r"([A-ZÇĞİÖŞÜ0-9]{3,6})\s*\.E\s+[^\d]{0,80}?" + r"\s+".join([N] * 6), metin):
            out.setdefault(m.group(1), (tr_sayi(m.group(4)), tr_sayi(m.group(7))))
    return donem, out


def satir_coz(satir):
    """Tek satir -> (kod, alis$, satis$) ya da None. 11.12 (paket112): icinde TOPLAM gecen satirlar (ornegin "GENEL TOPLAM")
    pay satiri sayilmaz; onceki surum ".E"siz bicimde "GENEL"i pay kodu sanabiliyordu (BIST 100 evreninde olmadigi icin
    skorlari etkilemez, ama mutabakati bozar)."""
    satir = re.sub(r"\s+\.E\b", ".E", satir)
    t = satir.split()
    if any("TOPLAM" in x.upper() for x in t):
        return None
    kod = next((x[:-2] for x in t if re.fullmatch(r"[A-ZÇĞİÖŞÜ0-9]{3,6}\.E", x)), None)
    if not kod and t and re.fullmatch(r"[A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜ0-9]{3,5}", t[0]) and t[0] not in DISLA:
        kod = t[0]                                    # 10.12e: 2021 sonu sonrasi PDF'lerde ".E" eki yok
    if not kod or len(t) < 7:
        return None
    sayi = [x for x in t if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+|\d+(?:,\d+)?", x)]
    if len(sayi) < 4:                                  # sondan: alis$ = -4, satis$ = -1 (ilk sayi ada yapisik olabilir)
        return None
    return kod, tr_sayi(sayi[-4]), tr_sayi(sayi[-1])


def java_sargi_coz(v):
    """10.12d: KAP /api/file/download PDF'i Java serilestirilmis byte[] icinde dondurur (AC ED 00 05 75 72 ... "[B" ...
    4 bayt uzunluk + PDF). Sargi varsa icteki PDF baytlari dondurulur; yoksa veri aynen doner."""
    if not v.startswith(b"\xac\xed\x00\x05"):
        return v
    i = v.find(b"%PDF")
    if i < 4:
        return v
    n = int.from_bytes(v[i - 4:i], "big")
    return v[i:i + n] if 0 < n <= len(v) - i else v[i:]


def yedek_donem(yayim):
    y, m = yayim.year, yayim.month - 1
    return (y - 1, 12) if m == 0 else (y, m)


def bildirimler():
    """KAP listesi (depodaki liste.json + son 120 gun guncellemesi, bellekte). Donus: [(yayim datetime, idx)]."""
    d = json.load(open(KAP_LISTE, encoding="utf-8"))
    oid = d.get("oid")
    tum = dict(d.get("tum", {}))
    try:
        ekt.robots()
        g = {"tum": tum, "hatalar": [], "son_tarama": (dt.date.today() - dt.timedelta(days=120)).isoformat()}
        if oid:
            ekt.listele(oid, g)
    except Exception as e:                                             # noqa: BLE001
        print(f"UYARI: KAP guncellemesi yapilamadi ({type(e).__name__})", file=sys.stderr)
    out = []
    for idx, b in tum.items():
        if (b.get("subject") or "").strip() == KONU and "BORSA" in (b.get("kapTitle") or "").upper():
            try:
                out.append((dt.datetime.strptime(b["publishDate"], "%d.%m.%Y %H:%M:%S"), int(idx)))
            except (KeyError, ValueError, TypeError):
                continue
    return sorted(out)


def aylik_veri(liste):
    """Her bildirim: sayfa -> ekler -> Turkce PDF bellekte -> ayristir. Ayni donem icin SON yayim gecerli degil, ILK yayim (PIT)."""
    import pdfplumber
    veri, hata = {}, []
    tani = TANI
    onb = onbellek_oku()
    if onb.get("_surum") != AYRISTIRICI_SURUM:
        onb = {}
    for yayim, idx in liste:
        if str(idx) in onb and onb.get("_surum") == AYRISTIRICI_SURUM:                                            # GitHub Actions onbellegi (depoya yazilmaz)
            d, tablo = onb[str(idx)][:2]
            meta = onb[str(idx)][2] if len(onb[str(idx)]) > 2 else {}
            if d and tuple(d) not in veri:
                veri[tuple(d)] = {"yayim": yayim, "idx": idx, "tablo": {k: tuple(v) for k, v in tablo.items()}, "meta": meta}
            continue
        try:
            s = ekt.getir(f"{ekt.KOK}/tr/Bildirim/{idx}")[0].decode("utf-8", errors="replace")
            # 10.12b: KAP sayfasi ek adresini www'siz verir (https://kap.org.tr/tr/api/file/download/<id>); ilk calismada
            # yalniz www kalibi arandigi icin 118 bildirimin hicbirinde ek bulunamadi. Her bicim kabul edilir.
            kimlik = list(dict.fromkeys(re.findall(r'/tr/api/file/download/([0-9a-f]{32})', s)))
            ekler = [f"{ekt.KOK}/tr/api/file/download/{k}" for k in kimlik]
            if not ekler:
                hata.append(f"{idx}: ek_yok")
                time.sleep(ekt.BEKLE)
                continue
            sonuc = None
            for u in ekler:
                v, tur, ad = ekt.getir(u)
                v = java_sargi_coz(v)
                if not v.startswith(b"%PDF"):
                    if len(tani) < 3:
                        tani.append({"idx": idx, "pdf": False, "tur": tur[:60], "bayt": len(v), "imza": v[:8].hex()})
                    continue
                with pdfplumber.open(io.BytesIO(v)) as pdf:
                    metin = "\n".join((p.extract_text() or "") for p in pdf.pages)
                ing = "FOREIGN" in metin.upper()[:600] and "YABANCI" not in metin.upper()[:600]
                donem, tablo = pdf_ayristir(metin, None if ing else yedek_donem(yayim))
                time.sleep(ekt.BEKLE)
                e_say = len(re.findall(r"\.E\b", metin))
                basarisiz = not (donem and len(tablo) >= 50)
                if not ing and (len(tani) < 3 or (basarisiz and sum(1 for x in tani if x.get("basarisiz")) < 4)):
                    ornek = next((l for l in metin.splitlines() if len(re.findall(r"\d", l)) > 20), "")
                    tani.append({"idx": idx, "pdf": True, "basarisiz": basarisiz, "metin_uzunluk": len(metin), "donem": donem,
                                 "E_jeton": e_say, "satir": len(tablo),
                                 "baslik": re.sub(r"\d", "#", " ".join(metin.split()[:12]))[:120],
                                 "ornek_satir_maskeli": re.sub(r"\d", "#", ornek)[:160]})
                if not ing and not basarisiz and e_say and len(tablo) < 0.8 * e_say:
                    EKSIK.append(f"{donem[0]}-{donem[1]}: {len(tablo)}/{e_say}")
                if donem and len(tablo) >= 50:
                    sonuc = (donem, tablo, mutabakat(metin, tablo))
                    break
            if sonuc:
                onb[str(idx)] = [list(sonuc[0]), sonuc[1], sonuc[2]]
            if sonuc and sonuc[0] not in veri:
                veri[sonuc[0]] = {"yayim": yayim, "idx": idx, "tablo": sonuc[1], "meta": sonuc[2]}
            elif not sonuc:
                hata.append(f"{idx}: pdf_ayrismadi ({len(ekler)} ek)")
        except Exception as e:                                         # noqa: BLE001
            hata.append(f"{idx}: {type(e).__name__} {str(e)[:60]}")
        time.sleep(ekt.BEKLE)
    onb["_surum"] = AYRISTIRICI_SURUM
    onbellek_yaz(onb)
    return veri, hata


EKSIK = []                               # satirlarinin %80inden azi okunan aylar (sayim)
TANI = []                                # ilk hatalarin tanisi (veri icermez: boyut, sayim, rakamlari # yapilmis baslik)
ONBELLEK = ".s1_onbellek/aylik.json"     # yalniz actions/cache ile saklanir; is akisi bu klasoru commit etmez


def onbellek_oku():
    try:
        return json.load(open(ONBELLEK, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return {}


def onbellek_yaz(onb):
    os.makedirs(os.path.dirname(ONBELLEK), exist_ok=True)
    json.dump(onb, open(ONBELLEK, "w", encoding="utf-8"))


# ---------------------------------------------------------------- ortak
def sonraki_seans(gunler, tarih):
    i = int(np.searchsorted(gunler, pd.Timestamp(tarih), side="right"))
    return i if i < len(gunler) else None


def eslesmis_kontrol(P, i, secilen, aday, sektor):
    """Her secilen pay icin ayni sektordeki secilmemis en yakin (21g getiri, 63g oynaklik) pay. Donus: kontrol listesi."""
    if i < 64:
        return []
    r21 = P.iloc[i] / P.iloc[i - 21] - 1
    vol = P.iloc[i - 63:i + 1].pct_change(fill_method=None).std()
    zr, zv = (r21 - r21[aday].mean()) / (r21[aday].std() or 1), (vol - vol[aday].mean()) / (vol[aday].std() or 1)
    havuz = [k for k in aday if k not in secilen]
    out = []
    for k in secilen:
        ad = [h for h in havuz if sektor.get(h) == sektor.get(k)] or havuz
        ad = [h for h in ad if np.isfinite(zr.get(h, np.nan)) and np.isfinite(zv.get(h, np.nan))]
        if ad and np.isfinite(zr.get(k, np.nan)):
            out.append(min(ad, key=lambda h: (zr[h] - zr[k]) ** 2 + (zv[h] - zv[k]) ** 2))
    return out


def ileri_getiri(P, i, h, kodlar):
    if i + h >= len(P) or not kodlar:
        return pd.Series(dtype=float)
    return (P.iloc[i + h][kodlar] / P.iloc[i][kodlar] - 1).dropna()


def ozet(x, maliyetli=True):
    x = np.asarray([v for v in x if v is not None and np.isfinite(v)])
    if len(x) < 3:
        return {"n": int(len(x))}
    sd = x.std(ddof=1)
    o = {"n": int(len(x)), "ort_pct": round(float(x.mean()), 3), "t": round(float(x.mean() / (sd / np.sqrt(len(x)))), 2) if sd > 0 else None,
         "isabet": round(float((x > 0).mean()), 3)}
    if maliyetli and sd > 0:
        o["brut_t"] = round(float((x.mean() + MALIYET) / (sd / np.sqrt(len(x)))), 2)
    return o


def hukum(o, plasebo_p, kontrol_ort):
    t = o.get("t")
    if t is None or o.get("n", 0) < 12:
        return "VERI_YETERSIZ"
    # TERS maliyet ONCESI getiriyle olculur (maliyet tek basina negatif t uretir; 10.12 sahte veri denemesinde goruldu)
    ob = o.get("brut_t")
    if ob is not None and ob <= -2.0:
        return "TERS"
    if t >= 2.0 and plasebo_p is not None and plasebo_p < 0.05 and kontrol_ort is not None and kontrol_ort > 0:
        return "TARIHSEL_TEYIT"
    return "KENAR_YOK"


# ---------------------------------------------------------------- S1A test
def s1a_donemler(P, maske, aylik, sektor, puan_kaynak=None):
    """Donus: donem kayitlari (tarih, fazla h10/h20 %, sessiz kol %, kontrol farki %). puan_kaynak: plasebo icin skor eslemesi."""
    gun = P.index
    kayit = []
    anahtarlar = sorted(aylik)
    for j, donem in enumerate(anahtarlar):
        a = aylik[donem]
        i = sonraki_seans(gun, a["yayim"].date())
        if i is None or i + H_BIRINCIL >= len(P):
            continue
        tablo = aylik[puan_kaynak[j]]["tablo"] if puan_kaynak else a["tablo"]
        uy = [k for k in maske.columns if maske.iloc[i][k] and np.isfinite(P.iloc[i][k])]
        sk = {k: (b - s) / (b + s) for k, (b, s) in tablo.items() if k in uy and (b + s) > 0}
        if len(sk) < 30:
            continue
        brut = pd.Series({k: sum(tablo[k]) for k in sk})
        tut = brut[brut > brut.quantile(BRUT_ALT)].index
        skor = pd.Series(sk)[tut].sort_values(ascending=False)
        n = max(1, int(round(len(skor) * DILIM)))
        q5 = skor.index[:n].tolist()
        ev = list(skor.index)
        r = {"tarih": str(gun[i].date())}
        for h in (H_BIRINCIL, H_IKINCIL):
            fs, fe = ileri_getiri(P, i, h, q5), ileri_getiri(P, i, h, ev)
            r[f"h{h}"] = float((fs.mean() - fe.mean()) * 100 - MALIYET) if len(fs) and len(fe) else None
        # sessiz kol: veri ayi getirisi (ay basi -> ay sonu) <= medyan
        y, m = donem
        ab, ason = pd.Timestamp(y, m, 1), pd.Timestamp(y, m, 1) + pd.offsets.MonthEnd(0)
        ib, ie = int(np.searchsorted(gun, ab)), int(np.searchsorted(gun, ason, side="right")) - 1
        if 0 < ib < ie < i:
            ag = (P.iloc[ie][ev] / P.iloc[ib - 1][ev] - 1).dropna()
            ses = [k for k in q5 if k in ag.index and ag[k] <= ag.median()]
            fs, fe = ileri_getiri(P, i, H_BIRINCIL, ses), ileri_getiri(P, i, H_BIRINCIL, ev)
            r["sessiz"] = float((fs.mean() - fe.mean()) * 100 - MALIYET) if len(fs) >= 2 and len(fe) else None
        kon = eslesmis_kontrol(P, i, q5, ev, sektor)
        fs, fk = ileri_getiri(P, i, H_BIRINCIL, q5), ileri_getiri(P, i, H_BIRINCIL, kon)
        r["kontrol"] = float((fs.mean() - fk.mean()) * 100) if len(fs) and len(fk) else None
        if PAY_YAZ:
            r["q5"] = q5
        kayit.append(r)
    return kayit


def s1a_plasebo(P, maske, aylik, sektor, gercek):
    rng = np.random.default_rng(TOHUM)
    n = len(aylik)
    if n < 6 or gercek is None:
        return None
    say, top = 0, 0
    for _ in range(PERM_A):
        perm = rng.permutation(n).tolist()
        if all(perm[j] == j for j in range(n)):
            continue
        k = s1a_donemler(P, maske, aylik, sektor, puan_kaynak=[sorted(aylik)[p] for p in perm])
        x = [r["h10"] for r in k if r.get("h10") is not None]
        if x:
            top += 1
            say += float(np.mean(x)) >= gercek
    return round(say / top, 3) if top else None


# ---------------------------------------------------------------- S1H test
def akim_serisi():
    anahtar = os.environ.get("TCMB_EVDS_API_KEY")
    if not anahtar:
        return None
    from likidite_pano import evds_seri
    s = evds_seri("TP.MKNETHAR.M7", anahtar, bas=dt.date(2014, 1, 1))
    return s if len(s) else None


def s1h_donemler(P, maske, akim, sektor, kaydir=0):
    gun = P.index
    Rw = P.resample("W-FRI").last().pct_change(fill_method=None)
    Mw = maske.resample("W-FRI").last().astype(bool)
    ew = Rw.where(Mw).mean(axis=1)
    fazla = Rw.sub(ew, axis=0)
    a = akim.copy()
    if kaydir:
        a = pd.Series(np.roll(a.values, kaydir), index=a.index)
    a_w = a.resample("W-FRI").sum(min_count=1)
    kayit = []
    i = 120
    while i + H_BIRINCIL < len(P):
        t = gun[i]
        bilinen = a_w[a_w.index + pd.Timedelta(days=AKIM_GECIKME) <= t].dropna()
        if len(bilinen) >= HAFTA_BETA + 52:
            z_ser = (bilinen - bilinen.rolling(156, min_periods=104).mean()) / bilinen.rolling(156, min_periods=104).std()
            z = z_ser.iloc[-1]
            if np.isfinite(z) and abs(z) > Z_ESIK:
                hafta = bilinen.index[-HAFTA_BETA:]
                x = ((bilinen - bilinen.mean()) / bilinen.std()).reindex(hafta)
                uy = [k for k in maske.columns if maske.iloc[i][k] and np.isfinite(P.iloc[i][k])]
                Y = fazla.reindex(hafta)[uy]
                ok = Y.notna().sum() >= 52
                Y = Y.loc[:, ok]
                xv = x.values
                beta = {k: float(np.polyfit(xv[Y[k].notna().values], Y[k].dropna().values, 1)[0]) for k in Y.columns}
                b = pd.Series(beta).sort_values(ascending=(z < 0))
                if len(b) >= 30:
                    n = max(1, int(round(len(b) * DILIM)))
                    sec, ev = b.index[:n].tolist(), list(b.index)
                    fs, fe = ileri_getiri(P, i, H_BIRINCIL, sec), ileri_getiri(P, i, H_BIRINCIL, ev)
                    r = {"tarih": str(t.date()), "z": round(float(z), 2),
                         "h10": float((fs.mean() - fe.mean()) * 100 - MALIYET) if len(fs) and len(fe) else None}
                    kon = eslesmis_kontrol(P, i, sec, ev, sektor)
                    fk = ileri_getiri(P, i, H_BIRINCIL, kon)
                    r["kontrol"] = float((fs.mean() - fk.mean()) * 100) if len(fs) and len(fk) else None
                    kayit.append(r)
        i += H_BIRINCIL
    return kayit


def s1h_plasebo(P, maske, akim, sektor, gercek):
    if gercek is None:
        return None
    rng = np.random.default_rng(TOHUM + 1)
    n = len(akim)
    say, top = 0, 0
    for _ in range(KAYDIR_H):
        k = s1h_donemler(P, maske, akim, sektor, kaydir=int(rng.integers(26, n - 26)))
        x = [r["h10"] for r in k if r.get("h10") is not None]
        if x:
            top += 1
            say += float(np.mean(x)) >= gercek
    return round(say / top, 3) if top else None


# ---------------------------------------------------------------- ana akis
def bolum(kayit, alan, ayrim):
    eski = [r[alan] for r in kayit if r.get(alan) is not None and r["tarih"] < ayrim]
    yeni = [r[alan] for r in kayit if r.get(alan) is not None and r["tarih"] >= ayrim]
    return {"tum": ozet(eski + yeni), "2024_oncesi": ozet(eski), "2024_sonrasi": ozet(yeni)}


def main():
    onay = onay_tarihi()
    if not onay:
        print("S1: ON_KAYIT_S1_YABANCI.md ONAYLANDI degil; calismadi.")
        return 0
    os.makedirs(CIKTI, exist_ok=True)
    u = json.load(open(UYELIK, encoding="utf-8"))
    donemler = {q: d for q, d in u["donemler"].items() if d["bas"] >= "2017-01-01"}
    kmap = yeni_kod_haritasi(u.get("kod_degisiklikleri") or [])
    sektor_h = json.load(open(HARITA, encoding="utf-8"))["harita"]
    sektor = {k: sektor_h.get(kmap.get(k, k), sektor_h.get(k, {})).get("sektor", "Bilinmiyor") for k in
              {k for d in donemler.values() for k in d["uyeler"]}}
    kodlar = set(sektor)
    P, _ = fiyatlar(kodlar, kmap, bas="2017-01-01")
    maske = uyelik_maskesi(P.index, donemler, P.columns)
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "onay": str(onay),
         "veri_politikasi": "toplu istatistik; pay bazinda deger yazilmaz" if not PAY_YAZ else "S1_PAY_YAZ=1"}
    # S1A
    liste = bildirimler()
    aylik, hata = aylik_veri(liste)
    s["S1A_veri"] = {"bildirim": len(liste), "ayristirilan_ay": len(aylik), "hata": hata[:20], "hata_sayi": len(hata), "tani": TANI, "eksik_satir_aylar": EKSIK, "satir_sayisi": satir_ozet(aylik), "mutabakat": mutabakat_ozet(aylik),
                     "ilk": "-".join(map(str, min(aylik))) if aylik else None, "son": "-".join(map(str, max(aylik))) if aylik else None,
                     "gecikme_is_gunu": gecikme_ozet(aylik)}
    kA = s1a_donemler(P, maske, aylik, sektor)
    # S1H
    akim = akim_serisi()
    kH = s1h_donemler(P, maske, akim, sektor) if akim is not None else []
    s["S1H_veri"] = {"akim_hafta": int(len(akim)) if akim is not None else 0}
    sinir = pd.Timestamp(onay)
    tarihsel_yol = f"{CIKTI}/tarihsel.json"
    if not os.path.exists(tarihsel_yol):
        tA = [r for r in kA if pd.Timestamp(r["tarih"]) < sinir]
        tH = [r for r in kH if pd.Timestamp(r["tarih"]) < sinir]
        gA = ozet([r["h10"] for r in tA if r.get("h10") is not None]).get("ort_pct")
        gH = ozet([r["h10"] for r in tH if r.get("h10") is not None]).get("ort_pct")
        pA = s1a_plasebo(P, maske, {k: v for k, v in aylik.items() if v["yayim"] < sinir.to_pydatetime()}, sektor, gA)
        pH = s1h_plasebo(P, maske, akim, sektor, gH) if akim is not None else None
        t = {"uretim_utc": s["uretim_utc"]}
        for ad, kay, p in (("S1A", tA, pA), ("S1H", tH, pH)):
            o = bolum(kay, "h10", "2024-01-01")
            ko = ozet([r["kontrol"] for r in kay if r.get("kontrol") is not None], maliyetli=False)
            t[ad] = {"h10": o, "kontrol_farki": ko, "plasebo_p": p, "hukum": hukum(o["tum"], p, ko.get("ort_pct"))}
        t["S1A"]["h20"] = bolum(tA, "h20", "2024-01-01")
        t["S1A"]["h20"]["hukum"] = hukum(t["S1A"]["h20"]["tum"], pA, t["S1A"]["kontrol_farki"].get("ort_pct"))
        t["S1A"]["sessiz"] = bolum(tA, "sessiz", "2024-01-01")
        t["S1A"]["sessiz"]["hukum"] = hukum(t["S1A"]["sessiz"]["tum"], pA, t["S1A"]["kontrol_farki"].get("ort_pct"))
        t["donem_sayi"] = {"S1A": [{"tarih": r["tarih"], "h10": round(r["h10"], 3) if r.get("h10") is not None else None} for r in tA],
                           "S1H": [{"tarih": r["tarih"], "h10": round(r["h10"], 3) if r.get("h10") is not None else None, "z": r["z"]} for r in tH]}
        json.dump(t, open(tarihsel_yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    t = json.load(open(tarihsel_yol, encoding="utf-8"))
    if t["S1A"]["h10"]["tum"].get("n", 0) == 0 and aylik and "S1A_duzeltme" not in t:
        # 10.12b veri hatasi duzeltmesi (ON KAYIT notu): ilk calismada S1A hic veri almadi, sonuc GORULMEDI. Yalniz S1A bir kez
        # hesaplanir; S1H tarihsel sonucu (gorulmus) DEGISTIRILMEZ.
        tA = [r for r in kA if pd.Timestamp(r["tarih"]) < sinir]
        gA = ozet([r["h10"] for r in tA if r.get("h10") is not None]).get("ort_pct")
        pA = s1a_plasebo(P, maske, {k: v for k, v in aylik.items() if v["yayim"] < sinir.to_pydatetime()}, sektor, gA)
        o = bolum(tA, "h10", "2024-01-01")
        ko = ozet([r["kontrol"] for r in tA if r.get("kontrol") is not None], maliyetli=False)
        t["S1A"] = {"h10": o, "kontrol_farki": ko, "plasebo_p": pA, "hukum": hukum(o["tum"], pA, ko.get("ort_pct"))}
        for alan in ("h20", "sessiz"):
            t["S1A"][alan] = bolum(tA, alan, "2024-01-01")
            t["S1A"][alan]["hukum"] = hukum(t["S1A"][alan]["tum"], pA, ko.get("ort_pct"))
        t["donem_sayi"]["S1A"] = [{"tarih": r["tarih"], "h10": round(r["h10"], 3) if r.get("h10") is not None else None} for r in tA]
        t["S1A_duzeltme"] = f"{s['uretim_utc']}: ilk calismada KAP ek adresi bulunamadi (0 ay); S1A tarihsel bir kez hesaplandi"
        json.dump(t, open(tarihsel_yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    eski = t.get("S1A_TAM")
    if eski and not eski.get("tamamlandi") and eski.get("ay_sayisi", 0) <= t.get("S1A_ay_sayisi_ilk", 70):
        # 10.12f: ilk S1A_TAM kosusu ayristirici duzelmeden (ayni 70 ay) calisti; S1A ile birebir ayni, yeni bilgi yok -> gecersiz.
        t["S1A_TAM_gecersiz"] = eski
        t.pop("S1A_TAM")
        json.dump(t, open(tarihsel_yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if S1A_TAM and "S1A_TAM" in t:
        print("S1A_TAM zaten hesaplandi; tekrar edilmez.")
    mz = mutabakat_ozet(aylik) or {}
    tam_hazir = (len(aylik) >= TAM_MIN_AY and (mz.get("oran_medyan") or 0) >= 0.90 and len(mz.get("sapan_aylar") or []) <= 5
                 and mz.get("mutabakatli_ay", 0) >= TAM_MIN_AY)
    if S1A_TAM and "S1A_TAM" not in t and aylik and not tam_hazir:
        print(f"S1A_TAM calismadi: ay {len(aylik)} (>= {TAM_MIN_AY}), mutabakat medyan {mz.get('oran_medyan')} (>= 0,90), "
              f"sapan ay {len(mz.get('sapan_aylar') or [])} (<= 5) kosullari saglanmali.")
    if S1A_TAM and "S1A_TAM" not in t and aylik and tam_hazir:
        # 10.12e: veri tamamlama kosusu (ON KAYIT notu). Ilk S1A sonucu (KENAR_YOK, eksik veri) GORULDU; bu kosu AYRI
        # 3 deneme olarak sayilir, tanim/esik ayni, BIR KEZ. Ileri donem karari bu bloga gore verilir.
        tA = [r for r in kA if pd.Timestamp(r["tarih"]) < sinir]
        gA = ozet([r["h10"] for r in tA if r.get("h10") is not None]).get("ort_pct")
        pA = s1a_plasebo(P, maske, {k: v for k, v in aylik.items() if v["yayim"] < sinir.to_pydatetime()}, sektor, gA)
        o = bolum(tA, "h10", "2024-01-01")
        ko = ozet([r["kontrol"] for r in tA if r.get("kontrol") is not None], maliyetli=False)
        b2 = {"h10": o, "kontrol_farki": ko, "plasebo_p": pA, "hukum": hukum(o["tum"], pA, ko.get("ort_pct")),
              "ay_sayisi": len(aylik), "uretim_utc": s["uretim_utc"], "tamamlandi": True}
        for alan in ("h20", "sessiz"):
            b2[alan] = bolum(tA, alan, "2024-01-01")
            b2[alan]["hukum"] = hukum(b2[alan]["tum"], pA, ko.get("ort_pct"))
        t["S1A_TAM"] = b2
        json.dump(t, open(tarihsel_yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    iA = [r for r in kA if pd.Timestamp(r["tarih"]) >= sinir]
    iH = [r for r in kH if pd.Timestamp(r["tarih"]) >= sinir]
    s["ileri"] = {}
    for ad, kay in (("S1A", iA), ("S1H", iH)):
        o = ozet([r["h10"] for r in kay if r.get("h10") is not None])
        ko = ozet([r["kontrol"] for r in kay if r.get("kontrol") is not None], maliyetli=False)
        kb = t["S1A_TAM"] if (ad == "S1A" and "S1A_TAM" in t) else t[ad]
        tar = [kb["hukum"]] + ([kb["h20"]["hukum"], kb["sessiz"]["hukum"]] if ad == "S1A" else [])
        kapali = all(h in ("KENAR_YOK", "TERS") for h in tar)     # kural 6 emsali (09.12 A1/A3): tarihsel kenar yoksa kapanir
        hk = "KAPANDI_TARIHSEL" if kapali else "BEKLEYEN_HUKUM" if o.get("n", 0) < ILERI_MIN[ad] else ("GECTI" if (o.get("t") or 0) >= 2 and (ko.get("ort_pct") or 0) > 0
                                                                      else ("TERS" if (o.get("brut_t") or 0) <= -2 else "KENAR_YOK"))
        s["ileri"][ad] = {"h10": o, "kontrol_farki": ko, "gereken_donem": ILERI_MIN[ad], "hukum": hk,
                          "donemler": [{"tarih": r["tarih"], "h10": None if r.get("h10") is None else round(r["h10"], 3)} for r in kay]}
    s["nakit_10_seans"] = nakit_bilgi()
    json.dump(s, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write(md(s, t))
    hk = {"S1A_H10": t["S1A"]["hukum"], "S1A_H20": t["S1A"]["h20"]["hukum"], "S1A_SESSIZ": t["S1A"]["sessiz"]["hukum"],
          "S1H_H10": t["S1H"]["hukum"]}
    if "S1A_TAM" in t:
        hk.update({"S1A_TAM_H10": t["S1A_TAM"]["hukum"], "S1A_TAM_H20": t["S1A_TAM"]["h20"]["hukum"],
                   "S1A_TAM_SESSIZ": t["S1A_TAM"]["sessiz"]["hukum"]})
    hk = {k: ("BEKLIYOR" if v == "VERI_YETERSIZ" else v) for k, v in hk.items()}
    from arastirma_defteri import deneme_ekle, evren_bilgisi                      # 10.12 paket110: yalniz ekleme (kayit butunlugu)
    if "S1A_TAM_gecersiz" in t:                                    # 10.12 paket111: gecersiz kosu deneme sayilmaya devam eder
        g = t["S1A_TAM_gecersiz"]
        hk.update({"S1A_TAM1_H10": g["hukum"], "S1A_TAM1_H20": g["h20"]["hukum"], "S1A_TAM1_SESSIZ": g["sessiz"]["hukum"]})
    hk.update({f"{k}_ileri": ("BEKLIYOR" if v["hukum"] == "BEKLEYEN_HUKUM" else v["hukum"]) for k, v in s["ileri"].items()
               if v["hukum"] != "KAPANDI_TARIHSEL"})                    # kapanan kol ileri deneme sayilmaz
    deneme_ekle(f"{CIKTI}/deneme_kaydi.json", ON_KAYIT, hk, guncelleme_utc=s["uretim_utc"], **evren_bilgisi("PIT"))
    print(f"S1: tarihsel {hk} | ileri {[(k, v['hukum'], v['h10'].get('n')) for k, v in s['ileri'].items()]} | aylar {len(aylik)}")
    return 0


def mutabakat(metin, tablo):
    """11.12 (paket112): BOLUM BAZINDA mutabakat. Her TOPLAM satiri (GENEL TOPLAM dahil) bir onceki TOPLAM'dan beri okunan pay
    satirlarinin alis$ toplamiyla karsilastirilir. Pay satiri olmayan bolumler (BYF/DIGER/VARANT ozeti, genel toplam) atlanir.
    Donus: okunan bolumlerde toplam oran (okunan/PDF), bolumlerin %1 icinde tutan orani, bicim. Yalniz oran/sayim."""
    bolum, calisan = [], 0.0
    for satir in metin.splitlines():
        t = satir.split()
        if any("TOPLAM" in x.upper() for x in t):
            sayi = [x for x in t if re.fullmatch(r"\d{1,3}(?:[.,]\d{3})+|\d+(?:,\d+)?", x)]
            if len(sayi) >= 4 and calisan > 0:
                bolum.append((calisan, tr_sayi(sayi[-4])))
            calisan = 0.0
            continue
        r = satir_coz(satir)
        if r:
            calisan += r[1]
    bicim = "virgul" if len(re.findall(r"\d,\d{3}\b", metin)) > len(re.findall(r"\d\.\d{3}\b", metin)) else "nokta"
    if not bolum:
        return {"bicim": bicim, "oran_alis": None, "bolum": 0, "bolum_tutan": 0}
    ok, pdf = sum(a for a, _ in bolum), sum(b for _, b in bolum)
    tutan = sum(1 for a, b in bolum if b > 0 and abs(a / b - 1) <= 0.01)
    return {"bicim": bicim, "oran_alis": round(ok / pdf, 4) if pdf else None, "bolum": len(bolum), "bolum_tutan": tutan}


def mutabakat_ozet(aylik):
    """Ay bazinda mutabakat ve bicim donemlerine gore okuma basarisi (yalniz oran/sayim; pay bazinda veri yok)."""
    if not aylik:
        return None
    m = {f"{y}-{mm:02d}": a.get("meta") or {} for (y, mm), a in aylik.items()}
    oran = {k: v.get("oran_alis") for k, v in m.items() if v.get("oran_alis") is not None}
    bicim = {}
    for k, v in m.items():
        b = v.get("bicim", "bilinmiyor")
        bicim.setdefault(b, {"ay": 0, "ilk": k, "son": k})
        bicim[b]["ay"] += 1
        bicim[b]["ilk"], bicim[b]["son"] = min(bicim[b]["ilk"], k), max(bicim[b]["son"], k)
    return {"mutabakatli_ay": len(oran), "oran_min": min(oran.values()) if oran else None,
            "oran_medyan": float(np.median(list(oran.values()))) if oran else None,
            "sapan_aylar": sorted(f"{k}:{v}" for k, v in oran.items() if v < 0.90 or v > 1.01),   # on kayit (10.12 paket110) bandi
            "bolum_tutma": f"{sum(v.get('bolum_tutan', 0) for v in m.values())}/{sum(v.get('bolum', 0) for v in m.values())}",
            "bicim_donemleri": bicim}


def satir_ozet(aylik):
    """Ay basina okunan pay sayisi (yalniz sayim). Medyanin %80'inden az okunan aylar listelenir."""
    if not aylik:
        return None
    n = {f"{y}-{m:02d}": len(a["tablo"]) for (y, m), a in aylik.items()}
    med = float(np.median(list(n.values())))
    return {"min": min(n.values()), "medyan": med, "max": max(n.values()),
            "dusuk_aylar": sorted(f"{k}:{v}" for k, v in n.items() if v < 0.8 * med)}


def gecikme_ozet(aylik):
    g = []
    for (y, m), a in aylik.items():
        ay_sonu = (pd.Timestamp(y, m, 1) + pd.offsets.MonthEnd(0)).date()
        g.append(int(np.busday_count(ay_sonu + dt.timedelta(days=1), a["yayim"].date())) + 1)
    return {"medyan": float(np.median(g)), "min": int(min(g)), "max": int(max(g))} if g else None


def nakit_bilgi():
    try:
        from aday_sinyaller import nakit_10_seans
        return nakit_10_seans("2018-01-01", str(dt.date.today()))
    except Exception:                                                  # noqa: BLE001
        return None


def md(s, t):
    def sat(ad, o, h):
        x = o["tum"]
        return (f"| {ad} | {x.get('n')} | {x.get('ort_pct')} | {x.get('t')} | {o['2024_oncesi'].get('ort_pct')} / {o['2024_sonrasi'].get('ort_pct')} | {h} |")
    L = ["# S1 - yabanci akimi adaylari (ADAY ailesi, golge)", "",
         f"Uretim {s['uretim_utc']} UTC | on kayit onayi {s['onay']} | veri politikasi: {s['veri_politikasi']}. Hukum bilgi; tavsiye degildir.", "",
         f"S1A veri: {s['S1A_veri']['bildirim']} KAP bildirimi, {s['S1A_veri']['ayristirilan_ay']} ay ({s['S1A_veri']['ilk']}..{s['S1A_veri']['son']}), "
         f"yayim gecikmesi (is gunu) {s['S1A_veri']['gecikme_is_gunu']}. S1H: {s['S1H_veri']['akim_hafta']} hafta EVDS akim.", "",
         "## Tarihsel kesif (bir kez; en fazla TARIHSEL_TEYIT)", "",
         "| Kol | n donem | Ort. fazla % (maliyet sonrasi) | t | 2024 oncesi / sonrasi | Hukum |", "|---|---|---|---|---|---|",
         sat("S1A h10", t["S1A"]["h10"], t["S1A"]["hukum"]), sat("S1A h20", t["S1A"]["h20"], t["S1A"]["h20"]["hukum"]),
         sat("S1A sessiz", t["S1A"]["sessiz"], t["S1A"]["sessiz"]["hukum"]), sat("S1H h10", t["S1H"]["h10"], t["S1H"]["hukum"])] + (
        [sat("S1A_TAM h10", t["S1A_TAM"]["h10"], t["S1A_TAM"]["hukum"]), sat("S1A_TAM h20", t["S1A_TAM"]["h20"], t["S1A_TAM"]["h20"]["hukum"]),
         sat("S1A_TAM sessiz", t["S1A_TAM"]["sessiz"], t["S1A_TAM"]["sessiz"]["hukum"]),
         f"S1A_TAM: {t['S1A_TAM']['ay_sayisi']} ay, plasebo p {t['S1A_TAM']['plasebo_p']}, kontrol farki {t['S1A_TAM']['kontrol_farki'].get('ort_pct')}"]
        if "S1A_TAM" in t else []) + ["",
         f"Plasebo p: S1A {t['S1A']['plasebo_p']}, S1H {t['S1H']['plasebo_p']} | eslesmis kontrol farki: S1A {t['S1A']['kontrol_farki'].get('ort_pct')}, "
         f"S1H {t['S1H']['kontrol_farki'].get('ort_pct')} | nakit (10 seans, bilgi): {s.get('nakit_10_seans')}", "",
         "## Ileri donem (hukum burada)", ""]
    for ad, o in s["ileri"].items():
        L.append(f"- {ad}: {o['h10'].get('n', 0)}/{o['gereken_donem']} donem, ort {o['h10'].get('ort_pct')}, t {o['h10'].get('t')} -> {o['hukum']}")
    L += ["", "Pay bazinda veri ve secilen paylar BIST telif sartlari nedeniyle bu dosyada yoktur.", "", "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    sys.exit(main())
