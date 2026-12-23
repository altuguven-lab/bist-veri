"""
LIKIDITE REJIMI x P1 (09.12.2026, paket99) - SALT OLCUM, Pine'a dokunmaz, emir uretmez. TAVSIYE DEGILDIR.
Kurallar: ON_KAYIT_LIKIDITE.md (bu betikten once; Durum ONAYLANDI degilse calismaz). Parametre secmez.

L1 = P1 (XU030 + oynaklik hedefi + nakit) x carpan; carpan = 0,5 likidite rejimi SIKI iken, aksi halde 1,0.
Rejim = likidite_pano.py bilesik z'si (her Cuma, yalniz o Cuma yayimlanmis veriyle). Cuma rejimi o gunun kapanisinda
hedef agirliga girer, ertesi islem gunu getirisine uygulanir (P1 ile ayni zamanlama).

Asamalar:
  tarihsel : 2016-07-01 .. son tamamlanmis ay. KESIF; en fazla TARIHSEL_TEYIT (kural 5). BIR KEZ kosulur.
  ileri    : onay commit'inin ertesi gunu baslar; YALNIZ data/likidite/rejim_kayit.json'daki (o hafta yazilmis) rejimlerle.
             >= 120 islem gunu ve >= 10 SIKI gun olunca hukum; oncesinde ara rapor (hukum degil).
Cikti: data/likidite/sonuc.json, sonuc.md, deneme_kaydi.json
"""
import datetime as dt
import json
import os
import subprocess
import sys

import numpy as np
import pandas as pd

import likidite_pano as lp
import portfoy_kiyas as pk

ON_KAYIT = "ON_KAYIT_LIKIDITE.md"
EK1 = "ON_KAYIT_LIKIDITE_EK1.md"           # paket199: WTREGEN birim duzeltmesi
CIKTI = "data/likidite"
TARIHSEL_BAS = "2016-07-01"
CARPAN_SIKI = 0.5
PLASEBO_SIM, TOHUM, MIN_KAYMA = 1000, 20261209, 26
P_ESIK_TARIHSEL, P_ESIK_ILERI = 0.05, 0.10
MIN_GUN_ILERI, MIN_SIKI_GUN, AZAMI_GUN_ILERI = 120, 10, 250
BLOK = 20
KONTROL_MA = 200


# ------------------------------------------------------------------ onay
def onayli(yol=ON_KAYIT):
    try:
        return pk.onay_satiri_var(open(yol, encoding="utf-8").read())
    except FileNotFoundError:
        return False


def kayit_tarihi():
    try:
        satirlar = subprocess.run(["git", "log", "--reverse", "--format=%H %cs", "--", ON_KAYIT],
                                  capture_output=True, text=True, timeout=30).stdout.split("\n")
        for s in satirlar:
            if s.strip():
                h, t = s.split()
                if pk.onay_satiri_var(subprocess.run(["git", "show", f"{h}:{ON_KAYIT}"], capture_output=True, text=True, timeout=20).stdout):
                    return t
    except Exception:                                                  # noqa: BLE001
        return None
    return None


# ------------------------------------------------------------------ portfoy
def gunluk_carpan(takvim, haftalik_rejim):
    """haftalik_rejim: Cuma -> rejim. Her islem gunu: tarihi <= gun olan SON Cuma'nin rejimi (kapanista bilinir)."""
    r = pd.Series(haftalik_rejim).sort_index()
    c = (r == "SIKI").map({True: CARPAN_SIKI, False: 1.0})
    return c.reindex(c.index.union(takvim)).ffill().reindex(takvim).fillna(1.0)


def overlay_nav(xu, bas, son, gf, hedef, carpan):
    """pk.p1 ile ayni; hedef agirlik carpanla olceklenir. carpan None ise P1'in kendisi."""
    pk.faiz_kontrol(gf, bas, son)
    c = xu["Close"]
    sig = pk.ewma_vol(c)
    nav, w, deger, agir = [], 0.0, 1.0, []
    for i in range(bas, son + 1):
        if i > bas:
            r = c.iat[i] / c.iat[i - 1] - 1
            deger *= 1 + w * r + (1 - w) * gf.iat[i - 1]
        hw = min(1.0, hedef / sig.iat[i]) if sig.iat[i] > 0 else 1.0
        if carpan is not None:
            hw *= float(carpan.iat[i])
        if i == bas or abs(hw - w) > pk.DENGE_ESIK:
            deger *= 1 - pk.YON_MALIYET * abs(hw - w)
            w = hw
        nav.append(deger)
        agir.append(w)
    return pd.Series(nav, index=c.index[bas:son + 1]), pd.Series(agir, index=c.index[bas:son + 1])


def olcu(nav, gf):
    r = nav.pct_change().dropna()
    fz = r - gf.reindex(r.index).fillna(0)
    sharpe = float(fz.mean() / fz.std() * np.sqrt(252)) if fz.std() > 0 else 0.0
    dd = float((nav / nav.cummax() - 1).min())
    q = r.quantile(0.05)
    cvar = float(r[r <= q].mean())
    yil = len(r) / 252
    return {"yillik_getiri_pct": round(((nav.iat[-1] / nav.iat[0]) ** (1 / yil) - 1) * 100, 2) if yil > 0 else None,
            "sharpe_nakit_ustu": round(sharpe, 3), "azami_dusus_pct": round(dd * 100, 2), "cvar5_gunluk_pct": round(cvar * 100, 3),
            "gun": int(len(r))}


def fark(l1, p1):
    return {"d_sharpe": round(l1["sharpe_nakit_ustu"] - p1["sharpe_nakit_ustu"], 3),
            "d_azami_dusus_puan": round(l1["azami_dusus_pct"] - p1["azami_dusus_pct"], 2),      # > 0: L1 dususu daha kucuk
            "d_cvar5_puan": round(l1["cvar5_gunluk_pct"] - p1["cvar5_gunluk_pct"], 3)}


def blok_bootstrap_ci(x, rng, n=2000, blok=BLOK):
    x = np.asarray(x, float)
    if len(x) < blok * 2:
        return None
    k = int(np.ceil(len(x) / blok))
    ort = []
    for _ in range(n):
        b = rng.integers(0, len(x) - blok + 1, k)
        ort.append(np.concatenate([x[j:j + blok] for j in b])[:len(x)].mean())
    return [round(float(np.quantile(ort, 0.025)) * 252 * 100, 2), round(float(np.quantile(ort, 0.975)) * 252 * 100, 2)]


def plasebo(xu, bas, son, gf, hedef, takvim, haftalik, p1_olcu, gercek_d, rng, n=PLASEBO_SIM):
    """Rejim dizisi dairesel kaydirilir (SIKI orani ve kaliciligi ayni, zamanlama rastgele)."""
    idx, deg = haftalik.index, haftalik.values
    if len(deg) < 2 * MIN_KAYMA + 1:
        return None
    say = 0
    for _ in range(n):
        k = int(rng.integers(MIN_KAYMA, len(deg) - MIN_KAYMA))
        c = gunluk_carpan(takvim, pd.Series(np.roll(deg, k), index=idx))
        nav, _ = overlay_nav(xu, bas, son, gf, hedef, c)
        if fark(olcu(nav, gf), p1_olcu)["d_sharpe"] >= gercek_d:
            say += 1
    return round((say + 1) / (n + 1), 4)


def kontrol_rejimi(xu, haftalik):
    """Eslestirilmis kontrol: ayni SIKI oraninda, yalniz fiyat bilgisiyle (XU030 / 200 gunluk ortalama en dusuk dilimi).
    Esik tum ornekleme gore secilir (oran eslestirmesi icin); kontrol oldugundan hukum degil, kiyas cizgisidir."""
    c = xu["Close"]
    oran = (c / c.rolling(KONTROL_MA, min_periods=KONTROL_MA).mean())
    cuma = oran.reindex(oran.index.union(haftalik.index)).ffill().reindex(haftalik.index)
    pay = float((haftalik == "SIKI").mean())
    if pay <= 0 or cuma.notna().sum() == 0:
        return pd.Series("NOTR", index=haftalik.index)
    esik = cuma.quantile(pay)
    return pd.Series(np.where(cuma <= esik, "SIKI", "NOTR"), index=haftalik.index)


def rejim_getiri(xu, gf, haftalik, ufuk=20):
    """Bilgi: rejim basina sonraki 20 islem gunu XU030 nakit ustu getiri (cakisan pencereler; t verilmez)."""
    c = xu["Close"]
    out = {}
    for r in ("GEVSEK", "NOTR", "SIKI"):
        g = []
        for f in haftalik.index[haftalik == r]:
            i = int(c.index.searchsorted(f, side="right"))
            if i + ufuk < len(c) and i > 0:
                g.append((c.iat[i + ufuk - 1] / c.iat[i - 1] - 1 - gf.iloc[i - 1:i - 1 + ufuk].sum()) * 100)
        out[r] = {"hafta": len(g), "ort_20g_fazla_pct": round(float(np.mean(g)), 2) if g else None}
    return out


def hukum(d, p, kontrol_d, ileri=False):
    esik = P_ESIK_ILERI if ileri else P_ESIK_TARIHSEL
    if p is None:
        return "VERI_YETERSIZ"
    if d["d_sharpe"] > 0 and d["d_azami_dusus_puan"] >= 0 and p < esik and d["d_sharpe"] > kontrol_d["d_sharpe"]:
        return "GECTI" if ileri else "TARIHSEL_TEYIT"
    if d["d_sharpe"] > 0 and d["d_azami_dusus_puan"] >= 0 and p < esik:
        return "KONTROLU_GECEMEDI"
    return "KENAR_YOK"


# ------------------------------------------------------------------ baglam
def baglam():
    import geriye_asamali as ga
    import geriye_p3 as g
    from h_testleri import _cek
    xu = _cek("XU030", False)
    takvim = xu.index
    kararlar = {**ga.evds_gunluk_kararlar(dt.date(2015, 12, 1), dt.date(2020, 9, 30)),
                **{t: v for t, v in g.faiz_kararlari().items() if t >= "2020-10-01"}}
    gf = pk.gun_faiz(takvim, pk.faiz_serisi(takvim, kararlar))
    sig = pk.ewma_vol(xu["Close"])
    hedef = float(sig[(sig.index >= pk.HEDEF_PENCERE[0]) & (sig.index <= pk.HEDEF_PENCERE[1])].median())
    return xu, takvim, gf, hedef


def aralik(takvim, bas, son=None):
    i = int(takvim.searchsorted(pd.Timestamp(bas)))
    j = len(takvim) - 1 if son is None else int(takvim.searchsorted(pd.Timestamp(son), side="right")) - 1
    return i, j


def degerlendir(xu, takvim, gf, hedef, haftalik, bas, son, rng, ileri=False):
    i, j = aralik(takvim, bas, son)
    c = gunluk_carpan(takvim, haftalik)
    p1n, _ = overlay_nav(xu, i, j, gf, hedef, None)
    l1n, w = overlay_nav(xu, i, j, gf, hedef, c)
    o_p1, o_l1 = olcu(p1n, gf), olcu(l1n, gf)
    d = fark(o_l1, o_p1)
    kh = kontrol_rejimi(xu, haftalik)
    kn, _ = overlay_nav(xu, i, j, gf, hedef, gunluk_carpan(takvim, kh))
    kd = fark(olcu(kn, gf), o_p1)
    p = plasebo(xu, i, j, gf, hedef, takvim, haftalik, o_p1, d["d_sharpe"], rng)
    gfark = (l1n.pct_change() - p1n.pct_change()).dropna()
    siki_gun = int((c.iloc[i:j + 1] < 1).sum())
    return {"donem": [str(takvim[i].date()), str(takvim[j].date())], "P1": o_p1, "L1": o_l1, "fark": d,
            "kontrol_fiyat_trendi": kd, "plasebo_p": p, "siki_gun": siki_gun, "siki_hafta_orani": round(float((haftalik == "SIKI").mean()), 3),
            "gunluk_fark_yillik_ci95_pct": blok_bootstrap_ci(gfark.values, rng), "rejim_getiri_bilgi": rejim_getiri(xu, gf, haftalik),
            "hukum": hukum(d, p, kd, ileri)}


def tarihsel_rejim(anahtar):
    ham, hatalar = lp.veri_topla(anahtar)
    df = lp.haftalik_tablo(ham, lp.cumalar(lp.VERI_BAS, lp.son_cuma(dt.date.today())))
    return df, hatalar


def ek1_kosusu(xu, takvim, gf, hedef, anahtar, donem, kayit):
    """EK1: ayni kural ve ayni donem, duzeltilmis birim. Eski hatali birim AYNI gunku veriyle de kosulur ki fark yalniz birimden okunsun.
    Ilk 'tarihsel' sonuc ve rejim_kayit satirlari DEGISMEZ."""
    ham, hatalar = lp.veri_topla(anahtar)
    if "FED_NET" not in ham or "FED_NET_HATALI" not in ham:
        return {"durum": "VERI_YOK", "not": "FRED cekilemedi; sonraki kosuda yeniden denenir. " + "; ".join(hatalar)}
    cum = lp.cumalar(lp.VERI_BAS, lp.son_cuma(dt.date.today()))
    yeni = lp.haftalik_tablo(ham, cum)
    eski = lp.haftalik_tablo(dict(ham, FED_NET=ham["FED_NET_HATALI"]), cum)
    out = {}
    for ad, df in (("yeni", yeni), ("eski", eski)):
        h = df["rejim"][df["z_bilesik"].notna()]
        out[ad] = degerlendir(xu, takvim, gf, hedef, h, donem[0], donem[1], np.random.default_rng(TOHUM))
    s = out["yeni"]
    s["ayni_veri_hatali_birim"] = {k: out["eski"][k] for k in ("L1", "fark", "plasebo_p", "siki_gun", "hukum")}
    ortak = yeni["z_bilesik"].notna() & eski["z_bilesik"].notna()
    s["rejimi_degisen_hafta"] = [int((yeni["rejim"] != eski["rejim"])[ortak].sum()), int(ortak.sum())]
    s["ileri_kayit_kiyasi"] = [{"hafta": k["hafta"], "kayitli": k["rejim"], "duzeltilmis": str(yeni["rejim"].get(pd.Timestamp(k["hafta"]), "YOK")),
                                "duzeltilmis_z": round(float(yeni["z_bilesik"].get(pd.Timestamp(k["hafta"]), np.nan)), 2)}
                               for k in kayit if k["hafta"] < "2026-12-23"]
    s["veri_hatalari"] = hatalar
    s["fed_bilgi"] = rejim_getiri(xu, gf, pd.Series(np.where(yeni["z_KU_FED_NET_LIKIDITE"] <= -lp.ESIK, "SIKI", np.where(
        yeni["z_KU_FED_NET_LIKIDITE"] >= lp.ESIK, "GEVSEK", "NOTR")), index=yeni.index)[yeni["z_KU_FED_NET_LIKIDITE"].notna()])
    return s


def tekil_bilesen_bilgi(xu, gf, df):
    """Bilgi (hukum vermez; defterde deneme sayilir): her bilesenin tek basina z <= -0,5 haftalarindaki 20 g fazla getiri."""
    out = {}
    for b in lp.BILESENLER:
        z = df["z_" + b["kod"]]
        h = pd.Series(np.where(z <= -lp.ESIK, "SIKI", np.where(z >= lp.ESIK, "GEVSEK", "NOTR")), index=df.index)[z.notna()]
        out[b["kod"]] = rejim_getiri(xu, gf, h)
    return out


def md(s):
    t = ["# Likidite rejimi x P1 (L1)", "", f"Uretim {s['uretim_utc']} UTC | on kayit sha `{s['on_kayit_sha'][:16]}`. Salt olcum, tavsiye degildir.", ""]
    for ad in ("tarihsel", "tarihsel_ek1", "ileri"):
        x = s.get(ad)
        if not x:
            continue
        if x.get("durum"):
            t += [f"## {ad.capitalize()}: {x['durum']}", "", x.get("not", ""), ""]
            continue
        t += [f"## {ad.capitalize()} {x['donem'][0]} .. {x['donem'][1]}: **{x['hukum']}**", "",
              "| | Yillik getiri % | Sharpe (nakit ustu) | Azami dusus % | CVaR5 gunluk % |", "|---|---|---|---|---|"]
        for k in ("P1", "L1"):
            o = x[k]
            t.append(f"| {k} | {o['yillik_getiri_pct']} | {o['sharpe_nakit_ustu']} | {o['azami_dusus_pct']} | {o['cvar5_gunluk_pct']} |")
        if ad == "tarihsel" and s.get("tarihsel_ek1"):
            t += ["", "**Not (EK1):** Bu ilk sonuc, Fed net likidite bileseninde hatali birimle (WTREGEN milyon yerine milyar) uretildi. Degistirilmedi; duzeltilmis kosu asagida."]
        if x.get("ayni_veri_hatali_birim"):
            t += ["", f"- Ayni gunun verisi, eski hatali birim: {x['ayni_veri_hatali_birim']}", f"- Rejimi degisen hafta: {x['rejimi_degisen_hafta'][0]} / {x['rejimi_degisen_hafta'][1]}",
                  f"- Ileri donemde hatali birimle kaydedilen haftalar: {x['ileri_kayit_kiyasi']}", f"- Fed net likidite tek basina (bilgi): {x['fed_bilgi']}"]
        t += ["", f"- Fark L1−P1: {x['fark']}", f"- Kontrol (fiyat trendi, ayni SIKI orani) farki: {x['kontrol_fiyat_trendi']}",
              f"- Plasebo p (dairesel kaydirma, {PLASEBO_SIM}): {x['plasebo_p']} | SIKI gun: {x['siki_gun']} | SIKI hafta orani: {x['siki_hafta_orani']}",
              f"- Gunluk fark, yillik %, blok bootstrap %95 GA: {x['gunluk_fark_yillik_ci95_pct']}",
              f"- Rejim basina 20 g XU030 nakit ustu (bilgi): {x['rejim_getiri_bilgi']}", ""]
    if s.get("tekil_bilgi"):
        t += ["## Tekil bilesenler (bilgi, hukum vermez)", ""] + [f"- {k}: {v}" for k, v in s["tekil_bilgi"].items()] + [""]
    t += [f"Defter bilgisi: {s.get('defter_bilgi', '')}", "", "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(t) + "\n"


def main():
    if not onayli():
        print("ON_KAYIT_LIKIDITE.md ONAYLANDI degil; calismaz.")
        return 0
    anahtar = os.environ.get("TCMB_EVDS_API_KEY")
    if not anahtar:
        print("HATA: TCMB_EVDS_API_KEY yok", file=sys.stderr)
        return 1
    os.makedirs(CIKTI, exist_ok=True)
    yol = os.path.join(CIKTI, "sonuc.json")
    eski = json.load(open(yol, encoding="utf-8")) if os.path.exists(yol) else {}
    import hashlib
    sha = hashlib.sha256(open(ON_KAYIT, "rb").read()).hexdigest()
    rng = np.random.default_rng(TOHUM)
    xu, takvim, gf, hedef = baglam()
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "on_kayit_sha": sha}
    if eski.get("tarihsel") and not eski["tarihsel"].get("durum"):
        s["tarihsel"], s["tekil_bilgi"] = eski["tarihsel"], eski.get("tekil_bilgi")     # bir kez: yeniden kosulmaz
    else:
        df, hatalar = tarihsel_rejim(anahtar)
        h = df["rejim"][df["z_bilesik"].notna()]
        ay_sonu = (pd.Timestamp(dt.date.today()).to_period("M") - 1).to_timestamp(how="end").normalize()
        s["tarihsel"] = degerlendir(xu, takvim, gf, hedef, h, TARIHSEL_BAS, ay_sonu, rng)
        s["tarihsel"]["veri_hatalari"] = hatalar
        s["tekil_bilgi"] = tekil_bilesen_bilgi(xu, gf, df)
    bas = kayit_tarihi()
    kayit = json.load(open(os.path.join(CIKTI, "rejim_kayit.json"), encoding="utf-8")) if os.path.exists(os.path.join(CIKTI, "rejim_kayit.json")) else []
    if eski.get("tarihsel_ek1") and not eski["tarihsel_ek1"].get("durum"):
        s["tarihsel_ek1"] = eski["tarihsel_ek1"]                                        # bir kez
    elif onayli(EK1):
        try:
            s["tarihsel_ek1"] = ek1_kosusu(xu, takvim, gf, hedef, anahtar, s["tarihsel"]["donem"], kayit)
        except Exception as e:                                                         # noqa: BLE001
            s["tarihsel_ek1"] = {"durum": "HATA", "not": type(e).__name__}
    if not bas:
        s["ileri"] = {"durum": "BASLAMADI", "not": "Onay commit'i bulunamadi (fetch-depth 0?)."}
    else:
        ib = pd.Timestamp(bas) + pd.Timedelta(days=1)
        h = pd.Series({pd.Timestamp(k["hafta"]): k["rejim"] for k in kayit if pd.Timestamp(k["kayit_utc"][:10]) >= ib - pd.Timedelta(days=7)})
        i, j = aralik(takvim, ib)
        gun = j - i
        c = gunluk_carpan(takvim, h) if len(h) else pd.Series(1.0, index=takvim)
        siki = int((c.iloc[i:j + 1] < 1).sum()) if gun > 0 else 0
        if gun < MIN_GUN_ILERI or (siki < MIN_SIKI_GUN and gun < AZAMI_GUN_ILERI):
            s["ileri"] = {"durum": "BEKLIYOR", "not": f"Ileri baslangic {ib.date()}; {max(gun, 0)} islem gunu, {siki} SIKI gun (hukum: >= {MIN_GUN_ILERI} gun ve >= {MIN_SIKI_GUN} SIKI gun; en gec {AZAMI_GUN_ILERI} gun)."}
        else:
            s["ileri"] = degerlendir(xu, takvim, gf, hedef, h, ib, None, rng, ileri=True)
            if siki < MIN_SIKI_GUN:
                s["ileri"]["hukum"] = "VERI_YETERSIZ"
    try:
        from arastirma_defteri import duzeltilmis_esik, toplam_deneme
        n = toplam_deneme()
        s["defter_bilgi"] = f"defter toplam deneme {n}; global esik z {duzeltilmis_esik(n)}"
    except Exception:                                                  # noqa: BLE001
        s["defter_bilgi"] = "defter okunamadi"
    json.dump(s, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    open(os.path.join(CIKTI, "sonuc.md"), "w", encoding="utf-8").write(md(s))
    hk = {"L1_tarihsel": s["tarihsel"].get("hukum", s["tarihsel"].get("durum"))}
    hk.update({f"tekil_{k}": "BILGI" for k in (s.get("tekil_bilgi") or {})})       # kural 10: tekil bilesenler de deneme sayilir
    if (s.get("tarihsel_ek1") or {}).get("hukum"):
        hk["L1_tarihsel_EK1"] = s["tarihsel_ek1"]["hukum"]
    if s["ileri"].get("hukum"):
        hk["L1_ileri"] = s["ileri"]["hukum"]
    from arastirma_defteri import deneme_ekle, evren_bilgisi                      # 10.12 paket110: yalniz ekleme (kayit butunlugu)
    deneme_ekle(os.path.join(CIKTI, "deneme_kaydi.json"), ON_KAYIT, hk, sha=sha, guncelleme_utc=s["uretim_utc"], **evren_bilgisi("ENDEKS"))
    print(f"Likidite L1: tarihsel {hk['L1_tarihsel']} | ileri {s['ileri'].get('hukum', s['ileri'].get('durum'))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
