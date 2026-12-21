#!/usr/bin/env python3
"""
GERI TEST - YAKIN DONEM, YAKLASIK TAM KURAL (21.12.2026, paket192). SALT BILGI; KANIT DEGILDIR; tavsiye degildir.
Altug 21.12: gölge defterle birlikte geriye donuk test. Yontem:
  1) Depo gunluk fiyat arsivinin (27.10.2026'dan) RS20 hesaplanabilen her gunu icin aday tablosu O GUNUN verisiyle yeniden kurulur:
     aday_tablosu.kayit_kur (F: RS20; A: o gunun canli Pine alarmlari, aylik arsivden; T: yalniz o gun bilinen temel liste -
     H6 dondurulmus aylik listeleri; P3 secimi yalniz guncel dosya oldugu icin GECMIS GUNLERDE YOK; SPK: o gune kadarki bultenler).
     Kayit VERI_EKSIK cikarsa (cogunlukla P3 eksikligi) "eksik olmasaydi" listesi kullanilir ve bu gun sayisi raporlanir.
  2) Bu listeler GOLGE_DEFTER_KURALLARI surum 1 ile golge_defter.calistir'a verilir (ayni kod; planlar zamaninda sayilir).
  3) 10.12'den beri gercek aday kayitlari varsa yeniden kurulan liste onlarla karsilastirilir (tutarlilik kontrolu).
Kurallar onceden yazildi; parametre ayari yapilmaz. Donem kisa (~25 karar gunu): yalniz "kurallar makul isliyor mu" sorusu.
Cikti: data/geri_test/yakin.json / .md. Gozlem amaclidir, tavsiye degildir.
"""
import datetime as dt
import json
import os
import sys
import tempfile

import numpy as np

import aday_kart as K
import aday_tablosu as A
import golge_defter as G

CIKTI = "data/geri_test/yakin"


def listeler(seri_a, uyelik, gunler):
    out, eksik = {}, {}
    for g in gunler:
        uy = uyelik.get(A.ceyrek(g), {}).get("uyeler", [])
        try:
            t = A.kayit_kur(g, seri_a, uy)
        except Exception as e:                                         # noqa: BLE001
            eksik[g] = f"hata {type(e).__name__}"
            continue
        if not t.get("satirlar"):
            continue
        lst = t.get("arastir") or t.get("arastir_veri_eksik_olmasaydi") or []
        if t.get("durum") != "TAMAM":
            eksik[g] = "; ".join(t.get("eksik") or [])[:160]
        out[g] = {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": lst, "_asil_durum": t.get("durum")}
    return out, eksik


def metrik(d, seri, gunler):
    deg = d["deger"]
    s = np.array([x["ozsermaye"] for x in deg])
    r = np.diff(s) / s[:-1] if len(s) > 1 else np.array([])
    tepe = np.maximum.accumulate(s) if len(s) else s
    # karsilastirma: ayni gunlerde BIST 100 esit agirlik (kapanis-kapanis), maliyetsiz
    bm = []
    for i, x in enumerate(deg[1:], 1):
        g0, g1 = deg[i - 1]["gun"], x["gun"]
        v = [seri[g1][k][3] / seri[g0][k][3] - 1 for k in seri[g1] if k in seri[g0] and seri[g0][k][3] > 0]
        bm.append(float(np.mean(v)) if v else 0.0)
    return {"gun": len(deg), "bas": deg[0]["gun"] if deg else None, "son": deg[-1]["gun"] if deg else None,
            "getiri_pct": round((s[-1] / G.SERMAYE - 1) * 100, 2) if len(s) else None,
            "bist100_esit_pct": round((float(np.prod([1 + b for b in bm])) - 1) * 100, 2) if bm else None,
            "en_buyuk_dusus_pct": round(float(((s - tepe) / tepe).min()) * 100, 2) if len(s) else None,
            "gunluk_oynaklik_pct": round(float(r.std()) * 100, 3) if len(r) > 1 else None}


def islem_ozeti(kok):
    t = [json.loads(x) for x in open(f"{kok}/islemler.jsonl", encoding="utf-8")] if os.path.exists(f"{kok}/islemler.jsonl") else []
    sat = [x for x in t if x["tur"] == "SAT"]
    atl = {}
    for x in t:
        if x["tur"] == "ATLANDI":
            atl[x["neden"]] = atl.get(x["neden"], 0) + 1
    fz = [x["fazla_pct"] for x in sat if x.get("fazla_pct") is not None]
    return {"alim": sum(1 for x in t if x["tur"] == "AL"), "kapanan": len(sat),
            "ort_fazla_pct": round(float(np.mean(fz)), 2) if fz else None,
            "kazanan": sum(1 for x in sat if x["kar_tl"] > 0), "ort_islem_getiri_pct": round(float(np.mean([x["getiri_pct"] for x in sat])), 2) if sat else None,
            "cikis_nedeni": {n: sum(1 for x in sat if x["neden"] == n) for n in ("ZAMAN", "IPTAL")}, "atlanan": atl}, t


def karsilastir(yeni, kok=f"{A.CIKTI}/gunluk"):
    out = []
    for g, k in yeni.items():
        y = f"{kok}/{g}.json"
        if os.path.exists(y):
            a = json.load(open(y, encoding="utf-8"))
            gercek = a.get("arastir") or a.get("arastir_veri_eksik_olmasaydi") or []
            out.append({"gun": g, "gercek": gercek, "yeniden": k["arastir"], "ayni": sorted(gercek) == sorted(k["arastir"])})
    return out


def md(o):
    m, i = o["metrik"], o["islem"]
    L = ["# Geri test — yakın dönem, yaklaşık tam kural (bilgi; KANIT DEĞİLDİR)", "",
         f"Üretim {o['uretim_utc']} UTC · {G.SURUM} · dönem {m['bas']} – {m['son']} ({m['gun']} gün) · başlangıç 1.000.000 TL sanal. "
         "Aday listesi o günün verisiyle yeniden kuruldu; **P3 temel listesi geçmiş günlerde yok** (yalnız H6). Gözlem amaçlıdır, tavsiye değildir.", "",
         f"- Getiri: %{m['getiri_pct']} · aynı günlerde BIST 100 eşit ağırlık: %{m['bist100_esit_pct']} · en büyük düşüş %{m['en_buyuk_dusus_pct']}",
         f"- Alım {i['alim']}, kapanan {i['kapanan']} (kazanan {i['kazanan']}), kapanan işlem ort. %{i['ort_islem_getiri_pct']} "
         f"(BIST 100 eşit ağırlığa göre fark ort. %{i['ort_fazla_pct']}) · çıkış {i['cikis_nedeni']} · atlanan {i['atlanan']}",
         f"- Boş nakde 1 hafta repo faizi işlendi: toplam {o.get('faiz_tl', 0):,.0f} TL. Pasif ikiz (aynı hisse payı BIST 100 eşit + aynı faiz): %{o.get('ikiz_getiri_pct')}.",
         f"- **Yalnız veri tamam günler** ({o['yalniz_tamam']['karar_gunu']} karar günü; veri eksik günde plan yok): getiri %{o['yalniz_tamam']['metrik']['getiri_pct']}, "
         f"pasif ikiz %{o['yalniz_tamam']['ikiz_getiri_pct']}, alım {o['yalniz_tamam']['islem']['alim']}, kapanan {o['yalniz_tamam']['islem']['kapanan']}, "
         f"piyasaya göre fark ort. %{o['yalniz_tamam']['islem']['ort_fazla_pct']}.",
         f"- Yeniden kurulan karar günü {o['karar_gunu']}; veri eksik sayılan {len(o['eksik_gunler'])} gün (\"eksik olmasaydı\" listesi kullanıldı)."]
    if o["karsilastirma"]:
        ay = sum(1 for x in o["karsilastirma"] if x["ayni"])
        L.append(f"- Tutarlılık: gerçek aday kaydı olan {len(o['karsilastirma'])} günün {ay}'inde yeniden kurulan liste aynı.")
        for x in o["karsilastirma"]:
            if not x["ayni"]:
                L.append(f"  - {x['gun']}: gerçek {x['gercek']} · yeniden {x['yeniden']}")
    L += ["", "## İşlemler", ""] + [f"- {x['gun']} {x['tur']} {x.get('kod', '')} " + " ".join(f"{k}={v}" for k, v in x.items()
                                    if k in ("neden", "adet", "fiyat", "getiri_pct", "bosluk_pct")) for x in o["islemler"] if x["tur"] in ("AL", "SAT", "ATLANDI")]
    L += ["", "Sınır: ~1 aylık dönem, tek piyasa rejimi; kayma ve komisyon varsayım. Sonuç kural ayarı için kullanılmaz."]
    return "\n".join(L) + "\n"


def main():
    seri_a = A.gunluk_seri()
    seri = K.ham_seri()
    uyelik = json.load(open(A.UYELIK, encoding="utf-8"))["donemler"]
    sektor = {k: v.get("sektor") for k, v in ((G.oku(K.HARITA, {}) or {}).get("harita") or {}).items()}
    gunler = [g for g in seri_a if g in seri]
    lst, eksik = listeler(seri_a, uyelik, gunler)
    def kos(liste):
        kok = tempfile.mkdtemp()
        G.BASLANGIC_KARAR = min(lst) if lst else gunler[-1]
        d = G.calistir({g: seri[g] for g in gunler}, sektor, kok=kok, simdi=dt.datetime(2000, 1, 1, tzinfo=dt.timezone.utc),
                       aday_oku=lambda g: liste.get(g), faiz_bul=G.repo_faizi(), uyelik=uyelik)
        return d, kok
    d, kok = kos(lst)
    isl, t = islem_ozeti(kok)
    # paket195 (dis inceleme 21.12): yalniz asil kaydi TAMAM olan gunler (veri eksik gunlerde liste kurulmaz -> o gun plan yok)
    temiz = {g: v for g, v in lst.items() if v.get("_asil_durum") == "TAMAM"}
    d2, kok2 = kos(temiz)
    isl2, _ = islem_ozeti(kok2)
    o = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "surum": G.SURUM, "karar_gunu": len(lst),
         "eksik_gunler": eksik, "metrik": metrik(d, seri, [x["gun"] for x in d["deger"]]), "islem": isl, "islemler": t,
         "listeler": {g: v["arastir"] for g, v in lst.items()}, "faiz_tl": round(d.get("faiz_tl", 0.0), 0),
         "ikiz_getiri_pct": round((d["deger"][-1].get("ikiz_ozsermaye", G.SERMAYE) / G.SERMAYE - 1) * 100, 2) if d["deger"] else None,
         "yalniz_tamam": {"karar_gunu": len(temiz), "metrik": metrik(d2, seri, [x["gun"] for x in d2["deger"]]), "islem": isl2,
                          "ikiz_getiri_pct": round((d2["deger"][-1].get("ikiz_ozsermaye", G.SERMAYE) / G.SERMAYE - 1) * 100, 2) if d2["deger"] else None}, "karsilastirma": karsilastir(lst), "deger": d["deger"]}
    os.makedirs(os.path.dirname(CIKTI), exist_ok=True)
    json.dump(o, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}.md", "w", encoding="utf-8").write(md(o))
    print(md(o)[:1500])
    return 0


if __name__ == "__main__":
    sys.exit(main())
