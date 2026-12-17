"""
ARDISIK KARAR (grup-ardisik izleme) - 15.12.2026, paket134. SALT OLCUM ALTYAPISI; sinyal ya da islem uretmez.
On kayit: ON_KAYIT_ARDISIK.md (ONAYLANDI degilse testlerin hukmu eski sabit-orneklem kuraliyla verilir; bu modul yalniz bilgi uretir).

Neden: sabit orneklemli testler (aday tablosu 60 gun, H2 60 gun, P2 120 seans) hukmu ancak sonda verir. Kanit erken guclenirse ya da
kenar olmadigi erken belli olursa beklemek zaman kaybidir. Ama her hafta "t>2 mi?" diye bakmak yanlis pozitifi sisirir.
Cozum (klinik denemelerdeki standart): Lan-DeMets O'Brien-Fleming tipi alfa harcama. Toplam yanlis pozitif orani sabit kalir;
erken bakislarda esik cok yuksek, sona yaklastikca sabit testin esigine iner. Ek olarak BAGLAYICI OLMAYAN beyhudelik (futility)
kurali: tasarim etkisi varsayilsa bile sonda esigi asma olasiligi (kosullu guc) %10'un altina dustuyse "kenar beklenmiyor" diye durulur.
Beyhudelik alfa'yi sisirmez (yalniz guc kaybettirir). En kotu durumda test eski suresinde biter; ortalama sure kisalir.

Istatistik: her bakista z = (Newey-West ya da kumelenmis) t; bilgi orani t_k = n_k / N. Z surecini Brown hareketi varsayar.
"""
import math
import numpy as np

TOHUM = 20261215


def _phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def _phi_ters(p):
    # Acklam yaklasimi yerine basit ikiye bolme (yeterli dogruluk)
    lo, hi = -10.0, 10.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if _phi(m) < p else (lo, m)
    return (lo + hi) / 2


def harcama(t, alfa):
    """Tek yonlu Lan-DeMets O'Brien-Fleming tipi alfa harcama fonksiyonu; harcama(1) = alfa."""
    if t <= 0:
        return 0.0
    z = _phi_ters(1 - alfa / 2)
    return min(alfa, 2 - 2 * _phi(z / math.sqrt(min(t, 1.0))))


def sinirlar(bakislar, alfa, n_sim=400000, tohum=TOHUM):
    """bakislar: artan bilgi oranlari (0,1]; son eleman 1 olmali. Donus: her bakisin z esigi (etkinlik).
    Monte Carlo ile: onceki bakislarda esigi asmamis yollar icinde bu bakista harcanacak alfa kadar kuyruk."""
    rng = np.random.default_rng(tohum)
    t = np.asarray(bakislar, float)
    artis = np.diff(np.concatenate([[0.0], t]))
    B = np.cumsum(rng.standard_normal((n_sim, len(t))) * np.sqrt(artis), axis=1)
    Z = B / np.sqrt(t)
    hayatta = np.ones(n_sim, bool)
    out, onceki = [], 0.0
    for k in range(len(t)):
        hedef = harcama(t[k], alfa) - onceki                       # bu bakista harcanacak olasilik (toplam yollara gore)
        z = Z[hayatta, k]
        adet = int(round(hedef * n_sim))
        if adet <= 0:
            b = float("inf")
        else:
            b = float(np.sort(z)[::-1][min(adet, len(z)) - 1])
        out.append(round(b, 3))
        gecen = hayatta & (Z[:, k] >= b)
        onceki += gecen.sum() / n_sim
        hayatta &= ~gecen
    return out


def tasarim_drift(alfa, guc=0.8):
    """Sabit orneklemli tek yonlu testte 'guc' saglayan beklenen son z (drift)."""
    return _phi_ters(1 - alfa) + _phi_ters(guc)


def kosullu_guc(z, t, son_esik, drift):
    """Bilgi orani t'de gozlenen z ile, kalan surede drift (tasarim etkisi) surerse sonda son_esik'i asma olasiligi."""
    if t >= 1:
        return 1.0 if z >= son_esik else 0.0
    B = z * math.sqrt(t)
    return 1 - _phi((son_esik - B - drift * (1 - t)) / math.sqrt(1 - t))


def karar(z, n, N, bakislar_n, alfa, futility_cp=0.10, futility_min_t=1 / 3, sinir=None):
    """Bir resmi bakis. bakislar_n: planlanan bakislardaki n (artan; sonuncusu N). n bu listede olmalidir (resmi bakis).
    Donus: {durum: ERKEN_GECTI | BEYHUDE | DEVAM | SON_GECTI | SON_GECMEDI, esik, kosullu_guc, t}"""
    t_list = [x / N for x in bakislar_n]
    sinir = sinir or sinirlar(t_list, alfa)
    if n not in bakislar_n:
        return {"durum": "RESMI_BAKIS_DEGIL", "t": round(n / N, 3)}
    k = bakislar_n.index(n)
    t = n / N
    esik = sinir[k]
    cp = kosullu_guc(z, t, sinir[-1], tasarim_drift(alfa))
    son = k == len(bakislar_n) - 1
    if z is not None and z >= esik:
        d = "SON_GECTI" if son else "ERKEN_GECTI"
    elif son:
        d = "SON_GECMEDI"
    elif t >= futility_min_t and cp < futility_cp:
        d = "BEYHUDE"
    else:
        d = "DEVAM"
    return {"durum": d, "esik": esik, "kosullu_guc": round(cp, 3), "t": round(t, 3), "bakis": k + 1, "bakis_sayisi": len(bakislar_n)}


def beklenen_sure(bakislar_n, alfa, drift_list=(0.0, None), n_sim=100000, tohum=TOHUM + 1, futility_cp=0.10, futility_min_t=1 / 3):
    """Senaryolara gore ortalama durma noktasi (n) ve sonuc oranlari. drift None = tasarim etkisi (%80 guc)."""
    N = bakislar_n[-1]
    t = np.array([x / N for x in bakislar_n])
    sinir = sinirlar(list(t), alfa)
    rng = np.random.default_rng(tohum)
    out = {}
    for d in drift_list:
        dr = tasarim_drift(alfa) if d is None else d
        artis = np.diff(np.concatenate([[0.0], t]))
        B = np.cumsum(rng.standard_normal((n_sim, len(t))) * np.sqrt(artis) + dr * artis, axis=1)
        Z = B / np.sqrt(t)
        dur = np.full(n_sim, N, float)
        gecti = np.zeros(n_sim, bool)
        bitti = np.zeros(n_sim, bool)
        for k in range(len(t)):
            canli = ~bitti
            g = canli & (Z[:, k] >= sinir[k])
            gecti |= g
            dur[g] = bakislar_n[k]
            bitti |= g
            if k < len(t) - 1 and t[k] >= futility_min_t:
                cp = 1 - np.array([_phi(x) for x in ((sinir[-1] - B[:, k] - tasarim_drift(alfa) * (1 - t[k])) / math.sqrt(1 - t[k]))])
                f = (~bitti) & (cp < futility_cp)
                dur[f] = bakislar_n[k]
                bitti |= f
        ad = "etki_yok" if d == 0 else ("tasarim_etkisi" if d is None else f"drift_{d}")
        out[ad] = {"ort_durma_n": round(float(dur.mean()), 1), "medyan_durma_n": float(np.median(dur)),
                   "gecti_orani": round(float(gecti.mean()), 3)}
    return {"N": N, "sinirlar": sinir, "senaryo": out}


if __name__ == "__main__":
    import json
    for ad, plan, alfa in (("aday_tablosu (60 olculen gun, 5 gunde bir bakis, 15. gunden)", list(range(15, 61, 5)), 0.025),
                           ("H2_ILERI (60 islem gunu, haftalik)", [32, 37, 42, 47, 52, 57, 60], 0.0084),
                           ("P2 (120 seans, 20 seansta bir)", [20, 40, 60, 80, 100, 120], 0.025)):
        print(ad, json.dumps(beklenen_sure(plan, alfa), ensure_ascii=False))


# ------------------------------------------------------------------ on kayitli planlar (ON_KAYIT_ARDISIK.md)
ON_KAYIT = "ON_KAYIT_ARDISIK.md"
PLANLAR = {
    "ADAY_TABLOSU": {"N": 60, "bakislar": list(range(15, 61, 5)), "alfa": 0.025, "birim": "olculen gun"},
    "H2_ILERI": {"N": 60, "bakislar": [32, 37, 42, 46, 51, 56, 60], "alfa": 0.0084, "birim": "islem gunu"},
    "P2": {"N": 120, "bakislar": [40, 60, 80, 100, 120], "alfa": 0.05, "birim": "islem gunu"},
    # 17.12 (paket163): ON_KAYIT_ARDISIK_EK3 secim kurali (madde 4): hicbir plan 1 puanda %50 guce ulasmadi -> N 250, beyhudeliksiz
    "ADAY_TAKVIM": {"N": 250, "bakislar": [83, 125, 167, 208, 250], "alfa": 0.025, "birim": "aktif gun", "beyhude": False},
}
_SINIR = {}

# 16.12.2026 (paket157): ON_KAYIT_ARDISIK_EK1.md onayliysa (1) P2 ailesi 4 kol icin Bonferroni: kol basina alfa 0,05/4 = 0,0125;
# (2) H2 etkinlik esikleri sifir-etki simulasyonu kalibrasyonuyla 1,138 carpaniyla yukseltilir. Onaysizken plan aynen kalir.
EK1 = "ON_KAYIT_ARDISIK_EK1.md"
P2_KOLLAR = ("P2a", "P2b", "P3", "P3_E100")
EK1_DEGISIKLIK = {"P2": {"alfa": 0.0125}, "H2_ILERI": {"carpan": 1.138}}


def ek1_onayli(yol=EK1):
    try:
        from arastirma_defteri import durum_onay_tarihi
        return durum_onay_tarihi(yol) is not None
    except Exception:                                                  # noqa: BLE001
        return False


if ek1_onayli():
    for _t, _d in EK1_DEGISIKLIK.items():
        PLANLAR[_t].update(_d)

# 16.12.2026 (paket158): ON_KAYIT_ARDISIK_EK2.md onayliysa ADAY_TABLOSU etkinlik esikleri sifir-etki kalibrasyonuyla 1,701 ile carpilir
# (ortusen 10 gunluk pencereler; 16.12 simulasyonunda kalibrasyonsuz yanlis gecis %13-14, hedef %2,5).
EK2 = "ON_KAYIT_ARDISIK_EK2.md"
EK3 = "ON_KAYIT_ARDISIK_EK3.md"
EK2_DEGISIKLIK = {"ADAY_TABLOSU": {"carpan": 1.701}}
if ek1_onayli(EK2):
    for _t, _d in EK2_DEGISIKLIK.items():
        PLANLAR[_t].update(_d)


def onayli(yol=ON_KAYIT):
    from arastirma_defteri import durum_onay_tarihi
    return durum_onay_tarihi(yol) is not None


def plan_sinirlari(test):
    if test not in _SINIR:
        p = PLANLAR[test]
        _SINIR[test] = [round(b * p.get("carpan", 1.0), 3) for b in sinirlar([x / p["N"] for x in p["bakislar"]], p["alfa"])]
    return _SINIR[test]


def test_karari(test, z, n, ek_kosul=True):
    """Resmi bakista grup-ardisik durum. ek_kosul: testin erken gecis icin gereken diger kosullari (ör. plasebo) saglandi mi.
    Donus sozlugu her zaman 'onayli' alanini tasir; onaysizken yalniz bilgi."""
    p = PLANLAR[test]
    sinir = plan_sinirlari(test)
    out = {"test": test, "n": n, "N": p["N"], "birim": p["birim"], "onayli": onayli(), "z": None if z is None else round(z, 2)}
    sonraki = [b for b in p["bakislar"] if b >= n]
    if sonraki:
        k = p["bakislar"].index(sonraki[0])
        out["sonraki_bakis_n"], out["sonraki_esik"] = sonraki[0], sinir[k]
    if z is None:
        out["durum"] = "VERI_YOK"
        return out
    if n < p["bakislar"][0]:
        out["durum"] = f"ILK_BAKIS_BEKLENIYOR ({n}/{p['bakislar'][0]})"
        out["kosullu_guc"] = round(kosullu_guc(z, n / p["N"], sinir[-1], tasarim_drift(p["alfa"])), 3) if n > 0 else None
        return out
    r = karar(z, n, p["N"], p["bakislar"], p["alfa"], sinir=sinir, futility_cp=0.10 if p.get("beyhude", True) else -1.0)
    if r["durum"] == "RESMI_BAKIS_DEGIL":
        r["kosullu_guc"] = round(kosullu_guc(z, n / p["N"], sinir[-1], tasarim_drift(p["alfa"])), 3)
    if r["durum"] in ("ERKEN_GECTI", "SON_GECTI") and not ek_kosul:
        r["durum"] = "DEVAM" if r["durum"] == "ERKEN_GECTI" else "SON_GECMEDI"
        r["not"] = "z sinirin ustunde ama ek kosul (plasebo/ortalama/getiri/dusus) saglanmadi"
    out.update(r)
    return out


# ---------------------------------------------------------------------------------------------------------------------------
# 16.12.2026 (paket152; dis inceleme): RESMI BAKIS KAYDI. Hukum her calismada yeniden hesaplaniyordu; ilk resmi hukmu sabitleyen kayit
# yoktu ve is akisi planlanan n'yi atlarsa (ör. 14 -> 16 olculen gun) o resmi bakis 'RESMI_BAKIS_DEGIL' olup kayboluyordu.
# Kural: (1) ON_KAYIT_ARDISIK onayliyken her resmi bakis data/ardisik/<TEST>.jsonl dosyasina YALNIZ EKLEME ile bir kez yazilir
#   (bakis_n, veri kesimi, girdi parmak izi, z, esik, ek kosul, durum). (2) Ilk SONLANDIRAN hukum (ERKEN_GECTI, BEYHUDE, SON_GECTI,
#   SON_GECMEDI) sabittir; sonraki calismalar ayni hukmu dondurur, guncel z yalniz bilgi olarak eklenir. (3) Atlanan bakis ilk n gozlemle
#   yeniden kurulur (z_fn verilmisse). Ek kosul onek uzerinde hesaplanamiyorsa (ör. plasebo) SAGLANMADI sayilir: erken gecis verilmez,
#   beyhudelik (yalniz z'ye bagli) verilebilir. Bu temkinli secim yanlis pozitifi artirmaz.
import hashlib
import json as _json
import os as _os

KAYIT_KOK = "data/ardisik"
SONLANDIRAN = ("ERKEN_GECTI", "BEYHUDE", "SON_GECTI", "SON_GECMEDI")


def parmak_izi(gozlem):
    def _n(x):
        try:
            return None if x is None else round(float(x), 6)
        except (TypeError, ValueError):
            return str(x)
    return hashlib.sha256(_json.dumps([_n(x) for x in gozlem], default=str).encode()).hexdigest()[:16]


def kayit_yolu(test, kok=None):
    return _os.path.join(kok or KAYIT_KOK, f"{test}.jsonl")


def kayit_oku(test, kol=None, kok=None):
    yol = kayit_yolu(test, kok)
    if not _os.path.exists(yol):
        return []
    out = []
    for satir in open(yol, encoding="utf-8"):
        if satir.strip():
            r = _json.loads(satir)
            if r.get("kol") == kol:
                out.append(r)
    return out


def _kayit_ekle(test, rec, kok=None):
    _os.makedirs(kok or KAYIT_KOK, exist_ok=True)
    with open(kayit_yolu(test, kok), "a", encoding="utf-8") as f:
        f.write(_json.dumps(rec, ensure_ascii=False) + "\n")


def kayitli_karar(test, z, n, ek_kosul=True, kol=None, gozlem=None, z_fn=None, ek_fn=None, veri_kesimi=None, kok=None,
                  onay=None, simdi=None, tarihler=None):
    """test_karari + resmi bakis kaydi. gozlem: sirali gozlem listesi (parmak izi ve onek icin; len(gozlem) >= n olmali);
    z_fn(onek) -> z; ek_fn(onek) -> bool|None (None = hesaplanamadi -> saglanmadi). tarihler: gozlemlerin tarihleri (bakisin veri kesimi
    tarihler[b-1] olur; verilmezse veri_kesimi). Donus test_karari sozlugu + 'kayit' alanlari."""
    import datetime as _dt
    out = test_karari(test, z, n, ek_kosul)
    if onay is not None:
        out["onayli"] = onay
    out["kol"] = kol
    if not out.get("onayli"):
        return out
    p = PLANLAR[test]
    sinir = plan_sinirlari(test)
    gecmis = kayit_oku(test, kol, kok)
    sabit = next((r for r in gecmis if r["durum"] in SONLANDIRAN), None)
    yazilan = {r["bakis_n"] for r in gecmis}
    zaman = (simdi or _dt.datetime.now(_dt.timezone.utc)).strftime("%Y-%m-%dT%H:%M")
    yeni = []
    for b in p["bakislar"]:
        if sabit or b > n or b in yazilan:
            continue
        if b == n:
            zb, ekb, kaynak, ek_not = z, ek_kosul, "canli", None
            onek = gozlem[:b] if gozlem is not None and len(gozlem) >= b else None
        else:
            onek = gozlem[:b] if gozlem is not None and len(gozlem) >= b else None
            if onek is None or z_fn is None:
                rec = {"test": test, "kol": kol, "bakis_n": b, "durum": "KACIRILDI_YENIDEN_KURULAMADI", "kayit_utc": zaman,
                       "veri_kesimi": str(tarihler[b - 1]) if tarihler is not None and len(tarihler) >= b else veri_kesimi}
                _kayit_ekle(test, rec, kok)
                yeni.append(rec)
                continue
            zb = z_fn(onek)
            e = ek_fn(onek) if ek_fn else None
            ekb, ek_not = bool(e), (None if e is not None else "ek kosul onekte hesaplanamadi -> saglanmadi sayildi")
            kaynak = "yeniden_kuruldu"
        r = (karar(zb, b, p["N"], p["bakislar"], p["alfa"], sinir=sinir, futility_cp=0.10 if p.get("beyhude", True) else -1.0)
             if zb is not None else {"durum": "VERI_YOK"})
        if r["durum"] in ("ERKEN_GECTI", "SON_GECTI") and not ekb:
            r["durum"] = "DEVAM" if r["durum"] == "ERKEN_GECTI" else "SON_GECMEDI"
        rec = {"test": test, "kol": kol, "bakis_n": b, "bakis_no": p["bakislar"].index(b) + 1, "N": p["N"],
               "z": None if zb is None else round(float(zb), 3), "esik": r.get("esik"), "kosullu_guc": r.get("kosullu_guc"),
               "ek_kosul": ekb, "ek_not": ek_not, "durum": r["durum"], "kaynak": kaynak, "kayit_utc": zaman,
               "veri_kesimi": str(tarihler[b - 1]) if tarihler is not None and len(tarihler) >= b else veri_kesimi,
               "parmak_izi": parmak_izi(onek) if onek is not None else None}
        _kayit_ekle(test, rec, kok)
        yeni.append(rec)
        yazilan.add(b)
        if rec["durum"] in SONLANDIRAN:
            sabit = rec
    out["resmi_bakislar"] = len(gecmis) + len(yeni)
    out["yeni_kayit"] = [r["bakis_n"] for r in yeni]
    if sabit:
        guncel = {k: out.get(k) for k in ("durum", "z", "n")}
        out.update({"durum": sabit["durum"], "sabit": True, "sabit_bakis_n": sabit["bakis_n"], "sabit_kayit_utc": sabit["kayit_utc"],
                    "guncel_bilgi": guncel, "esik": sabit.get("esik")})
    return out
