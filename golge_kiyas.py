"""V163.2 (canli) - V163.3 ADAY GOLGE kiyasi (08.12.2026, paket91).

Kurul K2/K3: V163.3 yalniz hata duzeltmesidir (Kural 7 serbest). Canliya alinmadan once golgede
teknik kabul olcutlerini gecmelidir (ON_KAYIT_V163_3_GECIS.md). Bu betik o olcutleri OTOMATIK hesaplar.
Hukum vermez; getiri olcmez (getiri P2/H14'te, surum ayrimli). Yalniz teknik tutarlilik.

Girdi : data/tv_alerts_latest.json + data/arsiv/tv_alerts_*.json  (canli, v163.2)
        data/golge/tv_alerts_golge.json + data/golge/arsiv/tvgolge_*.json (golge, v163.3-golge)
Cikti : data/golge/kiyas.json, data/golge/kiyas.md

Kapsam (paket92): iki surumun da GUNLUK_OZET gonderdigi (sembol, seans) ciftleri = ortak tam seanslar.
Beklenen semboller canlinin GUNLUK_OZET'inden; golgenin eksik oldugu seanslar ayrica sayilir. Bar anahtari
(sembol, interval, barTime). Kayip olcusu ham alarm farki DEGIL: golge GUNLUK_OZET'teki risk_tel telemetrisi
(T4a) ve Pine'in gonderdigi ile arsive ulasanin farki (T4b). Zaman: kopru kabul (T5a) ve GitHub kalici yazim (T5b).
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
EK_ALANLAR = ("bar_kapanis_utc", "stop0", "rejim0", "pozsebep0", "risk_tel")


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


def seanslar(liste):
    """GUNLUK_OZET olan (sembol, gun) ciftleri: o sembol o seansi sonuna kadar calisti demektir."""
    return {(k.get("sembol"), str(k.get("zaman_utc", ""))[:10]) for k in liste if k.get("sinyal") == "GUNLUK_OZET"}


def _gun(k):
    p = str(k.get("eventId", "")).split("|")
    return (p[3] if len(p) >= 4 else str(k.get("zaman_utc", "")))[:10]


def risk_tel(s):
    """'acil:h/g/k|poz:h/g/k|gercek_kayip:n' -> dict; bozuksa None."""
    try:
        p = dict(x.split(":", 1) for x in str(s).split("|"))
        a, b = [list(map(int, p[t].split("/"))) for t in ("acil", "poz")]
        return {"acil": a, "poz": b, "gercek_kayip": int(p["gercek_kayip"])}
    except (ValueError, KeyError, TypeError):
        return None


def kiyasla(canli, golge, ilk_commit=None):
    """Kapsam = iki tarafin da GUNLUK_OZET gonderdigi (sembol, seans) ciftleri (ortak tam seanslar).
    Beklenen sembol listesi canlinin GUNLUK_OZET'inden gelir; golgenin eksik oldugu seanslar ayrica sayilir."""
    if not golge:
        return {"durum": "GOLGE_VERISI_YOK", "canli_kayit": len(canli), "golge_kayit": 0}
    Sc, Sg = seanslar(canli), seanslar(golge)
    ortak = Sc & Sg
    if not ortak:
        return {"durum": "ORTAK_SEANS_YOK", "canli_kayit": len(canli), "golge_kayit": len(golge),
                "not": "Iki tarafta da GUNLUK_OZET olan (sembol, seans) yok; golge alarmlari kuruldu mu?"}
    ilk_gun = min(g for _, g in Sg)
    beklenen = sorted({s for s, g in Sc if g >= ilk_gun})
    son_ortak = max(g for _, g in ortak)
    # golgenin kurulum gunu (ilk gun) kismi olabilir: eksik sayimi ertesi gunden baslar
    eksik = sorted((s, g) for s, g in Sc if ilk_gun < g <= son_ortak and (s, g) not in Sg)
    sembol_seans = {s: sum(1 for x, _ in ortak if x == s) for s in beklenen}
    ck = [k for k in canli if (k.get("sembol"), _gun(k)) in ortak and k.get("sinyal") != "GUNLUK_OZET"]
    gk_ = [k for k in golge if (k.get("sembol"), _gun(k)) in ortak and k.get("sinyal") != "GUNLUK_OZET"]
    C, G = bar_setleri(ck), bar_setleri(gk_)
    ob = set(C) & set(G)
    ayni = sum(1 for b in ob if C[b] == G[b])
    risk = {}
    for s in RISK:
        cb = {b for b, v in C.items() if s in v}
        gb = {b for b, v in G.items() if s in v}
        risk[s] = {"canli": len(cb), "golge": len(gb), "yalniz_golge": len(gb - cb), "yalniz_canli": len(cb - gb)}
    # T4: telemetri (golge GUNLUK_OZET, seans sonu kumulatif) + teslim (Pine'in gonderdigi vs arsive ulasan)
    tel = {"acil_ham": 0, "acil_gon": 0, "acil_sonen": 0, "poz_ham": 0, "poz_gon": 0, "poz_sonen": 0, "gercek_kayip": 0,
           "telemetrisiz_seans": 0}
    teslim_eksik = []
    for k in golge:
        if k.get("sinyal") != "GUNLUK_OZET" or (k.get("sembol"), _gun(k)) not in ortak:
            continue
        t = risk_tel(k.get("risk_tel"))
        if not t:
            tel["telemetrisiz_seans"] += 1
            continue
        for ad, i in (("acil", 0), ("poz", 1)):
            h, g_, so = t[ad]
            tel[f"{ad}_ham"] += h
            tel[f"{ad}_gon"] += g_
            tel[f"{ad}_sonen"] += so
        tel["gercek_kayip"] += t["gercek_kayip"]
        anahtar = (k.get("sembol"), _gun(k))
        for ad, sinyal in (("acil", "ACIL_CIK"), ("poz", "POZ_AZALT")):
            ulasan = sum(1 for x in gk_ if x.get("sinyal") == sinyal and (x.get("sembol"), _gun(x)) == anahtar)
            if ulasan < t[ad][1]:
                teslim_eksik.append({"sembol": anahtar[0], "gun": anahtar[1], "sinyal": sinyal,
                                     "pine_gonderdi": t[ad][1], "arsive_ulasan": ulasan})
    risk_gecikme = []
    for k in gk_:
        alan = {"ACIL_CIK": "acil_ilk_utc", "POZ_AZALT": "poz_ilk_utc"}.get(k.get("sinyal"))
        a, b = (_t(k.get(alan)), _t(k.get("bar_kapanis_utc"))) if alan else (None, None)
        if a and b:
            risk_gecikme.append((b - a).total_seconds() / 60)
    eksik_alan = {a: sum(1 for k in gk_ if k.get(a) in (None, "", "NaN")) for a in EK_ALANLAR}
    gecikme, kalici = [], []
    for k in gk_:
        b, z = _t(k.get("bar_kapanis_utc")), _t(k.get("zaman_utc"))
        if b and z:
            gecikme.append((z - b).total_seconds())
        c = (ilk_commit or {}).get(k.get("eventId"))
        if c and z:
            kalici.append((c - z).total_seconds())
    med = lambda v: round(statistics.median(v), 1) if v else None  # noqa: E731
    return {
        "durum": "OLCULDU",
        "golge_ilk_gun": ilk_gun, "son_ortak_seans": son_ortak,
        "beklenen_sembol": len(beklenen), "ortak_seans": len(ortak),
        "sembol_basina_ortak_seans_min": min(sembol_seans.values()) if sembol_seans else 0,
        "golge_eksik_seans": len(eksik), "golge_eksik_ornek": [f"{s} {g}" for s, g in eksik[:20]],
        "golge_kayit": len(golge),
        "bar_canli": len(C), "bar_golge": len(G), "bar_ortak": len(ob),
        "ortak_ayni_set_orani": round(ayni / len(ob), 3) if ob else None,
        "yalniz_golge_bar": len(set(G) - set(C)), "yalniz_canli_bar": len(set(C) - set(G)),
        "risk": risk, "telemetri": tel, "teslim_eksik": teslim_eksik,
        "risk_gecikme_dk_medyan": med(risk_gecikme),
        "rejim0_farkli": sum(1 for k in gk_ if k.get("rejim0") not in (None, "", "NaN") and k.get("rejim0") != k.get("rejim")),
        "ek_alan_eksik": eksik_alan,
        "gecikme_medyan_sn": med(gecikme),
        "kalici_yazim_medyan_sn": med(kalici),
    }


def ilk_commitler(yol=GOLGE[0]):
    """{eventId: golge dosyasina ilk girdigi commit zamani} (git gecmisi; Actions'ta fetch-depth 0)."""
    try:
        import sinyal_izleme
        eski = sinyal_izleme.YOL
        sinyal_izleme.YOL = yol
        try:
            ilk, _ = sinyal_izleme.ilk_gorulme()
        finally:
            sinyal_izleme.YOL = eski
        return ilk
    except Exception as e:
        print(f"UYARI: git ilk gorulme: {e}")
        return {}


def md(s):
    if s["durum"] != "OLCULDU":
        return f"# V163.2 - V163.3 golge kiyasi\n\nDurum: {s['durum']}. {s.get('not', '')}\n"
    t = s["telemetri"]
    r = ["# V163.2 - V163.3 golge kiyasi", "",
         "Teknik tutarlilik; getiri ya da hukum degildir. Olcutler: GECIS_V163_3.md.",
         "Kapsam: iki surumun da GUNLUK_OZET gonderdigi (sembol, seans) ciftleri.", "",
         f"- Golge ilk gun {s['golge_ilk_gun']}, son ortak seans {s['son_ortak_seans']}",
         f"- Beklenen sembol {s['beklenen_sembol']}, ortak seans {s['ortak_seans']}, sembol basina en az {s['sembol_basina_ortak_seans_min']} (T1)",
         f"- Golgede eksik seans {s['golge_eksik_seans']}: {', '.join(s['golge_eksik_ornek']) or '-'}",
         f"- Bar: canli {s['bar_canli']}, golge {s['bar_golge']}, ortak {s['bar_ortak']}; ayni sinyal seti orani {s['ortak_ayni_set_orani']} (T6, bilgi)",
         f"- Ek alan eksik: {s['ek_alan_eksik']} (T3)",
         f"- Risk telemetrisi: ACIL ham {t['acil_ham']} / gonderilen {t['acil_gon']} / gonderilmeden sonen {t['acil_sonen']}; "
         f"POZ ham {t['poz_ham']} / {t['poz_gon']} / {t['poz_sonen']}; gercek pozisyonda kayip {t['gercek_kayip']} (T4a); telemetrisiz seans {t['telemetrisiz_seans']}",
         f"- Teslim eksigi (Pine gonderdi, arsive ulasmadi): {len(s['teslim_eksik'])} (T4b)",
         f"- Ilk risk barindan alarm barina medyan: {s['risk_gecikme_dk_medyan']} dk",
         f"- Bar kapanisi -> kopru kabul medyan {s['gecikme_medyan_sn']} sn (T5a); kopru -> GitHub kalici yazim medyan {s['kalici_yazim_medyan_sn']} sn (T5b)", "",
         "| Risk alarmi (bilgi) | canli | golge | yalniz golge | yalniz canli |", "|---|---|---|---|---|"]
    for k, v in s["risk"].items():
        r.append(f"| {k} | {v['canli']} | {v['golge']} | {v['yalniz_golge']} | {v['yalniz_canli']} |")
    r += ["", "'Yalniz canli/golge' kosul farkini da icerir (HTF duzeltmesi, mandal); kayip olcusu degildir. Kayip T4a/T4b'dir."]
    return "\n".join(r) + "\n"


def main(yaz=True):
    s = kiyasla(kayitlar(CANLI, CANLI_DESEN, False), kayitlar(GOLGE, GOLGE_DESEN, True), ilk_commitler())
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
