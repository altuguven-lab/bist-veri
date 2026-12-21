#!/usr/bin/env python3
"""
ACILIS BOSLUGU KAYDI (21.12.2026, paket190, C2). SALT OLCUM/BILGI; sinyal, hukum ya da tavsiye uretmez.
Soru: 15 dk Pine alarmlarinin goremedigi hareketler ne kadar? Her islem gunu BIST 100 uyelerinde (o ceyregin uyeligi)
|acilis / onceki kapanis - 1| >= %3 olan hisseler kaydedilir: bosluk, acilistan kapanisa gun ici getiri, hisse Pine
evreninde mi (config/universe.yml, BUGUNKU surum - gecmis gunler icin yaklasik), o gun ilk giris alarmi ve saati, 10:30 TR
oncesi alarm var mi, onceki gunun aday tablosundaki durumu. Fiyat: depo gunluk arsivi (yfinance, duzeltmesiz). Bedelsiz/bolunme
gunleri bosluk gibi gorunebilir; |bosluk| >= %25 satirlari "olasi sermaye islemi" diye isaretlenir ve ozet sayima girmez.
Cikti: data/acilis_boslugu.json / .md (her calismada son 60 islem gunu yeniden hesaplanir). Gozlem amaclidir, tavsiye degildir.
"""
import datetime as dt
import json
import os
import sys

import aday_tablosu as A

ESIK, SERMAYE, GUN_SAYISI = 3.0, 25.0, 60
TR = dt.timezone(dt.timedelta(hours=3))


def oku(y):
    try:
        return json.load(open(y, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return None


def pine_evreni():
    try:
        from universe import yukle_evren
        return set(yukle_evren()[0])
    except Exception:                                                  # noqa: BLE001
        return set()


def gun_alarmlari(gun):
    kayit, _ = A.canli_kayitlar(gun)
    out = {}
    for x in sorted(kayit, key=lambda x: x.get("zaman_utc", "")):
        if x.get("sinyal") in A.GIRIS_TUR and x.get("karar") in A.AL_KARAR and x.get("sembol") not in out:
            z = dt.datetime.fromisoformat(x["zaman_utc"].replace("Z", "+00:00")).astimezone(TR)
            out[x["sembol"]] = {"saat_tr": z.strftime("%H:%M"), "sinyal": x["sinyal"], "fiyat": x.get("fiyat")}
    return out, len(kayit)


def hesapla(seri, uyelik, evren, alarm_bul=gun_alarmlari, aday_bul=None, n=GUN_SAYISI):
    gunler = list(seri)
    satirlar, gunluk = [], []
    for i in range(max(1, len(gunler) - n), len(gunler)):
        g, p = gunler[i], gunler[i - 1]
        uyeler = uyelik.get(A.ceyrek(g), {}).get("uyeler", [])
        alarmlar, alarm_kayit = alarm_bul(g)
        aday = aday_bul(p) if aday_bul else None
        durum = {r["kod"]: r["durum"] for r in (aday or {}).get("satirlar", [])}
        say = 0
        for k in uyeler:
            if k not in seri[g] or k not in seri[p] or not seri[g][k][0] or not seri[p][k][1]:
                continue
            ac, kap, pk = seri[g][k][0], seri[g][k][1], seri[p][k][1]
            b = (ac / pk - 1) * 100
            if abs(b) < ESIK:
                continue
            al = alarmlar.get(k)
            satirlar.append({"gun": g, "kod": k, "bosluk_pct": round(b, 2), "gun_ici_pct": round((kap / ac - 1) * 100, 2),
                             "pine_evreni": k in evren, "ilk_giris_alarmi": al,
                             "alarm_1030_oncesi": bool(al and al["saat_tr"] <= "10:30"),
                             "onceki_gun_aday_durumu": durum.get(k), "olasi_sermaye_islemi": abs(b) >= SERMAYE})
            say += 1
        gunluk.append({"gun": g, "bosluk_sayisi": say, "alarm_kaydi": alarm_kayit})
    return satirlar, gunluk


def ozet(satirlar):
    s = [r for r in satirlar if not r["olasi_sermaye_islemi"]]
    yukari = [r for r in s if r["bosluk_pct"] > 0]
    ev = [r for r in yukari if r["pine_evreni"]]
    return {"bosluk": len(s), "yukari": len(yukari), "asagi": len(s) - len(yukari),
            "yukari_pine_evreninde": len(ev), "yukari_pine_disinda": len(yukari) - len(ev),
            "yukari_evrende_ayni_gun_giris_alarmi": sum(1 for r in ev if r["ilk_giris_alarmi"]),
            "yukari_evrende_1030_oncesi_alarm": sum(1 for r in ev if r["alarm_1030_oncesi"]),
            "yukari_onceki_gun_arastir": sum(1 for r in yukari if r["onceki_gun_aday_durumu"] == "ARASTIR"),
            "yukari_onceki_gun_izle": sum(1 for r in yukari if r["onceki_gun_aday_durumu"] == "IZLE"),
            "yukari_ort_bosluk": round(sum(r["bosluk_pct"] for r in yukari) / len(yukari), 2) if yukari else None,
            "yukari_ort_gun_ici": round(sum(r["gun_ici_pct"] for r in yukari) / len(yukari), 2) if yukari else None}


def md(o):
    z = o["ozet"]
    L = ["# Açılış boşluğu kaydı (15 dk alarmın kör noktası; bilgi, ölçüme girmez)", "",
         f"Üretim {o['uretim_utc']} UTC · son {o['gun_sayisi']} işlem günü · eşik |boşluk| ≥ %{ESIK:g} · BIST 100 üyeleri (çeyrek üyeliği). "
         f"Pine evreni bugünkü `config/universe.yml` ({o['pine_evreni_boyu']} hisse; geçmiş günler için yaklaşık). Gözlem amaçlıdır, tavsiye değildir.", "",
         f"- Boşluk: {z['bosluk']} (yukarı {z['yukari']}, aşağı {z['asagi']}); olası sermaye işlemi (|boşluk| ≥ %{SERMAYE:g}) sayılmadı.",
         f"- Yukarı boşlukların {z['yukari_pine_disinda']}'i Pine evreni **dışında** (alarm imkânı yok); evrendeki {z['yukari_pine_evreninde']} boşluğun "
         f"{z['yukari_evrende_ayni_gun_giris_alarmi']}'inde aynı gün giriş alarmı geldi, {z['yukari_evrende_1030_oncesi_alarm']}'inde 10:30'dan önce.",
         f"- Önceki günün aday tablosunda: ARAŞTIR {z['yukari_onceki_gun_arastir']}, İZLE {z['yukari_onceki_gun_izle']}.",
         f"- Yukarı boşluk ortalaması %{z['yukari_ort_bosluk']}, açılıştan kapanışa ortalama %{z['yukari_ort_gun_ici']} (boşluk sonrası devam mı, geri verme mi).", "",
         "## Son 5 günün boşlukları", "", "| Gün | Hisse | Boşluk | Açılış→kapanış | Pine evreni | İlk giriş alarmı | Önceki gün aday |", "|---|---|---|---|---|---|---|"]
    son5 = sorted({r["gun"] for r in o["satirlar"]})[-5:]
    for r in sorted([r for r in o["satirlar"] if r["gun"] in son5], key=lambda r: (r["gun"], -abs(r["bosluk_pct"])), reverse=False):
        al = r["ilk_giris_alarmi"]
        L.append(f"| {r['gun']} | {r['kod']}{' (sermaye işlemi?)' if r['olasi_sermaye_islemi'] else ''} | %{r['bosluk_pct']:+.2f} | %{r['gun_ici_pct']:+.2f} | "
                 f"{'evet' if r['pine_evreni'] else 'hayır'} | {(al['saat_tr'] + ' ' + al['sinyal']) if al else '-'} | {r['onceki_gun_aday_durumu'] or '-'} |")
    return "\n".join(L) + "\n"


def main():
    uyelik = (oku(A.UYELIK) or {}).get("donemler", {})
    seri = A.gunluk_seri(son_n=GUN_SAYISI + 5)
    evren = pine_evreni()
    satirlar, gunluk = hesapla(seri, uyelik, evren, aday_bul=lambda g: oku(f"{A.CIKTI}/gunluk/{g}.json"))
    o = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "gun_sayisi": len(gunluk),
         "pine_evreni_boyu": len(evren), "esik_pct": ESIK, "ozet": ozet(satirlar), "gunluk": gunluk, "satirlar": satirlar}
    json.dump(o, open("data/acilis_boslugu.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open("data/acilis_boslugu.md", "w", encoding="utf-8").write(md(o))
    print(f"Acilis boslugu: {o['ozet']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
