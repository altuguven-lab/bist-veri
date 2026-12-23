#!/usr/bin/env python3
"""
GOLGE ISLEM DEFTERI - KURAL defteri (21.12.2026, paket191). SANAL PARA; gercek emir YOK; SALT OLCUM. Tavsiye degildir.
Altug 21.12: "Sen kendin yonetecegin alim satim yapacagin bir golge dosya kur; bir hafta sonunda bakalim, sonra backtest."
Kurallar: GOLGE_DEFTER_KURALLARI.md (surum 1, 21.12.2026; veri gorulmeden). Ozet:
  Plan  : d kapanisinda aday tablosunun ARASTIR listesi (kayit TAMAM ve ZAMANINDA), sirayla; elde/bekleyen olan, sektor basina 1,
          toplam en fazla 3 pozisyon. Tez iptal = son 20 islem gunu en dusuk kapanis (d dahil; aday_kart ile ayni).
          Mesafe = karar/iptal - 1; < %2 ise ATLANDI (risk tanimsiz). Hedef tutar = %1 ozsermaye / mesafe, en fazla %25 ozsermaye.
  Giris : d+1 acilis. Acilis > karar x 1,03 -> ATLANDI_BOSLUK (>= %9,5 ise ATLANDI_TAVAN). Dolum = acilis x (1 + kayma);
          adet = taban(hedef / dolum), nakitle sinirli. Kayma: likidite dilimi (aday_kart; yuksek 0,05 / orta 0,10 / dusuk 0,25 %),
          komisyon %0,05; ikisi de her yonde.
  Cikis : (1) ZAMAN: karar gununden sonraki 10. islem gunu kapanisi; (2) IPTAL: kapanis < iptal -> ertesi acilis.
          Ayni gun ikisi: ZAMAN. Takdirle kar alma, ekleme (piramit) yok; listeye yeniden giren elde hisse yok sayilir.
Plan dosyasi data/golge_defter/kural/plan/<d>.json bir kez yazilir; d+1 09:40 TR'den sonra yazildiysa GEC_PLAN (uygulanmaz).
Islemler islemler.jsonl'e yalniz eklenir. Baslangic: 21.12.2026 karari (ilk giris 22.12 acilisi). Fiyat: depo gunluk arsivi (yfinance).
paket195 (21.12, surum 1.2, YALNIZ HESAP/KAYIT; dis inceleme 21.12): (a) plan uygulanmadan once plan dosyasinin DEPOYA ILK COMMIT
  zamani kontrol edilir (ortak yayin kaydi): commit yoksa PLAN_KANIT_YOK, d+1 09:40 TR'den sonraysa PLAN_GEC - ikisi de uygulanmaz;
  (b) PASIF IKIZ: her gun defterin bir onceki kapanistaki hisse payi kadar BIST 100 esit agirlik + kalani ayni nakit faizi (maliyetsiz);
  defter - ikiz = secim + giris gunu zamanlamasi + maliyet (etiket 23.12'de duzeltildi); (c) her AL/SAT kaydina kayma_tl. Secim, buyukluk, giris, cikis kurallari DEGISMEDI.
paket193 (21.12, surum 1.1, YALNIZ HESAP): bos nakde TCMB 1 hafta repo orani islenir (basit, takvim gunu/365; oran o gun bilinen son
  karar, data/tcmb_faiz_tablolari.json); her SAT kaydina ayni pencerede BIST 100 esit agirlik getirisi (kiyas_pct, maliyetsiz) ve
  fazla_pct = getiri_pct - kiyas_pct yazilir. Secim, buyukluk, giris ve cikis kurallari DEGISMEDI.
Gozlem amaclidir, tavsiye degildir.
"""
import datetime as dt
import json
import math
import os

import numpy as np
import sys

import aday_kart as K

KOK = "data/golge_defter/kural"
ADAY = "data/aday_tablosu/gunluk"
BASLANGIC_KARAR = "2026-12-21"
SERMAYE = 1_000_000.0
RISK, AZAMI_AGIRLIK, AZAMI_POZ, MIN_MESAFE = 0.01, 0.25, 3, 0.02
BOSLUK, TAVAN, KOMISYON = 0.03, 0.095, 0.0005
H = 10
SURUM = "GOLGE_DEFTER_KURALLARI surum 1.3 (23.12.2026, paket203 gecikmeli zaman cikisi; paket191; paket193 nakit faizi ve piyasaya gore fark; paket195 yayin kaniti, pasif ikiz)"
TR = dt.timezone(dt.timedelta(hours=3))


def oku(y, vars=None):
    try:
        return json.load(open(y, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return vars


def yaz(y, o):
    os.makedirs(os.path.dirname(y), exist_ok=True)
    json.dump(o, open(y, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def bos_durum():
    return {"surum": SURUM, "nakit": SERMAYE, "pozisyonlar": {}, "bekleyen_cikis": {}, "son_islenen_gun": None, "deger": [],
            "faiz_tl": 0.0}


_BAGLAM = {"uyelik": None, "seri": None, "gunler": None, "yayin_bul": None}


def ceyrek(g):
    return f"{g[:4]}Q{(int(g[5:7]) - 1) // 3 + 1}"


def repo_faizi(yol="data/tcmb_faiz_tablolari.json"):
    """gun -> yillik % (o gun bilinen son 1 hafta repo karari). Okunamazsa None (faiz islenmez)."""
    try:
        d = json.load(open(yol, encoding="utf-8"))
        sat = d["sayfalar"]["bir_hafta_repo"]["ozet"]["son_satirlar"]
        tablo = sorted((r["tarih"], float(r["borc_verme"])) for r in sat if r.get("borc_verme") is not None)
    except Exception:                                                  # noqa: BLE001
        return lambda g: None

    def bul(g):
        once = [v for t, v in tablo if t <= g]
        return once[-1] if once else None
    return bul


def piyasa_gunluk(g0, g1):
    """BIST 100 esit agirlik kapanis-kapanis (g0 -> g1), maliyetsiz; uyelik yoksa seride ortak tum hisseler."""
    seri, uy = _BAGLAM["seri"], _BAGLAM["uyelik"]
    if not seri or g0 not in seri or g1 not in seri:
        return 0.0
    kodlar = uy.get(ceyrek(g1), {}).get("uyeler", []) if uy else list(seri[g1])
    v = [seri[g1][k][3] / seri[g0][k][3] - 1 for k in kodlar if k in seri[g1] and k in seri[g0] and seri[g0][k][3] > 0]
    return float(np.mean(v)) if v else 0.0


def kiyas_getiri(giris_gun, cikis_gun, cikis_acilista):
    """Ayni pencerede BIST 100 (giris ceyreginin uyeleri) esit agirlik: giris acilisi -> cikis kapanisi (ya da acilisi), maliyetsiz."""
    uy, seri = _BAGLAM["uyelik"], _BAGLAM["seri"]
    if not uy or not seri or giris_gun not in seri or cikis_gun not in seri:
        return None
    j = 0 if cikis_acilista else 3
    v = [seri[cikis_gun][k][j] / seri[giris_gun][k][0] - 1 for k in uy.get(ceyrek(giris_gun), {}).get("uyeler", [])
         if k in seri[giris_gun] and k in seri[cikis_gun] and seri[giris_gun][k][0] > 0]
    return float(np.mean(v)) * 100 if len(v) >= 30 else None


def kayma(seri, gunler, i, kod):
    k = K.likidite(seri, gunler, i, kod)[2]
    return (k if k is not None else K.LIKIDITE_DILIM[-1][2]) / 100


def ozsermaye(d, seri, g):
    return d["nakit"] + sum(p["adet"] * seri[g].get(k, (0, 0, 0, p["son_fiyat"], 0))[3] for k, p in d["pozisyonlar"].items())


def ayni_pencere(d, isl):
    """Islemler - ayni pencere sepeti (TL): her alimin maliyeti kadar BIST 100 esit agirlik, AYNI giris acilisindan. Hisse secimi sorusu bununla
    okunur; pasif ikiz giris gununun acilis-kapanis hareketini gormez. Donus: (toplam, kiyas kurulamayan islem sayisi)."""
    top, eksik = 0.0, 0
    for p in d["pozisyonlar"].values():
        kz = kiyas_getiri(p["giris_gun"], d["son_islenen_gun"], False)
        if kz is None:
            eksik += 1
            continue
        top += p["adet"] * p["son_fiyat"] - p["maliyet_tl"] * (1 + kz / 100)
    for x in isl:
        if x["tur"] == "SAT":
            if x.get("fazla_pct") is None:
                eksik += 1
            else:
                top += x["kar_tl"] / x["getiri_pct"] * x["fazla_pct"] if x["getiri_pct"] else -x["kiyas_pct"] / 100 * x["adet"] * x["fiyat"]
    return top, eksik


def islem(kok, kayit):
    os.makedirs(kok, exist_ok=True)
    with open(f"{kok}/islemler.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(kayit, ensure_ascii=False) + "\n")


def sat(d, kod, fiyat_ham, kay, g, neden, kok):
    p = d["pozisyonlar"].pop(kod)
    fiyat = fiyat_ham * (1 - kay)
    kayma_tl = p["adet"] * fiyat_ham * kay
    tutar = p["adet"] * fiyat
    kom = tutar * KOMISYON
    d["nakit"] += tutar - kom
    kar = tutar - kom - p["maliyet_tl"]
    getiri = kar / p["maliyet_tl"] * 100
    kz = kiyas_getiri(p["giris_gun"], g, neden != "ZAMAN")
    islem(kok, {"gun": g, "tur": "SAT", "neden": neden, "kod": kod, "adet": p["adet"], "fiyat_ham": round(fiyat_ham, 4),
                "fiyat": round(fiyat, 4), "komisyon": round(kom, 2), "kayma_tl": round(kayma_tl, 2), "kar_tl": round(kar, 2),
                "getiri_pct": round(getiri, 3), "kiyas_pct": None if kz is None else round(kz, 3),
                "fazla_pct": None if kz is None else round(getiri - kz, 3), "giris_gun": p["giris_gun"], "karar_gun": p["karar_gun"]})


def plan_kur(d, g, i, seri, gunler, sektor, kayit, simdi):
    oz = ozsermaye(d, seri, g)
    plan = {"karar_gun": g, "uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "surum": SURUM, "ozsermaye": round(oz, 2),
            "aday_durum": kayit.get("durum"), "aday_yayin": kayit.get("yayin"), "emirler": [], "atlananlar": []}
    if kayit.get("durum") != "TAMAM" or kayit.get("yayin") == "GEC_YAYIN":
        plan["atlananlar"].append({"kod": "*", "neden": f"aday kaydi {kayit.get('durum')}/{kayit.get('yayin')}"})
        return plan
    acik = set(d["pozisyonlar"]) - {k for k in d["bekleyen_cikis"] if k in seri[g]}   # paket203: fiyati olmayan bekleyen cikis yeri bosaltmaz
    sek = {sektor.get(k) for k in acik}
    for kod in kayit.get("arastir") or []:
        if kod in d["pozisyonlar"]:
            plan["atlananlar"].append({"kod": kod, "neden": "ELDE"})
            continue
        if len(acik) + len(plan["emirler"]) >= AZAMI_POZ:
            plan["atlananlar"].append({"kod": kod, "neden": "AZAMI_POZISYON"})
            continue
        if sektor.get(kod) and sektor.get(kod) in sek:
            plan["atlananlar"].append({"kod": kod, "neden": f"SEKTOR_SINIRI ({sektor.get(kod)})"})
            continue
        if kod not in seri[g]:
            plan["atlananlar"].append({"kod": kod, "neden": "FIYAT_YOK"})
            continue
        karar = seri[g][kod][3]
        iptal = K.iptal_seviyesi(seri, gunler, i, kod)
        mesafe = karar / iptal - 1 if iptal else 0
        if mesafe < MIN_MESAFE:
            plan["atlananlar"].append({"kod": kod, "neden": f"MESAFE_YOK ({mesafe * 100:.2f}%)"})
            continue
        hedef = min(RISK * oz / mesafe, AZAMI_AGIRLIK * oz)
        plan["emirler"].append({"kod": kod, "sektor": sektor.get(kod), "karar_fiyati": karar, "iptal": iptal,
                                "mesafe_pct": round(mesafe * 100, 2), "hedef_tl": round(hedef, 2),
                                "agirlik_pct": round(hedef / oz * 100, 2), "ust_limit": round(karar * (1 + BOSLUK), 4),
                                "kayma_pct": round(kayma(seri, gunler, i, kod) * 100, 2)})
        sek.add(sektor.get(kod))
    return plan


def plan_zamaninda(plan, gunler, i):
    """Plan d+1 09:40 TR'den once yazilmali. d+1 bilinmiyorsa takvim gunu + 1 (hafta sonu daha da gec, guvenli)."""
    uret = dt.datetime.fromisoformat(plan["uretim_utc"]).replace(tzinfo=dt.timezone.utc)
    ertesi = gunler[i + 1] if i + 1 < len(gunler) else None
    if ertesi is None:
        return True
    sinir = dt.datetime.fromisoformat(f"{ertesi}T09:40:00").replace(tzinfo=TR)
    return uret < sinir


def gun_isle(d, g, seri, gunler, sektor, kok, simdi, aday_oku, faiz_bul=None):
    i = gunler.index(g)
    # 0) bos nakde faiz: onceki islenen gunden bu gune takvim gunu, o gun bilinen oran (paket193)
    onceki = d.get("son_islenen_gun")
    oran = faiz_bul(g) if faiz_bul else None
    gun_say = (dt.date.fromisoformat(g) - dt.date.fromisoformat(onceki)).days if onceki else 0
    # pasif ikiz (paket195): onceki kapanistaki hisse payi kadar BIST 100 esit agirlik + kalani ayni nakit faizi
    if onceki and d["deger"]:
        son = d["deger"][-1]
        pay = max(0.0, min(1.0, 1 - son["nakit"] / son["ozsermaye"])) if son["ozsermaye"] > 0 else 0.0
        rf = (oran or 0) / 100 * gun_say / 365
        d["ikiz"] = d.get("ikiz", SERMAYE) * (1 + pay * piyasa_gunluk(onceki, g) + (1 - pay) * rf)
    if onceki and oran and d["nakit"] > 0:
        f = d["nakit"] * oran / 100 * gun_say / 365
        d["nakit"] += f
        d["faiz_tl"] = d.get("faiz_tl", 0.0) + f
    # 1) acilis: bekleyen iptal cikislari, sonra onceki gunun plani
    for kod in list(d["bekleyen_cikis"]):
        if kod in d["pozisyonlar"] and kod in seri[g] and seri[g][kod][0] > 0:   # paket203: acilis 0 ise satis yazilmaz, bekler
            sat(d, kod, seri[g][kod][0], kayma(seri, gunler, i, kod), g, d["bekleyen_cikis"][kod], kok)
            d["bekleyen_cikis"].pop(kod)
    p = gunler[i - 1] if i > 0 else None
    plan = oku(f"{kok}/plan/{p}.json") if p else None
    if plan and plan.get("emirler"):
        yb = _BAGLAM.get("yayin_bul")
        if yb is not None:                                              # paket195: plan dosyasinin depoya ilk commit zamani
            z = yb(f"{kok}/plan/{p}.json")
            durum = "KANIT_YOK" if not z else ("ZAMANINDA" if z < f"{g}T06:40" else "GEC")
        else:                                                           # test/geri test: uretim saati
            durum = "ZAMANINDA" if plan_zamaninda(plan, gunler, i - 1) else "GEC"
        if durum != "ZAMANINDA":
            islem(kok, {"gun": g, "tur": "PLAN_GEC" if durum == "GEC" else "PLAN_KANIT_YOK", "karar_gun": p,
                        "not": "plan d+1 09:40 TR sonrasinda yayimlandi" if durum == "GEC" else "plan dosyasinin commit kaydi yok; uygulanmadi"})
        else:
            for e in plan["emirler"]:
                kod = e["kod"]
                if kod not in seri[g] or seri[g][kod][0] <= 0:
                    islem(kok, {"gun": g, "tur": "ATLANDI", "neden": "ACILIS_YOK", "kod": kod, "karar_gun": p})
                    continue
                o = seri[g][kod][0]
                bos = o / e["karar_fiyati"] - 1
                if bos >= TAVAN or bos > BOSLUK:
                    islem(kok, {"gun": g, "tur": "ATLANDI", "neden": "ATLANDI_TAVAN" if bos >= TAVAN else "ATLANDI_BOSLUK", "kod": kod,
                                "karar_gun": p, "acilis": o, "bosluk_pct": round(bos * 100, 2)})
                    continue
                kay = e["kayma_pct"] / 100
                fiyat = o * (1 + kay)
                adet = int(math.floor(min(e["hedef_tl"], d["nakit"] / (1 + KOMISYON)) / fiyat))
                if adet <= 0:
                    islem(kok, {"gun": g, "tur": "ATLANDI", "neden": "NAKIT_YOK", "kod": kod, "karar_gun": p})
                    continue
                tutar = adet * fiyat
                kom = tutar * KOMISYON
                d["nakit"] -= tutar + kom
                d["pozisyonlar"][kod] = {"adet": adet, "giris_fiyat": round(fiyat, 4), "giris_gun": g, "karar_gun": p,
                                         "iptal": e["iptal"], "maliyet_tl": round(tutar + kom, 2), "son_fiyat": o,
                                         "cikis_gunu": gunler[i - 1 + H] if i - 1 + H < len(gunler) else None}
                islem(kok, {"gun": g, "tur": "AL", "kod": kod, "adet": adet, "acilis": o, "fiyat": round(fiyat, 4),
                            "komisyon": round(kom, 2), "kayma_tl": round(adet * o * kay, 2), "karar_fiyati": e["karar_fiyati"],
                            "hedef_tl": e["hedef_tl"], "gerceklesen_tl": round(tutar + kom, 2), "bosluk_pct": round(bos * 100, 2), "karar_gun": p, "iptal": e["iptal"]})
    # 2) kapanis: zaman cikisi, iptal isareti
    for kod in list(d["pozisyonlar"]):
        pz = d["pozisyonlar"][kod]
        ki = gunler.index(pz["karar_gun"])
        if kod not in seri[g]:
            # paket203 (dis inceleme 23.12, P0): d+10'da fiyat yoksa cikis kaybolmaz; ilk gecerli acilista satilir (neden ZAMAN_GECIKMELI)
            if i >= ki + H and kod not in d["bekleyen_cikis"]:
                d["bekleyen_cikis"][kod] = "ZAMAN_GECIKMELI"
                islem(kok, {"gun": g, "tur": "ZAMAN_ERTELENDI", "kod": kod, "karar_gun": pz["karar_gun"], "not": "d+10 kapanis fiyati yok; ilk acilista satilacak"})
            continue
        kap = seri[g][kod][3]
        pz["son_fiyat"] = kap
        if ki + H < len(gunler):
            pz["cikis_gunu"] = gunler[ki + H]
        if ki + H == i:
            d["bekleyen_cikis"].pop(kod, None)
            sat(d, kod, kap, kayma(seri, gunler, i, kod), g, "ZAMAN", kok)
        elif kap < pz["iptal"] and kod not in d["bekleyen_cikis"]:
            d["bekleyen_cikis"][kod] = "IPTAL"
            islem(kok, {"gun": g, "tur": "IPTAL_ISARETI", "kod": kod, "kapanis": kap, "iptal": pz["iptal"]})
    # 3) degerleme
    oz = ozsermaye(d, seri, g)
    d["deger"].append({"gun": g, "ozsermaye": round(oz, 2), "nakit": round(d["nakit"], 2), "pozisyon": len(d["pozisyonlar"]),
                       "getiri_pct": round((oz / SERMAYE - 1) * 100, 3), "faiz_tl": round(d.get("faiz_tl", 0.0), 2), "repo_pct": oran,
                       "ikiz_ozsermaye": round(d.get("ikiz", SERMAYE), 2), "hisse_payi_pct": round((1 - d["nakit"] / oz) * 100, 2) if oz else 0})
    # 4) ertesi gun plani (bir kez)
    yol = f"{kok}/plan/{g}.json"
    kayit = aday_oku(g)
    if g >= BASLANGIC_KARAR and kayit and not os.path.exists(yol):
        yaz(yol, plan_kur(d, g, i, seri, gunler, sektor, kayit, simdi))
    d["son_islenen_gun"] = g


def calistir(seri, sektor, kok=KOK, simdi=None, aday_oku=None, faiz_bul=None, uyelik=None, yayin_bul=None):
    simdi = simdi or dt.datetime.now(dt.timezone.utc)
    aday_oku = aday_oku or (lambda g: oku(f"{ADAY}/{g}.json"))
    gunler = list(seri)
    _BAGLAM.update(uyelik=uyelik, seri=seri, gunler=gunler, yayin_bul=yayin_bul)
    d = oku(f"{kok}/durum.json") or bos_durum()
    for g in gunler:
        if g < BASLANGIC_KARAR or (d["son_islenen_gun"] and g <= d["son_islenen_gun"]):
            continue
        gun_isle(d, g, seri, gunler, sektor, kok, simdi, aday_oku, faiz_bul)
    yaz(f"{kok}/durum.json", d)
    return d


def md(d, kok=KOK):
    son = d["deger"][-1] if d["deger"] else None
    sat_ = [json.loads(x) for x in open(f"{kok}/islemler.jsonl", encoding="utf-8")] if os.path.exists(f"{kok}/islemler.jsonl") else []
    L = ["# Gölge işlem defteri — KURAL (sanal para; gerçek emir yok; tavsiye değildir)", "",
         f"{SURUM}. Başlangıç 1.000.000 TL, ilk karar {BASLANGIC_KARAR}. Aday listesi KANIT YOK; bu defter kuralın uygulanabilirliğini ölçer.", ""]
    if son:
        L += [f"**{son['gun']} kapanışı:** özsermaye {son['ozsermaye']:,.0f} TL (%{son['getiri_pct']:+.2f}) · nakit {son['nakit']:,.0f} TL · "
              f"{son['pozisyon']} pozisyon · nakit faizi toplam {son.get('faiz_tl', 0):,.0f} TL (repo %{son.get('repo_pct')})",
              f"**Pasif ikiz** (aynı hisse payı BIST 100 eşit ağırlık + aynı nakit faizi): {son.get('ikiz_ozsermaye', 0):,.0f} TL "
              f"(%{(son.get('ikiz_ozsermaye', SERMAYE) / SERMAYE - 1) * 100:+.2f}) · defter − ikiz: "
              f"{son['ozsermaye'] - son.get('ikiz_ozsermaye', SERMAYE):+,.0f} TL"]
        ap, ap_eksik = ayni_pencere(d, sat_)
        L += [f"**İşlemler − aynı pencere sepeti** (aynı açılıştan, aynı tutarda BIST 100 eşit ağırlık; maliyet dahil): {ap:+,.0f} TL"
              + (f" ({ap_eksik} işlemde kıyas kurulamadı)" if ap_eksik else ""), "",
              "İkiz önceki kapanışın hisse payını kullanır: farkı hisse seçimini, giriş gününün açılış–kapanış hareketini ve maliyeti birlikte içerir. "
              "Aynı pencere satırı giriş zamanlamasını ayırır. İkisi de hüküm değildir.", ""]
    L += ["## Açık pozisyonlar", "", "| Hisse | Adet | Giriş (gün, fiyat) | Son | Getiri | İptal | Çıkış günü |", "|---|---|---|---|---|---|---|"]
    for k, p in d["pozisyonlar"].items():
        L.append(f"| {k}{' (çıkış bekliyor: ' + d['bekleyen_cikis'][k] + ')' if k in d['bekleyen_cikis'] else ''} | {p['adet']} | {p['giris_gun']} {p['giris_fiyat']} | "
                 f"{p['son_fiyat']} | %{(p['adet'] * p['son_fiyat'] / p['maliyet_tl'] - 1) * 100:+.2f} | {p['iptal']} | {p.get('cikis_gunu') or 'd+10'} |")
    if not d["pozisyonlar"]:
        L.append("| (yok) | | | | | | |")
    plan = oku(f"{kok}/plan/{d['son_islenen_gun']}.json") if d.get("son_islenen_gun") else None
    if plan:
        L += ["", f"## Yarınki plan ({plan['karar_gun']} kararı; d+1 açılışı; üretim {plan['uretim_utc']} UTC)", ""]
        for e in plan["emirler"]:
            L.append(f"- {e['kod']}: karar {e['karar_fiyati']} · üst limit {e['ust_limit']} (+%3) · iptal {e['iptal']} (mesafe %{e['mesafe_pct']}) · "
                     f"hedef {e['hedef_tl']:,.0f} TL (%{e['agirlik_pct']})")
        for a in plan["atlananlar"]:
            L.append(f"- atlandı {a['kod']}: {a['neden']}")
        if not plan["emirler"] and not plan["atlananlar"]:
            L.append("- (aday yok)")
    L += ["", "## Son işlemler", ""] + [f"- {x['gun']} {x['tur']} {x.get('kod', '')} " + " ".join(
        f"{k}={v}" for k, v in x.items() if k not in ("gun", "tur", "kod")) for x in sat_[-15:]] + ([] if sat_ else ["- (henüz yok)"])
    return "\n".join(L) + "\n\nGözlem amaçlıdır, tavsiye değildir.\n"


def main():
    seri = K.ham_seri()
    sektor = {k: v.get("sektor") for k, v in ((oku(K.HARITA, {}) or {}).get("harita") or {}).items()}
    uyelik = (oku("data/arsiv/endeks_uyelik_geri/bist100.json", {}) or {}).get("donemler")
    import aday_tablosu as A
    d = calistir(seri, sektor, faiz_bul=repo_faizi(), uyelik=uyelik, yayin_bul=A.ilk_commit_utc)
    open(f"{KOK}/sonuc.md", "w", encoding="utf-8").write(md(d))
    print(f"Golge defter KURAL: son {d['son_islenen_gun']}, {len(d['pozisyonlar'])} pozisyon, nakit {d['nakit']:.0f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
