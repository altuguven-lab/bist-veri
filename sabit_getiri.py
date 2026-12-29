"""
SABIT GETIRI KARSILASTIRMASI (16.12.2026, paket141). BILGI KATMANI: olcum ve siralama; kisisel yatirim tavsiyesi DEGILDIR.
Altug 16.12: "Stopaj avantaji olan TL ve YP sabit getirili araclardan hangisi en iyi durumda, nasil olcebiliriz?"
Yontem:
  1) Her aracin brut getirisi birincil seriden (EVDS haftalik akim faizleri, TLREF; TL gosterge tahvil getirileri kopru dosyasindan).
  2) Stopaj (tam mukellef gercek kisi) config/stopaj_kurallari.yml'dan; brut x (1 - stopaj) - ucret = net. Basit kotasyonlar vade
     gun sayisiyla yillik bilesige cevrilir.
  3) Ortak olcu: (a) TL nominal net, (b) TL reel net (PKA 12 ay TUFE beklentisiyle), (c) USD bazli net. Kur icin IKI senaryo:
     anket (PKA 12 ay USD/TRY beklentisi) ve vadeli (VIOP likit vadeden yillik deger kaybi; faiz paritesi). EUR icin USD senaryosu
     kullanilir (yaklasik; tabloda belirtilir).
  4) Her doviz araci icin "basabas deger kaybi": en iyi TL aracina esit getiri icin TL'nin yilda ne kadar deger kaybetmesi gerekir.
  5) Stopaj kurali bitisine 30 gun ve daha az kaldiysa UYARI; bitis sonrasi varsayilan oranla net getiri ayrica gosterilir.
Girdiler: TCMB EVDS (anahtar TCMB_EVDS_API_KEY), data/piyasa_gunluk.json, data/makro_beklenti.json, data/vadeli_reel_faiz.json.
Cikti: data/sabit_getiri.json / .md ; haftalik satir arsivi data/arsiv/sabit_getiri/YYYY.jsonl (ayni gun bir kez).
"""
import datetime as dt
import json
import os
import sys

CIKTI = "data/sabit_getiri"
ARSIV = "data/arsiv/sabit_getiri"
UYARI_GUN = 30


def oku(yol):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except (OSError, ValueError):
        return None


def yillik_bilesik(net_pct, kotasyon, vade_gun):
    if net_pct is None:
        return None
    if kotasyon == "yillik_bilesik":
        return net_pct
    if kotasyon == "yari_yillik_basit":
        # 29.12 (paket210): TR02Y/TR05Y/TR10Y yilda iki kuponlu tahvilin BASIT yillik getirisidir (25.12: TR02Y 38,01; ayni gun
        # TRT081128T15 basit 38,03, bilesik 41,65). Once bilesik saniliyordu; DIBS 3-4 puan dusuk gorunuyordu.
        return ((1 + net_pct / 200) ** 2 - 1) * 100
    v = max(int(vade_gun), 1)
    return ((1 + net_pct / 100 * v / 365) ** (365 / v) - 1) * 100


def stopaj_orani(kural, bugun, sonrasi=False):
    if not kural:
        return None
    if sonrasi:
        return kural.get("sonra")
    b = kural.get("bitis")
    if b and bugun > dt.date.fromisoformat(b):
        return kural.get("sonra")
    return kural.get("oran")


def arac_hesapla(a, brut, tarih, kurallar, bugun):
    k = kurallar.get(a["stopaj"]) or {}
    s = stopaj_orani(k, bugun)
    out = {"ad": a["ad"], "para_birimi": a["para_birimi"], "seri": a["seri"], "son_tarih": tarih, "brut_pct": brut,
           "stopaj_kural": a["stopaj"], "stopaj_pct": s, "stopaj_teyit": k.get("teyit"), "durum": "OK" if brut is not None else "VERI_YOK"}
    if brut is None:
        return out
    ucret = a.get("ucret_pct", 0) or 0
    net = brut * (1 - (s or 0) / 100) - ucret if s is not None else brut - ucret
    out["net_basit_pct"] = round(net, 2)
    out["net_yillik_pct"] = round(yillik_bilesik(net, a["kotasyon"], a["vade_gun"]), 2)
    out["fiyat_turu"] = a.get("fiyat_turu") or {"piyasa_gunluk": "gosterge", "evds": "ortalama"}.get(a.get("kaynak"), "bilinmiyor")
    if a.get("ucret_pct"):
        out["fiyat_turu"] = "varsayim"
    if s is None:
        # 16.12 (paket155; dis inceleme): stopaj belirsizse brut deger net siralamaya GIRMEZ. Brut bilgi olarak kalir.
        out["durum"] = "STOPAJ_BELIRSIZ"
        out["brut_yillik_pct"] = out.pop("net_yillik_pct")
        out.pop("net_basit_pct", None)
        out["not"] = "stopaj belirsiz: net hesaplanmadi, siralama disi (brut yalniz bilgi)"
        return out
    b = k.get("bitis")
    if b and (dt.date.fromisoformat(b) - bugun).days <= UYARI_GUN:
        s2 = stopaj_orani(k, bugun, sonrasi=True)
        out["stopaj_bitis"] = b
        if s2 is not None:
            n2 = brut * (1 - s2 / 100) - ucret
            out["bitis_sonrasi_stopaj_pct"] = s2
            out["bitis_sonrasi_net_yillik_pct"] = round(yillik_bilesik(n2, a["kotasyon"], a["vade_gun"]), 2)
    return out


def senaryolar():
    v = oku("data/vadeli_reel_faiz.json") or {}
    t = v.get("tasima_primi") or {}
    s = {}
    if t.get("anket_ima_deger_kaybi_pct") is not None:
        s["anket"] = {"deger_kaybi_pct": t["anket_ima_deger_kaybi_pct"], "kaynak": f"PKA 12 ay USD/TRY ({t.get('anket_donemi')}) / spot"}
    if t.get("vadeli_ima_yillik_deger_kaybi_pct") is not None:
        s["vadeli"] = {"deger_kaybi_pct": t["vadeli_ima_yillik_deger_kaybi_pct"], "kaynak": f"VIOP {v.get('gun')} likit vade {t.get('gosterge_vade')}"}
    enf = None
    for r in (oku("data/makro_beklenti.json") or {}).get("beklenti") or []:
        if r.get("kod") == "TP.PKAUO.S01.E.U" and r.get("durum") == "OK":
            enf = {"pct": r["son"], "donem": r["son_donem"]}
    return s, enf


def karsilastir(sonuclar, sen, enf):
    for r in sonuclar:
        if r.get("durum") != "OK":
            continue
        n = r["net_yillik_pct"] / 100
        r["senaryo"] = {}
        for ad, sc in sen.items():
            d = sc["deger_kaybi_pct"] / 100
            if r["para_birimi"] == "TRY":
                tl, usd = n, (1 + n) / (1 + d) - 1
            else:
                tl, usd = (1 + n) * (1 + d) - 1, n
            r["senaryo"][ad] = {"tl_pct": round(tl * 100, 2), "usd_pct": round(usd * 100, 2),
                                "tl_reel_pct": round(((1 + tl) / (1 + enf["pct"] / 100) - 1) * 100, 2) if enf else None}
    tl_ok = [r for r in sonuclar if r.get("durum") == "OK" and r["para_birimi"] == "TRY"]
    en_iyi_tl = max(tl_ok, key=lambda r: r["net_yillik_pct"]) if tl_ok else None
    if en_iyi_tl:
        for r in sonuclar:
            if r.get("durum") == "OK" and r["para_birimi"] != "TRY":
                r["basabas_deger_kaybi_pct"] = round(((1 + en_iyi_tl["net_yillik_pct"] / 100) / (1 + r["net_yillik_pct"] / 100) - 1) * 100, 2)
                r["basabas_karsi"] = en_iyi_tl["ad"]
    siralama = {ad: [r["ad"] for r in sorted([x for x in sonuclar if x.get("senaryo", {}).get(ad)],
                                             key=lambda x: -x["senaryo"][ad]["tl_pct"])] for ad in sen}
    return siralama


def md(out):
    L = ["# Sabit getiri karşılaştırması (stopaj sonrası; bilgi katmanı)", "",
         f"Üretim {out['uretim_utc'][:16]} UTC. Tam mükellef gerçek kişi varsayımı. Ölçüm ve sıralamadır; kişisel yatırım tavsiyesi değildir.",
         "Mevduat faizleri TCMB'nin haftalık yeni açılan hesap ortalamasıdır (✅ EVDS); bankadan bankaya ve tutara göre değişir.", ""]
    for u in out.get("uyarilar") or []:
        L.append(f"⚠ {u}")
    if out.get("uyarilar"):
        L.append("")
    sen = out.get("senaryolar") or {}
    L += ["Kur senaryoları: " + "; ".join(f"{k}: TL yılda %{v['deger_kaybi_pct']} değer kaybı ({v['kaynak']})" for k, v in sen.items())
          + (f". Enflasyon beklentisi (PKA 12 ay): %{out['enflasyon']['pct']} ({out['enflasyon']['donem']})." if out.get("enflasyon") else ""), "",
          "| Araç | Son veri | Brüt % | Stopaj % | Net yıllık % | " + " | ".join(f"TL ({k}) % | TL reel ({k}) % | USD ({k}) %" for k in sen) + " | Başabaş değer kaybı % | Fiyat türü |",
          "|---|---|---|---|---|" + "---|---|---|" * len(sen) + "---|---|"]
    for r in out["araclar"]:
        if r.get("durum") == "STOPAJ_BELIRSIZ":
            L.append(f"| {r['ad']} | {r['son_tarih']} | {r['brut_pct']} | belirsiz | SIRALAMA DIŞI (brüt yıllık %{r.get('brut_yillik_pct')}) |"
                     + " - |" * (3 * len(sen) + 1) + f" {r.get('fiyat_turu')} |")
            continue
        if r.get("durum") != "OK":
            L.append(f"| {r['ad']} | {r.get('durum')} |" + " - |" * (4 + 3 * len(sen)) + " - |")
            continue
        hucre = " | ".join(f"{r['senaryo'][k]['tl_pct']} | {r['senaryo'][k]['tl_reel_pct']} | {r['senaryo'][k]['usd_pct']}" for k in sen)
        ek = ""
        if r.get("stopaj_bitis"):
            ek = (f" (bitiş {r['stopaj_bitis']}; sonrası %{r['bitis_sonrasi_stopaj_pct']} → net %{r['bitis_sonrasi_net_yillik_pct']})"
                  if r.get("bitis_sonrasi_stopaj_pct") is not None else f" (bitiş {r['stopaj_bitis']}; sonrası belirsiz)")
        L.append(f"| {r['ad']} | {r['son_tarih']} | {r['brut_pct']} | {r['stopaj_pct']}{ek} | {r['net_yillik_pct']} | {hucre} | {r.get('basabas_deger_kaybi_pct', '-')} | {r.get('fiyat_turu')} |")
    L += ["", "Sıralama (TL nominal net, senaryoya göre): " + " · ".join(f"{k}: " + " > ".join(v[:4]) for k, v in (out.get("siralama") or {}).items())]
    L += ["", "Fiyat türü: **gösterge** = piyasa gösterge getirisi (gerçek alım kotasyonu farklı olabilir; aracı kurumda alış fiyatı ve komisyon); "
          "**ortalama** = TCMB haftalık yeni hesap ortalaması (bankanın size vereceği oran farklıdır); **varsayım** = ücret varsayımlı tahmin. "
          "Alım kararı için banka/aracı kurum kotasyonu ve net nakit akışı ayrıca alınmalıdır; bu tablo karşılaştırma altyapısıdır.",
          "Stopajı belirsiz araçlar net sıralamaya girmez (16.12 kuralı); kural Resmî Gazete ile netleşince otomatik geri girer."]
    L += ["", "Veri bulunamayan araçlar: " + "; ".join(f"{e['ad']} ({e['neden']})" for e in out.get("eksik") or [])]
    L += ["", "Brüt % kotasyon oranıdır (basit). Net yıllık % stopaj sonrası bileşiktir: tahvilde kupon, mevduatta vade sonu tutar aynı faizle yeniden "
          "yatırılır varsayılır. 29.12.2026'da (paket210) DİBS satırlarının basit getirisi bileşiğe çevrildi; daha eski arşiv satırları 3–4 puan düşüktür."]
    L += ["", "Notlar: EUR araçları USD kur senaryosuyla çevrilir (yaklaşık). Kısa vadeli mevduat ve fon aynı faizle yenileme varsayar. "
          "EVDS mevduat faizi hacim ağırlıklıdır; büyük tutarlı hesapların yüksek faizi ortalamayı yukarı çeker. Tahvil getirileri vadeye kadar tutma varsayar; fiyat riski "
          "(faiz değişince değer kaybı/kazancı) ayrıca vardır. Stopaj kaynakları ◐ (banka tablosu ve haber); asıl kaynak Resmî Gazete."]
    if out.get("hatalar"):
        L += ["", "Hatalar: " + "; ".join(out["hatalar"])]
    return "\n".join(L) + "\n"


def evds_son(kod, anahtar, bugun):
    from makro_akim_reel import cek
    ham = cek(kod, bugun - dt.timedelta(days=60), bugun, anahtar)
    return (ham[-1]["deger"], ham[-1]["tarih"]) if ham else (None, None)


def piyasa_son(seri):
    s = ((oku("data/piyasa_gunluk.json") or {}).get("seriler") or {}).get(seri) or {}
    if not s:
        return None, None
    g = max(s)
    return s[g], g


def main():
    import yaml
    cfg = yaml.safe_load(open("config/sabit_getiri.yml", encoding="utf-8"))
    kurallar = yaml.safe_load(open("config/stopaj_kurallari.yml", encoding="utf-8"))["kurallar"]
    anahtar = os.environ.get("TCMB_EVDS_API_KEY")
    bugun = dt.date.today()
    hatalar, sonuc = [], []
    for a in cfg["araclar"]:
        brut, tarih = None, None
        try:
            if a["kaynak"] == "piyasa_gunluk":
                brut, tarih = piyasa_son(a["seri"])
            elif anahtar:
                brut, tarih = evds_son(a["seri"], anahtar, bugun)
            else:
                hatalar.append(f"{a['seri']}: EVDS anahtari yok")
        except Exception as e:                                         # noqa: BLE001
            hatalar.append(f"{a['seri']}: {str(e)[:80]}")
        sonuc.append(arac_hesapla(a, brut, tarih, kurallar, bugun))
    sen, enf = senaryolar()
    siralama = karsilastir(sonuc, sen, enf)
    uyarilar = sorted({f"Stopaj kuralı '{kurallar[r['stopaj_kural']]['ad']}' {r['stopaj_bitis']} tarihinde bitiyor; sonrası için Resmî Gazete'yi izle."
                       for r in sonuc if r.get("stopaj_bitis")})
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "araclar": sonuc, "senaryolar": sen,
           "enflasyon": enf, "siralama": siralama, "uyarilar": uyarilar, "eksik": cfg.get("eksik") or [], "hatalar": hatalar}
    if not any(r.get("durum") == "OK" for r in sonuc) and os.path.exists(f"{CIKTI}.json"):
        print("Hicbir arac okunamadi; mevcut dosya korunuyor", file=sys.stderr)
        return 1
    json.dump(out, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}.md", "w", encoding="utf-8").write(md(out))
    os.makedirs(ARSIV, exist_ok=True)
    yol, gun = f"{ARSIV}/{bugun.year}.jsonl", bugun.isoformat()
    var = os.path.exists(yol) and any(json.loads(s).get("gun") == gun for s in open(yol, encoding="utf-8") if s.strip())
    if not var:
        with open(yol, "a", encoding="utf-8") as f:
            f.write(json.dumps({"gun": gun, "yontem": "paket210", "araclar": [{k: r.get(k) for k in ("ad", "son_tarih", "brut_pct", "stopaj_pct", "net_yillik_pct")}
                                                        for r in sonuc], "senaryolar": sen}, ensure_ascii=False) + "\n")
    print(f"Sabit getiri: {sum(1 for r in sonuc if r.get('durum') == 'OK')}/{len(sonuc)} arac; uyari {len(uyarilar)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
