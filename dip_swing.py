#!/usr/bin/env python3
"""ASIRI SATIMDAN AL - ASIRI ALIMDA SAT (DIP_SWING; 30.12.2026, paket212). ON KAYIT: ON_KAYIT_DIP_SWING.md (Durum ONAYLANDI degilse calismaz).
Tarihsel, BIR KEZ. Sinyal, alarm, Pine, portfoy agirligi URETMEZ.
Kural (rsi_asiri_satim_swing_backtest.py ile ayni; yalniz evren ve dolum degisti):
  AL  : RSI14 (Wilder) dun < 30, bugun >= 30 (kapanis). Hisse o gun BIST 100 uyesi. Giris ERTESI ACILIS; acilis >= +%9,5 ise alinamaz.
  SAT : kapanista RSI < 30 (donus basarisiz) | RSI >= 70 (asiri alim) | giristen 90 takvim gunu. Cikis ERTESI ACILIS; taban kilidinde
        (a4_pit.kilitli) ilk kilitsiz acilis. Fiyat kesilirse son kapanis.
  Portfoy: pozisyon basina 1/max(20, acik pozisyon); kalan para gecelik fonlama maliyetinde (TP.APIFON4). Tek yon maliyet %0,125.
Donem A (HUKUM): sinyal 2016-01-04..2021-07-30 (bu fikir icin gorulmemis). Donem B: 2021-08-02..2026-11-30 (eski test bu donemi gordu).
Olcu : gunluk secim farki = portfoy - ayni hisse oraniyla esit agirlikli BIST 100; nakit farki = portfoy - tam nakit. NW t (gecikme 20).
Plasebo: ayni gunler ve ayni tutma sureleriyle rastgele BIST 100 uyesi (500 tekrar, tohum 212).
Cikti: data/dip_swing/{sonuc.json,sonuc.md,islemler.csv,deneme_kaydi.json}
"""
import csv
import datetime as dt
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd

from a4_pit import kilitli, ohlc, onayli
from sagkalim_pit_duyarlilik import ceyrek, yeni_kod_haritasi

ON_KAYIT, UYELIK, CIKTI = "ON_KAYIT_DIP_SWING.md", "data/arsiv/endeks_uyelik_geri/bist100.json", "data/dip_swing"
DONEM = {"A": ("2016-01-04", "2021-07-30"), "B": ("2021-08-02", "2026-11-30")}
VERI_SON = "2026-12-29"
ALT, UST, MAKS_GUN, YUVA, TEK_YON, KAPSAMA, EN_AZ, NW_L, PLASEBO, UC = 30, 70, 90, 20, 0.00125, 0.90, 100, 20, 500, 0.25
SABIT = 27                                                   # bilgi: 38 takvim gunu (eski testin ortalama tutma suresi) ~ 27 seans


def rsi(c, n=14):
    d = c.diff()
    k = d.where(d > 0, 0.0).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    z = (-d.where(d < 0, 0.0)).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    return (100 - 100 / (1 + k / z.replace(0, np.nan))).where(z != 0, 100.0)


def nw_t(x, gecikme=NW_L):
    x = np.asarray(x, float)
    n = len(x)
    if n < 30:
        return None
    u = x - x.mean()
    s = u @ u / n + sum(2 * (1 - g / (gecikme + 1)) * (u[g:] @ u[:-g]) / n for g in range(1, min(gecikme, n - 1) + 1))
    return float(x.mean() / np.sqrt(s / n)) if s > 0 else None


def islemler(O, H, C, uye, bas, son, sabit=None):
    """Hisse basina tek acik pozisyon. Donus: (kod, sinyal_i, giris_i, cikis_i, neden, son_kapanis_mi)."""
    idx, out = C.index, []
    b0, b1 = pd.Timestamp(bas), pd.Timestamp(son)
    for k in C.columns:
        s = C[k].dropna()
        if len(s) < 30:
            continue
        r = rsi(s).values
        yer = idx.get_indexer(s.index)
        c, o, h = s.values, O[k].reindex(s.index).values, H[k].reindex(s.index).values
        n, j = len(s), 1
        while j < n - 1:
            t = s.index[j]
            if t > b1:
                break
            if not (b0 <= t and r[j - 1] < ALT <= r[j] and uye[k].iat[yer[j]]
                    and np.isfinite(o[j + 1]) and o[j + 1] / c[j] - 1 < 0.095):
                j += 1
                continue
            e, x, neden = j + 1, None, "VERI_SONU"
            for q in range(e, n):
                if sabit:
                    neden_q = "SABIT" if q - e + 1 >= sabit else None
                else:
                    neden_q = ("BASARISIZ" if r[q] < ALT else "ASIRI_ALIM" if r[q] >= UST
                               else "SURE" if (s.index[q] - s.index[e]).days >= MAKS_GUN else None)
                if neden_q:
                    x, neden = q + 1, neden_q
                    while x < n and (not np.isfinite(o[x]) or kilitli(o[x], h[x], c[x - 1])):
                        x += 1
                    break
            bitti = x is None or x >= n
            xi = n - 1 if bitti else x
            out.append((k, int(yer[j]), int(yer[e]), int(yer[xi]), neden, bitti))
            j = max(xi, j + 1) if not bitti else n
    return out


def getiri_matrisi(O, C):
    """Acilistan acilisa gunluk getiri; |r| > %25 veri hatasi sayilir (0 yazilir, sayisi raporlanir). Islem gormeyen gun 0."""
    of = O.ffill()
    R = of.shift(-1) / of - 1
    kotu = R.abs() > UC
    return R.mask(kotu, 0.0), int(kotu.sum().sum())


def portfoy(isl, R, C, O, evren, nakit, tek_yon=TEK_YON):
    """Donus: acik pozisyonlu gunlerin (gun_i, secim_farki, nakit_farki, hisse_orani) dizisi."""
    T = len(R)
    top, n, islem = np.zeros(T), np.zeros(T), np.zeros(T)
    Rv, sut = R.fillna(0.0).values, {k: i for i, k in enumerate(R.columns)}
    for k, _, e, x, _, bitti in isl:
        top[e:x] += Rv[e:x, sut[k]]
        n[e:x] += 1
        islem[e] += 1
        if bitti and np.isfinite(O[k].iat[x]) and np.isfinite(C[k].iat[x]):          # fiyat kesildi: son gunun acilis->kapanisi
            top[x] += C[k].iat[x] / O[k].iat[x] - 1
            n[x] += 1
        islem[min(x, T - 1)] += 1
    w = 1 / np.maximum(YUVA, n)
    oran = w * n
    maliyet = tek_yon * w * islem
    p = w * top + (1 - oran) * nakit - maliyet
    a = np.where((n > 0) | (islem > 0))[0]
    return a, (p - oran * evren - (1 - oran) * nakit)[a], (p - nakit)[a], oran[a]


def ozet(isl, R, C, O, evren, nakit, tek_yon=TEK_YON):
    if not isl:
        return {"islem": 0}
    a, s, m, oran = portfoy(isl, R, C, O, evren, nakit, tek_yon)
    Rv, sut = R.fillna(0.0), {k: i for i, k in enumerate(R.columns)}
    L = np.log1p(Rv.values)
    kar, fark = [], []
    for k, _, e, x, _, _ in isl:
        g = np.expm1(L[e:x, sut[k]].sum()) - 2 * tek_yon
        kar.append(g - (np.prod(1 + nakit[e:x]) - 1))
        fark.append(g - (np.prod(1 + evren[e:x]) - 1))
    kar, fark = np.array(kar), np.array(fark)
    yil = pd.Series(s, index=C.index[a]).groupby(lambda t: t.year).sum()
    return {"islem": len(isl), "hisse": len({i[0] for i in isl}), "ort_tutma_seans": round(float(np.mean([i[3] - i[2] for i in isl])), 1),
            "acik_gun": int(len(a)), "ort_hisse_orani_pct": round(float(oran.mean()) * 100, 1),
            "secim_yillik_pct": round(float(s.mean()) * 252 * 100, 2), "secim_t": None if (t := nw_t(s)) is None else round(t, 2),
            "nakit_farki_yillik_pct": round(float(m.mean()) * 252 * 100, 2), "nakit_t": None if (t := nw_t(m)) is None else round(t, 2),
            "islem_endeks_farki_pct": round(float(fark.mean()) * 100, 2), "islem_endeks_farki_medyan_pct": round(float(np.median(fark)) * 100, 2),
            "endeksi_gecen_pct": round(float((fark > 0).mean()) * 100, 1), "islem_nakit_farki_pct": round(float(kar.mean()) * 100, 2),
            "en_iyi_5pct_haric_endeks_farki_pct": round(float(np.sort(fark)[:max(1, int(len(fark) * .95))].mean()) * 100, 2),
            "neden": {n: sum(i[4] == n for i in isl) for n in sorted({i[4] for i in isl})},
            "yil_secim_toplam_pct": {int(y): round(float(v) * 100, 2) for y, v in yil.items()}}


def plasebo_p(isl, R, C, O, evren, nakit, uye, tekrar=PLASEBO, tohum=212):
    """Gercek ortalama secim farkina esit ya da ustun plasebo orani."""
    rng = np.random.default_rng(tohum)
    gercek = portfoy(isl, R, C, O, evren, nakit)[1].mean()
    var = O.notna().values & uye.values
    aday = [np.where(var[e])[0] for _, _, e, _, _, _ in isl]
    kol, m = list(C.columns), []
    for _ in range(tekrar):
        y = [(kol[a[rng.integers(len(a))]] if len(a) else i[0], i[1], i[2], i[3], i[4], False) for a, i in zip(aday, isl)]
        m.append(portfoy(y, R, C, O, evren, nakit)[1].mean())
    m = np.array(m)
    return round(float((1 + (m >= gercek).sum()) / (tekrar + 1)), 4), round(float(m.mean()) * 252 * 100, 2)


def hukum(A, B, p):
    if A.get("islem", 0) < EN_AZ or A.get("secim_t") is None or B.get("secim_t") is None:
        return "VERI_YETERSIZ"
    if A["secim_t"] <= -1.96:
        return "TERS"
    if (A["secim_t"] >= 1.96 and p < 0.05 and A["nakit_farki_yillik_pct"] > 0 and A["nakit_t"] >= 1.65
            and B["secim_yillik_pct"] > 0 and B["nakit_farki_yillik_pct"] > 0):
        return "TARIHSEL_TEYIT"
    if A["secim_t"] >= 1.65 and A["nakit_farki_yillik_pct"] > 0:
        return "ZAYIF"
    return "KENAR_YOK"


def nakit_serisi(idx, fon):
    """fon: {(yil, ay): yillik %}. Bir ONCEKI ayin son degeri kullanilir (ileriye bakmaz). Eksik ay -> KeyError.
    30.12 (paket213): donem A'dan onceki gunler (RSI isinmasi) olcume girmez; 0 yazilir. Ilk calisma 2015-05 faizini arayip
    sonuc uretmeden durmustu; kural ve olcut degismedi."""
    gun = np.append(np.diff(idx.values).astype("timedelta64[D]").astype(int), 1)
    out = []
    for t, g in zip(idx, gun):
        if t < pd.Timestamp(DONEM["A"][0]):
            out.append(0.0)
            continue
        o = (t.year, t.month - 1) if t.month > 1 else (t.year - 1, 12)
        out.append(fon[o] / 100 * g / 365)
    return np.array(out)


def hesapla(O, H, C, uye, nakit):
    R, uc = getiri_matrisi(O, C)
    evren = R.where(uye & O.notna()).mean(axis=1).fillna(0.0).values
    s, I = {"veri_hatasi_sayilan_gun": uc}, {}
    for d, (b, e) in DONEM.items():
        I[d] = islemler(O, H, C, uye, b, e)
        s[d] = ozet(I[d], R, C, O, evren, nakit)
        s[d + "_cift_maliyet"] = {k: v for k, v in ozet(I[d], R, C, O, evren, nakit, 2 * TEK_YON).items() if k in ("secim_yillik_pct", "secim_t", "nakit_farki_yillik_pct")}
        sb = ozet(islemler(O, H, C, uye, b, e, sabit=SABIT), R, C, O, evren, nakit)
        s[d + "_sabit27"] = {k: sb.get(k) for k in ("islem", "secim_yillik_pct", "secim_t", "nakit_farki_yillik_pct", "nakit_t", "islem_endeks_farki_pct")}
    s["plasebo_p"], s["plasebo_ort_yillik_pct"] = plasebo_p(I["A"], R, C, O, evren, nakit, uye) if I["A"] else (1.0, None)
    s["hukum"] = hukum(s["A"], s["B"], s["plasebo_p"])
    return s, I


def md(s):
    A, B = s["A"], s["B"]
    ad = [("islem", "İşlem"), ("ort_tutma_seans", "Ortalama tutma (seans)"), ("ort_hisse_orani_pct", "Ortalama hisse oranı %"),
          ("secim_yillik_pct", "Endekse göre yıllık fark %"), ("secim_t", "t"), ("nakit_farki_yillik_pct", "Nakde göre yıllık fark %"), ("nakit_t", "t"),
          ("islem_endeks_farki_pct", "İşlem başına endeks farkı %"), ("islem_endeks_farki_medyan_pct", "Aynısı, medyan %"),
          ("endeksi_gecen_pct", "Endeksi geçen işlem %"), ("en_iyi_5pct_haric_endeks_farki_pct", "En iyi %5 hariç endeks farkı %"),
          ("islem_nakit_farki_pct", "İşlem başına nakit farkı %")]
    L = ["# Aşırı satımdan al, aşırı alımda sat (DIP_SWING; tarihsel, bir kez)", "",
         f"Üretim {s['uretim_utc']} UTC · ön kayıt sha {s['on_kayit_sha256'][:16]} · fiyat kapsaması %{s['fiyat_kapsama_pct']} · "
         f"fiyatsız eski üyeler: {', '.join(s['fiyatsiz_kod']) or '-'} (dışarıda bırakıldı).", "",
         f"**Hüküm: {s['hukum']}** (plasebo p {s['plasebo_p']}). Hüküm A dönemindendir; B eski testin gördüğü dönemdir.", "",
         "| Ölçü | A 2016-01..2021-07 | B 2021-08..2026-11 |", "|---|---|---|"]
    L += [f"| {t} | {A.get(k)} | {B.get(k)} |" for k, t in ad]
    L += ["", f"Çıkış nedenleri: A {A.get('neden')} · B {B.get('neden')}",
          f"Bilgi, SAT kuralı yerine sabit {SABIT} seans: A {s['A_sabit27']} · B {s['B_sabit27']}",
          f"Bilgi, iki kat maliyet: A {s['A_cift_maliyet']} · B {s['B_cift_maliyet']}",
          f"Yıllara göre endeks farkı (toplam %): A {A.get('yil_secim_toplam_pct')} · B {B.get('yil_secim_toplam_pct')}",
          f"Veri hatası sayılıp sıfırlanan hisse-gün: {s['veri_hatasi_sayilan_gun']}", "",
          "Geçmiş veri hüküm değildir (kural 5): TARIHSEL_TEYIT yalnız ayrı ön kayıtlı ileri gölge ölçüme aday yapar. Diğer hükümlerde fikir kapanır (kural 6).",
          "", "Gözlem amaçlıdır, tavsiye değildir."]
    return "\n".join(L) + "\n"


def main():
    if not onayli(ON_KAYIT):
        print("DIP_SWING: on kayit ONAYLANDI degil; calismadi.")
        return 0
    if os.path.exists(f"{CIKTI}/sonuc.json"):
        print("DIP_SWING: tarihsel olcum zaten yapildi (bir kez).")
        return 0
    from geriye_p3 import fonlama_aylik
    fon = fonlama_aylik(bas=dt.date(2015, 11, 1))
    if not fon:
        print("::error::fonlama maliyeti (EVDS) okunamadi; olcum YAPILMADI, hak harcanmadi")
        return 1
    u = json.load(open(UYELIK, encoding="utf-8"))
    donem = {q: set(d["uyeler"]) for q, d in u["donemler"].items() if "2015-10-01" <= d["bas"] <= VERI_SON}
    kodlar = set().union(*donem.values())
    O, H, C = ohlc(kodlar, yeni_kod_haritasi(u.get("kod_degisiklikleri") or []), bas="2015-06-01")
    if C.empty:
        print("::error::fiyat yok; olcum YAPILMADI")
        return 1
    C = C.loc[:VERI_SON]
    C = C[C.notna().sum(axis=1) >= 0.5 * C.notna().sum(axis=1).rolling(20, min_periods=1).median()]        # tatil/kirik gun
    O, H = O.reindex(C.index).reindex(columns=C.columns), H.reindex(C.index).reindex(columns=C.columns)
    uye = pd.DataFrame([[k in donem.get(ceyrek(t), ()) for k in C.columns] for t in C.index], index=C.index, columns=C.columns)
    ic = [i for i, t in enumerate(C.index) if DONEM["A"][0] <= str(t.date()) <= DONEM["B"][1]]
    kaps = float(np.mean([(uye.iloc[i] & C.iloc[max(0, i - 9):i + 1].notna().any()).sum() / max(len(donem.get(ceyrek(C.index[i]), ())), 1) for i in ic]))
    if kaps < KAPSAMA:
        print(f"::error::fiyat kapsamasi %{kaps * 100:.1f} < %{KAPSAMA * 100:.0f}; olcum YAPILMADI, hak harcanmadi")
        return 1
    try:
        nakit = nakit_serisi(C.index, fon)
    except KeyError as e:
        print(f"::error::fonlama serisinde eksik ay {e}; olcum YAPILMADI, hak harcanmadi")
        return 1
    s, I = hesapla(O, H, C, uye, nakit)
    s = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"),
         "on_kayit_sha256": hashlib.sha256(open(ON_KAYIT, "rb").read()).hexdigest(), "donem": DONEM, "fiyat_kapsama_pct": round(kaps * 100, 1),
         "fiyatsiz_kod": sorted(kodlar - set(C.columns)), **s}
    os.makedirs(CIKTI, exist_ok=True)
    with open(f"{CIKTI}/islemler.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["donem", "kod", "sinyal", "giris", "cikis", "neden", "fiyat_kesildi"])
        for d, L in I.items():
            w.writerows([d, k, *(str(C.index[i].date()) for i in (a, e, x)), n, int(b)] for k, a, e, x, n, b in L)
    with open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8") as fh:
        fh.write(md(s))
    with open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8") as fh:
        json.dump(s, fh, ensure_ascii=False, indent=1)
    from arastirma_defteri import deneme_ekle, evren_bilgisi
    deneme_ekle(f"{CIKTI}/deneme_kaydi.json", ON_KAYIT, {"DIP_SWING": s["hukum"], "DIP_SWING_SABIT27": "BILGI"},
                guncelleme_utc=s["uretim_utc"], **evren_bilgisi("PIT", veri_kesim_tarihi=VERI_SON))
    print(md(s))
    return 0


if __name__ == "__main__":
    sys.exit(main())
