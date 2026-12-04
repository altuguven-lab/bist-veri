#!/usr/bin/env python3
"""SONUC META VERISI VE VERI SOZLESMESI (04.12.2026, paket79).

Her olcum sonucu su alanlari tasir (dis degerlendirme onerisi):
  data_asof, price_provider, adjustment, universe_asof, fundamental_asof, missing_rate, source_hash, code_commit, paketler
  04.12 (paket80) v2: veri_hashleri (mali tablolar, KAP tarihleri, endeks uyelikleri, sektor haritasi, faiz/makro, KAP/haber),
  execution_model, transaction_cost_model, research_family, trial_count (alt/merkez/ust).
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


VERI_KAYNAKLARI = {
    "mali_tablolar": ["data/temel/ham_*.json"],
    "kap_tarihleri": ["data/kap_finansal_rapor_tarihleri.json"],
    "endeks_uyelik": ["data/endeks_uyelik/donemsel.json"],
    "sektor_haritasi": ["h4_bilanco_surprizi.py", "alarm_karne.py"],
    "faiz_makro": ["data/tcmb_ppk.json", "data/makro_akim_reel.json"],
    "kap_haber": ["data/kap_bildirimleri.json"],
}


def dosya_hash(desenler, kok="."):
    """Desenlere uyan dosyalarin (ad + icerik) ortak ozeti; dosya yoksa None."""
    import glob
    h, n = hashlib.sha256(), 0
    for d in desenler:
        for f in sorted(glob.glob(os.path.join(kok, d))):
            try:
                with open(f, "rb") as fh:
                    h.update(os.path.relpath(f, kok).encode())
                    h.update(fh.read())
                n += 1
            except OSError:
                continue
    return {"hash": h.hexdigest()[:16], "dosya": n} if n else None


def veri_hashleri(kok="."):
    return {ad: dosya_hash(d, kok) for ad, d in VERI_KAYNAKLARI.items()}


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


def deneme_sayisi():
    try:
        import arastirma_defteri
        return arastirma_defteri.senaryolar()
    except Exception:
        return None


def meta(fiyat_paneller=(), saglayici="yfinance", duzeltme="ham_kapanis+bedelsiz_duzeltme (h_testleri.panel_kur adj=False)",
         evren="nokta_zaman", temel="nokta_zaman (KAP tarihi; yoksa donem sonu + yasal gecikme)", eksik=None, ek=None,
         aile=None, islem="kayit gununden sonraki ilk islem gunu acilisi", maliyet="tek yon %0,125 (portfoy_kiyas.YON_MALIYET)"):
    m = {"data_asof": dt.datetime.now(dt.timezone.utc).date().isoformat(), "price_provider": saglayici, "adjustment": duzeltme,
         "universe_asof": evren, "fundamental_asof": temel, "missing_rate": eksik,
         "source_hash": panel_hash(*fiyat_paneller) if fiyat_paneller else None, "veri_hashleri": veri_hashleri(),
         "execution_model": islem, "transaction_cost_model": maliyet, "research_family": aile, "trial_count": deneme_sayisi(),
         "code_commit": commit(), "paketler": paketler()}
    if ek:
        m.update(ek)
    return m


def meta_guvenli(**kw):
    """Canli kayitlar icin: meta hesaplanamazsa kaydi bozmaz, hatayi yazar."""
    try:
        return meta(**kw)
    except Exception as e:  # pragma: no cover
        return {"hata": f"{type(e).__name__}: {e}"[:200]}


def kisa(m):
    """Ileri kayit satirlarina eklenecek kisa iz."""
    return {k: m.get(k) for k in ("code_commit", "source_hash", "data_asof")} | \
        {"veri": {a: (v or {}).get("hash") for a, v in (m.get("veri_hashleri") or {}).items()}}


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
