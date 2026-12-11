#!/usr/bin/env python3
"""
P2 KARAR TABLOSU (11.12.2026, paket113; dis inceleme istegi). BILGI: ON_KAYIT_PORTFOY_KIYAS hukmunu DEGISTIRMEZ.

Kurulun yeni giris filtresi secmeden once gormek istedigi tablo, P2a ve P2b icin:
  1) olgun seans: ileri donemde gecen seans / hukum icin gereken (MIN_GUN_HUKUM)
  2) ortalama hisse maruziyeti: her gun kapanista 1 - nakit/deger (p2(..., maruz=[]) ile; NAV degismez)
  3) nakit katkisi: sum_t (1 - maruziyet_{t-1}) * gunluk faiz_{t-1}  -> toplam getirinin nakitten gelen kismi (puan, yaklasik)
  4) esit maruziyetli kiyas (P1e): her gun P2'nin bir onceki gunku hisse maruziyeti kadar XU030, kalani nakit faizi;
     agirlik degisiminde tek yon maliyet. "P2 hisse secimi, ayni miktarda endeks tutmaktan iyi mi?" sorusunun kiyasi.
  5) gerceklesebilir islem maliyeti: P2 ayni kurallarla maliyetsiz, baz (%0,125 tek yon) ve 2x (%0,25 tek yon; kayma/komisyon
     temkini) maliyetle yeniden hesaplanir; maliyet etkisi ve 2x maliyette P1e'ye fark.
Gozlem amaclidir, tavsiye degildir.
"""
import numpy as np
import pandas as pd


def _p1e(xu_close, maruz, gf, bas, son, yon_maliyet):
    """Esit maruziyetli XU030: w_t = P2'nin t-1 kapanis maruziyeti."""
    c = xu_close
    deger, w, nav = 1.0, 0.0, []
    for j, i in enumerate(range(bas, son + 1)):
        if j > 0:
            r = c.iat[i] / c.iat[i - 1] - 1
            deger *= 1 + w * r + (1 - w) * gf.iat[i - 1]
        hedef = maruz[j] if j < len(maruz) else w
        deger *= 1 - yon_maliyet * abs(hedef - w)
        w = hedef
        nav.append(deger)
    return pd.Series(nav, index=c.index[bas:son + 1])


def _toplam(nav):
    return round((nav.iat[-1] / nav.iat[0] - 1) * 100, 3) if len(nav) > 1 else 0.0


def tablo(pk, alarm, C, O, xu, takvim, gf, bas, son, sektor):
    """pk: portfoy_kiyas modulu (p2, YON_MALIYET, MIN_GUN_HUKUM). Donus: {P2a: {...}, P2b: {...}}."""
    out = {}
    baz = pk.YON_MALIYET
    for ad, sadece in (("P2a", False), ("P2b", True)):
        maruz = []
        nav, isl = pk.p2(alarm, C, O, takvim, gf, bas, son, sektor, sadece, maruz=maruz)
        m = np.asarray(maruz, dtype=float)
        nakit_katki = float(sum((1 - m[j - 1]) * gf.iat[bas + j - 1] for j in range(1, len(m)))) * 100 if len(m) > 1 else 0.0
        p1e = _p1e(xu["Close"], list(m), gf, bas, son, baz)
        maliyet = {}
        try:
            for et, k in (("sifir", 0.0), ("baz", baz), ("iki_kat", 2 * baz)):
                pk.YON_MALIYET = k
                n2, _ = pk.p2(alarm, C, O, takvim, gf, bas, son, sektor, sadece)
                maliyet[et] = _toplam(n2)
            pk.YON_MALIYET = 2 * baz
            p1e2 = _p1e(xu["Close"], list(m), gf, bas, son, 2 * baz)
        finally:
            pk.YON_MALIYET = baz
        olgun = len(nav) - 1
        out[ad] = {
            "olgun_seans": olgun, "gereken_seans": pk.MIN_GUN_HUKUM, "kalan_seans": max(0, pk.MIN_GUN_HUKUM - olgun),
            "islem": int(len(isl)),
            "ort_hisse_maruziyeti_pct": round(float(m.mean()) * 100, 1) if len(m) else None,
            "azami_maruziyet_pct": round(float(m.max()) * 100, 1) if len(m) else None,
            "toplam_pct": _toplam(nav),
            "nakit_katkisi_puan": round(nakit_katki, 3),
            "hisse_katkisi_puan_yaklasik": round(_toplam(nav) - nakit_katki, 3),
            "P1e_esit_maruziyet_toplam_pct": _toplam(p1e),
            "fark_P1e_puan": round(_toplam(nav) - _toplam(p1e), 3),
            "maliyet_duyarliligi_toplam_pct": maliyet,
            "maliyet_etkisi_baz_puan": round(maliyet["sifir"] - maliyet["baz"], 3),
            "fark_P1e_iki_kat_maliyet_puan": round(maliyet["iki_kat"] - _toplam(p1e2), 3),
        }
    return out


def md(kt, ad="Karar tablosu (bilgi; hukmu degistirmez)", gecmis=False):
    L = [f"### {ad}", "",
         "| Portfoy | Olgun seans | Islem | Ort. hisse maruziyeti % | Toplam % | Nakit katkisi (puan) | Hisse katkisi (puan, yaklasik) | "
         "Esit maruziyetli XU030 % | Fark (puan) | Maliyet etkisi (puan) | 2x maliyetle fark (puan) |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, v in (kt or {}).items():
        ol = "- (gecmis; hukum yok)" if gecmis else f"{v['olgun_seans']}/{v['gereken_seans']}"
        L.append(f"| {k} | {ol} | {v['islem']} | {v['ort_hisse_maruziyeti_pct']} | {v['toplam_pct']} | "
                 f"{v['nakit_katkisi_puan']} | {v['hisse_katkisi_puan_yaklasik']} | {v['P1e_esit_maruziyet_toplam_pct']} | {v['fark_P1e_puan']} | "
                 f"{v['maliyet_etkisi_baz_puan']} | {v['fark_P1e_iki_kat_maliyet_puan']} |")
    L += ["", "Esit maruziyetli XU030: her gun P2'nin bir onceki gunku hisse payi kadar XU030, kalani nakit (TCMB politika faizi). "
          "2x maliyet: tek yon %0,25 (kayma/komisyon temkini). Nakit katkisi toplamsal yaklasiktir.", ""]
    return L
