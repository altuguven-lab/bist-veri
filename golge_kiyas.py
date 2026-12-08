"""V163.2 (canli) - V163.3 ADAY GOLGE kiyasi (08.12.2026, paket91).

Kurul K2/K3: V163.3 yalniz hata duzeltmesidir (Kural 7 serbest). Canliya alinmadan once golgede
teknik kabul olcutlerini gecmelidir (ON_KAYIT_V163_3_GECIS.md). Bu betik o olcutleri OTOMATIK hesaplar.
Hukum vermez; getiri olcmez (getiri P2/H14'te, surum ayrimli). Yalniz teknik tutarlilik.

Girdi : data/tv_alerts_latest.json + data/arsiv/tv_alerts_*.json  (canli, v163.2)
        data/golge/tv_alerts_golge.json + data/golge/arsiv/tvgolge_*.json (golge, v163.3-golge)
Cikti : data/golge/kiyas.json, data/golge/kiyas.md

Eslestirme anahtari: (sembol, interval, barTime) - ayni 15 dk bar. Iki surum ayni grafik/sembol
listesinde calismalidir; golge yalniz bazi sembollerde aciksa kapsam yalniz o semboller olur.
Olcutler:
  K-a  kapsama       : golgenin sinyal urettigi gun sayisi ve sembol sayisi
  K-b  ortak bar     : iki surumun da sinyal gonderdigi barlarda ayni sinyal seti orani
  K-c  ACIL_CIK/POZ_AZALT : canlida olmayip golgede olan (mandal geri kazanimi) / tersi (kayip)
  K-d  rejim0 vs rejim : golgede karar-bari rejimi ile 1-bar gecikmeli rejim farki (bilgi)
  K-e  alan butunlugu: golge kayitlarinda bar_kapanis_utc, stop0, rejim0, pozsebep0 dolu mu
  K-f  zaman         : bar_kapanis_utc -> zaman_utc gecikmesi (medyan, saniye)
"""
import glob
import json
import os
import statistics
from datetime import datetime, timezone

CANLI = ["data/tv_alerts_latest.json"]
CANLI_DESEN = "data/arsiv/tv_alerts_*.json"
GOLGE = ["data/golge/tv_alerts_golge.json"]
GOLGE_DESEN = "data/golge/arsiv/tvgolge_*.json"
CIKTI = "data/golge"
RISK = ("ACIL_CIK", "POZ_AZALT")
EK_ALANLAR = ("bar_kapanis_utc", "stop0", "rejim0", "pozsebep0")


def _oku(yol):
    try:
        with open(yol, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def kayitlar(yollar, desen, golge):
    """eventId+zaman tekil kayit listesi; golge=True ise yalniz golge semali, False ise golge semasi DISARIDA."""
    gorulen, cikti = set(), []
    for yol in list(yollar) + sorted(glob.glob(desen)):
        d = _oku(yol) or {}
        for k in d.get("sinyal_gecmisi", []) or d.get("sinyaller", []):
            sv = str(k.get("schemaVersion", ""))
            if ("golge" in sv.lower()) != golge:
                continue
            a = (k.get("eventId"), k.get("zaman_utc"))
            if a in gorulen:
                continue
            gorulen.add(a)
            cikti.append(k)
    return cikti


def bar_anahtari(k):
    ev = str(k.get("eventId", ""))
    p = ev.split("|")
    bar = p[3] if len(p) >= 4 else ""
    return (k.get("sembol"), str(k.get("interval")), bar)


def bar_setleri(liste):
    s = {}
    for k in liste:
        s.setdefault(bar_anahtari(k), set()).add(k.get("sinyal"))
    return s


def _t(x):
    try:
        return datetime.fromisoformat(str(x).replace("Z", "+00:00"))
    except ValueError:
        return None


def kiyasla(canli, golge):
    if not golge:
        return {"durum": "GOLGE_VERISI_YOK", "canli_kayit": len(canli), "golge_kayit": 0}
    semboller = {k.get("sembol") for k in golge}
    gunler = sorted({str(k.get("zaman_utc", ""))[:10] for k in golge})
    ilk = gunler[0]
    # kapsam: golgenin acik oldugu semboller ve golgenin ilk gununden itibaren
    canli_k = [k for k in canli if k.get("sembol") in semboller and str(k.get("zaman_utc", ""))[:10] >= ilk]
    C, G = bar_setleri(canli_k), bar_setleri(golge)
    ortak = set(C) & set(G)
    ayni = sum(1 for b in ortak if C[b] == G[b])
    risk = {}
    for s in RISK:
        cb = {b for b, v in C.items() if s in v}
        gb = {b for b, v in G.items() if s in v}
        risk[s] = {"canli": len(cb), "golge": len(gb), "yalniz_golge": len(gb - cb), "yalniz_canli": len(cb - gb)}
    rejim_fark = sum(1 for k in golge if k.get("rejim0") not in (None, "", "NaN") and k.get("rejim0") != k.get("rejim"))
    eksik = {a: sum(1 for k in golge if k.get(a) in (None, "", "NaN")) for a in EK_ALANLAR}
    gecikme = []
    for k in golge:
        b, z = _t(k.get("bar_kapanis_utc")), _t(k.get("zaman_utc"))
        if b and z:
            gecikme.append((z - b).total_seconds())
    return {
        "durum": "OLCULDU",
        "golge_ilk_gun": ilk,
        "golge_gun_sayisi": len(gunler),
        "golge_sembol_sayisi": len(semboller),
        "canli_kayit_kapsamda": len(canli_k),
        "golge_kayit": len(golge),
        "bar_canli": len(C), "bar_golge": len(G), "bar_ortak": len(ortak),
        "ortak_ayni_set_orani": round(ayni / len(ortak), 3) if ortak else None,
        "yalniz_golge_bar": len(set(G) - set(C)), "yalniz_canli_bar": len(set(C) - set(G)),
        "risk": risk,
        "rejim0_farkli": rejim_fark,
        "ek_alan_eksik": eksik,
        "gecikme_medyan_sn": round(statistics.median(gecikme), 1) if gecikme else None,
    }


def md(s):
    if s["durum"] != "OLCULDU":
        return f"# V163.2 - V163.3 golge kiyasi\n\nDurum: {s['durum']} (canli kayit {s.get('canli_kayit')}).\n"
    r = ["# V163.2 - V163.3 golge kiyasi", "",
         "Teknik tutarlilik; getiri ya da hukum degildir. Olcutler: ON_KAYIT_V163_3_GECIS.md.", "",
         f"- Golge: {s['golge_ilk_gun']} itibariyla {s['golge_gun_sayisi']} gun, {s['golge_sembol_sayisi']} sembol, {s['golge_kayit']} kayit",
         f"- Bar: canli {s['bar_canli']}, golge {s['bar_golge']}, ortak {s['bar_ortak']}; ortakta ayni sinyal seti orani {s['ortak_ayni_set_orani']}",
         f"- Yalniz golgede bar {s['yalniz_golge_bar']}, yalniz canlida bar {s['yalniz_canli_bar']}",
         f"- rejim0 != rejim (karar bari vs 1 bar gecikmeli): {s['rejim0_farkli']}",
         f"- Ek alan eksik: {s['ek_alan_eksik']}",
         f"- bar kapanisi -> kayit medyan gecikme: {s['gecikme_medyan_sn']} sn", "",
         "| Risk alarmi | canli | golge | yalniz golge | yalniz canli |", "|---|---|---|---|---|"]
    for k, v in s["risk"].items():
        r.append(f"| {k} | {v['canli']} | {v['golge']} | {v['yalniz_golge']} | {v['yalniz_canli']} |")
    return "\n".join(r) + "\n"


def main(yaz=True):
    s = kiyasla(kayitlar(CANLI, CANLI_DESEN, False), kayitlar(GOLGE, GOLGE_DESEN, True))
    s["uretim_utc"] = datetime.now(timezone.utc).isoformat()
    if yaz:
        os.makedirs(CIKTI, exist_ok=True)
        with open(os.path.join(CIKTI, "kiyas.json"), "w", encoding="utf-8") as f:
            json.dump(s, f, ensure_ascii=False, indent=1)
        with open(os.path.join(CIKTI, "kiyas.md"), "w", encoding="utf-8") as f:
            f.write(md(s))
    print(json.dumps({k: s[k] for k in s if k in ("durum", "golge_kayit", "bar_ortak", "ortak_ayni_set_orani")}, ensure_ascii=False))
    return s


if __name__ == "__main__":
    main()
