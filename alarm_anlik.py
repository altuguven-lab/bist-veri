#!/usr/bin/env python3
"""
ALARM -> SIMDI (21.12.2026, paket190, C3). SALT OLCUM/BILGI; sinyal, hukum ya da tavsiye uretmez. Olcume (ON_KAYIT) girmez.
Bugunun canli Pine giris alarmlari (aday_tablosu.GIRIS_TUR + AL karari) ve risk alarmlari icin: alarm saati ve fiyati,
alarm anindaki gun ici degisim, son 15 dk bar fiyati ve alarmdan bu yana degisim. Ayrica son aday tablosunun ARASTIR/IZLE
hisselerinin gun ici degisimi (kapsam disi adaylar fetch_bist ile eklenir). Fiyat: Yahoo 15 dk, birkac dakika gecikmeli (◐).
Cikti: data/alarm_anlik.json / .md. Gozlem amaclidir, tavsiye degildir.
"""
import datetime as dt
import glob
import gzip
import json
import os
import sys

import aday_tablosu as A

TR = dt.timezone(dt.timedelta(hours=3))
CIKTI = "data/alarm_anlik"


def oku(y):
    try:
        return json.load(open(y, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return None


def onceki_kapanis(gun, kok="data/arsiv/gunluk"):
    """gun'den onceki en son arsiv gununun kapanislari: (tarih, {kod: kapanis})."""
    for f in sorted(glob.glob(f"{kok}/*/*/*.json.gz"), reverse=True):
        try:
            d = json.load(gzip.open(f))
        except Exception:                                              # noqa: BLE001
            continue
        if d.get("tarih", "9") < gun:
            return d["tarih"], {k: float(v[3]) for k, v in d["veri"].items() if v and v[3]}
    return None, {}


def kur(gun, canli, intraday, pc, aday):
    seri = intraday.get("seriler") or {}
    son = {k: v[-1]["k"] for k, v in seri.items() if v}
    son_bar = max((v[-1]["t"] for v in seri.values() if v), default=None)
    alarmlar, gor = [], set()
    for x in sorted(canli, key=lambda x: x.get("zaman_utc", "")):
        tur = x.get("sinyal")
        giris = tur in A.GIRIS_TUR and x.get("karar") in A.AL_KARAR
        risk = tur in A.RISK
        if not (giris or risk):
            continue
        k = x.get("sembol")
        anahtar = (k, "giris" if giris else "risk")
        if anahtar in gor:                                             # sembol basina ilk giris ve ilk risk alarmi
            continue
        gor.add(anahtar)
        try:
            f = float(x.get("fiyat"))
        except (TypeError, ValueError):
            f = None
        z = dt.datetime.fromisoformat(x["zaman_utc"].replace("Z", "+00:00")).astimezone(TR)
        r = {"saat_tr": z.strftime("%H:%M"), "kod": k, "sinyal": tur, "karar": x.get("karar"), "tip": anahtar[1], "alarm_fiyat": f,
             "alarmda_gun_ici_pct": round((f / pc[k] - 1) * 100, 2) if f and pc.get(k) else None,
             "son": son.get(k), "alarmdan_pct": round((son[k] / f - 1) * 100, 2) if f and son.get(k) else None}
        alarmlar.append(r)
    adaylar = []
    for durum in ("arastir", "izle"):
        for k in (aday or {}).get(durum) or []:
            adaylar.append({"kod": k, "durum": durum.upper(), "aday_gunu": aday.get("gun"),
                            "gun_ici_pct": round((son[k] / pc[k] - 1) * 100, 2) if son.get(k) and pc.get(k) else None})
    return {"gun": gun, "son_bar": son_bar, "fiyat_guncelleme_utc": intraday.get("guncelleme_zamani_utc"), "alarmlar": alarmlar, "adaylar": adaylar}


def md(o):
    L = [f"# Alarm → şimdi ({o['gun']}; bilgi, ölçüme girmez, KANIT YOK)", "",
         f"Son 15 dk bar {o.get('son_bar') or '-'} · fiyat Yahoo, birkaç dakika gecikmeli (◐) · önceki kapanış {o.get('onceki_kapanis_gunu') or '-'}. "
         "Gözlem amaçlıdır, tavsiye değildir.", "",
         "| Saat | Hisse | Alarm | Karar | Alarm fiyatı | Alarmda gün içi | Son | Alarmdan bu yana |", "|---|---|---|---|---|---|---|---|"]
    for r in o["alarmlar"]:
        L.append(f"| {r['saat_tr']} | {r['kod']} | {r['sinyal']} ({r['tip']}) | {r['karar'] or '-'} | {r['alarm_fiyat'] or '-'} | "
                 f"{'-' if r['alarmda_gun_ici_pct'] is None else '%{:+.2f}'.format(r['alarmda_gun_ici_pct'])} | {r['son'] or '-'} | "
                 f"{'-' if r['alarmdan_pct'] is None else '%{:+.2f}'.format(r['alarmdan_pct'])} |")
    if not o["alarmlar"]:
        L.append("| - | (bugün giriş/risk alarmı yok) | | | | | | |")
    if o["adaylar"]:
        L += ["", f"Aday tablosu ({o['adaylar'][0]['aday_gunu']} kararı) bugün: " + " · ".join(
            f"{a['kod']} ({a['durum']}) " + ("-" if a["gun_ici_pct"] is None else f"%{a['gun_ici_pct']:+.2f}") for a in o["adaylar"])]
    return "\n".join(L) + "\n"


def main():
    gun = dt.datetime.now(TR).date().isoformat()
    canli, _ = A.canli_kayitlar(gun)
    intraday = oku("data/bist_intraday.json") or {}
    pg, pc = onceki_kapanis(gun)
    aday_yol = sorted(glob.glob("data/aday_tablosu/gunluk/*.json"))
    aday = oku(aday_yol[-1]) if aday_yol else None
    o = kur(gun, canli, intraday, pc, aday)
    o["onceki_kapanis_gunu"] = pg
    os.makedirs("data", exist_ok=True)
    json.dump(o, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(f"{CIKTI}.md", "w", encoding="utf-8").write(md(o))
    print(f"Alarm anlik: {len(o['alarmlar'])} alarm, {len(o['adaylar'])} aday")
    return 0


if __name__ == "__main__":
    sys.exit(main())
