"""
KAP IKINCIL BASLIK TAKIBI (17.12.2026, paket164). KAP'a istek ATILMAZ; KAP bildirimlerini yeniden yayimlayan haber kaynaklarindan
yalniz baslik + baglanti. Etiket: "ikincil - KAP'tan teyit edilmeli". Olcum/hukum verisi degildir. Gozlem amaclidir, tavsiye degildir.
Kaynaklar config/kap_ikincil.yml; robots.txt kurali gorus_akisi ile ayni (YASAK/OKUNAMADI -> istek yok).
Cikti: data/kap_ikincil.json / .md (izlenen hisseler isaretli), arsiv data/arsiv/kap_ikincil/YYYY.jsonl (tekrarsiz).
"""
import datetime as dt
import json
import os
import re
import sys

import yaml

import gorus_akisi as ga
from kap_liste import ONEMLI, izlenenler

ARSIV = "data/arsiv/kap_ikincil"
KOD = re.compile(r"\b([A-Z]{4,6}[0-9]?)\b")
DISLA = {"KAP", "BIST", "SPK", "TCMB", "ABD", "USD", "EUR", "TL", "TRY", "HABER", "BORSA", "XU100", "XU030", "AS", "A.S"}


def kodlar(baslik, link, izl):
    adaylar = set(KOD.findall(baslik)) | set(KOD.findall(link.upper().split("KAPHABER/")[-1][:60] if "KAPHABER" in link.upper() else ""))
    return sorted(k for k in adaylar if k not in DISLA and (k in izl or len(k) >= 5))


def main():
    cfg = yaml.safe_load(open("config/kap_ikincil.yml", encoding="utf-8"))
    simdi = dt.datetime.now(dt.timezone.utc)
    izl = izlenenler()
    durum, ogeler = [], []
    for k in cfg["kaynaklar"]:
        kayit, o = ga.kaynak_topla(k, {})
        durum.append(kayit)
        for x in o:
            x["teyit"] = "ikincil - KAP'tan teyit edilmeli"
            x["kodlar"] = kodlar(x["baslik"], x["link"], izl)
            x["izlenen"] = {c: izl[c] for c in x["kodlar"] if c in izl}
            x["onemli"] = bool(ONEMLI.search(x["baslik"]))
        ogeler += o
    yeni = len(ga.arsive_ekle(ogeler, simdi.strftime("%Y-%m-%dT%H:%MZ"), kok=ARSIV))
    os.makedirs("data", exist_ok=True)
    json.dump({"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "kaynaklar": durum, "ogeler": ogeler},
              open("data/kap_ikincil.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# KAP ikincil baslik takibi (ikincil - KAP'tan teyit edilmeli; tavsiye degildir)", "",
         f"Uretim {simdi:%Y-%m-%d %H:%M} UTC. KAP'a istek atilmadi (config/kap_erisim.yml). Yeni arsiv kaydi: {yeni}.", "",
         "| Kaynak | robots | Sayfa | Baslik |", "|---|---|---|---|"]
    L += [f"| {d['ad']} | {d['robots']} | {d['sayfa']} | {d['baslik_sayisi']} |" for d in durum]
    sirali = sorted(ogeler, key=lambda x: (not x["izlenen"], not x["onemli"]))
    L += ["", "| Izlenen | Onemli | Kodlar | Baslik |", "|---|---|---|---|"]
    L += [f"| {', '.join(f'{c} ({v})' for c, v in x['izlenen'].items()) or '-'} | {'●' if x['onemli'] else ''} | {', '.join(x['kodlar']) or '-'} | "
          f"[{x['baslik'][:110]}]({x['link']}) |" for x in sirali[:60]]
    L += ["", "Ikincil kaynaktir: KAP'taki asil bildirimle (elle) teyit edilmeden brifingde kesin bilgi olarak kullanilmaz.",
          "", "Gozlem amaclidir, tavsiye degildir."]
    open("data/kap_ikincil.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("KAP ikincil:", "; ".join(f"{d['ad']} {d['robots']}/{d['sayfa']}/{d['baslik_sayisi']}" for d in durum))
    return 0


if __name__ == "__main__":
    sys.exit(main())
