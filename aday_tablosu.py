#!/usr/bin/env python3
"""
GUNLUK ADAY TABLOSU - GOLGE OLCUM (11.12.2026, paket124; 11.12b paket126 dis kurul duzeltmeleri, ileri veri GORULMEDEN).
ON KAYIT: ON_KAYIT_ADAY_TABLOSU.md (+ Degisiklik 1). SALT OLCUM: emir, Telegram, AKSIYON, Pine yok. TAVSIYE DEGILDIR.

Her is gunu, o gunun BIST 100 uyeleri icin uc bilesen (ayni fiyat hareketinden turetilen olculer TEK oy):
  F (fiyat)  : 20 seanslik getiri, evren esit agirlikli getirisine gore ust %20'de
  T (temel)  : P3 faktor sepetinde YA DA H6 dondurulmus G1/G2 listesinde - yalniz o gun BILINEN surum (nokta-zaman)
  A (alarm)  : o seansta canli V163 akisinda GIRIS TURU sinyal (portfoy_kiyas.GIRIS) ve karar AL/ADAY AL/ERKEN AL.
               Seans eventId'deki bar zamanindan alinir; TASIMA, SEKTOR_ROTASYONU, GUNLUK_OZET, IC_STOP vb. A vermez.
  C (celiski): o seansta canli akista ACIL_CIK, POZ_AZALT, IC_STOP ya da CIK -> ARASTIR olamaz
  SPK        : o gunun SPK suzgeci "gercek para haric" listesinde -> ELENDI
Durum: ARASTIR = F+T+A >= 2, C yok, SPK temiz; ilk 3 (skor, sonra RS20). IZLE = skor >= 2 ama C var ya da ilk 3 disi.
       ELENDI = digerleri (neden kodlu). Bos liste gecerli ciktidir. Kritik kaynak eksik/uyumsuzsa gun VERI_EKSIK (ayri sayilir).
Kayit: data/aday_tablosu/gunluk/<gun>.json DEGISMEZ (CI: kayit_butunluk.py). Tum evren satiri, kaynak tarihleri ve parmak izleri.
Olcum (bagliyici, Degisiklik 1): GERCEKLESEBILIR - aday ve eslesmis kontrol d+1 ACILIS -> d+10 KAPANIS (10 seans), - %0,25.
       Bilgi: kapanistan kapanisa (d -> d+10) "tahmin kalitesi". Eslesmis kontrol: ayni sektor, aday olmayan, uygun, 20 gunluk
       ortalama TL hacmi en yakin uye. T+10 fiyati olmayanlar iki tarafta ayni kuralla dislanir ve sayilir.
Belirsizlik: Newey-West t (gecikme 9, ortusen 10 seanslik pencereler), gun bloklu bootstrap %95. Plasebo: ayni uygun havuzdan
       ayni sayida rastgele (SPK ve celiski vetolari uygulanmis), ayni dislama kurali; 1000 tekrar, tohum 20261211.
"""
import datetime as dt
import glob
import gzip
import hashlib
import json
import os
import re
import sys

import numpy as np

ON_KAYIT = "ON_KAYIT_ADAY_TABLOSU.md"
UYELIK = "data/arsiv/endeks_uyelik_geri/bist100.json"
ARSIV = "data/arsiv/gunluk"
HARITA = "data/arsiv/endeks_agirlik/sektor_resmi/harita.json"
CANLI = ["data/tv_alerts_latest.json"]
CANLI_AY = "data/arsiv/tv_alerts_{ay}.json"
P3_YOL, H6_YOL, SPK_YOL = "data/faktor_portfoy/secim.json", "data/h6/golge.json", "data/spk_tedbir/suzgec.json"
CIKTI = "data/aday_tablosu"
GIRIS_TUR = {"P1_KALITELI_AL", "P1_AL", "P2_ERKEN_AL", "P2_DIP_DONUS", "P2_DESTEK_DONUS", "P2_ADAY", "P3_SKOR_AL"}   # = portfoy_kiyas.GIRIS
AL_KARAR = {"AL", "ADAY AL", "ERKEN AL", "TEYITLI AL"}
RISK = {"ACIL_CIK", "POZ_AZALT", "IC_STOP", "CIK"}
RS_GUN, H, MALIYET, ILK_N, DILIM = 20, 10, 0.25, 3, 0.20
SIM, TOHUM, BOOT = 1000, 20261211, 2000
MIN_GUN_HUKUM = 60
MIN_OZET_KAPSAMA = 20          # canli GUNLUK_OZET gonderen sembol sayisi (32 kurulu); altinda alarm verisi eksik sayilir


def d1_acilis_utc(gun):
    """Seans gununden sonraki ilk islem gununun pay piyasasi acilisi (10:00 TR = 07:00 UTC), 'YYYY-MM-DDTHH:MM'."""
    try:
        from golge_kiyas import sonraki_islem_gunu, tatil_kumesi
        d1 = sonraki_islem_gunu(gun, tatil_kumesi())
    except Exception:                                                  # noqa: BLE001
        d = dt.date.fromisoformat(gun) + dt.timedelta(days=1)
        while d.weekday() >= 5:
            d += dt.timedelta(days=1)
        d1 = d.isoformat()
    return f"{d1}T07:00"


YAYIN_ZAMANI = "data/aday_tablosu/yayin_zamani.json"


def ilk_commit_utc(yol):
    """16.12 (paket152; dis inceleme): dosyanin depoya ILK girdigi commit'in zamani (UTC, 'YYYY-MM-DDTHH:MM'); yoksa None.
    Is akisi tam gecmisle (fetch-depth 0, blob'suz) calisir. Commit zamani push'tan birkac saniye-dakika once olabilir (yeniden deneme)."""
    import subprocess
    try:
        r = subprocess.run(["git", "log", "--diff-filter=A", "--no-renames", "--format=%cI", "--", yol], capture_output=True, text=True, timeout=60)
        satir = [x for x in r.stdout.split() if x]
        if r.returncode or not satir:
            return None
        t = dt.datetime.fromisoformat(satir[-1]).astimezone(dt.timezone.utc)
        return t.strftime("%Y-%m-%dT%H:%M")
    except Exception:                                                  # noqa: BLE001
        return None


def yayin_zamanlari(gunler, kok="data/aday_tablosu/gunluk", yol=None, bul=ilk_commit_utc):
    """{gun: ilk commit UTC}. Bulunan zaman kalici dosyada saklanir (bir kez yazilir, degismez); bulunamayan sonraki calismada denenir."""
    yol = yol or YAYIN_ZAMANI
    try:
        kayit = json.load(open(yol, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        kayit = {}
    degisti = False
    for g in gunler:
        if g not in kayit:
            z = bul(f"{kok}/{g}.json")
            if z:
                kayit[g] = z
                degisti = True
    if degisti:
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        json.dump(dict(sorted(kayit.items())), open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return kayit


def yayin_durumu(k, yz=None):
    """14.12 (paket132; dis inceleme): kayit d+1 acilisindan ONCE yazildiysa ZAMANINDA, sonra yazildiysa GEC_YAYIN.
    GEC_YAYIN gunleri gerceklesebilir (d+1 acilis) olcume girmez; ayrica sayilir. Eski kayitlarda uretim_utc'den turetilir."""
    # 16.12 (paket152): once DEPOYA ILK COMMIT zamani (gercek yayin); yoksa uretim zamani (eski davranis, 'uretim' kaynakli sayilir).
    if yz and k.get("gun") in yz:
        return "ZAMANINDA" if yz[k["gun"]] < d1_acilis_utc(k["gun"]) else "GEC_YAYIN"
    if k.get("yayin"):
        return k["yayin"]
    u = k.get("uretim_utc")
    if not u or not k.get("gun"):
        return "BILINMIYOR"
    return "ZAMANINDA" if u[:16] < d1_acilis_utc(k["gun"]) else "GEC_YAYIN"


def yayin_kaniti(k, yz):
    """21.12 (paket195; dis inceleme 21.12 madde 1): ORTAK YAYIN KAYDI - aday tablosu, FTA, Pine politikasi, golge kollar, yakalama ve
    golge defter ayni kurali kullanir. Yalniz DEPOYA ILK COMMIT zamani kanittir:
      ZAMANINDA (commit < d+1 acilisi) | GEC_YAYIN (commit >= d+1 acilisi) | KANIT_YOK (commit kaydi yok; uretim saati kanit sayilmaz).
    Olcume yalniz ZAMANINDA girer. yz None ise (git gecmisi olmayan test/yerel calisma) eski yayin_durumu kuralina duser."""
    if yz is None:                                                     # eski davranis (yalniz testler/yerel): GEC_YAYIN disi olculur
        return "GEC_YAYIN" if yayin_durumu(k) == "GEC_YAYIN" else "ZAMANINDA"
    g = k.get("gun")
    if not g or g not in yz:
        return "KANIT_YOK"
    return "ZAMANINDA" if yz[g] < d1_acilis_utc(g) else "GEC_YAYIN"


def onayli(yol=None):
    return onay_tarihi(yol) is not None


def onay_tarihi(yol=None):
    """14.12 (paket132): yalniz Durum satiri (arastirma_defteri.durum_onay_tarihi)."""
    from arastirma_defteri import durum_onay_tarihi
    return durum_onay_tarihi(yol or ON_KAYIT)


def ceyrek(g):
    return f"{g[:4]}Q{(int(g[5:7]) - 1) // 3 + 1}"


def iz(yol):
    try:
        return hashlib.sha256(open(yol, "rb").read()).hexdigest()[:12]
    except Exception:                                                  # noqa: BLE001
        return None


def gunluk_seri(son_n=None):
    """{gun: {kod: (acilis, kapanis, hacim)}} - BIST resmi gunluk arsiv."""
    out = {}
    for f in sorted(glob.glob(f"{ARSIV}/*/*/*.json.gz"))[-(son_n or 10 ** 6):]:
        try:
            d = json.load(gzip.open(f))
            gun = d.get("tarih") or "-".join(f.split("/")[-3:]).replace(".json.gz", "")
            out[gun] = {k: (float(v[0] or 0), float(v[3]), float(v[4] or 0)) for k, v in d["veri"].items() if v and v[3]}
        except Exception:                                              # noqa: BLE001
            continue
    return dict(sorted(out.items()))


def seans(x):
    """Kaydin seansi: eventId'deki bar zamani (son alan), yoksa bar_kapanis_utc, yoksa zaman_utc."""
    e = str(x.get("eventId") or "")
    m = re.search(r"(\d{4}-\d{2}-\d{2})T\d{2}:\d{2}", e.split("|")[-1]) if "|" in e else None
    if m:
        return m.group(1)
    return str(x.get("bar_kapanis_utc") or x.get("zaman_utc") or "")[:10]


def canli_kayitlar(gun):
    yollar = CANLI + [CANLI_AY.format(ay=gun[:7].replace("-", "_"))]
    out, var = {}, []
    for y in yollar:
        try:
            d = json.load(open(y, encoding="utf-8"))
            var.append(y)
        except Exception:                                              # noqa: BLE001
            continue
        for x in d.get("sinyal_gecmisi") or d.get("sinyaller") or []:
            if seans(x) == gun and not re.search(r"golge|test", str(x.get("schemaVersion", "")), re.I):
                out[x.get("eventId") or json.dumps(x, sort_keys=True)] = x
    return list(out.values()), var


def alarm_bilesenleri(kayit):
    giris = {x.get("sembol") for x in kayit if x.get("sinyal") in GIRIS_TUR and x.get("karar") in AL_KARAR}
    risk = {x.get("sembol") for x in kayit if x.get("sinyal") in RISK}
    ozet = {x.get("sembol") for x in kayit if x.get("sinyal") == "GUNLUK_OZET"}
    return giris, risk, ozet


def temel_kume(gun):
    """Yalniz o gun BILINEN temel listeler. Donus: (kume, kaynak bilgisi, eksik nedenleri)."""
    t, bilgi, eksik = set(), {}, []
    try:
        p3 = json.load(open(P3_YOL, encoding="utf-8"))
        uret = str(p3.get("uretim_utc", ""))[:10]
        bilgi["P3"] = {"uretim": uret, "fiyat_tarihi": p3.get("fiyat_tarihi"), "iz": iz(P3_YOL)}
        if uret and uret <= gun:
            t |= set(p3.get("secilen") or [])
        else:
            eksik.append(f"P3 secimi seanstan sonra uretilmis ({uret})")
    except Exception:                                                  # noqa: BLE001
        eksik.append("P3 okunamadi")
    try:
        h = json.load(open(H6_YOL, encoding="utf-8"))
        aylar = [a for a in sorted(h["aylar"]) if str(h["aylar"][a].get("dondurma_utc", ""))[:10] <= gun]
        if aylar:
            a = h["aylar"][aylar[-1]]
            t |= set(a.get("G1") or []) | set(a.get("G2") or [])
            bilgi["H6"] = {"ay": aylar[-1], "dondurma": str(a.get("dondurma_utc", ""))[:16], "iz": iz(H6_YOL)}
        else:
            eksik.append("H6: seans gunu bilinen dondurulmus liste yok")
    except Exception:                                                  # noqa: BLE001
        eksik.append("H6 okunamadi")
    return t, bilgi, eksik


def spk_haric(gun):
    """14.12 (paket132; dis inceleme): NOKTA-ZAMAN. Eskiden kurum taramasinin yazdigi guncel suzgec.json okunuyor ve seanstan
    3 gun sonrasina kadar uretilmis snapshot kabul ediliyordu (sonraki bultenler gecmis listeye sizabilirdi). Artik suzgec
    spk_suzgec.hesapla(bugun=seans gunu) ile YENIDEN hesaplanir: yalniz tarihi <= seans gunu olan bultenler (ayni aksam
    yayimlanan bulten liste aksam yayimlandigi icin bilinir sayilir). Bulten arsivinin parmak izi kayda yazilir."""
    try:
        import spk_suzgec
        d = spk_suzgec.hesapla(bugun=dt.date.fromisoformat(gun))
    except Exception as e:                                             # noqa: BLE001
        return set(), {"hata": str(e)[:120]}, ["SPK suzgeci hesaplanamadi"]
    kayitlar = spk_suzgec.bulten_kayitlari()
    bilinen = [k for k in kayitlar if k.get("tarih") and k["tarih"] <= gun]
    son = max((k["tarih"] for k in bilinen), default=None)
    bilgi = {"yontem": "nokta-zaman (spk_suzgec.hesapla, bulten tarihi <= seans)", "son_bulten_tarihi": son,
             "bulten_sayisi": len(bilinen), "iz": iz("data/spk_tedbir/arsiv.json")}
    if not son:
        return set(), bilgi, ["SPK bulten arsivi bos"]
    if (dt.date.fromisoformat(gun) - dt.date.fromisoformat(son)).days > 21:
        return set(), bilgi, [f"SPK bulten arsivi bayat (son bulten {son})"]
    return set(d.get("gercek_para_haric") or []), bilgi, []


def tablo(gun, seri, uyeler, temel, giris, risk, spk):
    gunler = list(seri)
    if gun not in seri or gunler.index(gun) < RS_GUN:
        return None
    once, bugun = seri[gunler[gunler.index(gun) - RS_GUN]], seri[gun]
    rs = {k: bugun[k][1] / once[k][1] - 1 for k in uyeler if k in bugun and k in once and once[k][1] > 0}
    if len(rs) < 30:
        return None
    ev = float(np.mean(list(rs.values())))
    sira = sorted(rs, key=lambda k: -rs[k])
    ust = set(sira[:max(1, int(round(len(sira) * DILIM)))])
    satir = []
    for k in sira:
        F, T, A, C = int(k in ust), int(k in temel), int(k in giris), int(k in risk)
        skor = F + T + A
        neden = (["SPK"] if k in spk else []) + (["SKOR<2"] if skor < 2 else []) + (["CELISKI"] if C else [])
        satir.append({"kod": k, "F": F, "T": T, "A": A, "C": C, "skor": skor, "rs20_puan": round((rs[k] - ev) * 100, 2),
                      "neden": neden, "kombinasyon": "+".join(b for b, v in (("F", F), ("T", T), ("A", A)) if v) or "-"})
    uygun = sorted([r for r in satir if not r["neden"]], key=lambda r: (-r["skor"], -r["rs20_puan"]))
    arastir = [r["kod"] for r in uygun[:ILK_N]]
    for r in satir:
        r["durum"] = "ARASTIR" if r["kod"] in arastir else ("IZLE" if r["skor"] >= 2 and "SPK" not in r["neden"] else "ELENDI")
        if r["durum"] == "IZLE" and not r["neden"]:
            r["neden"] = ["ILK3_DISI"]
    return {"gun": gun, "veri_kesimi": gun, "uye": len(rs), "fiyatsiz_uye": sorted(set(uyeler) - set(rs)), "arastir": arastir,
            "izle": [r["kod"] for r in satir if r["durum"] == "IZLE"], "satirlar": satir}     # TUM evren saklanir


def uygun_havuz(k):
    """Plasebo ve kontrol icin o gun uygun (SPK ve celiski vetosu yok) uyeler."""
    return [r["kod"] for r in k.get("satirlar", []) if "SPK" not in r["neden"] and not r.get("C")]


_ADV = {}


def adv_gun(seri, gunler, i):
    """i gunu icin tum uyelerin 20 gunluk ortalama TL hacmi (onbellekli; plasebo hizi icin)."""
    a = (id(seri), i)
    if a not in _ADV:
        top = {}
        for g in gunler[max(0, i - 19):i + 1]:
            for k, v in seri[g].items():
                top.setdefault(k, []).append(v[1] * v[2])
        _ADV[a] = {k: float(np.mean(x)) for k, x in top.items() if np.mean(x) > 0}
    return _ADV[a]


def adv(seri, gunler, i, kod):
    return adv_gun(seri, gunler, i).get(kod)


def eslesmis(kod, i, seri, gunler, havuz, sektor, haric):
    d = adv_gun(seri, gunler, i)
    a = d.get(kod)
    if a is None:
        return None
    adaylar = [k for k in havuz if k not in haric and k in d]
    ayni = [k for k in adaylar if sektor.get(k) == sektor.get(kod)] or adaylar
    return min(ayni, key=lambda k: abs(np.log(d[k] / a))) if ayni else None


def getiri(seri, gunler, i, kod, gercek):
    """gercek: d+1 acilis -> d+10 kapanis; degilse d kapanis -> d+10 kapanis. Fiyat yoksa None."""
    son = gunler[i + H]
    if kod not in seri[son]:
        return None
    if gercek:
        g1 = gunler[i + 1]
        if kod not in seri[g1] or seri[g1][kod][0] <= 0:
            return None
        return seri[son][kod][1] / seri[g1][kod][0] - 1
    return seri[son][kod][1] / seri[gunler[i]][kod][1] - 1 if kod in seri[gunler[i]] else None


def gun_farki(secim, i, seri, gunler, havuz, sektor, gercek, kodlu=False):
    f, dislanan, kod_fark = [], 0, {}
    for kod in secim:
        kon = eslesmis(kod, i, seri, gunler, havuz, sektor, set(secim))
        r = getiri(seri, gunler, i, kod, gercek)
        rk = getiri(seri, gunler, i, kon, gercek) if kon else None
        if r is None or rk is None:
            dislanan += 1
            continue
        v = (r - rk) * 100 - MALIYET
        f.append(v)
        kod_fark[kod] = v
    return (f, dislanan, kod_fark) if kodlu else (f, dislanan)


def olc(kayitlar, seri, sektor, bas=None, sayac=None, yz=None):
    """14.12 (paket132; dis inceleme): aday bazinda fark saklanir (kombinasyon kirilimi aday bazinda); butun adaylari
    dislanan gun satir uretmez ama 'olculemeyen' olarak sayilir; GEC_YAYIN gunleri olcume girmez, ayrica sayilir."""
    gunler = list(seri)
    satir = []
    sayac = sayac if sayac is not None else {}
    for k_ in ("adayli", "olgun", "olculemeyen", "gec_yayin", "yayin_commit", "yayin_uretim", "yayin_kaniti_yok"):
        sayac.setdefault(k_, 0)
    for gun, k in sorted(kayitlar.items()):
        if gun not in seri or k.get("durum") == "VERI_EKSIK" or not k.get("arastir") or (bas and gun < bas):
            continue
        sayac["adayli"] += 1
        sayac["yayin_commit" if yz and gun in yz else "yayin_uretim"] += 1
        yk = yayin_kaniti(k, yz)                                       # paket195: ortak yayin kaydi
        if yk != "ZAMANINDA":
            sayac["gec_yayin" if yk == "GEC_YAYIN" else "yayin_kaniti_yok"] += 1
            continue
        i = gunler.index(gun)
        if i + H >= len(gunler):
            continue
        sayac["olgun"] += 1
        havuz = uygun_havuz(k)
        fg, dg, kod_fark = gun_farki(k["arastir"], i, seri, gunler, havuz, sektor, True, kodlu=True)
        fk, _ = gun_farki(k["arastir"], i, seri, gunler, havuz, sektor, False)
        if not fg:
            sayac["olculemeyen"] += 1
            continue
        kmb = {r["kod"]: r["kombinasyon"] for r in k["satirlar"] if r["kod"] in k["arastir"]}
        satir.append({"gun": gun, "fark_pct": float(np.mean(fg)), "kapanis_fark_pct": float(np.mean(fk)) if fk else None,
                      "aday": len(fg), "dislanan_t10": dg, "kodlar": k["arastir"], "kombinasyon": kmb,
                      "aday_fark": {kod: round(v, 4) for kod, v in kod_fark.items()}})
    return satir


_TK_VEK = {}


def _takvim_vektor(kod, i, seri, gunler, havuz, sektor, haric):
    """Pozisyonun H gunluk goreli getiri vektoru (aday - eslesmis kontrol, %, maliyet giris/cikis gunune yari yari) ya da None."""
    a = (id(seri), kod, i, frozenset(haric))   # paket169: kontrol secimi 'haric'e bagli; anahtarda yoksa plasebo onbellekten yanlis kontrol alirdi
    if a in _TK_VEK:
        return _TK_VEK[a]
    kon = eslesmis(kod, i, seri, gunler, havuz, sektor, haric)
    v = None
    if kon:
        v = []
        for j in range(1, H + 1):
            g, g0 = gunler[i + j], gunler[i + j - 1]
            try:
                if j == 1:
                    r = seri[g][kod][1] / seri[g][kod][0] - seri[g][kon][1] / seri[g][kon][0]
                else:
                    r = seri[g][kod][1] / seri[g0][kod][1] - seri[g][kon][1] / seri[g0][kon][1]
            except (KeyError, ZeroDivisionError):
                r = None
            v.append(None if r is None else r * 100 - (MALIYET / 2 if j in (1, H) else 0.0))
    _TK_VEK[a] = v
    return v


def takvim_plasebo(girisler, seri, sektor, gercek_ort, n=SIM, tohum=20261217, son_gun=None):
    """17.12 (paket163; Ek 3): her giris gununde havuzdan rastgele ayni sayida hisse, ayni kontrol ve takvim kurali. p = plasebo
    ortalamasinin (aktif gun ortalamasi) gercek ortalamaya esit ya da ustunde oldugu oran.
    paket169 (17.12; tekrarlanabilirlik): son_gun verilirse yalniz o gune kadar (dahil) olan gunler ve o gune ETKI EDEN girisler kullanilir.
    Girisler gune gore sirali ve tohum sabit oldugundan ayni onek her calismada AYNI p'yi verir (sonradan eklenen girisler rastgele
    sayi dizisini degistirmez)."""
    gunler = list(seri)
    k_son = gunler.index(son_gun) if son_gun is not None else len(gunler) - 1
    girisler = [g for g in sorted(girisler, key=lambda x: x[0]) if g[0] + 1 <= k_son]
    rng = np.random.default_rng(tohum)
    sim = []
    for _ in range(n):
        top, say = {}, {}
        for i, k_say, havuz in girisler:
            sec = rng.choice(havuz, min(k_say, len(havuz)), replace=False) if havuz else []
            for kod in sec:
                v = _takvim_vektor(kod, i, seri, gunler, havuz, sektor, set(sec))
                if not v:
                    continue
                for j, r in enumerate(v, start=1):
                    if r is not None and i + j <= k_son:
                        g = gunler[i + j]
                        top[g] = top.get(g, 0.0) + r
                        say[g] = say.get(g, 0) + 1
        if top:
            sim.append(float(np.mean([top[g] / say[g] for g in top])))
    return round(float((np.array(sim) >= gercek_ort).mean()), 4) if sim else None


def takvim_olcum(kayitlar, seri, sektor, bas=None, yz=None):
    """17.12 (paket162; Ek 3 adayi, BILGI): takvim zamanli portfoy. Her ARASTIR adayi d+1 acilis -> d+10 kapanis tutulur, eslesmis
    kontrolle (ayni kural) gunluk goreli getiri; maliyet %0,25 gidis-donus (giris ve cikis gunune yari yari). Her takvim gunu o gun
    tutulan pozisyonlarin esit agirlikli ortalamasi -> tek gunluk seri (pencereler ortusmez). Gec yayin / yayin kaniti yok gunler girmez."""
    gunler = list(seri)
    top, say, girisler = {}, {}, []
    for gun, k in sorted(kayitlar.items()):
        if gun not in seri or k.get("durum") == "VERI_EKSIK" or not k.get("arastir") or (bas and gun < bas):
            continue
        if yayin_kaniti(k, yz) != "ZAMANINDA":                         # paket195: ortak yayin kaydi
            continue
        i = gunler.index(gun)
        if i + H >= len(gunler):
            continue
        havuz = uygun_havuz(k)
        girisler.append((i, len(k["arastir"]), havuz))
        for kod in k["arastir"]:
            v = _takvim_vektor(kod, i, seri, gunler, havuz, sektor, set(k["arastir"]))
            if not v:
                continue
            for j, r in enumerate(v, start=1):
                if r is None:
                    continue
                g = gunler[i + j]
                top[g] = top.get(g, 0.0) + r
                say[g] = say.get(g, 0) + 1
    # paket169 (17.12; tekrarlanabilirlik): bir gunun degeri, o gunu kapsayan TUM giris gruplari (d-10..d-1) olgunlasinca kesinlesir.
    # Kesinlesmemis son gunler seriye girmez; boylece serinin her oneki sonraki calismalarda degismez.
    sira = {g: k for k, g in enumerate(gunler)}
    kesin_son = len(gunler) - H
    seri_g = [(g, top[g] / say[g]) for g in sorted(top) if sira[g] <= kesin_son]
    bekleyen = sum(1 for g in top if sira[g] > kesin_son)
    x = [v for _, v in seri_g]
    return {"aktif_gun": len(x), "kesinlesmemis_gun": bekleyen, "_girisler": girisler, "ort_gunluk_pct": round(float(np.mean(x)), 4) if x else None,
            "nw_t_lag5": round(nw_t(x, lag=5), 2) if len(x) >= 10 and nw_t(x, lag=5) is not None else None,
            "ilk_gun": seri_g[0][0] if seri_g else None, "son_gun": seri_g[-1][0] if seri_g else None,
            "seri": [[g, round(v, 4)] for g, v in seri_g]}


def nw_t(x, lag=H - 1):
    x = np.asarray(x, dtype=float)
    n = len(x)
    if n < lag + 5:
        return None
    e = x - x.mean()
    var = (e @ e) / n + sum(2 * (1 - l / (lag + 1)) * (e[l:] @ e[:-l]) / n for l in range(1, lag + 1))
    return float(x.mean() / np.sqrt(var / n)) if var > 0 else None


def blok_bootstrap(x, blok=H, n=BOOT):
    x = np.asarray(x, dtype=float)
    if len(x) < 2 * blok:
        return None
    rng = np.random.default_rng(TOHUM + 7)
    k = int(np.ceil(len(x) / blok))
    ort = [np.mean(np.concatenate([x[s:s + blok] for s in rng.integers(0, len(x) - blok + 1, k)])[:len(x)]) for _ in range(n)]
    return [round(float(np.percentile(ort, 2.5)), 3), round(float(np.percentile(ort, 97.5)), 3)]


def plasebo(satir, kayitlar, seri, sektor, gercek, n=SIM):
    if not satir or gercek is None:
        return None
    rng = np.random.default_rng(TOHUM)
    gunler = list(seri)
    say = 0
    for _ in range(n):
        top = []
        for s in satir:
            i = gunler.index(s["gun"])
            havuz = uygun_havuz(kayitlar[s["gun"]])
            sec = list(rng.choice(havuz, size=min(len(s["kodlar"]), len(havuz)), replace=False))
            f, _ = gun_farki(sec, i, seri, gunler, havuz, sektor, True)
            if f:
                top.append(np.mean(f))
        say += float(np.mean(top)) >= gercek if top else 0
    return round(say / n, 4)


def tekrar_orani(satir):
    son, tekrar, toplam = {}, 0, 0
    for j, s in enumerate(satir):
        for kod in s["kodlar"]:
            toplam += 1
            if kod in son and j - son[kod] < H:
                tekrar += 1
            son[kod] = j
    return round(tekrar / toplam, 3) if toplam else None


def kayit_kur(gun, seri, uyeler):
    kayit_alarm, kaynaklar = canli_kayitlar(gun)
    giris, risk, ozet = alarm_bilesenleri(kayit_alarm)
    temel, tbilgi, teksik = temel_kume(gun)
    spk, sbilgi, seksik = spk_haric(gun)
    eksik = teksik + seksik
    if len(ozet) < MIN_OZET_KAPSAMA:
        eksik.append(f"canli alarm kapsamasi dusuk: {len(ozet)} sembol GUNLUK_OZET (< {MIN_OZET_KAPSAMA})")
    t = tablo(gun, seri, uyeler, temel, giris, risk, spk)
    if t is None:
        eksik.append("fiyat verisi yetersiz")
        t = {"gun": gun, "veri_kesimi": gun, "arastir": [], "izle": [], "satirlar": []}
    fyol = f"{ARSIV}/{gun[:4]}/{gun[5:7]}/{gun[8:]}.json.gz"
    t.update({"durum": "VERI_EKSIK" if eksik else "TAMAM", "eksik": eksik,
              "kaynak": {"fiyat": {"gun": gun, "dosya": fyol, "iz": iz(fyol)},
                         "alarm": {"dosyalar": kaynaklar, "iz": {y: iz(y) for y in kaynaklar}, "kayit": len(kayit_alarm),
                                   "ozet_sembol": len(ozet), "giris_turleri": sorted(GIRIS_TUR)},
                         "temel": tbilgi, "spk": sbilgi, "uyelik_iz": iz(UYELIK)}})
    if eksik:
        t["arastir_veri_eksik_olmasaydi"] = t.pop("arastir")          # bilgi; hukme girmez
        t["arastir"] = []
    return t


def takvim_hukum(kayit, seri, sektor, bas=None, yz=None, kok=None, n_sim=SIM, simdi=None, onay=None):
    """paket169 (17.12): takvim zamanli olcum + plasebo + Ek 3 resmi bakis kaydi tek yerde. Atlanan bakis (ornegin 82'den 84'e
    gecis) yeniden kurulurken plasebo O ONEKLE yeniden hesaplanir; gun gun ve toplu islem ayni istatistigi, plaseboyu ve karari verir."""
    import ardisik_karar as ak
    tk = takvim_olcum(kayit, seri, sektor, bas=bas, yz=yz)
    girisler = tk.pop("_girisler")
    ort = tk["ort_gunluk_pct"]
    tk["plasebo_p"] = (takvim_plasebo(girisler, seri, sektor, ort, n=n_sim, son_gun=tk["son_gun"])
                       if tk["aktif_gun"] >= 10 and ort is not None else None)
    onayli = ak.ek1_onayli(ak.EK3) if onay is None else onay
    if not onayli or tk.get("hata"):
        return tk, None
    xs = [v for _, v in tk["seri"]]
    tarihler = [g for g, _ in tk["seri"]]

    def ek_fn(onek):
        if not onek or float(np.mean(onek)) <= 0:
            return False
        pb = takvim_plasebo(girisler, seri, sektor, float(np.mean(onek)), n=n_sim, son_gun=tarihler[len(onek) - 1]) if len(onek) >= 10 else None
        return None if pb is None else pb < 0.05

    tz = nw_t(xs, lag=5) if len(xs) >= 10 else None
    # canli bakis da AYNI fonksiyonla (yayimlanan seri degerleri, ayni onek, ayni tohum): gun gun = toplu
    ard = ak.kayitli_karar("ADAY_TAKVIM", tz, len(xs), ek_kosul=bool(ek_fn(xs)),
                           gozlem=xs, z_fn=lambda o: nw_t(o, lag=5), ek_fn=ek_fn, veri_kesimi=tk.get("son_gun"), tarihler=tarihler,
                           kok=kok, simdi=simdi, onay=True)
    ard["etiket"] = "DUSUK GUC (1 puanda ~%22; KENAR_YOK = olculemedi)"
    return tk, ard


def ozet_kur(kayit, s, bas, p, simdi, sayac=None, takvim=None, ard_takvim=None):
    x = [r["fark_pct"] for r in s]
    ort = float(np.mean(x)) if x else None
    t_ = nw_t(x)
    hk = "BEKLIYOR" if len(s) < MIN_GUN_HUKUM else ("GECTI" if ort > 0 and (t_ or 0) >= 2 and p is not None and p < 0.05 else
                                                   "TERS" if (t_ or 0) <= -2 else "KENAR_YOK")
    # 15.12 (paket134): grup-ardisik karar (ON_KAYIT_ARDISIK.md). Onayliysa resmi bakislarda erken hukum/beyhudelik; onaysizsa bilgi.
    import ardisik_karar as ak
    # 16.12 (paket152): resmi bakislar data/ardisik/ADAY_TABLOSU.jsonl'e yalniz ekleme ile yazilir; ilk sonlandiran hukum sabittir;
    # atlanan bakis ilk n olculen gunle yeniden kurulur (plasebo onekte hesaplanmaz -> erken gecis verilmez, beyhudelik verilebilir).
    ard = ak.kayitli_karar("ADAY_TABLOSU", t_, len(s), ek_kosul=bool(ort is not None and ort > 0 and p is not None and p < 0.05),
                           gozlem=x, z_fn=nw_t, ek_fn=lambda o: False if (not o or float(np.mean(o)) <= 0) else None,
                           veri_kesimi=s[-1]["gun"] if s else None, tarihler=[r["gun"] for r in s])
    if ard.get("onayli") and hk != "TERS":
        if ard.get("durum") in ("ERKEN_GECTI", "SON_GECTI"):
            hk = "GECTI" + (" (erken)" if ard["durum"] == "ERKEN_GECTI" else "")
        elif ard.get("durum") == "BEYHUDE":
            hk = "KENAR_YOK (erken, beyhude)"
        elif ard.get("durum") == "SON_GECMEDI":
            hk = "KENAR_YOK"
    # 17.12 (paket163): Ek 3 onayliysa hukum TAKVIM ZAMANLI olcumle (ADAY_TAKVIM plani: 250 aktif gun, beyhudeliksiz, DUSUK GUC);
    # eski (ortusen pencere) olcum ve Ek 2 karari bilgi olarak kalir.
    if ard_takvim is not None:                                         # paket169: takvim_hukum() hesaplar (atlanan bakista onek plasebosu)
        xs = [v for _, v in takvim["seri"]]
        tz = nw_t(xs, lag=5) if len(xs) >= 10 else None
        hk_eski = hk
        hk = "BEKLIYOR"
        if ard_takvim.get("durum") in ("ERKEN_GECTI", "SON_GECTI"):
            hk = "GECTI" + (" (erken)" if ard_takvim["durum"] == "ERKEN_GECTI" else "")
        elif ard_takvim.get("durum") == "SON_GECMEDI":
            hk = "KENAR_YOK (olculemedi; dusuk guc)" if (tz or 0) > -2 else "TERS"
        ard_takvim["eski_olcum_hukmu_bilgi"] = hk_eski
    ileri = {g: k for g, k in kayit.items() if not bas or g >= bas}
    kmb = sorted({kb for r in s for kb in r["kombinasyon"].values()})
    kf = [r["kapanis_fark_pct"] for r in s if r["kapanis_fark_pct"] is not None]
    return {"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "kayit_gunu": len(ileri),
            "veri_eksik_gunu": sum(k.get("durum") == "VERI_EKSIK" for k in ileri.values()),
            "temiz_bos_liste_gunu": sum(k.get("durum") != "VERI_EKSIK" and not k.get("arastir") for k in ileri.values()),
            "olculen_gun": len(s), "gereken_gun": MIN_GUN_HUKUM, "olcum": "gerceklesebilir (d+1 acilis -> d+10 kapanis)",
            "ort_fark_pct": round(ort, 3) if ort is not None else None, "nw_t": round(t_, 2) if t_ is not None else None,
            "bootstrap95": blok_bootstrap(x), "plasebo_p": p, "hukum": hk,
            "bilgi_kapanis_kapanis_ort_pct": round(float(np.mean(kf)), 3) if kf else None,
            "t10_dislanan": sum(r["dislanan_t10"] for r in s), "tekrar_orani": tekrar_orani(s),
            # 14.12 (paket132): kombinasyon ortalamasi ADAY bazinda (ayni gundeki F+T+A ve F+T adaylari ayri gruplara)
            "kombinasyon": {kb: {"ort": round(float(np.mean(v)), 3), "aday": len(v)} for kb in kmb
                            for v in [[f for r in s for kod, f in (r.get("aday_fark") or {}).items() if r["kombinasyon"].get(kod) == kb]] if v},
            "gun_sayaci": dict(sayac or {}), "ardisik": ard, "ardisik_takvim": ard_takvim}


def main():
    if not onayli():
        print("Aday tablosu: ON_KAYIT_ADAY_TABLOSU.md ONAYLANDI degil; calismadi.")
        return 0
    u = json.load(open(UYELIK, encoding="utf-8"))
    sektor = {k: v["sektor"] for k, v in json.load(open(HARITA, encoding="utf-8"))["harita"].items()}
    seri = gunluk_seri()      # paket169 (17.12): tum arsiv; 260 gunluk kayan pencere Ek 3'un erken gunlerini sonradan dusurup onekleri degistirirdi
    os.makedirs(f"{CIKTI}/gunluk", exist_ok=True)
    simdi = dt.datetime.now(dt.timezone.utc)
    tamam = [g for g in seri if g < simdi.date().isoformat() or simdi.hour * 60 + simdi.minute >= 15 * 60 + 30]
    gun = max(tamam) if tamam else None
    if gun:
        yol = f"{CIKTI}/gunluk/{gun}.json"
        if not os.path.exists(yol):                                    # DEGISMEZ: bir gun bir kez yazilir
            t = kayit_kur(gun, seri, u["donemler"].get(ceyrek(gun), {}).get("uyeler", []))
            t["uretim_utc"] = simdi.strftime("%Y-%m-%dT%H:%M")
            # 14.12 (paket132): karar kesimi ve yayin zamani; d+1 acilisindan sonra yazilan kayit GEC_YAYIN (olcume girmez)
            t["karar_kesim_tr"] = f"{gun} 18:10 (seans kapanisi; kaynaklar bu ana kadar bilinenle sinirli)"
            t["d1_acilis_utc"] = d1_acilis_utc(gun)
            t["yayin"] = "ZAMANINDA" if t["uretim_utc"] < t["d1_acilis_utc"] else "GEC_YAYIN"
            json.dump(t, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    kayit = {os.path.basename(f)[:10]: json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(f"{CIKTI}/gunluk/*.json"))}
    bas = onay_tarihi()
    sayac = {}
    yz = yayin_zamanlari(sorted(kayit))
    s = olc(kayit, seri, sektor, bas=bas, sayac=sayac, yz=yz)
    ort = float(np.mean([r["fark_pct"] for r in s])) if s else None
    p = plasebo(s, kayit, seri, sektor, ort) if len(s) >= 10 else None
    try:                              # 17.12 (paket162-163, 169): takvim zamanli olcum; Ek 3 onayliysa hukum bununla
        tk, ard_tk = takvim_hukum(kayit, seri, sektor, bas=bas, yz=yz)
    except Exception as e:            # noqa: BLE001
        tk, ard_tk = {"hata": f"{type(e).__name__}: {str(e)[:120]}"}, None
    ozet = ozet_kur(kayit, s, bas, p, simdi, sayac, takvim=tk, ard_takvim=ard_tk)
    hk = ozet["hukum"]
    json.dump({"ozet": ozet, "olcum": s, "takvim": tk}, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    son = kayit.get(gun) if gun else None
    import ardisik_karar as _ak
    L = ["# Gunluk aday tablosu (golge olcum; tavsiye degildir)", "",
         f"Uretim {ozet['uretim_utc']} UTC | ileri kayit {ozet['kayit_gunu']} gun (veri eksik {ozet['veri_eksik_gunu']}, temiz bos liste "
         f"{ozet['temiz_bos_liste_gunu']}) | olculen {len(s)}/{MIN_GUN_HUKUM} | ort. fark {ozet['ort_fark_pct']} | NW t {ozet['nw_t']} | "
         f"bootstrap {ozet['bootstrap95']} | plasebo p {p} | **{hk}**", "",
         f"Takvim zamanli olcum (Ek 3 adayi, bilgi): aktif gun {tk.get('aktif_gun')}, gunluk ort. {tk.get('ort_gunluk_pct')} puan, "
         f"NW t (gecikme 5) {tk.get('nw_t_lag5')}, plasebo p {tk.get('plasebo_p')}, kesinlesmemis (giris gruplari olgunlasmamis) gun "
         f"{tk.get('kesinlesmemis_gun')}" + (f" | HATA {tk['hata']}" if tk.get("hata") else "")
         + (f" | HUKUM OLCUMU (Ek 3): {ozet['ardisik_takvim'].get('durum')} n {ozet['ardisik_takvim'].get('n')}/250, esik "
            f"{ozet['ardisik_takvim'].get('esik') or ozet['ardisik_takvim'].get('sonraki_esik')}; {ozet['ardisik_takvim']['etiket']}"
            if ozet.get("ardisik_takvim") else " (bilgi; Ek 3 onaysiz)") + ".", "",
         f"Bagliyici olcum: {ozet['olcum']}. Bilgi: kapanistan kapanisa {ozet['bilgi_kapanis_kapanis_ort_pct']}; kombinasyon kirilimi "
         f"{ozet['kombinasyon'] or '-'}; tekrar orani {ozet['tekrar_orani']}; T+10 fiyati olmadigi icin dislanan {ozet['t10_dislanan']}.",
         f"Gun sayaci: adayli {sayac.get('adayli', 0)}, olgun (T+10 doldu) {sayac.get('olgun', 0)}, olculemeyen (tum adaylar dislandi) "
         f"{sayac.get('olculemeyen', 0)}, gec yayin (d+1 acilisindan sonra yayimlandi; olcume girmez) {sayac.get('gec_yayin', 0)}. "
         f"Yayin zamani kaynagi: depoya ilk commit {sayac.get('yayin_commit', 0)} gun, uretim zamani (commit bulunamadi) {sayac.get('yayin_uretim', 0)} gun.",
         f"Grup-ardisik ({'ONAYLI' if ozet['ardisik'].get('onayli') else 'bilgi; ON_KAYIT_ARDISIK onaysiz'}): durum {ozet['ardisik'].get('durum')}, "
         f"sonraki resmi bakis {ozet['ardisik'].get('sonraki_bakis_n')}. olculen gunde z >= {ozet['ardisik'].get('sonraki_esik')}, "
         f"kosullu guc {ozet['ardisik'].get('kosullu_guc')}.",
         # 16.12 (paket159; kurul P0): kural surumu ve esik raporda acik
         f"Kural surumu: ON_KAYIT_ARDISIK{' + EK2 (esik carpani ' + str(_ak.PLANLAR['ADAY_TABLOSU'].get('carpan')) + ')' if _ak.PLANLAR['ADAY_TABLOSU'].get('carpan') else ' (kalibrasyonsuz)'}; "
         f"resmi bakis esikleri {', '.join(str(x) for x in _ak.plan_sinirlari('ADAY_TABLOSU'))}.", ""]
    if son:
        onc = " (onay oncesi seans; hukme girmez)" if bas and son["gun"] < bas else ""
        L += [f"## {son['gun']}{onc} - durum {son.get('durum', '-')}", ""]
        if son.get("eksik"):
            L += [f"- VERI_EKSIK: {'; '.join(son['eksik'])} (bu gun hukme girmez)"]
        L += [f"- ARASTIR: {', '.join(son.get('arastir') or []) or '(bos)'}", f"- IZLE: {', '.join(son.get('izle') or []) or '-'}", "",
              "| Kod | Durum | F | T | A | Celiski | Skor | RS20 (puan) | Neden |", "|---|---|---|---|---|---|---|---|---|"]
        for r in sorted(son.get("satirlar", []), key=lambda r: ({"ARASTIR": 0, "IZLE": 1, "ELENDI": 2}[r["durum"]], -r["skor"], -r["rs20_puan"]))[:20]:
            L.append(f"| {r['kod']} | {r['durum']} | {r['F']} | {r['T']} | {r['A']} | {r['C']} | {r['skor']} | {r['rs20_puan']} | {', '.join(r['neden']) or '-'} |")
    L += ["", "F: 20 seanslik goreli guc ust %20. T: o gun bilinen P3 sepeti ya da H6 G1/G2. A: canli GIRIS turu sinyal + AL karari. "
          "Celiski: ayni seans risk/cikis sinyali. Tum evren JSON kaydinda. ARASTIR bir alim onerisi DEGILDIR.", "", "Gozlem amaclidir, tavsiye degildir."]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    from arastirma_defteri import deneme_ekle, evren_bilgisi
    deneme_ekle(f"{CIKTI}/deneme_kaydi.json", ON_KAYIT, {"ADAY_TABLOSU": hk}, guncelleme_utc=ozet["uretim_utc"], **evren_bilgisi("ILERI"))
    print(f"Aday tablosu: {gun} {son.get('durum') if son else '-'} ARASTIR {son.get('arastir') if son else None} | {hk} ({len(s)}/{MIN_GUN_HUKUM})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
