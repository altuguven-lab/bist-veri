#!/usr/bin/env python3
"""
P2a SURUM FARKI (17.12.2026, paket170; dis degerlendirme 17.12). SALT OLCUM; hukum yok. Gozlem amaclidir, tavsiye degildir.

Soru: Asama A (gecmis) P2a sonucu 12.12 raporunda 52 islem / %3,566 / ortalama hisse payi %22,6 iken 17.12 raporunda 60 islem / %2,180 /
%26,7 oldu. Ayni fiyat paneli ve ayni kurallarla P2a, iki alarm arsivi surumuyle (eski: git ref, yeni: calisma anindaki dosya) yeniden
calistirilir; fark ISLEM DUZEYINDE yazilir: yalniz eskide olan, yalniz yenide olan, ikisinde olup getirisi degisen islemler ve her yeni
islemin giris alarminin eski arsivde bulunup bulunmadigi.

Kullanim: python p2a_fark.py [eski_ref]   (varsayilan ac6df3402 = 12.12.2026 23:20 UTC alarm karnesi; 12.12 raporunun girdisi)
Cikti: data/portfoy_kiyas/p2a_fark.md / .json
"""
import json
import os
import subprocess
import sys
from io import StringIO

import pandas as pd

import portfoy_kiyas as pk

ESKI_REF = "ac6df3402"
CIKTI = "data/portfoy_kiyas/p2a_fark"


def eski_alarm(ref):
    metin = subprocess.run(["git", "show", f"{ref}:{pk.ALARM_CSV}"], capture_output=True, text=True, check=True).stdout
    return pd.read_csv(StringIO(metin), dtype=str)


def kosu(alarm, xu, C, O, kararlar, sektor, bas, son):
    takvim = xu.index                                                  # portfoy_kiyas.calistir ile ayni takvim
    C, O = C.reindex(takvim), O.reindex(takvim)
    gf = pk.gun_faiz(takvim, pk.faiz_serisi(takvim, kararlar))
    i0 = int(takvim.searchsorted(pd.Timestamp(bas)))
    i1 = int(takvim.searchsorted(pd.Timestamp(son), side="right")) - 1
    maruz = []
    nav, isl = pk.p2(alarm, C, O, takvim, gf, i0, i1, sektor, False, maruz=maruz)
    nav = pd.Series(nav).reset_index(drop=True)
    isl = pd.DataFrame(isl) if not isinstance(isl, pd.DataFrame) else isl
    toplam = round(float(nav.iat[-1] / nav.iat[0] - 1) * 100, 3)
    return isl, toplam, round(sum(maruz) / len(maruz), 4) if maruz else None


def karsilastir(e, y, alarm_eski):
    anahtar = ["sembol", "giris", "cikis"]
    e = e.assign(_k=e[anahtar].astype(str).agg("|".join, axis=1))
    y = y.assign(_k=y[anahtar].astype(str).agg("|".join, axis=1))
    sadece_e = e[~e["_k"].isin(y["_k"])]
    sadece_y = y[~y["_k"].isin(e["_k"])]
    ortak = e.merge(y, on="_k", suffixes=("_eski", "_yeni"))
    degisen = ortak[ortak["getiri_pct_eski"].astype(float).round(3) != ortak["getiri_pct_yeni"].astype(float).round(3)]
    ae = alarm_eski.assign(gun=pd.to_datetime(alarm_eski["zaman_utc"].astype(str).str[:10], errors="coerce"))

    def kaynak(r):
        # giris alarmi girisi en fazla 7 takvim gunu once gelir; eski arsivde ayni sembol + sinyal bu aralikta var miydi?
        g = pd.Timestamp(r["giris"])
        m = ae[(ae["sembol"] == r["sembol"]) & (ae["sinyal"] == r["sinyal"]) & (ae["gun"] <= g) & (ae["gun"] >= g - pd.Timedelta(days=7))]
        return "eski arsivde VAR" if len(m) else "eski arsivde YOK (kurtarilan alarm)"
    return sadece_e, sadece_y, degisen, kaynak


def main():
    from alarm_karne import SEKTOR
    from h_testleri import _cek, evren_oku, panel_kur
    ref = sys.argv[1] if len(sys.argv) > 1 else ESKI_REF
    xu = _cek("XU030", False)
    semboller, fallback = evren_oku()
    C, O, _, _ = panel_kur(semboller, fallback, adj=False)
    kararlar = json.load(open("data/tcmb_ppk.json", encoding="utf-8"))["kararlar"]
    sektor = dict(SEKTOR)
    bas, son = pk.ASAMA_A_BAS, pk.kayit_tarihi()
    a_e, a_y = eski_alarm(ref), pd.read_csv(pk.ALARM_CSV, dtype=str)
    (ie, te, me), (iy, ty, my) = kosu(a_e, xu, C, O, kararlar, sektor, bas, son), kosu(a_y, xu, C, O, kararlar, sektor, bas, son)
    sadece_e, sadece_y, degisen, kaynak = karsilastir(ie, iy, a_e)
    sadece_y = sadece_y.assign(alarm_kaynagi=[kaynak(r) for _, r in sadece_y.iterrows()])
    g = lambda a: a[(a["zaman_utc"].astype(str).str[:10] >= bas) & (a["zaman_utc"].astype(str).str[:10] <= son)]
    ozet = {"eski_ref": ref, "donem": [bas, son], "ayni_fiyat_paneli": True,
            "eski": {"alarm_donem": int(len(g(a_e))), "islem": int(len(ie)), "toplam_pct": te, "ort_pay": me},
            "yeni": {"alarm_donem": int(len(g(a_y))), "islem": int(len(iy)), "toplam_pct": ty, "ort_pay": my},
            "sadece_eski": int(len(sadece_e)), "sadece_yeni": int(len(sadece_y)), "getirisi_degisen": int(len(degisen))}
    os.makedirs(os.path.dirname(CIKTI), exist_ok=True)
    json.dump({"ozet": ozet, "sadece_eski": sadece_e.drop(columns="_k").to_dict("records"),
               "sadece_yeni": sadece_y.drop(columns="_k").to_dict("records"), "getirisi_degisen": degisen.to_dict("records")},
              open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    L = ["# P2a surum farki - Asama A (salt olcum; tavsiye degildir)", "",
         f"Donem {bas} - {son}. Eski alarm arsivi: git `{ref}`; yeni: calisma anindaki {pk.ALARM_CSV}. Fiyat paneli ve kurallar ikisinde AYNI; "
         "fark yalniz alarm arsivinden gelir. Not: 12.12 raporu o gunun fiyat verisiyle uretildi; burada iki kosu da bugunun fiyatini kullanir.", "",
         "| Surum | Donem alarmi | Islem | Toplam % | Ort. hisse payi |", "|---|---|---|---|---|",
         f"| Eski | {ozet['eski']['alarm_donem']} | {ozet['eski']['islem']} | {te} | {me} |",
         f"| Yeni | {ozet['yeni']['alarm_donem']} | {ozet['yeni']['islem']} | {ty} | {my} |", "",
         f"Yalniz eskide {len(sadece_e)} islem, yalniz yenide {len(sadece_y)} islem, ikisinde olup getirisi degisen {len(degisen)} islem.", ""]
    for baslik, d, alan in (("Yalniz yeni surumde", sadece_y, ["sembol", "sinyal", "giris", "cikis", "neden", "getiri_pct", "alarm_kaynagi"]),
                            ("Yalniz eski surumde", sadece_e, ["sembol", "sinyal", "giris", "cikis", "neden", "getiri_pct"])):
        L += [f"## {baslik}", "", "| " + " | ".join(alan) + " |", "|" + "---|" * len(alan)]
        L += ["| " + " | ".join(str(r.get(a, "")) for a in alan) + " |" for _, r in d.iterrows()] or ["| (yok) |"]
        L += [""]
    if len(degisen):
        L += ["## Ikisinde olup getirisi degisen", "", "| sembol | giris | cikis | eski % | yeni % |", "|---|---|---|---|---|"]
        L += [f"| {r['sembol_eski']} | {r['giris_eski']} | {r['cikis_eski']} | {r['getiri_pct_eski']} | {r['getiri_pct_yeni']} |"
              for _, r in degisen.iterrows()] + [""]
    L += ["Gozlem amaclidir, tavsiye degildir."]
    open(f"{CIKTI}.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("P2a fark:", json.dumps(ozet, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
