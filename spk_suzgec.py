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


def suz(kayitlar, bugun, gun_yaptirim=90, gun_satis=14):
    s1, s2 = (bugun - dt.timedelta(days=gun_yaptirim)).isoformat(), (bugun - dt.timedelta(days=gun_satis)).isoformat()
    yap, sat = {}, {}
    for b in kayitlar:
        if b["tarih"] >= s1:
            for tur, kod in (b.get("karar_kodlari") or {}).items():
                if any(t in tur for t in YAPTIRIM):
                    for k in kod:
                        yap.setdefault(k, []).append(f"{b['bulten_no']} {tur}")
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
            out.append({**{k: v for k, v in o.items() if k != "tarih"}, "tarih": t.isoformat(), "kalan_gun": (t - bugun).days})
    return sorted(out, key=lambda x: x["kalan_gun"])


def son_secim(yol):
    d = oku(yol)
    if not d:
        return []
    if "kayitlar" in d:
        d = d["kayitlar"][-1] if d["kayitlar"] else {}
    return d.get("secilen") or []


def main(bugun=None):
    bugun = bugun or dt.date.today()
    yap, sat = suz(bulten_kayitlari(), bugun)
    fon, kd = liste("config/fon_krizi_baglantili.txt"), liste("config/kapsam_disi.txt")
    haric = set(yap) | fon | kd
    uyari = {}
    for m, yol in SECIMLER.items():
        for s in son_secim(yol):
            n = [x for x, kume in (("SPK yaptirim (90 gun)", yap), ("pay satis bilgi formu (14 gun)", sat), ("fon krizi listesi", fon),
                                   ("kapsam disi", kd)) if s in kume]
            if n:
                uyari.setdefault(m, {})[s] = n
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "tarih": bugun.isoformat(),
           "yaptirimli_90g": {k: v for k, v in sorted(yap.items())}, "pay_satis_14g": {k: v for k, v in sorted(sat.items())},
           "gercek_para_haric": sorted(haric), "secim_uyarilari": uyari, "takvim": takvim(bugun),
           "not": "Bultende adi gecmek ilgili sirket hakkinda hukum degildir; islem yasaklarinin cogu kisiler hakkindadir."}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(out, open(f"{CIKTI}/suzgec.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = [f"# SPK suzgeci ve duzenleme takvimi ({bugun})", "", "## Takvim", ""] + \
        [f"- {t['tarih']} ({t['kalan_gun']} gun): {t['olay']} - etki: {t['etki']} [teyit: {t['teyit']}]" for t in out["takvim"]] + \
        ["", f"## SPK yaptirim bolumlerinde gecen (90 gun): {', '.join(out['yaptirimli_90g']) or '-'}",
         f"## Pay satis bilgi formu (14 gun): {', '.join(out['pay_satis_14g']) or '-'}",
         f"## Gercek para suzgeci (haric): {len(haric)} kod", "", "## Son secimlerde uyari", ""] + \
        ([f"- {m}: " + "; ".join(f"{s} ({', '.join(n)})" for s, n in v.items()) for m, v in uyari.items()] or ["- (yok)"]) + \
        ["", out["not"], "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/suzgec.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))
    return out


if __name__ == "__main__":
    main()
