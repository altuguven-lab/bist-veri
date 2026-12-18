#!/usr/bin/env python3
"""
RESMI GAZETE FIHRIST TAKIBI (18.12.2026, paket175) - SALT VERI, TAVSIYE DEGILDIR.

Neden: Reeskont/avans tebligi (17.12, sayi 33463) ve stopaj surelerine iliskin Cumhurbaskani Kararlari brifinglerde "teyitsiz"
kaldi; brifing ortami resmigazete.gov.tr'yi acamiyor (ROBOTS_UNREACHABLE). GitHub Actions gunluk fihristi okur:
  https://www.resmigazete.gov.tr/eskiler/YYYY/MM/YYYYMMDD.htm  (+ mukerrer: YYYYMMDDM1.htm, M2, M3)
Fihristteki her baslik (metin + baglanti) ayiklanir; piyasa ile ilgili olanlar (TCMB, reeskont, stopaj/tevkifat, vergi, SPK, BDDK,
Borsa, mevduat, Cumhurbaskani Karari ...) ONEMLI isaretlenir. Karar metni kopyalanmaz; yalniz baslik, sayi ve baglanti.
robots.txt'e uyulur (tuik_takvim.izinli). Son 7 gun okunur; gecmis gunler arsivde varsa yeniden istenmez.
Cikti: data/resmi_gazete.json / .md, arsiv data/arsiv/resmi_gazete/YYYY-MM.jsonl
"""
import datetime as dt
import glob
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse

from tuik_takvim import getir, izinli

TR = dt.timezone(dt.timedelta(hours=3))
KOK = "https://www.resmigazete.gov.tr/eskiler/{y}/{a:02d}/{y}{a:02d}{g:02d}{ek}.htm"
CIKTI = "data/resmi_gazete"
ARSIV = "data/arsiv/resmi_gazete"
GUN = 7
ONEMLI = re.compile(r"Merkez Bankas|reeskont|avans|stopaj|tevkifat|vergi|Gelir Vergisi|Kurumlar Vergisi|Sermaye Piyasas|"
                    r"Borsa|BDDK|Bankac[ıi]l[ıi]k|mevduat|kat[ıi]l[ıi]m fon|kambiyo|T[üu]rk Paras[ıi]n[ıi]n K[ıi]ymetini|"
                    r"Cumhurba[şs]kan[ıi] Karar|Hazine|bor[çc]lanma|faiz|kur |d[öo]viz|enflasyon|asgari [üu]cret|"
                    r"Tasarruf Mevduat[ıi] Sigorta|TMSF|SPK|zorunlu kar[şs][ıi]l[ıi]k|kredi kart|[ÖO]TV|[ÖO]zel T[üu]ketim", re.I)
# 18.12 (paket176): her gun yayimlanan rutin baslik ve genel "tebliğ" eslesmesi gurultu uretiyordu
RUTIN = re.compile(r"D[öo]viz Kurlar[ıi] ve Devlet [İI][çc] Bor[çc]lanma Senetlerinin G[üu]nl[üu]k", re.I)


def fihrist_ayikla(ham, url):
    """Fihrist HTML'inden (sayi, [{baslik, link, bolum, onemli}]). Bolum basliklari (YURUTME VE IDARE BOLUMU ...) konumla eslenir."""
    duz = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ham)))   # 18.12 (paket176): sayi etiketler/&nbsp; arasinda
    sayi = re.search(r"Say[ıi]\s*:?\s*(\d{5})", duz, re.I) or re.search(r"Say[ıi]\s*:?\s*(\d{5})", ham, re.I)
    bolumler = [(m.start(), re.sub(r"\s+", " ", m.group(0)).strip())
                for m in re.finditer(r"[A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜ ,.\-–]{3,60}B[ÖO]L[ÜU]M[ÜU]", ham)]
    out, gor = [], set()
    for m in re.finditer(r'(?is)<a\b[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', ham):
        href = html.unescape(m.group(1))
        if not re.search(r"\.(htm|pdf)", href, re.I):
            continue
        metin = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))).strip()
        link = urllib.parse.urljoin(url, href)
        if len(metin) < 8 or link in gor:
            continue
        gor.add(link)
        bolum = next((b for p, b in reversed(bolumler) if p < m.start()), None)
        out.append({"baslik": metin[:300], "link": link, "bolum": bolum, "onemli": bool(ONEMLI.search(metin)) and not RUTIN.search(metin)})
    return (sayi.group(1) if sayi else None), out


def arsiv_gunleri():
    gun = set()
    for y in glob.glob(f"{ARSIV}/*.jsonl"):
        for l in open(y, encoding="utf-8"):
            if l.strip():
                gun.add(json.loads(l)["gun"] + json.loads(l).get("ek", ""))
    return gun


def main():
    simdi = dt.datetime.now(dt.timezone.utc)
    bugun = simdi.astimezone(TR).date()
    os.makedirs(ARSIV, exist_ok=True)
    bilinen = arsiv_gunleri()
    durum, yeni = [], []
    for i in range(GUN):
        d = bugun - dt.timedelta(days=i)
        for ek in ("", "M1", "M2", "M3"):
            anahtar = d.isoformat() + ek
            if anahtar in bilinen and i > 0:                           # bugun her calismada yeniden okunur (mukerrer gec gelebilir)
                continue
            url = KOK.format(y=d.year, a=d.month, g=d.day, ek=ek)
            k = {"gun": d.isoformat(), "ek": ek, "url": url}
            if not izinli(url):
                k["durum"] = "ROBOTS_YASAK_YA_DA_OKUNAMADI"
                durum.append(k)
                break
            try:
                kod, _, _, govde = getir(url)
                ham = govde.decode("utf-8", "replace") if b"charset=windows-1254" not in govde[:3000].lower() else govde.decode("cp1254", "replace")
                sayi, ogeler = fihrist_ayikla(ham, url)
                k.update({"durum": kod, "sayi": sayi, "baslik": len(ogeler), "onemli": sum(o["onemli"] for o in ogeler)})
                if ogeler and anahtar not in bilinen:
                    yeni.append({"gun": d.isoformat(), "ek": ek, "sayi": sayi, "url": url, "ogeler": ogeler,
                                 "okuma_utc": simdi.strftime("%Y-%m-%dT%H:%M")})
                    bilinen.add(anahtar)
            except urllib.error.HTTPError as e:
                k.update({"durum": e.code})
                durum.append(k)
                break                                                  # mukerrer yoksa sonraki ekler denenmez
            except Exception as e:                                     # noqa: BLE001
                k.update({"durum": "HATA", "hata": f"{type(e).__name__}: {str(e)[:120]}"})
                durum.append(k)
                break
            durum.append(k)
            time.sleep(1)
            if not ek and k.get("durum") != 200:
                break
    for y in yeni:
        with open(f"{ARSIV}/{y['gun'][:7]}.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(y, ensure_ascii=False) + "\n")
    # son 7 gunun tamami arsivden (ayni gun+ek icin son okuma)
    son = {}
    sinir = (bugun - dt.timedelta(days=GUN - 1)).isoformat()
    for yol in sorted(glob.glob(f"{ARSIV}/*.jsonl"))[-2:]:
        for l in open(yol, encoding="utf-8"):
            if l.strip():
                r = json.loads(l)
                if r["gun"] >= sinir:
                    son[r["gun"] + r.get("ek", "")] = r
    gunler = [son[k] for k in sorted(son, reverse=True)]
    for g in gunler:                                                   # paket176: arsivdeki eski isaretler guncel kuralla yeniden
        for o in g["ogeler"]:
            o["onemli"] = bool(ONEMLI.search(o["baslik"])) and not RUTIN.search(o["baslik"])
    out = {"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "kaynak": "resmigazete.gov.tr gunluk fihrist (birincil, Actions okumasi)",
           "durum": durum, "gunler": gunler,
           "not": "Yalniz baslik ve baglanti; karar metni kopyalanmaz. 'onemli' = piyasa ile ilgili anahtar kelime eslesmesi. Salt veri, tavsiye degildir."}
    json.dump(out, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Resmi Gazete - piyasa ile ilgili basliklar (son 7 gun; salt veri, tavsiye degildir)", "",
         f"Uretim {out['uretim_utc']} UTC. Kaynak: resmigazete.gov.tr gunluk fihrist (birincil, GitHub Actions okumasi).", ""]
    for g in gunler:
        on = [o for o in g["ogeler"] if o["onemli"]]
        L.append(f"## {g['gun']}{g.get('ek', '')} - sayi {g.get('sayi') or '?'} ({len(g['ogeler'])} baslik, {len(on)} ilgili) - [fihrist]({g['url']})")
        L += [f"- [{o['baslik'][:200]}]({o['link']})" for o in on] or ["- (ilgili baslik yok)"]
        L.append("")
    hata = [d for d in durum if d.get("durum") not in (200, 404)]
    if hata:
        L += ["Okunamayan: " + "; ".join(f"{d['gun']}{d['ek']} {d.get('durum')}" for d in hata), ""]
    L.append("Gozlem amaclidir, tavsiye degildir.")
    open(f"{CIKTI}.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"Resmi Gazete: {len(gunler)} gun, yeni {len(yeni)}; " + ", ".join(f"{d['gun']}{d['ek']}:{d.get('durum')}" for d in durum[:10]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
