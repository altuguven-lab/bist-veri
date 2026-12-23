#!/usr/bin/env python3
"""
GERI TEST - UZUN DONEM, YALNIZ FIYAT (21.12.2026, paket192). SALT BILGI; KANIT DEGILDIR; tavsiye degildir. Elle tetiklenir (Actions).
Soru: GOLGE_DEFTER_KURALLARI surum 1'in uygulama kurallari (bosluk sinirlari, %1 risk/mesafe buyuklugu, %25 tavan, sektor basina 1,
en fazla 3 pozisyon, 10 gun / tez iptal cikisi) yalniz fiyata dayali bir aday listesiyle 2015-2026'da nasil sonuc verirdi?
  Aday listesi (vekil): her gun o ceyregin BIST 100 uyeleri (data/arsiv/endeks_uyelik_geri/bist100.json, NOKTA-ZAMAN) icinde 20 gunluk
  getiriye gore ilk 3 (aday tablosunun F bileseni; T ve A gecmiste yok). Yurutme golge_defter.calistir ile BIREBIR ayni kod.
  Fiyat: yfinance gunluk acilis/kapanis, bedelsiz/bolunme duzeltmeli (h_testleri.fiyat_cek). Cikarilmis/kapanmis hisselerin
  verisi yoksa evren disi kalir (hayatta kalan yanliligi; sayisi raporlanir); son fiyattan sonra ileri doldurulur (cikis son fiyattan).
  Maliyet: TEMEL = komisyon %0,05 + kayma %0,10 (her yon); STRES = kayma %0,25. Hacim verisi kullanilmaz (sabit dilim).
  Kiyas: BIST 100 esit agirlik (ayni ceyrek uyeleri, kapanis-kapanis, maliyetsiz) ve politika faizi + 20 puan (config/politika_faizi_yillik.yml).
paket195 (dis inceleme 21.12): nakit faizi NOKTA-ZAMAN (onceki ay sonu politika faizi, config/politika_faizi_aylik.yml; yillik ortalama
  artik yalniz hedef tablosunda); PASIF IKIZ (ayni gunluk hisse payi kadar BIST 100 esit agirlik + ayni nakit faizi) ve secimin katkisi
  = defter - ikiz.
Kurallar onceden yazildi; parametre taramasi yapilmaz. Sonuc iyimser olabilir (vekil liste, duzeltilmis fiyat, sabit kayma).
Cikti: data/geri_test/uzun.json / .md. Gozlem amaclidir, tavsiye degildir.
"""
import datetime as dt
import json
import os
import sys
import tempfile

import numpy as np
import yaml

import golge_defter as G

CIKTI = "data/geri_test/uzun"
ILK_N, RS = 3, 20
DILIM_HACIM = {"TEMEL": 2e8, "STRES": 5e7}          # aday_kart.likidite dilimi: 2e8 TL -> orta (%0,10), 5e7 TL -> dusuk (%0,25)


def ceyrek(g):
    return f"{g[:4]}Q{(int(g[5:7]) - 1) // 3 + 1}"


def seri_kur(C, O, hacim_tl):
    """{gun: {kod: (acilis, kapanis, kapanis, kapanis, hacim)}} - yuksek/dusuk kullanilmaz."""
    C, O = C.ffill(), O.ffill()
    out = {}
    for t in C.index:
        g = str(t)[:10]
        c, o = C.loc[t], O.loc[t]
        out[g] = {k: (float(o[k]), float(c[k]), float(c[k]), float(c[k]), hacim_tl / float(c[k]))
                  for k in C.columns if np.isfinite(c[k]) and np.isfinite(o[k]) and c[k] > 0 and o[k] > 0}
    return out


def listeler(seri, uyelik):
    gunler = list(seri)
    out = {}
    for i in range(RS, len(gunler)):
        g, g0 = gunler[i], gunler[i - RS]
        uy = uyelik.get(ceyrek(g), {}).get("uyeler", [])
        rs = {k: seri[g][k][3] / seri[g0][k][3] - 1 for k in uy if k in seri[g] and k in seri[g0]}
        if len(rs) >= 30:
            out[g] = {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": sorted(rs, key=lambda k: (-rs[k], k))[:ILK_N]}
    return out


def kiyas(seri, uyelik):
    gunler = list(seri)
    r = {}
    for i in range(1, len(gunler)):
        g, g0 = gunler[i], gunler[i - 1]
        uy = uyelik.get(ceyrek(g), {}).get("uyeler", [])
        v = [seri[g][k][3] / seri[g0][k][3] - 1 for k in uy if k in seri[g] and k in seri[g0]]
        r[g] = float(np.mean(v)) if len(v) >= 30 else 0.0
    return r


def yillik(deger, bm, faiz):
    yil = {}
    for x in deger:
        yil.setdefault(x["gun"][:4], []).append(x)
    out, onceki, onceki_i = [], G.SERMAYE, G.SERMAYE
    for y, xs in sorted(yil.items()):
        son = xs[-1]["ozsermaye"]
        son_i = xs[-1].get("ikiz_ozsermaye", G.SERMAYE)
        b = float(np.prod([1 + bm.get(x["gun"], 0.0) for x in xs])) - 1
        f = faiz.get(int(y))
        out.append({"yil": y, "getiri_pct": round((son / onceki - 1) * 100, 2), "ikiz_pct": round((son_i / onceki_i - 1) * 100, 2),
                    "bist100_esit_pct": round(b * 100, 2),
                    "faiz_pct": f, "hedef_faiz_arti20_pct": round(f + 20, 2) if f is not None else None, "gun": len(xs)})
        onceki, onceki_i = son, son_i
    return out


def ozet(d, kok, bm):
    s = np.array([x["ozsermaye"] for x in d["deger"]])
    tepe = np.maximum.accumulate(s)
    yil = len(s) / 252
    t = [json.loads(x) for x in open(f"{kok}/islemler.jsonl", encoding="utf-8")] if os.path.exists(f"{kok}/islemler.jsonl") else []
    sat = [x for x in t if x["tur"] == "SAT"]
    atl = {}
    for x in t:
        if x["tur"] == "ATLANDI":
            atl[x["neden"]] = atl.get(x["neden"], 0) + 1
    poz = np.array([x["pozisyon"] for x in d["deger"]])
    nakit = np.array([x["nakit"] for x in d["deger"]])
    bmk = float(np.prod([1 + v for v in bm.values()]))
    ikiz = d["deger"][-1].get("ikiz_ozsermaye", G.SERMAYE)
    ikiz_cagr = ((ikiz / G.SERMAYE) ** (1 / yil) - 1) * 100 if yil > 0 else None
    cagr = ((s[-1] / G.SERMAYE) ** (1 / yil) - 1) * 100 if yil > 0 else None
    return {"bas": d["deger"][0]["gun"], "son": d["deger"][-1]["gun"], "gun": len(s),
            "toplam_getiri_pct": round((s[-1] / G.SERMAYE - 1) * 100, 1),
            "yillik_bilesik_pct": round(((s[-1] / G.SERMAYE) ** (1 / yil) - 1) * 100, 2) if yil > 0 else None,
            "bist100_esit_yillik_bilesik_pct": round((bmk ** (1 / yil) - 1) * 100, 2) if yil > 0 else None,
            "en_buyuk_dusus_pct": round(float(((s - tepe) / tepe).min()) * 100, 2),
            "ikiz_yillik_bilesik_pct": round(ikiz_cagr, 2) if ikiz_cagr is not None else None,
            "secim_katkisi_yillik_puan": round(cagr - ikiz_cagr, 2) if cagr is not None and ikiz_cagr is not None else None,
            "islem": len(sat), "kazanan_orani_pct": round(sum(1 for x in sat if x["kar_tl"] > 0) / len(sat) * 100, 1) if sat else None,
            "ort_islem_getiri_pct": round(float(np.mean([x["getiri_pct"] for x in sat])), 3) if sat else None,
            "medyan_islem_getiri_pct": round(float(np.median([x["getiri_pct"] for x in sat])), 3) if sat else None,
            "cikis": {n: sum(1 for x in sat if x["neden"] == n) for n in ("ZAMAN", "IPTAL", "ZAMAN_GECIKMELI")}, "atlanan": atl,
            "fiyati_donmeyen_acik": sum(1 for k in d["pozisyonlar"] if d["bekleyen_cikis"].get(k) == "ZAMAN_GECIKMELI"),
            "faiz_tl": round(d.get("faiz_tl", 0.0), 0), **fazla_ozet(sat),
            "ort_pozisyon": round(float(poz.mean()), 2), "ort_yatirim_orani_pct": round(float((1 - nakit / s).mean()) * 100, 1)}


def fazla_ozet(sat):
    """paket193: islem getirisi (net) - ayni pencerede BIST 100 esit agirlik (maliyetsiz). t: islemler bagimsiz sayilarak (ortusen
    pencereler yuzunden IYIMSER), ayrica ayni karar gunu kumelenmis t."""
    x = [s["fazla_pct"] for s in sat if s.get("fazla_pct") is not None]
    if len(x) < 10:
        return {"fazla_n": len(x)}
    a = np.asarray(x)
    kume = {}
    for s in sat:
        if s.get("fazla_pct") is not None:
            kume.setdefault(s["karar_gun"][:7], []).append(s["fazla_pct"])
    km = np.array([np.mean(v) for v in kume.values()])
    return {"fazla_n": len(x), "ort_fazla_pct": round(float(a.mean()), 3), "medyan_fazla_pct": round(float(np.median(a)), 3),
            "fazla_pozitif_pct": round(float((a > 0).mean()) * 100, 1),
            "fazla_t_bagimsiz": round(float(a.mean() / (a.std(ddof=1) / np.sqrt(len(a)))), 2),
            "fazla_t_aylik_kume": round(float(km.mean() / (km.std(ddof=1) / np.sqrt(len(km)))), 2) if len(km) > 5 else None}


def aylik_faiz_bul(aylar):
    """gun -> onceki ay sonu orani (o gun kesin bilinen); yoksa en yakin onceki ay."""
    anahtar = sorted(aylar)

    def bul(g):
        y, m = int(g[:4]), int(g[5:7])
        hedef = f"{y - 1}-12" if m == 1 else f"{y}-{m - 1:02d}"
        once = [k for k in anahtar if k <= hedef]
        return aylar[once[-1]] if once else None
    return bul


def kos(C, O, uyelik, sektor, faiz, hata=None, faiz_bul=None):
    sonuc = {}
    for ad, hacim in DILIM_HACIM.items():
        seri = seri_kur(C, O, hacim)
        lst = listeler(seri, uyelik)
        bm = kiyas(seri, uyelik)
        kok = tempfile.mkdtemp()
        G.BASLANGIC_KARAR = min(lst) if lst else list(seri)[-1]
        d = G.calistir(seri, sektor, kok=kok, simdi=dt.datetime(2000, 1, 1, tzinfo=dt.timezone.utc), aday_oku=lambda g: lst.get(g),
                       faiz_bul=faiz_bul or (lambda g: faiz.get(int(g[:4]))), uyelik=uyelik)
        sonuc[ad] = {"ozet": ozet(d, kok, {g: v for g, v in bm.items() if g >= G.BASLANGIC_KARAR}),
                     "yillik": yillik(d["deger"], bm, faiz), "egri": [[x["gun"], x["ozsermaye"]] for x in d["deger"][::5]]}
    return sonuc


def md(o):
    L = ["# Geri test — uzun dönem, yalnız fiyat (bilgi; KANIT DEĞİLDİR)", "",
         f"Üretim {o['uretim_utc']} UTC · {o['surum']} · aday vekili: o çeyreğin BIST 100 üyelerinde RS20 ilk {ILK_N} · {o['veri']}. "
         "Kurallar önceden yazıldı, ayar yapılmadı. Gözlem amaçlıdır, tavsiye değildir.", ""]
    for ad, s in o["sonuc"].items():
        z = s["ozet"]
        L += [f"## {ad} maliyet ({'kayma %0,10' if ad == 'TEMEL' else 'kayma %0,25'} + komisyon %0,05, her yön)", "",
              f"- {z['bas']} – {z['son']}: toplam %{z['toplam_getiri_pct']} · yıllık bileşik %{z['yillik_bilesik_pct']} "
              f"(BIST 100 eşit ağırlık %{z['bist100_esit_yillik_bilesik_pct']}) · en büyük düşüş %{z['en_buyuk_dusus_pct']}",
              f"- İşlem {z['islem']} · kazanan %{z['kazanan_orani_pct']} · ort. %{z['ort_islem_getiri_pct']} · medyan %{z['medyan_islem_getiri_pct']} · "
              f"çıkış {z['cikis']} · fiyatı dönmeyen açık pozisyon {z.get('fiyati_donmeyen_acik', '-')} · atlanan {z['atlanan']} · ort. pozisyon {z['ort_pozisyon']} · ort. yatırım oranı %{z['ort_yatirim_orani_pct']}",
              f"- Nakit faizi toplam {z.get('faiz_tl', 0):,.0f} TL (önceki ay sonu politika faizi, nokta-zaman; boş nakde)",
              f"- **Pasif ikiz** (aynı günlük hisse payı BIST 100 eşit ağırlık + aynı nakit faizi): yıllık bileşik %{z.get('ikiz_yillik_bilesik_pct')} · "
              f"**defter − ikiz: {z.get('secim_katkisi_yillik_puan')} puan/yıl** (seçim + giriş günü zamanlaması + maliyet)",
              f"- **Piyasaya göre fark** (işlem net getirisi − aynı pencerede BIST 100 eşit ağırlık): ort. %{z.get('ort_fazla_pct')} · medyan "
              f"%{z.get('medyan_fazla_pct')} · pozitif %{z.get('fazla_pozitif_pct')} · t (bağımsız, iyimser) {z.get('fazla_t_bagimsiz')} · "
              f"t (aylık küme) {z.get('fazla_t_aylik_kume')} · n {z.get('fazla_n')}", "",
              "| Yıl | Defter | Pasif ikiz | BIST 100 eşit | Politika faizi (ort.) | Hedef: faiz + 20 |", "|---|---|---|---|---|---|"]
        for y in s["yillik"]:
            L.append(f"| {y['yil']} | %{y['getiri_pct']} | %{y.get('ikiz_pct')} | %{y['bist100_esit_pct']} | %{y['faiz_pct']} | %{y['hedef_faiz_arti20_pct']} |")
        L.append("")
    L += ["Sınırlar: vekil liste yalnız F (RS20); T ve A geçmişte yok. Düzeltilmiş fiyatla açılış dolumu iyimser olabilir; "
          "kapanmış hisselerin bir kısmının verisi yok (hayatta kalan yanlılığı). Hedef karşılaştırması yıllık ortalama faizle yaklaşıktır."]
    return "\n".join(L) + "\n"


def main():
    from h_testleri import panel_kur
    uyelik = json.load(open("data/arsiv/endeks_uyelik_geri/bist100.json", encoding="utf-8"))["donemler"]
    sem = sorted({k for d in uyelik.values() for k in d.get("uyeler", [])})
    C, O, _, hata = panel_kur(sem, {}, adj=True)
    ortak = sorted(set(C.columns) & set(O.columns))
    C, O = C.reindex(columns=ortak), O.reindex(columns=ortak)
    harita = (G.oku("data/arsiv/endeks_agirlik/sektor_resmi/harita.json", {}) or {}).get("harita") or {}
    sektor = {k: v.get("sektor") for k, v in harita.items()}
    faiz = {int(k): float(v) for k, v in yaml.safe_load(open("config/politika_faizi_yillik.yml", encoding="utf-8"))["yillar"].items()}
    aylar = {str(k): float(v) for k, v in yaml.safe_load(open("config/politika_faizi_aylik.yml", encoding="utf-8"))["aylar"].items()}
    o = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "surum": G.SURUM,
         "veri": f"{len(ortak)}/{len(sem)} hisse fiyatlı ({str(C.index[0])[:10]} – {str(C.index[-1])[:10]}); fiyatsız {len(hata)}",
         "fiyatsiz": sorted(hata)[:200], "sonuc": kos(C, O, uyelik, sektor, faiz, faiz_bul=aylik_faiz_bul(aylar))}
    os.makedirs("data/geri_test", exist_ok=True)
    json.dump(o, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}.md", "w", encoding="utf-8").write(md(o))
    print(md(o))
    return 0


if __name__ == "__main__":
    sys.exit(main())
