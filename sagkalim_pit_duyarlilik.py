#!/usr/bin/env python3
"""
HAYATTA KALMA YANLILIGI DUYARLILIGI - NOKTA-ZAMAN BIST 100 (10.12.2026, paket107; Asama 2 bulgu V1'in kapanisi).
SALT OLCUM / BILGI. Hukum vermez, yeni kural onermez, Pine'a dokunmaz. TAVSIYE DEGILDIR.

Soru: Geriye donuk testler bugunun BIST 100 listesiyle calistiginda sonuclar ne kadar yanli? Ayni olcumleri o tarihteki
  gercek uyelikle (data/arsiv/endeks_uyelik_geri/bist100.json; resmi duyurular + KAP, 38/46 ceyrek DUYURU, 8 YAKLASIK)
  tekrar calistirip farki raporlar.
Olcumler (parametreler veriden ONCE sabit; mevcut calismalarin tanimlari):
  E  : esit agirlikli BIST 100 (gunluk esit agirlik) - "evren getirisi" farki = hayatta kalma primi
  A1 : kisa vadeli ters donus (aday_sinyaller.py A1 tanimi): 20 gunluk getiriye gore en kotu %20, 10 seans tut, %0,25 gidis-donus;
       ayni evrenin esit agirlikli getirisine gore fazla getiri. Ortusmeyen 10 seanslik donemler.
  M  : momentum 12-1 ay: t-252..t-21 getirisine gore en iyi %20, 21 seans tut, %0,25; evren EW'ye gore fazla. Ortusmeyen donemler.
Iki evren: PIT (o ceyregin uyeleri) ve BUGUN (config/bist100_uyeler.txt, tum doneme uygulanir).
Fiyat: Yahoo (auto_adjust=True: temettu ve bolunme dahil), KAP kod degisiklikleri yeni koda eslenir. Fiyati olmayan uye o gun
  evrene giremez; kapsama orani raporlanir (cikan/batan paylarin bir kismi bu yuzden yine eksik: yanlilik AZALIR, SIFIRLANMAZ).
Donem: 2016-07-01 .. son tamamlanmis ay. Ceyrek ici donem ici degisiklikler gunluk degil ceyrek basi uyelikle islenir.
Deneme sayimi (kural 10): A1 zaten sayildi (ADAY ailesi); M ve E bilgi olarak defterde 2 deneme (SAGKALIM_PIT) yazilir.
Cikti: data/sagkalim_pit/sonuc.json, sonuc.md, deneme_kaydi.json
"""
import datetime as dt
import json
import os
import sys

import numpy as np
import pandas as pd

UYELIK = "data/arsiv/endeks_uyelik_geri/bist100.json"
BUGUN_LISTE = "config/bist100_uyeler.txt"
CIKTI = "data/sagkalim_pit"
BAS = "2016-07-01"
MALIYET = 0.25
A1_PENCERE, A1_TUT, DILIM = 20, 10, 0.20
M_BAK, M_ATLA, M_TUT = 252, 21, 21


def ceyrek(t):
    return f"{t.year}Q{(t.month - 1) // 3 + 1}"


def yeni_kod_haritasi(kd):
    h = {e: y for _, e, y, _ in kd}
    out = {}
    for k in h:
        x, n = k, 0
        while x in h and n < 10:
            x, n = h[x], n + 1
        out[k] = x
    return out


def fiyatlar(kodlar, harita, bas="2015-06-01"):
    import yfinance as yf
    seri, kaynak = {}, {}
    for k in sorted(kodlar):
        t = harita.get(k, k)
        try:
            df = yf.Ticker(t + ".IS").history(start=bas, interval="1d", auto_adjust=True)
            s = df["Close"].dropna()
            s = s[s > 0]
            if len(s):
                s.index = pd.to_datetime(s.index).tz_localize(None).normalize()
                seri[k] = s[~s.index.duplicated()]
                kaynak[k] = t
        except Exception:                                              # noqa: BLE001
            continue
    return pd.DataFrame(seri).sort_index(), kaynak


def uyelik_maskesi(gunler, donemler, sutunlar):
    """PIT: gun -> o ceyregin uyeleri. Donus: bool DataFrame (gun x kod)."""
    m = pd.DataFrame(False, index=gunler, columns=sutunlar)
    for q, d in donemler.items():
        gs = [g for g in gunler if ceyrek(g) == q]
        uy = [k for k in d["uyeler"] if k in m.columns]
        if gs and uy:
            m.loc[gs, uy] = True
    return m


def ew_getiri(R, maske):
    """Gunluk esit agirlikli getiri: dun uye olan ve bugun getirisi olan paylar."""
    m = maske.shift(1).fillna(False) & R.notna()
    return (R.where(m)).mean(axis=1)


def donem_getirisi(P, i, j, kodlar):
    r = P.iloc[j][kodlar] / P.iloc[i][kodlar] - 1
    return r.dropna()


def secim_testi(P, maske, bak, atla, tut, dilim, yon):
    """yon -1: en kotu dilim (ters donus), +1: en iyi dilim (momentum). Ortusmeyen donemler.
    Donus: donem fazla getirileri (%; maliyet dusulmus) ve ortalama secim/evren buyuklugu."""
    out, boy = [], []
    i = bak + 1
    while i + tut < len(P):
        uy = [k for k in maske.columns if maske.iloc[i][k]]
        uy = [k for k in uy if np.isfinite(P.iloc[i][k]) and np.isfinite(P.iloc[i - bak][k]) and np.isfinite(P.iloc[i - atla][k])]
        if len(uy) >= 20:
            gecmis = (P.iloc[i - atla][uy] / P.iloc[i - bak][uy] - 1).dropna()
            n = max(1, int(round(len(gecmis) * dilim)))
            sec = gecmis.sort_values(ascending=(yon < 0)).index[:n].tolist()
            ileri_sec = donem_getirisi(P, i, i + tut, sec)
            ileri_ev = donem_getirisi(P, i, i + tut, uy)
            if len(ileri_sec) and len(ileri_ev):
                out.append((ileri_sec.mean() - ileri_ev.mean()) * 100 - MALIYET)
                boy.append(len(uy))
        i += tut
    return np.array(out), (float(np.mean(boy)) if boy else None)


def ozet(x, periyot_yil):
    if len(x) < 3:
        return {"n": int(len(x))}
    t = float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))) if x.std(ddof=1) > 0 else None
    return {"n": int(len(x)), "ort_pct": round(float(x.mean()), 3), "t": None if t is None else round(t, 2),
            "yillik_pct": round(float(x.mean()) * periyot_yil, 2)}


def md(s):
    L = ["# Hayatta kalma yanliligi duyarliligi (nokta-zaman BIST 100)", "",
         f"Uretim {s['uretim_utc']} UTC | donem {s['donem'][0]} .. {s['donem'][1]}. Bilgi; hukum degildir, tavsiye degildir.", "",
         f"Fiyat kapsamasi: PIT uye-gunlerin %{s['kapsama']['PIT']}'inde, BUGUN listesinin %{s['kapsama']['BUGUN']}'inde fiyat var.", "",
         # 11.12 (paket115; dis inceleme): eksik fiyat ve cikan pay varsayimi sonucla birlikte yazilir
         f"Fiyati bulunamayan eski uyeler ({len(s.get('fiyatsiz_kod') or [])}): {', '.join(s.get('fiyatsiz_kod') or []) or '-'}. "
         "VARSAYIM: bu paylar ilgili donemlerde evrenden CIKARILDI; son islem/endeksten cikis getirisi (genelde negatif) VARSAYILMADI. "
         "Bu yuzden PIT sonucu da hafif yukari yanli olabilir; asagidaki prim, iki evrenin GOZLENEN farkidir, saf yanlilik tahmini degildir "
         "(ceyrek ici uyelik degisimleri ve sembol gecmisi/birlesme kaynakli bosluklar da farka karisir).", "",
         "| Olcum | Evren | n donem | Ort. donem fazla % | t | Yillik % | Ort. evren |", "|---|---|---|---|---|---|---|"]
    for k in ("A1", "M"):
        for ev in ("PIT", "BUGUN"):
            o = s[k][ev]
            L.append(f"| {k} | {ev} | {o.get('n')} | {o.get('ort_pct')} | {o.get('t')} | {o.get('yillik_pct')} | {o.get('ort_evren')} |")
    e = s["E"]
    L += ["", f"Esit agirlikli evren getirisi (yillik bilesik): PIT %{e['PIT_yillik']}, BUGUN %{e['BUGUN_yillik']} -> "
          f"hayatta kalma primi (BUGUN - PIT) %{e['prim_yillik']} / yil.", "",
          f"Fark (BUGUN - PIT, yillik puan): A1 {s['fark']['A1']}, M {s['fark']['M']}.", "",
          "Okuma: fark pozitifse bugunku listeyle yapilan test o olcumu olduğundan iyi gosteriyordu (yukari yanli).",
          "Sinir: fiyati olmayan cikmis paylar PIT evrene de giremiyor; donem ici degisiklikler ceyrek basi uyelikle islendi.", "",
          "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


def main():
    u = json.load(open(UYELIK, encoding="utf-8"))
    donemler = {q: d for q, d in u["donemler"].items() if d["bas"] >= "2016-04-01"}
    bugun = sorted(l.strip().split()[0] for l in open(BUGUN_LISTE, encoding="utf-8") if l.strip() and not l.startswith("#"))
    harita = yeni_kod_haritasi(u.get("kod_degisiklikleri") or [])
    kodlar = set(bugun) | {k for d in donemler.values() for k in d["uyeler"]}
    P, kaynak = fiyatlar(kodlar, harita)
    ay_sonu = (pd.Timestamp(dt.date.today()).to_period("M") - 1).to_timestamp(how="end").normalize()
    P = P[(P.index >= pd.Timestamp(BAS) - pd.Timedelta(days=420)) & (P.index <= ay_sonu)]
    R = P.pct_change(fill_method=None)
    m_pit = uyelik_maskesi(P.index, donemler, P.columns)
    m_bug = pd.DataFrame(False, index=P.index, columns=P.columns)
    m_bug.loc[:, [k for k in bugun if k in P.columns]] = True
    pencere = P.index >= pd.Timestamp(BAS)
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"),
         "donem": [str(P.index[pencere][0].date()), str(P.index[-1].date())],
         "fiyatsiz_kod": sorted(kodlar - set(P.columns)), "kod_eslesme": {k: v for k, v in kaynak.items() if k != v}}
    def kaps(m):                                                       # uye-gunlerin kacinda fiyat var
        mm = m[pencere]
        uye_gun = int(mm.values.sum())
        fiyatli = int((mm & P[pencere].notna()).values.sum())
        eksik = sum(len([k for k in d["uyeler"] if k not in P.columns]) * sum(1 for g in P.index[pencere] if ceyrek(g) == q)
                    for q, d in donemler.items()) if m is m_pit else len([k for k in bugun if k not in P.columns]) * int(pencere.sum())
        return round(100 * fiyatli / (uye_gun + eksik), 1) if uye_gun + eksik else None
    s["kapsama"] = {"PIT": kaps(m_pit), "BUGUN": kaps(m_bug)}
    yil = {}
    for ad, m in (("PIT", m_pit), ("BUGUN", m_bug)):
        e = ew_getiri(R, m)[pencere].dropna()
        yil[ad] = round(((1 + e).prod() ** (252 / len(e)) - 1) * 100, 2) if len(e) else None
    s["E"] = {"PIT_yillik": yil["PIT"], "BUGUN_yillik": yil["BUGUN"],
              "prim_yillik": None if None in yil.values() else round(yil["BUGUN"] - yil["PIT"], 2)}
    Pw = P[P.index >= pd.Timestamp(BAS) - pd.Timedelta(days=420)]
    bas_i = int(np.searchsorted(Pw.index, pd.Timestamp(BAS)))
    for ad, (bak, atla, tut, yon) in {"A1": (A1_PENCERE, 0, A1_TUT, -1), "M": (M_BAK, M_ATLA, M_TUT, +1)}.items():
        s[ad] = {}
        for ev, m in (("PIT", m_pit), ("BUGUN", m_bug)):
            sub = Pw.iloc[max(0, bas_i - bak - 1):]
            x, boy = secim_testi(sub, m.loc[sub.index], bak, atla, tut, DILIM, yon)
            o = ozet(x, 252 / tut)
            o["ort_evren"] = None if boy is None else round(boy, 1)
            s[ad][ev] = o
    s["fark"] = {k: (None if s[k]["PIT"].get("yillik_pct") is None or s[k]["BUGUN"].get("yillik_pct") is None
                     else round(s[k]["BUGUN"]["yillik_pct"] - s[k]["PIT"]["yillik_pct"], 2)) for k in ("A1", "M")}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(s, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write(md(s))
    from arastirma_defteri import deneme_ekle, evren_bilgisi                      # 10.12 paket110: yalniz ekleme (kayit butunlugu)
    deneme_ekle(f"{CIKTI}/deneme_kaydi.json", None, {"SAGKALIM_E": "BILGI", "SAGKALIM_M": "BILGI"}, guncelleme_utc=s["uretim_utc"], **evren_bilgisi("PIT"))
    print(f"Sagkalim PIT: prim {s['E']['prim_yillik']} | fark A1 {s['fark']['A1']} M {s['fark']['M']} | kapsama {s['kapsama']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
