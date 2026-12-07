#!/usr/bin/env python3
"""ORAN KURALI ILERI GOLGE OLCUMU (07.12.2026, paket83; yontem 2 paket84). SALT OLCUM, emir uretmez, TAVSIYE DEGILDIR.
Kurallar: ON_KAYIT_ORAN_GOLGE.md (Durum ONAYLANDI olmadan ileri donem hesaplanmaz; ILK onay commit'inin tarihi kayit tarihidir).

Soru: Hisse orani kurali (faktor_portfoy.hisse_orani; aylik kayit data/faktor_portfoy/secim_gecmisi.json) ILERI donemde
nakdi ve sabit orani geciyor mu? Geriye testte 2021-26 gecti (p 0,017), 2016-21 gecemedi (TEYIT_YOK) -> rejime bagli olabilir.

YONTEM 2 (paket84, On kayit Degisiklik 1; ileri veri yokken): geriye testle AYNI muhasebe (geriye_p3.endeks_oranli):
  hisse (XU030 adedi) ve nakit bakiyesi ayri tasinir; agirlik getiriyle kayar; yeni oran kaydi (ya da kayit tarihindeki son oran)
  bir SONRAKI islem gununun ACILISINDA uygulanir; maliyet yalniz gerceklesen islemde |islem| x %0,125. Nakit politika faiziyle
  (karar ertesi gun) takvim gunu/365 islenir.
  SABIT: ayni tarihlerde 0,526'ya dengelenir. XU030: kayit gunu kapanisindan al-tut. NAKIT: yalniz faiz.
HUKUM (degismez kayit): kayit gununden sonraki ILK 120 Yahoo XU030 seansi tamamlaninca bir kez yazilir; 250. seansta ikinci bakis.
  ILERI_TEYIT = ORAN toplam getirisi NAKIT'ten VE SABIT'ten buyuk; ILERI_RED = ikisinden de kucuk; aksi KARISIK.
  Kayit data/oran_golge/hukumler.json'a EKLENIR (kayit_butunluk.py: yalniz ekleme). Sonraki gunler hukmu degistirmez.
Cikti: data/oran_golge/sonuc.json, sonuc.md, nav.csv (guncel, hukum degil), hukumler.json (degismez)
"""
import datetime as dt
import json
import os
import subprocess

import pandas as pd

ON_KAYIT = "ON_KAYIT_ORAN_GOLGE.md"
CIKTI = "data/oran_golge"
HUKUM_DOSYA = f"{CIKTI}/hukumler.json"
SABIT_ORAN = 0.526
BAKISLAR = (120, 250)
YONTEM = 2


def onay_satiri_var(metin):
    return any(l.startswith("**Durum:** ONAYLANDI") for l in metin.splitlines())


def kayit_tarihi(yol=ON_KAYIT):
    """Satir basinda '**Durum:** ONAYLANDI' bulunan ILK commit'in tarihi (portfoy_kiyas ile ayni kural). Yoksa None."""
    try:
        satirlar = subprocess.run(["git", "log", "--reverse", "--format=%H %cs", "--", yol],
                                  capture_output=True, text=True, timeout=30).stdout.split("\n")
        for s in satirlar:
            if not s.strip():
                continue
            h, tarih = s.split()
            icerik = subprocess.run(["git", "show", f"{h}:{yol}"], capture_output=True, text=True, timeout=20).stdout
            if onay_satiri_var(icerik):
                return tarih
    except Exception:
        return None
    return None


def oranlar_kur(kayitlar, kt):
    """{tarih: w}: kayit tarihinde bilinen SON kayit (kayit tarihine yazilir -> ertesi seans acilisi) + sonraki kayitlar.
    Kaydin tarihi uretim (UTC) tarihidir; endeks_oranli bir sonraki islem gununde uygular."""
    L = []
    for r in kayitlar or []:
        w = r.get("hisse_orani")
        w = w.get("hisse_orani") if isinstance(w, dict) else w
        u = (r.get("uretim_utc") or "")[:10]
        if w is not None and u:
            L.append((u, float(w)))
    L.sort()
    once = [x for x in L if x[0] <= kt]
    out = {kt: once[-1][1]} if once else {}
    for u, w in L:
        if u > kt:
            out[u] = w
    return out


def simule(xu, gf, oranlar, kt, son=None):
    """xu: DataFrame[Open, Close] (takvim indeksli); gf: gunluk nakit getirisi (i kapanisi -> i+1). Donus: DataFrame NAV."""
    import geriye_p3 as g3
    takvim = xu.index
    bas = int(takvim.searchsorted(pd.Timestamp(kt), side="right")) - 1    # kayit gunu (ya da oncesindeki son seans)
    son = len(takvim) - 1 if son is None else son
    if bas < 0 or son - bas < 1:
        return None
    oran = g3.endeks_oranli(xu, takvim, gf, bas, son, oranlar)
    sabit = g3.endeks_oranli(xu, takvim, gf, bas, son, {d: SABIT_ORAN for d in oranlar})
    nak = g3.nakit_nav(gf, takvim, bas, son)
    c = xu["Close"].iloc[bas:son + 1]
    return pd.DataFrame({"ORAN": oran / oran.iat[0], "SABIT": sabit / sabit.iat[0], "XU030": c / c.iat[0], "NAKIT": nak / nak.iat[0]})


def olcu(D):
    out = {"gun": len(D) - 1, "son_tarih": str(D.index[-1].date())}
    for c in ("ORAN", "SABIT", "XU030", "NAKIT"):
        s = D[c]
        out[c] = {"toplam_pct": round((s.iloc[-1] - 1) * 100, 3), "maks_dusus_pct": round(((s / s.cummax()) - 1).min() * 100, 3)}
    for b in ("NAKIT", "SABIT", "XU030"):
        f_ = (D["ORAN"].pct_change() - D[b].pct_change()).dropna()
        t = float(f_.mean() / (f_.std() / len(f_) ** 0.5)) if len(f_) > 2 and f_.std() > 0 else None
        out[f"ORAN-{b}"] = {"toplam_fark_pct": round(out["ORAN"]["toplam_pct"] - out[b]["toplam_pct"], 3),
                            "t_gunluk": round(t, 2) if t is not None else None}
    return out


def hukum(o):
    n, s = o["ORAN-NAKIT"]["toplam_fark_pct"], o["ORAN-SABIT"]["toplam_fark_pct"]
    return "ILERI_TEYIT" if (n > 0 and s > 0) else ("ILERI_RED" if (n < 0 and s < 0) else "KARISIK")


def hukumleri_yaz(D, meta, yol=HUKUM_DOSYA):
    """Her bakis (120, 250) icin, o seans sayisina ulasildiysa ve daha once yazilmadiysa ILK N seansin olcusunu EKLER."""
    try:
        H = json.load(open(yol, encoding="utf-8"))
    except Exception:
        H = {"not": "Degismez kayit: her bakis bir kez yazilir; kayit_butunluk.py yalniz eklemeye izin verir.", "hukumler": []}
    var = {h["bakis"] for h in H["hukumler"]}
    yeni = []
    for n in BAKISLAR:
        if n in var or len(D) - 1 < n:
            continue
        o = olcu(D.iloc[:n + 1])
        yeni.append({"bakis": n, "hukum": hukum(o), "olcu": o, **meta, "yazim_utc": dt.datetime.now(dt.timezone.utc).isoformat()})
    if yeni:
        H["hukumler"] += yeni
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        json.dump(H, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return H["hukumler"]


def main():
    from portfoy_kiyas import faiz_serisi, gun_faiz
    from h_testleri import _cek, sha256
    os.makedirs(CIKTI, exist_ok=True)
    kt = kayit_tarihi()
    meta = {"on_kayit_sha256": sha256(ON_KAYIT), "kayit_tarihi": kt, "git_sha": os.environ.get("GITHUB_SHA"), "yontem": YONTEM}
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), **meta, "sabit_oran": SABIT_ORAN, "bakislar": list(BAKISLAR)}
    if not kt:
        out["durum"] = "ON_KAYIT_ONAYLANMADI"
        out["not"] = f"{ON_KAYIT} satir basinda '**Durum:** ONAYLANDI' ile main'e commit edilmeden ileri donem baslamaz."
    else:
        xu = _cek("XU030", False)
        kararlar = json.load(open("data/tcmb_ppk.json", encoding="utf-8"))["kararlar"]
        gf = gun_faiz(xu.index, faiz_serisi(xu.index, kararlar))
        kay = (json.load(open("data/faktor_portfoy/secim_gecmisi.json", encoding="utf-8")).get("kayitlar") or [])
        D = simule(xu, gf, oranlar_kur(kay, kt), kt)
        if D is None:
            out["durum"] = "VERI_YOK (kayit tarihinden sonra en az bir seans gerekir)"
        else:
            D.to_csv(f"{CIKTI}/nav.csv")
            meta["veri_son_tarih"] = str(D.index[-1].date())
            H = hukumleri_yaz(D, meta)
            out.update({"durum": "OLCULDU", "guncel_olcu": olcu(D), "hukumler": H,
                        "sonraki_bakis": next((n for n in BAKISLAR if n not in {h["bakis"] for h in H}), None)})
    json.dump(out, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    L = ["# Oran kurali ileri golge olcumu", "",
         f"On kayit: {ON_KAYIT} · kayit tarihi {kt or '-'} · yontem {YONTEM} · durum {out['durum']}", ""]
    for h in out.get("hukumler") or []:
        L.append(f"- **{h['bakis']}. seans hukmu (degismez): {h['hukum']}** · veri sonu {h['olcu']['son_tarih']} · "
                 f"ORAN-NAKIT {h['olcu']['ORAN-NAKIT']['toplam_fark_pct']} · ORAN-SABIT {h['olcu']['ORAN-SABIT']['toplam_fark_pct']}")
    if out.get("guncel_olcu"):
        o = out["guncel_olcu"]
        L += ["", f"Guncel durum (HUKUM DEGILDIR): {o['gun']} seans · sonraki bakis {out.get('sonraki_bakis')}. seans", "",
              "| Portfoy | Toplam % | Maks dusus % |", "|---|---|---|"] + \
             [f"| {c} | {o[c]['toplam_pct']} | {o[c]['maks_dusus_pct']} |" for c in ("ORAN", "SABIT", "XU030", "NAKIT")] + \
             ["", "| Fark | Toplam fark (puan) | t (gunluk) |", "|---|---|---|"] + \
             [f"| ORAN-{b} | {o['ORAN-' + b]['toplam_fark_pct']} | {o['ORAN-' + b]['t_gunluk']} |" for b in ("NAKIT", "SABIT", "XU030")]
    elif out.get("not"):
        L.append(out["not"])
    L += ["", "Salt olcum; emir uretmez. Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
