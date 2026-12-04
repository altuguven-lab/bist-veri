#!/usr/bin/env python3
"""SONUC META VERISI VE VERI SOZLESMESI (04.12.2026, paket79).

Her olcum sonucu su alanlari tasir (dis degerlendirme onerisi):
  data_asof, price_provider, adjustment, universe_asof, fundamental_asof, missing_rate, source_hash, code_commit, paketler
Veri sozlesmesi: esik asilirsa SozlesmeIhlali firlatilir -> is akisi KIRMIZI olur (yalniz JSON'a uyari yazmak yetmez).
"""
import datetime as dt
import hashlib
import importlib.metadata as im
import os
import subprocess

import numpy as np
import pandas as pd


class SozlesmeIhlali(RuntimeError):
    pass


def panel_hash(*paneller):
    """Fiyat panellerinin icerik ozeti (sutun adlari, tarih, degerler; 6 ondalik). Saglayici gecmisi degistirirse hash degisir."""
    h = hashlib.sha256()
    for P in paneller:
        if P is None:
            continue
        P = P.sort_index(axis=1)
        h.update(",".join(map(str, P.columns)).encode())
        h.update(",".join(map(str, P.index.astype(str))).encode())
        h.update(np.nan_to_num(np.round(P.to_numpy(dtype=float), 6), nan=-1.0).tobytes())
    return h.hexdigest()[:16]


def eksik_orani(P, bas=None, bit=None):
    """Panelde (secilen aralik) eksik hucre orani; tamamen bos sutunlar dahil."""
    if P is None or P.empty:
        return None
    Q = P.loc[bas:bit] if (bas or bit) else P
    return round(float(Q.isna().to_numpy().mean()), 4) if Q.size else None


def commit():
    s = os.environ.get("GITHUB_SHA")
    if s:
        return s
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, timeout=10).stdout.strip() or None
    except Exception:
        return None


def paketler(adlar=("pandas", "numpy", "yfinance")):
    out = {}
    for a in adlar:
        try:
            out[a] = im.version(a)
        except Exception:
            out[a] = None
    return out


def meta(fiyat_paneller=(), saglayici="yfinance", duzeltme="ham_kapanis+bedelsiz_duzeltme (h_testleri.panel_kur adj=False)",
         evren="nokta_zaman", temel="nokta_zaman (KAP tarihi; yoksa donem sonu + yasal gecikme)", eksik=None, ek=None):
    m = {"data_asof": dt.datetime.now(dt.timezone.utc).date().isoformat(), "price_provider": saglayici, "adjustment": duzeltme,
         "universe_asof": evren, "fundamental_asof": temel, "missing_rate": eksik,
         "source_hash": panel_hash(*fiyat_paneller) if fiyat_paneller else None, "code_commit": commit(), "paketler": paketler()}
    if ek:
        m.update(ek)
    return m


def sozlesme(kontroller):
    """kontroller: [(ad, deger, esik, yon)] yon 'ust' -> deger <= esik olmali; 'alt' -> deger >= esik. Deger None ise ihlal."""
    ihlal = []
    for ad, deger, esik, yon in kontroller:
        if deger is None or (yon == "ust" and deger > esik) or (yon == "alt" and deger < esik):
            ihlal.append(f"{ad}={deger} (esik {'<=' if yon == 'ust' else '>='} {esik})")
    if ihlal:
        raise SozlesmeIhlali("Veri sozlesmesi ihlali: " + "; ".join(ihlal))
    return True


def fiyat_kapsama(C, semboller, bas, bit, min_gozlem=0.5):
    """Aralikta gozlemlerinin en az yarisi olan sembol payi."""
    Q = C.reindex(columns=list(semboller)).loc[bas:bit]
    if Q.empty:
        return 0.0
    return round(float((Q.notna().mean() >= min_gozlem).mean()), 4)


if __name__ == "__main__":
    print(meta(fiyat_paneller=(pd.DataFrame({"A": [1.0, 2.0]}),)))
