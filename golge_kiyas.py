"""V163.2 (canli) - V163.3 ADAY GOLGE kiyasi (08.12.2026, paket91).

Kurul K2/K3: V163.3 yalniz hata duzeltmesidir (Kural 7 serbest). Canliya alinmadan once golgede
teknik kabul olcutlerini gecmelidir (ON_KAYIT_V163_3_GECIS.md). Bu betik o olcutleri OTOMATIK hesaplar.
Hukum vermez; getiri olcmez (getiri P2/H14'te, surum ayrimli). Yalniz teknik tutarlilik.

Girdi : data/tv_alerts_latest.json + data/arsiv/tv_alerts_*.json  (canli, v163.2)
        data/golge/tv_alerts_golge.json + data/golge/arsiv/tvgolge_*.json (golge, v163.3-golge)
Cikti : data/golge/kiyas.json, data/golge/kiyas.md

Kapsam (paket93): beklenen evren config/golge_kurulum.yml (kurulumda sabit). Sembol basina ilk tam seans = ilk golge
kaydinin gununden sonraki islem gunu. Her (sembol, seans): ikisi var / canli eksik / golge eksik / ikisi eksik.
Kiyas yalniz "ikisi var" seanslarinda. Bar anahtari
(sembol, interval, barTime). Kayip olcusu ham alarm farki DEGIL: golge GUNLUK_OZET'teki risk_tel telemetrisi
(T4a) ve Pine'in gonderdigi ile arsive ulasanin farki (T4b). Zaman: kopru kabul (T5a) ve GitHub kalici yazim (T5b).
"""
import glob
import json
import os
import statistics
from datetime import datetime, timezone

CANLI = ["data/tv_alerts_latest.json"]
CANLI_DESEN = "data/arsiv/tv_alerts_*.json"
GOLGE = ["data/golge/tv_alerts_golge.json"]
GOLGE_DESEN = "data/golge/arsiv/tvgolge_*.json"
CIKTI = "data/golge"
RISK = ("ACIL_CIK", "POZ_AZALT")
# 08.12 (paket94): rapor bitisi = BIST takvimine gore son TAMAMLANMIS seans. GUNLUK_OZET seans sonunda (~15:00 UTC)
# gelir; kopru 2 dk'da bir aktarir. Arsiv gecikmesi payi: seans gunu 17:00 UTC'den once o gun "tamamlanmis" sayilmaz.
ARSIV_KESIM_UTC = (17, 0)
EK_ALANLAR = ("bar_kapanis_utc", "stop0", "rejim0", "pozsebep0", "risk_tel")


def _oku(yol):
    try:
        with open(yol, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def kayitlar(yollar, desen, golge):
    """eventId+zaman tekil kayit listesi; golge=True ise yalniz golge semali, False ise golge semasi DISARIDA."""
    gorulen, cikti = set(), []
    for yol in list(yollar) + sorted(glob.glob(desen)):
        d = _oku(yol) or {}
        for k in d.get("sinyal_gecmisi", []) or d.get("sinyaller", []):
            sv = str(k.get("schemaVersion", ""))
            if ("golge" in sv.lower()) != golge:
                continue
            a = (k.get("eventId"), k.get("zaman_utc"))
            if a in gorulen:
                continue
            gorulen.add(a)
            cikti.append(k)
    return cikti


def son_surum(golge):
    """31.12 (paket218): kiyas yalniz EN YENI golge surumuyle yapilir. V163.4 kurulunca sayim bastan baslar; V163.3 kayitlari arsivde kalir."""
    v = max((str(k.get("schemaVersion")) for k in golge), default=None)
    return v, [k for k in golge if str(k.get("schemaVersion")) == v]


def etiket_mi(k):
    """L1: ETK_* yalniz grafik etiketi kaydidir; alarm kiyasina girmez."""
    return str(k.get("sinyal", "")).startswith("ETK_")


def bar_anahtari(k):
    ev = str(k.get("eventId", ""))
    p = ev.split("|")
    bar = p[3] if len(p) >= 4 else ""
    return (k.get("sembol"), str(k.get("interval")), bar)


def bar_setleri(liste):
    s = {}
    for k in liste:
        s.setdefault(bar_anahtari(k), set()).add(k.get("sinyal"))
    return s


def _t(x):
    try:
        return datetime.fromisoformat(str(x).replace("Z", "+00:00"))
    except ValueError:
        return None


def seanslar(liste):
    """GUNLUK_OZET olan (sembol, gun) ciftleri: o sembol o seansi sonuna kadar calisti demektir."""
    return {(k.get("sembol"), str(k.get("zaman_utc", ""))[:10]) for k in liste if k.get("sinyal") == "GUNLUK_OZET"}


def _gun(k):
    p = str(k.get("eventId", "")).split("|")
    return (p[3] if len(p) >= 4 else str(k.get("zaman_utc", "")))[:10]


def risk_tel(s):
    """'acil:h/g/s[/b]|poz:h/g/s[/b]|gercek_kayip:n[|gercek_bekleyen:n]' -> dict; bozuksa None.
    (paket92 bicimi 3 sayi, paket93 bicimi 4 sayi: ham/gonderilen/sonen/bekleyen)"""
    try:
        p = dict(x.split(":", 1) for x in str(s).split("|"))
        a, b = [list(map(int, p[t].split("/"))) for t in ("acil", "poz")]
        if len(a) not in (3, 4) or len(b) not in (3, 4):
            return None
        a, b = (a + [0])[:4], (b + [0])[:4]
        return {"acil": a, "poz": b, "gercek_kayip": int(p["gercek_kayip"]),
                "gercek_bekleyen": int(p.get("gercek_bekleyen", 0))}
    except (ValueError, KeyError, TypeError, AttributeError):
        return None


def yeniden_kurulum_gunleri(golge):
    """14.12 (paket132; dis inceleme P0-1): gölge alarmin seans icinde YENIDEN KURULDUGU (sembol, gun) ciftleri, veriden.
    Pine telemetri sayaclari (acil/poz ham-gonderilen-sonen) seans basinda sifirlanir ve alarm yeniden kurulunca script o gunun
    TARIHSEL barlarini yeniden hesaplar; bu barlarda alert() gonderilmez ama _tPozGon/_tAcilGon sayaci artar (V163.3 satir ~2848).
    Isaretler: (a) ayni gun icinde bir sayacin azalmasi (yeni ornek), (b) manuel_poz girdisinin bir onceki kayda gore degismesi
    (girdi yalniz alarm yeniden kurularak degisir). Donus: {(sembol, gun): neden}."""
    out, son_mp = {}, {}
    for k in sorted(golge, key=lambda x: str(x.get("zaman_utc", ""))):
        sm, g = k.get("sembol"), _gun(k)
        if not sm or not g:
            continue
        mp = k.get("manuel_poz")
        if sm in son_mp and mp is not None and son_mp[sm][0] is not None and str(mp) != str(son_mp[sm][0]):
            out.setdefault((sm, g), f"manuel_poz {son_mp[sm][0]} -> {mp}")
        t = risk_tel(k.get("risk_tel"))
        if t and sm in son_mp and son_mp[sm][1] == g and son_mp[sm][2]:
            o = son_mp[sm][2]
            if any(a < b for a, b in zip(t["acil"][:3] + t["poz"][:3], o["acil"][:3] + o["poz"][:3])):
                out.setdefault((sm, g), "seans ici sayac azaldi (yeni alarm ornegi)")
        son_mp[sm] = (mp if mp is not None else (son_mp.get(sm) or (None,))[0], g, t or (son_mp.get(sm) or (None, None, None))[2])
    return out


def kayip_olaylari(golge, kurulum=None, test_semboller=()):
    """16.12 (paket152; dis inceleme P0): gercek pozisyon kaybi / bekleyeni OLAY bazinda acar (toplu sayac yetmiyor).
    Her (sembol, seans) icin risk_tel tasiyan kayitlar zaman sirasiyla okunur; gercek_kayip ya da gercek_bekleyen'in ilk arttigi
    kayit olayin goruldugu bardir. Alanlar: sembol, seans, olay turu (hangi sonen sayaci artti), ilk teyitli risk bari (acil/poz_ilk_utc),
    olayin goruldugu bar ve bir onceki kayit (aralik), pozisyon kaynagi (manuel_poz/poz_kaynak), ayni seansta ACIL gonderildi mi,
    onceki seanstan tasinma, seans ici yeniden kurulum, test amacli manuel pozisyon. Gonderilmeme NEDENI Pine kaydinda yoktur
    (bekleme suresi / azaltma araligi / pozisyon yonetimi ayrimi yapilamaz) -> 'KAYITTA_YOK'."""
    kurulum = kurulum or {}
    grup = {}
    for k in golge:
        t = risk_tel(k.get("risk_tel"))
        if t and k.get("sembol"):
            grup.setdefault((k["sembol"], _gun(k)), []).append((str(k.get("bar_kapanis_utc") or k.get("zaman_utc") or ""), str(k.get("zaman_utc", "")), k, t))
    out = []
    for (sm, g), v in sorted(grup.items()):
        v.sort(key=lambda x: (x[0], x[1]))
        onceki = None
        for _, _, k, t in v:
            o = onceki[1] if onceki else {"acil": [0] * 4, "poz": [0] * 4, "gercek_kayip": 0, "gercek_bekleyen": 0}
            artis = {a: t[a] - o[a] for a in ("gercek_kayip", "gercek_bekleyen")}
            if any(x > 0 for x in artis.values()):
                turler = [ad for ad, i in (("ACIL_CIK", "acil"), ("POZ_AZALT", "poz")) if t[i][2] > o[i][2] or t[i][3] > o[i][3]]
                ilk = {"ACIL_CIK": k.get("acil_ilk_utc"), "POZ_AZALT": k.get("poz_ilk_utc")}
                acik = next((x for x in out if (x["sembol"], x["seans"], x["olay"]) == (sm, g, turler or ["BELIRLENEMEDI"])
                             and x["durum"] == "BEKLIYOR"), None)
                if acik and artis["gercek_kayip"] > 0:          # ayni olay: once bekleyen, sonra gonderilmeden sondu -> tek satir
                    acik.update({"durum": "KAYIP", "kayip_artis": acik["kayip_artis"] + artis["gercek_kayip"],
                                 "kayip_goruldugu_bar_utc": k.get("bar_kapanis_utc"), "kayip_onceki_kayit_bar_utc": onceki[0].get("bar_kapanis_utc"),
                                 "risk_tel": k.get("risk_tel")})
                    onceki = (k, t)
                    continue
                out.append({
                    "durum": "KAYIP" if artis["gercek_kayip"] > 0 else "BEKLIYOR",
                    "sembol": sm, "seans": g, "olay": turler or ["BELIRLENEMEDI"],
                    "kayip_artis": max(artis["gercek_kayip"], 0),
                    "ilk_teyitli_bar_utc": {a: ilk[a] for a in (turler or ilk)},
                    "goruldugu_bar_utc": k.get("bar_kapanis_utc"), "onceki_kayit_bar_utc": onceki[0].get("bar_kapanis_utc") if onceki else None,
                    "risk_tel": k.get("risk_tel"), "manuel_poz": k.get("manuel_poz"), "poz_kaynak": k.get("poz_kaynak"),
                    "ayni_seans_acil_gonderildi": t["acil"][1] > 0,
                    "ayni_bar_acil_ve_poz": bool(k.get("acil_ilk_utc")) and k.get("acil_ilk_utc") == k.get("poz_ilk_utc"),
                    "onceki_seanstan_tasindi": any(str(ilk[a] or "")[:10] not in ("", g) for a in (turler or ilk)),
                    "yeniden_kurulum": kurulum.get((sm, g)),
                    "test_amacli_manuel_poz": sm in set(test_semboller),
                    "gonderilmeme_nedeni": "KAYITTA_YOK (Pine nedeni yazmiyor)"})
            onceki = (k, t)
    return out


def islem_gunleri(bas, son, tatiller=()):
    from datetime import date, timedelta
    g, s_, out = date.fromisoformat(bas), date.fromisoformat(son), []
    while g <= s_:
        if g.weekday() < 5 and g.isoformat() not in tatiller:
            out.append(g.isoformat())
        g += timedelta(days=1)
    return out


def sonraki_islem_gunu(gun, tatiller=()):
    from datetime import date, timedelta
    g = date.fromisoformat(gun) + timedelta(days=1)
    while g.weekday() >= 5 or g.isoformat() in tatiller:
        g += timedelta(days=1)
    return g.isoformat()


def son_tamamlanmis_seans(simdi, tatiller=()):
    """simdi (UTC aware) icin raporlanabilir son islem gunu: bugun islem gunuyse ve kesim saati gectiyse bugun, degilse onceki islem gunu."""
    from datetime import timedelta
    g = simdi.date()
    gecti = (simdi.hour, simdi.minute) >= ARSIV_KESIM_UTC
    if g.weekday() < 5 and g.isoformat() not in tatiller and gecti:
        return g.isoformat()
    g -= timedelta(days=1)
    while g.weekday() >= 5 or g.isoformat() in tatiller:
        g -= timedelta(days=1)
    return g.isoformat()


def kapsama(canli, golge, semboller, tatiller=(), son_gun=None, istisnalar=()):
    """T1: kurulumda sabitlenen sembol listesi; sembol basina ilk tam seans = ilk golge kaydinin gununden SONRAKI islem gunu.
    Her (sembol, seans) icin: ikisi_var / canli_eksik / golge_eksik / ikisi_eksik.
    son_gun: takvime gore son tamamlanmis seans (paket94; veri gelmese de o gune kadar sayilir). Verilmezse veriden (yedek).
    istisnalar: {(sembol, gun)} - config'te gerekcesi yazilmis "ikisi eksik" gunleri (aciklanmis)."""
    Sc, Sg = seanslar(canli), seanslar(golge)
    tum = [g for _, g in Sc | Sg]
    if not tum and not son_gun:
        return {"son_gun": None, "semboller": {}, "ortak": set()}
    son = son_gun or max(tum)
    ilk_kayit = {}
    for k in golge:
        sm, g = k.get("sembol"), _gun(k)
        if sm and g and (sm not in ilk_kayit or g < ilk_kayit[sm]):
            ilk_kayit[sm] = g
    tablo, ortak = {}, set()
    for sm in semboller:
        if sm not in ilk_kayit:
            tablo[sm] = {"durum": "KURULMADI", "ilk_tam_seans": None, "ikisi_var": 0, "canli_eksik": 0, "golge_eksik": 0, "ikisi_eksik": 0,
                         "ikisi_eksik_aciklanmamis": 0, "golge_eksik_aciklanmamis": 0}
            continue
        ilk = sonraki_islem_gunu(ilk_kayit[sm], tatiller)
        say = {"ikisi_var": 0, "canli_eksik": 0, "golge_eksik": 0, "ikisi_eksik": 0, "ikisi_eksik_aciklanmamis": 0,
               "golge_eksik_aciklanmamis": 0}
        eksikler = []
        for g in islem_gunleri(ilk, son, tatiller) if ilk <= son else []:
            c, o = (sm, g) in Sc, (sm, g) in Sg
            k_ = "ikisi_var" if c and o else "golge_eksik" if c else "canli_eksik" if o else "ikisi_eksik"
            say[k_] += 1
            if k_ == "ikisi_eksik" and (sm, g) not in istisnalar:
                say["ikisi_eksik_aciklanmamis"] += 1
            if k_ == "golge_eksik" and (sm, g) not in istisnalar:      # 11.12: istisna golge eksik gunu de aciklar
                say["golge_eksik_aciklanmamis"] += 1
            if c and o:
                ortak.add((sm, g))
            else:
                eksikler.append(f"{g}:{k_}")
        tablo[sm] = {"durum": "OLCULUYOR", "ilk_kayit_gunu": ilk_kayit[sm], "ilk_tam_seans": ilk, **say, "eksik_ornek": eksikler[:10]}
    return {"son_gun": son, "semboller": tablo, "ortak": ortak}


def kiyasla(canli, golge, ilk_commit=None, semboller=None, tatiller=(), son_gun=None, istisnalar=()):
    """Kapsam: kapsama() - kurulum listesi, sembol basina ilk tam seans, iki tarafin da GUNLUK_OZET gonderdigi seanslar."""
    if not golge:
        return {"durum": "GOLGE_VERISI_YOK", "canli_kayit": len(canli), "golge_kayit": 0}
    surum, golge = son_surum(golge)
    etiket = {}
    for k in golge:
        if etiket_mi(k):
            etiket[k["sinyal"]] = etiket.get(k["sinyal"], 0) + 1
    ek = {"golge_surum": surum, "etiket_sayisi": dict(sorted(etiket.items()))}
    golge = [k for k in golge if not etiket_mi(k)]
    Sc = seanslar(canli)
    if semboller is None:                      # yedek: kurulum listesi verilmezse canlinin GUNLUK_OZET sembolleri
        semboller = sorted({sm for sm, _ in Sc})
    KP = kapsama(canli, golge, semboller, tatiller, son_gun, istisnalar)
    ortak = KP["ortak"]
    if not ortak:
        T0 = KP["semboller"]
        return {"durum": "ORTAK_SEANS_YOK", **ek, "canli_kayit": len(canli), "golge_kayit": len(golge),
                "kapsama_son_gun": KP["son_gun"], "kapsama_sembol": T0,
                "kurulu": sorted(sm for sm, v in T0.items() if v["durum"] != "KURULMADI"),
                "kurulmayan": sorted(sm for sm, v in T0.items() if v["durum"] == "KURULMADI"),
                "not": "Henuz ortak tam seans yok (kurulum gunu sayilmaz; ilk tam seans kurulumun ertesi islem gunu)."}
    T = KP["semboller"]
    ilk_gun = min((v["ilk_tam_seans"] for v in T.values() if v["ilk_tam_seans"]), default=None)
    son_ortak = max(g for _, g in ortak)
    toplam = {k_: sum(v[k_] for v in T.values()) for k_ in ("ikisi_var", "canli_eksik", "golge_eksik", "ikisi_eksik", "ikisi_eksik_aciklanmamis",
                                         "golge_eksik_aciklanmamis")}
    ck = [k for k in canli if (k.get("sembol"), _gun(k)) in ortak and k.get("sinyal") != "GUNLUK_OZET"]
    gk_ = [k for k in golge if (k.get("sembol"), _gun(k)) in ortak and k.get("sinyal") != "GUNLUK_OZET"]
    C, G = bar_setleri(ck), bar_setleri(gk_)
    ob = set(C) & set(G)
    ayni = sum(1 for b in ob if C[b] == G[b])
    risk = {}
    for s in RISK:
        cb = {b for b, v in C.items() if s in v}
        gb = {b for b, v in G.items() if s in v}
        risk[s] = {"canli": len(cb), "golge": len(gb), "yalniz_golge": len(gb - cb), "yalniz_canli": len(cb - gb)}
    # T4: telemetri (golge GUNLUK_OZET, seans sonu kumulatif) + teslim (Pine'in gonderdigi vs arsive ulasan)
    tel = {"acil_ham": 0, "acil_gon": 0, "acil_sonen": 0, "acil_bekleyen": 0, "poz_ham": 0, "poz_gon": 0, "poz_sonen": 0,
           "poz_bekleyen": 0, "gercek_kayip": 0, "gercek_bekleyen": 0, "telemetrisiz_seans": 0}
    teslim_eksik = []
    kurulum = yeniden_kurulum_gunleri(golge)
    tek_oz = {}                                  # paket94: ayni GUNLUK_OZET tekrar gelirse (sembol, seans) basina en gec kabul edilen
    for k in golge:
        if k.get("sinyal") == "GUNLUK_OZET" and (k.get("sembol"), _gun(k)) in ortak:
            a = (k.get("sembol"), _gun(k))
            if a not in tek_oz or str(k.get("zaman_utc", "")) > str(tek_oz[a].get("zaman_utc", "")):
                tek_oz[a] = k
    for k in tek_oz.values():
        t = risk_tel(k.get("risk_tel"))
        if not t:
            tel["telemetrisiz_seans"] += 1
            continue
        for ad in ("acil", "poz"):
            h, g_, so, be = t[ad]
            tel[f"{ad}_ham"] += h
            tel[f"{ad}_gon"] += g_
            tel[f"{ad}_sonen"] += so
            tel[f"{ad}_bekleyen"] += be
        tel["gercek_kayip"] += t["gercek_kayip"]
        tel["gercek_bekleyen"] += t["gercek_bekleyen"]
        anahtar = (k.get("sembol"), _gun(k))
        for ad, sinyal in (("acil", "ACIL_CIK"), ("poz", "POZ_AZALT")):
            ulasan = len({x.get("eventId") for x in gk_ if x.get("sinyal") == sinyal and (x.get("sembol"), _gun(x)) == anahtar})
            if ulasan != t[ad][1]:                 # paket94: iki yonlu (eksik ve fazla teslim)
                teslim_eksik.append({"sembol": anahtar[0], "gun": anahtar[1], "sinyal": sinyal, "yon": "EKSIK" if ulasan < t[ad][1] else "FAZLA",
                                     "pine_gonderdi": t[ad][1], "arsive_ulasan": ulasan,
                                     **({"yeniden_kurulum": kurulum[anahtar]} if anahtar in kurulum else {})})
    risk_gecikme = []
    for k in gk_:
        alan = {"ACIL_CIK": "acil_ilk_utc", "POZ_AZALT": "poz_ilk_utc"}.get(k.get("sinyal"))
        a, b = (_t(k.get(alan)), _t(k.get("bar_kapanis_utc"))) if alan else (None, None)
        if a and b:
            risk_gecikme.append((b - a).total_seconds() / 60)
    eksik_alan = {a: sum(1 for k in gk_ if k.get(a) in (None, "", "NaN")) for a in EK_ALANLAR}
    gecikme, kalici = [], []
    beklenen_yazim = {k.get("eventId") for k in gk_ if k.get("eventId")}
    for k in {x.get("eventId"): x for x in gk_}.values():
        b, z = _t(k.get("bar_kapanis_utc")), _t(k.get("zaman_utc"))
        if b and z:
            gecikme.append((z - b).total_seconds())
        c = (ilk_commit or {}).get(k.get("eventId"))
        if c and z:
            kalici.append((c - z).total_seconds())
    med = lambda v: round(statistics.median(v), 1) if v else None  # noqa: E731
    return {
        "durum": "OLCULDU", **ek,
        "golge_ilk_gun": ilk_gun, "son_ortak_seans": son_ortak,
        "kapsama_son_gun": KP["son_gun"],
        "beklenen_sembol": len(semboller), "kurulmayan": [sm for sm, v in T.items() if v["durum"] == "KURULMADI"],
        "ortak_seans": len(ortak), "kapsama_toplam": toplam,
        "sembol_basina_ortak_seans_min": min((v["ikisi_var"] for v in T.values()), default=0),
        "kapsama_sembol": T,
        "golge_kayit": len(golge),
        "bar_canli": len(C), "bar_golge": len(G), "bar_ortak": len(ob),
        "ortak_ayni_set_orani": round(ayni / len(ob), 3) if ob else None,
        "yalniz_golge_bar": len(set(G) - set(C)), "yalniz_canli_bar": len(set(C) - set(G)),
        "risk": risk, "telemetri": tel, "teslim_eksik": teslim_eksik,
        # 14.12 (paket132): alarmin yeniden kuruldugu seanslardaki farklar ayri sayilir (telemetri tarihsel barlari da sayar);
        # T4b olcutu bu seanslar disinda uygulanir. Bu seanslar ayrica kanit ister: TradingView alarm gunlugu (bkz. GECIS notu).
        "teslim_eksik_sayi": sum(1 for x in teslim_eksik if x["yon"] == "EKSIK" and not x.get("yeniden_kurulum")),
        "teslim_fazla_sayi": sum(1 for x in teslim_eksik if x["yon"] == "FAZLA" and not x.get("yeniden_kurulum")),
        "teslim_kurulum_seansi": [x for x in teslim_eksik if x.get("yeniden_kurulum")],
        "yeniden_kurulum": {f"{a}|{b}": v for (a, b), v in sorted(kurulum.items())},
        # 16.12 (paket152): gercek pozisyon kaybi olay bazinda (yalniz ortak seanslar; toplu T4a sayaciyla ayni kapsam)
        "kayip_olaylari": kayip_olaylari([k for k in golge if (k.get("sembol"), _gun(k)) in ortak], kurulum,
                                         [x.get("sembol") for x in kurulum_notlari()[0]]),
        "risk_gecikme_dk_medyan": med(risk_gecikme),
        "rejim0_farkli": sum(1 for k in gk_ if k.get("rejim0") not in (None, "", "NaN") and k.get("rejim0") != k.get("rejim")),
        "ek_alan_eksik": eksik_alan,
        "gecikme_medyan_sn": med(gecikme),
        "kalici_yazim_medyan_sn": med(kalici),
        "kalici_yazim_eslesen": len(kalici), "kalici_yazim_beklenen": len(beklenen_yazim),
        "kopru_gecikme_olculen": len(gecikme), "risk_gecikme_olculen": len(risk_gecikme),
    }


def kurulum_listesi(yol="config/golge_kurulum.yml"):
    try:
        import yaml
        return list(yaml.safe_load(open(yol, encoding="utf-8"))["semboller"])
    except Exception as e:
        print(f"UYARI: kurulum listesi okunamadi ({e}); canli GUNLUK_OZET sembolleri kullanilacak")
        return None


def kurulum_notlari(yol="config/golge_kurulum.yml"):
    """11.12 (paket123): manuel_poz_test ve bilinen_olaylar (bilgi; olcutleri degistirmez)."""
    try:
        import yaml
        y = yaml.safe_load(open(yol, encoding="utf-8")) or {}
        return y.get("manuel_poz_test") or [], y.get("bilinen_olaylar") or []
    except Exception:                                                  # noqa: BLE001
        return [], []


def istisnalar(yol="config/golge_kurulum.yml"):
    """config istisnalar: [{sembol, gun, gerekce}] - gerekcesi bos olan sayilmaz."""
    try:
        import yaml
        L = yaml.safe_load(open(yol, encoding="utf-8")).get("istisnalar") or []
        return {(x["sembol"], str(x["gun"])) for x in L if str(x.get("gerekce", "")).strip()}
    except Exception:
        return set()


def tatil_kumesi():
    try:
        from piyasa_takvimi import tatil_gunleri_yukle
        return {t.isoformat() for t in tatil_gunleri_yukle()}
    except Exception as e:
        print(f"UYARI: tatil listesi: {e}")
        return set()


def ilk_commitler(yol=GOLGE[0]):
    """{eventId: golge dosyasina ilk girdigi commit zamani} (git gecmisi; Actions'ta fetch-depth 0)."""
    try:
        import sinyal_izleme
        eski = sinyal_izleme.YOL
        sinyal_izleme.YOL = yol
        try:
            ilk, _ = sinyal_izleme.ilk_gorulme()
        finally:
            sinyal_izleme.YOL = eski
        return ilk
    except Exception as e:
        print(f"UYARI: git ilk gorulme: {e}")
        return {}


def md(s):
    if s["durum"] != "OLCULDU":
        r = [f"# V163.2 - golge kiyasi ({s.get('golge_surum')})", "", f"Durum: {s['durum']}. {s.get('not', '')}"]
        if s.get("kapsama_sembol") is not None:
            r += ["", f"- Son tamamlanmis seans: {s.get('kapsama_son_gun')}",
                  f"- Kurulu ({len(s['kurulu'])}): {', '.join(s['kurulu']) or '-'}",
                  f"- Kurulmayan ({len(s['kurulmayan'])}): {', '.join(s['kurulmayan']) or '-'}", "",
                  "| Sembol | ilk golge kaydi | ilk tam seans |", "|---|---|---|"]
            for sm, v in s["kapsama_sembol"].items():
                if v["durum"] != "KURULMADI":
                    r.append(f"| {sm} | {v.get('ilk_kayit_gunu')} | {v['ilk_tam_seans']} |")
        return "\n".join(r) + "\n"
    t = s["telemetri"]
    r = [f"# V163.2 - golge kiyasi ({s.get('golge_surum')})", "",
         "Teknik tutarlilik; getiri ya da hukum degildir. Olcutler: GECIS_V163_3.md (V163.4 icin GECIS_V163_4.md ayni olcutleri kullanir).",
         "Kapsam: iki surumun da GUNLUK_OZET gonderdigi (sembol, seans) ciftleri.", "",
         f"- Golge ilk gun {s['golge_ilk_gun']}, son ortak seans {s['son_ortak_seans']}",
         f"- Kurulum listesi {s['beklenen_sembol']} sembol (config/golge_kurulum.yml); kurulmayan: {', '.join(s['kurulmayan']) or '-'}",
         f"- Test amacli manuel pozisyon (golge, T6 bu sembollerde yorumlanmaz): {', '.join(x['sembol'] + ' (' + str(x.get('bas')) + ')' for x in kurulum_notlari()[0]) or '-'}",
         f"- Bilinen olaylar: {'; '.join(x['sembol'] + ' ' + ','.join(x.get('gunler', [])) + ': ' + x.get('neden', '') for x in kurulum_notlari()[1]) or '-'}",
         f"- Ilk tam seanstan son tamamlanmis seans {s['kapsama_son_gun']} gunune: {s['kapsama_toplam']}; sembol basina en az {s['sembol_basina_ortak_seans_min']} ortak tam seans (T1)",
         f"- Bar: canli {s['bar_canli']}, golge {s['bar_golge']}, ortak {s['bar_ortak']}; ayni sinyal seti orani {s['ortak_ayni_set_orani']} (T6, bilgi)",
         f"- Grafik etiketi kaydi (L1; bilgi): {s.get('etiket_sayisi') or 'yok'}",
         f"- Ek alan eksik: {s['ek_alan_eksik']} (T3)",
         f"- Risk telemetrisi: ACIL ham {t['acil_ham']} / gonderilen {t['acil_gon']} / gonderilmeden sonen {t['acil_sonen']}; "
         f"POZ ham {t['poz_ham']} / {t['poz_gon']} / {t['poz_sonen']}; seans sonunda bekleyen ACIL {t['acil_bekleyen']}, POZ {t['poz_bekleyen']}; "
         f"gercek pozisyonda kayip {t['gercek_kayip']}, bekleyen {t['gercek_bekleyen']} (T4a); telemetrisiz seans {t['telemetrisiz_seans']}",
         f"- Teslim farki (T4b): eksik {s['teslim_eksik_sayi']} (Pine gonderdi, arsivde yok), fazla {s['teslim_fazla_sayi']} (arsivde Pine sayisindan fazla tekil olay)"
         + (f"; alarmin yeniden kuruldugu seanslarda ayrica {len(s.get('teslim_kurulum_seansi') or [])} fark (telemetri tarihsel barlari da sayar; T4b disi, "
            + ", ".join(f"{x['sembol']} {x['gun']} {x['sinyal']} ({x['yeniden_kurulum']})" for x in s.get('teslim_kurulum_seansi') or []) + ")"
            if s.get("teslim_kurulum_seansi") else ""),
         f"- Teyitli risk baslangicindan (bar kapanisi) alarm barina medyan: {s['risk_gecikme_dk_medyan']} dk ({s['risk_gecikme_olculen']} olay)",
         f"- Bar kapanisi -> kopru kabul medyan {s['gecikme_medyan_sn']} sn ({s['kopru_gecikme_olculen']} kayit) (T5a)",
         f"- Kopru -> GitHub kalici yazim medyan {s['kalici_yazim_medyan_sn']} sn; eslesen {s['kalici_yazim_eslesen']} / beklenen {s['kalici_yazim_beklenen']} (T5b)", "",
         "| Sembol | ilk tam seans | ikisi var | canli eksik | golge eksik (aciklanmamis) | ikisi eksik (aciklanmamis) |", "|---|---|---|---|---|---|"]
    for sm, v in s["kapsama_sembol"].items():
        r.append(f"| {sm} | {v['ilk_tam_seans'] or 'KURULMADI'} | {v['ikisi_var']} | {v['canli_eksik']} | {v['golge_eksik']} ({v.get('golge_eksik_aciklanmamis', 0)}) | "
                 f"{v['ikisi_eksik']} ({v['ikisi_eksik_aciklanmamis']}) |")
    r += ["",
         "| Risk alarmi (bilgi) | canli | golge | yalniz golge | yalniz canli |", "|---|---|---|---|---|"]
    for k, v in s["risk"].items():
        r.append(f"| {k} | {v['canli']} | {v['golge']} | {v['yalniz_golge']} | {v['yalniz_canli']} |")
    ko = s.get("kayip_olaylari") or []
    r += ["", f"## Gercek pozisyon kaybi / bekleyen - olay bazinda ({len(ko)})", ""]
    if ko:
        r += ["| Sembol | Seans | Olay | Ilk teyitli bar (UTC) | Bekleyen/kayip goruldugu bar (onceki kayit) | Poz kaynagi | Ayni seans ACIL gonderildi | Tasinan | Yeniden kurulum | Test poz | Neden |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for x in ko:
            r.append(f"| {x['sembol']} | {x['seans']} | {', '.join(x['olay'])} - {x['durum']} | "
                     f"{', '.join(f'{a} {b}' for a, b in x['ilk_teyitli_bar_utc'].items())} | {x['goruldugu_bar_utc']} ({x['onceki_kayit_bar_utc']})"
                     + (f"; kayip {x['kayip_goruldugu_bar_utc']} ({x['kayip_onceki_kayit_bar_utc']})" if x.get('kayip_goruldugu_bar_utc') else "") + " | "
                     f"{x['poz_kaynak']} (manuel_poz {x['manuel_poz']}) | {'evet' if x['ayni_seans_acil_gonderildi'] else 'hayir'}"
                     f"{' (ayni bar)' if x['ayni_bar_acil_ve_poz'] else ''} | {'evet' if x['onceki_seanstan_tasindi'] else 'hayir'} | "
                     f"{x['yeniden_kurulum'] or '-'} | {'evet' if x['test_amacli_manuel_poz'] else 'hayir'} | {x['gonderilmeme_nedeni']} |")
        r += ["", "Olay bazli tablo bilgidir; T4a olcutunu degistirmez. Neden alani Pine'a gecisle birlikte eklenecek telemetriyle dolar (GECIS notu 16.12)."]
    else:
        r += ["- Yok."]
    r += ["", "'Yalniz canli/golge' kosul farkini da icerir (HTF duzeltmesi, mandal); kayip olcusu degildir. Kayip T4a/T4b'dir."]
    return "\n".join(r) + "\n"


def arsivle(yol=GOLGE[0], desen=GOLGE_DESEN):
    """31.12 (paket217): kopru golge dosyasinda yalniz SON 400 kaydi tutuyor; ay ortasinda daha eskiler dusuyordu ve T1 (>= 8 seans)
    hicbir zaman olculemiyordu. Canlidaki TV Arsiv Birlestir gibi, her calismada kayitlar aylik golge arsivine EKLENIR.
    Var olan kayit degistirilmez ve silinmez. Bicim koprunun ay donumundeki arsiviyle ayni."""
    aylar = {}
    for k in (_oku(yol) or {}).get("sinyal_gecmisi", []):
        if k.get("zaman_utc") and "golge" in str(k.get("schemaVersion", "")).lower():
            aylar.setdefault(k["zaman_utc"][:7], []).append(k)
    eklenen = 0
    for ay, L in aylar.items():
        hedef = desen.replace("*", ay.replace("-", "_"))
        if os.path.exists(hedef) and _oku(hedef) is None:
            raise RuntimeError(f"{hedef} okunamiyor; uzerine yazilmadi")
        eski = (_oku(hedef) or {}).get("sinyaller", [])
        var = {(k.get("eventId"), k.get("zaman_utc")) for k in eski}
        yeni = [k for k in L if (k.get("eventId"), k.get("zaman_utc")) not in var]
        if not yeni:
            continue
        T = sorted(eski + yeni, key=lambda k: str(k.get("zaman_utc")), reverse=True)
        os.makedirs(os.path.dirname(hedef), exist_ok=True)
        with open(hedef + ".tmp", "w", encoding="utf-8") as f:
            json.dump({"ay": ay, "sinyal_sayisi": len(T), "sinyaller": T}, f, ensure_ascii=False)
        os.replace(hedef + ".tmp", hedef)
        eklenen += len(yeni)
    return eklenen


def main(yaz=True):
    if yaz:
        arsivle()
    tat = tatil_kumesi()
    s = kiyasla(kayitlar(CANLI, CANLI_DESEN, False), kayitlar(GOLGE, GOLGE_DESEN, True), ilk_commitler(),
                kurulum_listesi(), tat, son_tamamlanmis_seans(datetime.now(timezone.utc), tat), istisnalar())
    s["uretim_utc"] = datetime.now(timezone.utc).isoformat()
    if yaz:
        os.makedirs(CIKTI, exist_ok=True)
        with open(os.path.join(CIKTI, "kiyas.json"), "w", encoding="utf-8") as f:
            json.dump(s, f, ensure_ascii=False, indent=1)
        with open(os.path.join(CIKTI, "kiyas.md"), "w", encoding="utf-8") as f:
            f.write(md(s))
    print(json.dumps({k: s[k] for k in s if k in ("durum", "golge_kayit", "bar_ortak", "ortak_ayni_set_orani")}, ensure_ascii=False))
    return s


if __name__ == "__main__":
    main()
