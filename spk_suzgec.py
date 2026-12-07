#!/usr/bin/env python3
"""SPK SUZGECI VE DUZENLEME TAKVIMI (04.12.2026, paket81). SALT VERI; brifing ve gercek para katmani icindir.

- yaptirimli_90g : son 90 gunde SPK bulteninde islem yasagi / tedbir / suc duyurusu bolumunde gecen kodlar
                   (data/spk_tedbir/yaptirim.json + kurum_taramasi son bulten ozetleri)
- pay_satis_14g  : son 14 gunde pay satis bilgi formu satirinda gecen kodlar (buyuk ortak borsa disi satisi)
- gercek_para_haric : yaptirimli_90g + fon krizi listesi + kapsam disi listesi (P5-P8 kurallarini DEGISTIRMEZ;
                      yalniz gercek para seciminde uygulanacak suzgec)
- secim_uyarilari : son kayitli P3/P5/P6/P7 secimlerinde bu kumelere giren hisseler
- takvim         : config/duzenleme_takvimi.yml geri sayimi
Cikti: data/spk_tedbir/suzgec.json, suzgec.md. Bultende adi gecmek hukum degildir.
"""
import datetime as dt
import json
import os

import yaml

CIKTI = "data/spk_tedbir"
SECIMLER = {"P3": "data/faktor_portfoy/secim.json", "P5": "data/test_portfoyleri/secim_gecmisi_P5.json",
            "P6": "data/test_portfoyleri/secim_gecmisi_P6.json", "P7": "data/test_portfoyleri/secim_gecmisi_P7.json"}
YAPTIRIM = ("islem_yasagi", "tedbir", "suc_duyurusu")


def oku(yol):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except Exception:
        return None


def liste(yol):
    try:
        return {l.split("#")[0].strip().split()[0] for l in open(yol, encoding="utf-8") if l.split("#")[0].strip()}
    except OSError:
        return set()


def bulten_kayitlari():
    """(tarih, bulten_no, karar_kodlari, pay_satis_kodlari): arsiv + kurum taramasindaki son bultenler."""
    out = {}
    for b in (oku(f"{CIKTI}/arsiv.json") or {}).values():
        out[b.get("bulten_no")] = b
    kt = oku("data/kurum_taramasi.json") or {}
    for k in kt.get("kaynaklar") or []:
        if k.get("kaynak") == "spk_bulten":
            for no, o in (k.get("bulten_ozetleri") or {}).items():
                out.setdefault(no, {"bulten_no": no, **(o or {})})
    return [b for b in out.values() if b and b.get("tarih")]


AGIR = {"islem_bazli_manipulasyon", "bilgi_bazli_manipulasyon", "bilgi_suistimali"}


def bilinen_bultenler(kayitlar, bugun, ayni_gun=True):
    """07.12 (paket84): nokta-zaman. bugun itibariyla BILINEN bultenler: tarih <= bugun (ayni_gun=True; aksam calisan canli
    suzgec icin) ya da tarih < bugun (ayni_gun=False; bultenler genelde aksam yayimlanir, gun ici alarm o gunun bultenini bilemez)."""
    b = bugun.isoformat() if hasattr(bugun, "isoformat") else str(bugun)
    return [k for k in kayitlar if k.get("tarih") and (k["tarih"] <= b if ayni_gun else k["tarih"] < b)]


def ampirik_tedbir_suresi(kayitlar, varsayilan=6):
    """07.12 (paket83): arsivde SURESI OKUNAN tedbir kararlarinin en sik suresi (ay). Suresi okunamayan tedbire uygulanir.
    paket82 arsivinde: 6 ay 181, 3 ay 15 (3 aylar 2017 donemi). Veri yoksa varsayilan."""
    from collections import Counter
    c = Counter()
    for b in kayitlar:
        for tur, kod in (b.get("karar_kodlari") or {}).items():
            if "tedbir" in tur:
                for k in kod:
                    s = ((b.get("kod_gerekce") or {}).get(k) or {}).get("sure_ay")
                    if s:
                        c[s] += 1
    return max(c, key=lambda s: (c[s], s)) if c else varsayilan


def sure_kapsama(kayitlar):
    """07.12 (paket83): arsivdeki kod anilmalarinda sure okunma durumu, karar turune gore.
    Sure TASIMAYAN turler (idari para cezasi, suc duyurusu, izin iptali) eksik sayilmaz."""
    out = {"sure_okundu": 0, "sure_tasimayan_tur": 0, "tedbir_suresiz": 0, "diger_suresiz": 0}
    for b in kayitlar:
        tur_k = {}
        for tur, kod in (b.get("karar_kodlari") or {}).items():
            for k in kod:
                tur_k.setdefault(k, set()).update(tur.split("+"))
        for k, g_ in (b.get("kod_gerekce") or {}).items():
            t = tur_k.get(k, set())
            if g_.get("sure_ay"):
                out["sure_okundu"] += 1
            elif "tedbir" in t:
                out["tedbir_suresiz"] += 1
            elif "islem_yasagi" in t:
                out["diger_suresiz"] += 1
            else:
                out["sure_tasimayan_tur"] += 1
    return out


def suz(kayitlar, bugun, gun_yaptirim=90, gun_satis=14, tedbir_ay=None, ayni_gun=True):
    """07.12 (paket82): pencere = max(90 gun, bultende okunan tedbir suresi). Kayit: bulten, tur, gerekce, sure.
    07.12 (paket83): suresi okunamayan TEDBIR kararina arsivdeki en sik tedbir suresi uygulanir (sure_kaynak alani);
    tedbirsiz kararlar (suc duyurusu, kisi islem yasagi) 90 gun kalir."""
    s2 = (bugun - dt.timedelta(days=gun_satis)).isoformat()
    # 07.12 (paket84): yalniz bugun itibariyla yayimlanmis bultenler; varsayilan sure de AYNI kumeden (ileri bilgi yok)
    kayitlar = bilinen_bultenler(kayitlar, bugun, ayni_gun)
    tedbir_ay = tedbir_ay if tedbir_ay is not None else ampirik_tedbir_suresi(kayitlar)
    yap, sat = {}, {}
    for b in kayitlar:
        for tur, kod in (b.get("karar_kodlari") or {}).items():
            if not any(t in tur for t in YAPTIRIM):
                continue
            for k in kod:
                g_ = (b.get("kod_gerekce") or {}).get(k) or {}
                sure, kaynak = g_.get("sure_ay"), "bulten"
                if not sure and "tedbir" in tur:
                    sure, kaynak = tedbir_ay, "varsayilan_ampirik"
                elif not sure:
                    kaynak = "yok_90_gun"
                pencere = max(gun_yaptirim, 30 * (sure or 0))
                if b["tarih"] >= (bugun - dt.timedelta(days=pencere)).isoformat():
                    yap.setdefault(k, []).append({"bulten": b["bulten_no"], "tarih": b["tarih"], "tur": tur,
                                                  "gerekce": g_.get("gerekce") or ["okunmadi"], "sure_ay": sure,
                                                  "sure_kaynak": kaynak, **({"maddeler": g_["maddeler"]} if g_.get("maddeler") else {})})
        if b["tarih"] >= s2:
            for k in b.get("pay_satis_kodlari") or []:
                sat.setdefault(k, []).append(b["bulten_no"])
    return yap, sat


def takvim(bugun, yol="config/duzenleme_takvimi.yml"):
    try:
        y = yaml.safe_load(open(yol, encoding="utf-8")) or {}
    except OSError:
        return []
    out = []
    for o in y.get("olaylar") or []:
        t = o["tarih"] if isinstance(o["tarih"], dt.date) else dt.date.fromisoformat(str(o["tarih"]))
        if t >= bugun:
            out.append({**{k: (v.isoformat() if isinstance(v, dt.date) else v) for k, v in o.items() if k != "tarih"},
                        "tarih": t.isoformat(), "kalan_gun": (t - bugun).days})
    return sorted(out, key=lambda x: x["kalan_gun"])


def son_secim(yol):
    d = oku(yol)
    if not d:
        return []
    if "kayitlar" in d:
        d = d["kayitlar"][-1] if d["kayitlar"] else {}
    return d.get("secilen") or []


def hesapla(bugun=None):
    """07.12 (paket83b): suzgec sozlugu (dosya YAZMADAN). alarm_etiket.py gibi baska is akislari, kurum taramasinin
    yazdigi suzgec.json'un (eski bicimde ya da bayat olabilir) yerine bunu kullanir."""
    return main(bugun, yaz=False)


def main(bugun=None, yaz=True):
    bugun = bugun or dt.date.today()
    kayitlar = bulten_kayitlari()
    yap, sat = suz(kayitlar, bugun)
    fon, kd = liste("config/fon_krizi_baglantili.txt"), liste("config/kapsam_disi.txt")
    # 07.12 (paket82): gercek parada HARIC = manipulasyon/bilgi suistimali gerekceli ya da suc duyurusu; digerleri yalniz uyari
    agir = {k for k, v in yap.items() if any(set(x["gerekce"]) & AGIR or "suc_duyurusu" in x["tur"] for x in v)}
    haric = agir | fon | kd
    uyari = {}
    for m, yol in SECIMLER.items():
        for s in son_secim(yol):
            n = [x for x, kume in (("SPK yaptirim (pencere)", yap), ("pay satis bilgi formu (14 gun)", sat), ("fon krizi listesi", fon),
                                   ("kapsam disi", kd)) if s in kume]
            if n:
                uyari.setdefault(m, {})[s] = n
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "tarih": bugun.isoformat(),
           "yaptirimli_90g": {k: v for k, v in sorted(yap.items())}, "pay_satis_14g": {k: v for k, v in sorted(sat.items())},
           "gercek_para_haric": sorted(haric), "yalniz_uyari": sorted(set(yap) - agir), "secim_uyarilari": uyari, "takvim": takvim(bugun),
           "sure_kapsama": sure_kapsama(kayitlar), "tedbir_varsayilan_ay": ampirik_tedbir_suresi(kayitlar),
           "not": "Bultende adi gecmek ilgili sirket hakkinda hukum degildir; islem yasaklarinin cogu kisiler hakkindadir."}
    if not yaz:
        return out
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(out, open(f"{CIKTI}/suzgec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = [f"# SPK suzgeci ve duzenleme takvimi ({bugun})", "", "## Takvim", ""] + \
        [f"- {t['tarih']} ({t['kalan_gun']} gun): {t['olay']} - etki: {t['etki']} [teyit: {t['teyit']}]" for t in out["takvim"]] + \
        ["", "## SPK yaptirim bolumlerinde gecen (90 gun ya da tedbir suresi)", ""] + \
        [f"- {k}: " + "; ".join(f"{x['bulten']} {x['tur']} [{', '.join(x['gerekce'])}]" + (f" {x['sure_ay']} ay" + (" (varsayilan)" if x.get("sure_kaynak") == "varsayilan_ampirik" else "") if x.get("sure_ay") else "")
                                for x in v) for k, v in out["yaptirimli_90g"].items()] + \
        ["",
         f"## Pay satis bilgi formu (14 gun): {', '.join(out['pay_satis_14g']) or '-'}",
         f"## Gercek para suzgeci (haric): {len(haric)} kod; yalniz uyari (gerekce agir degil): {', '.join(out['yalniz_uyari']) or '-'}",
         f"## Sure kapsamasi (arsiv): {out['sure_kapsama']} - suresi okunamayan tedbire {out['tedbir_varsayilan_ay']} ay uygulanir",
         "", "## Son secimlerde uyari", ""] + \
        ([f"- {m}: " + "; ".join(f"{s} ({', '.join(n)})" for s, n in v.items()) for m, v in uyari.items()] or ["- (yok)"]) + \
        ["", out["not"], "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/suzgec.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))
    return out


if __name__ == "__main__":
    main()
