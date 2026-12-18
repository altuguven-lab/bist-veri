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

18.12.2026 (paket178):
- ICERIK OKUMA: ilan bolumu disindaki her basligin metni (htm; pdf icin pypdf) acilir, data/resmi_gazete_icerik.json onbellegine
  yazilir (ayni link bir kez okunur, 30 gunden eski kayit silinir). Metinden: yayimlayan kurum ("...ndan:" satiri), Resmi Gazete
  sayisi, yururluk cumlesi ve oran/tutar/tarih iceren en fazla 6 kisa cumle (alinti). Mevzuat metinleri FSEK md.31 kapsaminda
  korunmaz; yine de yalniz kisa alinti saklanir, tam metin degil.
- ONEMLI genisledi: baslik eslesmesi (banka/ucret/finansal tuketici/kredi/sigorta/odeme/enerji/ithalat ...) YA DA yayimlayan
  kurum eslesmesi (TCMB, BDDK, SPK, Hazine ve Maliye/GIB, TMSF, EPDK, Ticaret Bakanligi, Rekabet Kurumu ...). 18.12'de TCMB'nin
  iki banka ucreti tebligi (2026/15, 2026/16) eski filtreye takilmamisti.
- SAYI: fihristte gecmiyor; once tebliğ sayfasindan okunur, yoksa capa gunden hesaplanir (18.12.2026 = 33464, her takvim gunu +1;
  mukerrer ayni sayiyi tasir). Hesaplanan sayi "sayi_kaynagi": "hesaplandi" ile isaretlenir.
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

from tuik_takvim import duz_metin, getir, izinli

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
ONEMLI_EK = re.compile(r"Banka|Finansal T[üu]ketici|[ÜU]cretlere|Kredi|Sigorta|[ÖO]deme Hizmet|Elektronik Para|Kripto|"
                       r"Yat[ıi]r[ıi]m Fon|Varl[ıi]k Fonu|Halka Arz|Menkul|[İI]thalat Rejimi|Antidamping|Damping|G[üu]mr[üu]k Vergi|"
                       r"Devlet Yard[ıi]m|Te[şs]vik|Akaryak[ıi]t|Do[ğg]al ?[Gg]az|Elektrik Piyasas|EPDK|Rekabet|Fiyat [İI]stikrar|"
                       r"Varl[ıi]k Bar[ıi][şs][ıi]|Yap[ıi]land[ıi]rma|Ma[şs]t|Emekli", re.I)
KURUM_ONEMLI = re.compile(r"Merkez Bankas|Bankac[ıi]l[ıi]k D[üu]zenleme|Sermaye Piyasas[ıi] Kurulu|Hazine ve Maliye|Gelir [İI]daresi|"
                          r"Tasarruf Mevduat[ıi]|Enerji Piyasas[ıi]|Ticaret Bakanl|Rekabet Kurumu|Borsa [İI]stanbul|Strateji ve B[üu]t[çc]e|"
                          r"Sanayi ve Teknoloji Bakanl|Enerji ve Tabii Kaynaklar", re.I)
ICERIK = "data/resmi_gazete_icerik.json"
ICERIK_LIMIT = 60                                                       # calisma basina en fazla yeni metin okumasi
ICERIK_SURE = 300                                                       # sn; adim zaman asimi 8 dk, fihrist okumasina pay birakir
SAYI_CAPA = (dt.date(2026, 12, 18), 33464)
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
        out.append({"baslik": metin[:300], "link": link, "bolum": bolum, "onemli": onemli_mi(metin)})
    return (sayi.group(1) if sayi else None), out


def sayi_hesapla(gun):
    """Resmi Gazete her takvim gunu bir sayi; capa 18.12.2026 = 33464 (17.12=33463, 24.11=33440, 18.11=33434 ile tutarli)."""
    return str(SAYI_CAPA[1] + (dt.date.fromisoformat(gun) - SAYI_CAPA[0]).days)


def onemli_mi(baslik, kurum=None):
    if RUTIN.search(baslik or ""):
        return False
    return bool(ONEMLI.search(baslik or "") or ONEMLI_EK.search(baslik or "") or (kurum and KURUM_ONEMLI.search(kurum)))


def pdf_metin(govde):
    try:
        import io
        import pypdf
        return "\n".join((sy.extract_text() or "") for sy in pypdf.PdfReader(io.BytesIO(govde)).pages[:6])
    except Exception:                                                  # noqa: BLE001
        return ""


_DEGER = re.compile(r"%\s?\d|y[üu]zde\s?\d|\d[\d.,]*\s?(?:TL|lira|Türk lirası|milyon|milyar|bin\b)|\d{1,2}/\d{1,2}/\d{4}|"
                    r"\d{1,2}\s(?:Ocak|[ŞS]ubat|Mart|Nisan|May[ıi]s|Haziran|Temmuz|A[ğg]ustos|Eyl[üu]l|Ekim|Kas[ıi]m|Aral[ıi]k)\s\d{4}", re.I)


def icerik_ayikla(metin):
    """Teblig/karar metninden {kurum, sayi, yururluk, alinti[]}. Tam metin saklanmaz."""
    t = re.sub(r"[ \t\xa0]+", " ", metin or "")
    sayi = re.search(r"Say[ıi]\s*:\s*(\d{5})", t)
    kurum = None
    m = re.search(r"\n\s*([A-ZÇĞİÖŞÜ][^\n:]{3,160}?(?:ndan|nden|tan|ten|dan|den))\s*:", t)
    if m:
        kurum = re.sub(r"\s+", " ", m.group(1)).strip()
    duz = re.sub(r"\s+", " ", t)
    yururluk = None
    for c in re.findall(r"[^.]{0,300}y[üu]r[üu]rl[üu][ğg]e\s+gir[^.]{0,200}\.", duz, re.I):
        if "MADDE" in c.upper() or len(c) < 400:
            yururluk = c.strip()[-300:]
    govde = t[m.end():] if m else t                                    # baslik/sayi blogu atlanir
    alinti = []
    for satir in govde.splitlines():
        for c in re.split(r"(?<=[.!?;])\s+(?=[A-ZÇĞİÖŞÜ(\d])", satir.strip()):
            c = c.strip()
            if 15 <= len(c) and _DEGER.search(c) and not re.match(r"(?i)(Sayı|Resmî Gazete|Resmi Gazete)\b", c) and c[:300] not in alinti:
                alinti.append(c[:300])
            if len(alinti) >= 6:
                break
        if len(alinti) >= 6:
            break
    return {"kurum": kurum, "sayi": sayi.group(1) if sayi else None, "yururluk": yururluk, "alinti": alinti}


def icerik_oku(gunler, onbellek, bugun, simdi):
    """Ilan bolumu disindaki basliklarin metnini okur (onbellekte yoksa). Okuma sayisini dondurur."""
    n, bas = 0, time.monotonic()
    for g in gunler:
        for o in g["ogeler"]:
            if o["link"] in onbellek or n >= ICERIK_LIMIT or time.monotonic() - bas > ICERIK_SURE:
                continue
            if re.search(r"[İI]LAN", o.get("bolum") or "", re.I):
                continue
            if not izinli(o["link"]):                                  # gecici olabilir (07:32 robots okunamadi): onbellege yazilmaz
                continue
            try:
                kod, _, tur, govde = getir(o["link"])
                if o["link"].lower().endswith(".pdf") or "pdf" in (tur or "").lower():
                    metin = pdf_metin(govde)
                else:
                    ham = govde.decode("cp1254", "replace") if b"windows-1254" in govde[:3000].lower() else govde.decode("utf-8", "replace")
                    metin = duz_metin(ham)
                k = {"gun": g["gun"], "durum": kod if metin.strip() else "METIN_YOK", "okuma_utc": simdi.strftime("%Y-%m-%dT%H:%M"),
                     **icerik_ayikla(metin)}
            except urllib.error.HTTPError as e:
                k = {"gun": g["gun"], "durum": e.code}
            except Exception as e:                                     # noqa: BLE001
                k = {"gun": g["gun"], "durum": "HATA", "hata": f"{type(e).__name__}: {str(e)[:120]}"}
            n += 1
            if k["durum"] in (200, 404, 410, "METIN_YOK"):              # kalici sonuclar onbellege; HATA/5xx sonraki calismada yeniden
                onbellek[o["link"]] = k
            else:
                o["_gecici"] = k
            time.sleep(1)
    sinir = (bugun - dt.timedelta(days=30)).isoformat()
    for l in [l for l, v in onbellek.items() if (v.get("gun") or "") < sinir]:
        del onbellek[l]
    return n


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
    try:
        onbellek = json.load(open(ICERIK, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        onbellek = {}
    okunan = icerik_oku(gunler, onbellek, bugun, simdi)
    json.dump(onbellek, open(ICERIK, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for g in gunler:                                                   # paket176/178: isaretler guncel kural + kurum + icerikle yeniden
        sayilar = []
        for o in g["ogeler"]:
            ic = onbellek.get(o["link"]) or o.pop("_gecici", None) or {}
            o["kurum"] = ic.get("kurum")
            o["onemli"] = onemli_mi(o["baslik"], ic.get("kurum"))
            o["icerik"] = ({"yururluk": ic.get("yururluk"), "alinti": ic.get("alinti") or [], "durum": ic.get("durum")}
                           if o["onemli"] and ic else None)
            if ic.get("sayi"):
                sayilar.append(ic["sayi"])
        if not g.get("sayi"):
            if sayilar:
                g["sayi"], g["sayi_kaynagi"] = max(set(sayilar), key=sayilar.count), "teblig sayfasi"
            else:
                g["sayi"], g["sayi_kaynagi"] = sayi_hesapla(g["gun"]), "hesaplandi"
        else:
            g.setdefault("sayi_kaynagi", "fihrist")
    out = {"uretim_utc": simdi.strftime("%Y-%m-%dT%H:%M"), "kaynak": "resmigazete.gov.tr gunluk fihrist (birincil, Actions okumasi)",
           "durum": durum, "gunler": gunler,
           "icerik_okunan": okunan,
           "not": "Baslik + yayimlayan kurum + metinden kisa alinti (oran/tutar/tarih ve yururluk cumlesi); tam metin saklanmaz. "
                  "'onemli' = baslik ya da kurum eslesmesi. Salt veri, tavsiye degildir."}
    json.dump(out, open(f"{CIKTI}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Resmi Gazete - piyasa ile ilgili basliklar (son 7 gun; salt veri, tavsiye degildir)", "",
         f"Uretim {out['uretim_utc']} UTC. Kaynak: resmigazete.gov.tr gunluk fihrist (birincil, GitHub Actions okumasi).", ""]
    for g in gunler:
        on = [o for o in g["ogeler"] if o["onemli"]]
        sk = " (hesaplandi)" if g.get("sayi_kaynagi") == "hesaplandi" else ""
        L.append(f"## {g['gun']}{g.get('ek', '')} - sayi {g.get('sayi') or '?'}{sk} ({len(g['ogeler'])} baslik, {len(on)} ilgili) - [fihrist]({g['url']})")
        if not on:
            L.append("- (ilgili baslik yok)")
        for o in on:
            L.append(f"- [{o['baslik'][:200]}]({o['link']})" + (f" — {o['kurum']}" if o.get("kurum") else ""))
            ic = o.get("icerik") or {}
            if ic.get("yururluk"):
                L.append(f"  - Yururluk: {ic['yururluk'][:300]}")
            for a in (ic.get("alinti") or [])[:4]:
                L.append(f"  - {a[:300]}")
            if o.get("icerik") is None or ic.get("durum") not in (200,):
                L.append(f"  - (metin okunamadi: {ic.get('durum') or 'henuz okunmadi'}; baglantiyi acin)")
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
