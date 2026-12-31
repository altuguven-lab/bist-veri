#!/usr/bin/env python3
"""
SENARYO ESIK KONTROLU (10.12.2026) - SALT OLCUM, TAVSIYE DEGILDIR.

config/senaryo_esikleri.yml'deki erken uyari esiklerini depodaki son veriyle karsilastirir.
Girdi: data/endeks_intraday.json (Brent, ABD 10Y, DXY, VIX, S&P vadeli, ons altin; yfinance, gecikmeli)
       data/makro_akim_reel.json (TCMB EVDS: PKA beklentileri, yabanci DIBS akimi)
Cikti: data/senaryo_esik_durumu.json, data/senaryo_esik_durumu.md
Ag erisimi yok; yalniz depodaki dosyalari okur. Eksik seri hata degil, "veri yok" olarak raporlanir.
Esik asimi islem karari degildir; senaryo kartina not dusulmesi icin isarettir. Olasilik verilmez.

--issue: yalniz KIRMIZI seviyede TETIK olan esikler icin GitHub issue acar (etiket risk-esigi).
  Ayni esik icin acik issue varsa yenisi acilmaz (portfoy_risk_kontrol.py ile ayni mekanizma).
  Sari esikler ve YAKIN durumlari yalniz raporda gorunur (alarm yukunu sinirlamak icin).
  GITHUB_TOKEN yoksa issue adimi sessizce atlanir.
"""
import datetime as dt
import json
import os
import sys
import urllib.request

import yaml

TOKEN = os.environ.get("GITHUB_TOKEN")
REPO = os.environ.get("GITHUB_REPOSITORY", "altuguven-lab/bist-veri")
ISSUE_ETIKET = "risk-esigi"
ISSUE_ON_EK = "🔴 SENARYO ESIGI"

KOK = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(KOK, "config", "senaryo_esikleri.yml")
ENDEKS = os.path.join(KOK, "data", "endeks_intraday.json")
EVDS = os.path.join(KOK, "data", "makro_akim_reel.json")
CIKTI_JSON = os.path.join(KOK, "data", "senaryo_esik_durumu.json")
CIKTI_MD = os.path.join(KOK, "data", "senaryo_esik_durumu.md")
YAKIN_PAY = 0.02  # esige %2'den yakinsa "yakin" bayragi


def _oku(yol):
    try:
        with open(yol, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def _bugun():
    return dt.datetime.now(dt.timezone.utc).date()


def deger_bul(esik, endeks, evds):
    """(deger, tarih, ek_bilgi) dondurur; veri yoksa (None, None, neden)."""
    k, seri = esik["kaynak"], esik["seri"]
    if k == "endeks":
        g = ((endeks or {}).get("gostergeler") or {}).get(seri) or {}
        if g.get("son") is None:
            # 31.12 (paket220): seri bu okumada yoksa son bilinen gun sonu degeri TARIHIYLE kullanilir (en fazla 5 gun eski)
            gs = ((endeks or {}).get("gun_sonlari_yedek") or {}).get(seri) or {}
            t = max(gs, default=None)
            if t and (_bugun() - dt.date.fromisoformat(t)).days <= 5:
                return float(gs[t]), t, "son bilinen deger; seri guncellenmiyor"
            return None, None, "endeks serisi yok"
        return float(g["son"]), g.get("onceki_kapanis_tarihi") or g.get("bar_zamani"), None
    s = (((evds or {}).get("seriler") or {}).get(seri) or {}).get("gozlem") or []
    if not s:
        return None, None, "EVDS serisi yok"
    if k == "evds":
        return float(s[-1]["deger"]), s[-1]["tarih"], None
    if k == "evds_ardisik_negatif":
        n = int(esik.get("hafta", 4))
        son = [x for x in s if x.get("deger") is not None][-n:]
        if len(son) < n:
            return None, None, f"{n} haftalik gozlem yok"
        # deger = ardisik negatif hafta sayisi (sondan geriye)
        ardisik = 0
        for x in reversed(s):
            if x.get("deger") is None or float(x["deger"]) >= 0:
                break
            ardisik += 1
        return float(ardisik), son[-1]["tarih"], f"son {n} hafta: " + ", ".join(f"{float(x['deger']):.0f}" for x in son)
    return None, None, f"bilinmeyen kaynak: {k}"


def degerlendir(esik, deger):
    if esik["kaynak"] == "evds_ardisik_negatif":
        n = int(esik.get("hafta", 4))
        return deger >= n, False
    e = float(esik["esik"])
    if esik["yon"] == "ust":
        tetik = deger >= e
    else:
        tetik = deger <= e
    yakin = (not tetik) and abs(deger - e) <= abs(e) * YAKIN_PAY
    return tetik, yakin


def kontrol(cfg, endeks, evds):
    satirlar = []
    for es in cfg["esikler"]:
        deger, tarih, bilgi = deger_bul(es, endeks, evds)
        if deger is None:
            durum, tetik, yakin = "veri yok", False, False
        else:
            tetik, yakin = degerlendir(es, deger)
            durum = "TETIK" if tetik else ("YAKIN" if yakin else "normal")
        satirlar.append({
            "id": es["id"], "senaryo": es["senaryo"], "seri": es["seri"], "seviye": es["seviye"],
            "yon": es.get("yon"), "esik": es.get("esik", es.get("hafta")), "deger": deger, "tarih": tarih,
            "durum": durum, "bilgi": bilgi, "gerekce": es.get("gerekce", ""),
        })
    return satirlar


def md_yaz(cfg, satirlar, uretim):
    ad = {k: v["ad"] for k, v in cfg["senaryolar"].items()}
    tetik = [s for s in satirlar if s["durum"] == "TETIK"]
    yakin = [s for s in satirlar if s["durum"] == "YAKIN"]
    L = ["# Senaryo erken uyari esikleri", "",
         f"Uretim: {uretim} UTC. Esikler: `config/senaryo_esikleri.yml` (10.12.2026, kurum gorunumleri v3).",
         "Salt olcum; esik asimi islem karari degildir, senaryo kartina not icin isarettir. Olasilik verilmez.", ""]
    L.append(f"**Ozet:** {len(tetik)} tetik, {len(yakin)} yakin (esige <%{int(YAKIN_PAY*100)}).")
    for s in tetik:
        L.append(f"- TETIK ({s['seviye']}): {ad.get(s['senaryo'], s['senaryo'])} - {s['seri']} {s['deger']} (esik {s['esik']})")
    for s in yakin:
        L.append(f"- YAKIN: {ad.get(s['senaryo'], s['senaryo'])} - {s['seri']} {s['deger']} (esik {s['esik']})")
    L += ["", "| Senaryo | Gosterge | Kosul | Son deger (tarih) | Seviye | Durum | Gerekce |", "|---|---|---|---|---|---|---|"]
    for s in satirlar:
        if s["yon"] == "ust":
            kosul = f">= {s['esik']}"
        elif s["yon"] == "alt":
            kosul = f"<= {s['esik']}"
        else:
            kosul = f"{s['esik']} hafta ust uste < 0"
        d = "-" if s["deger"] is None else f"{s['deger']:g}"
        if s["bilgi"]:
            d += f" [{s['bilgi']}]"
        L.append(f"| {ad.get(s['senaryo'], s['senaryo'])} | {s['seri']} | {kosul} | {d} ({s['tarih'] or '-'}) | "
                 f"{s['seviye']} | {s['durum']} | {s['gerekce']} |")
    L += ["", "Gozlem amaclidir, tavsiye degildir.", ""]
    return "\n".join(L)


def github_api(yol, method="GET", veri=None):
    """portfoy_risk_kontrol.py / saglik_kontrol.py ile ayni mekanizma."""
    if not TOKEN:
        return None
    req = urllib.request.Request(
        f"https://api.github.com{yol}", method=method,
        headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json",
                 "User-Agent": "bist-senaryo-esigi"},
        data=json.dumps(veri).encode() if veri else None,
    )
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except Exception as e:  # ag/izin hatasi raporu bozmasin
        print(f"UYARI: GitHub API {yol} -> {e}", file=sys.stderr)
        return None


def issue_basligi(s):
    return f"{ISSUE_ON_EK}: {s['id']} - {s['seri']} {s['deger']:g} (esik {s['esik']})"


def issue_adaylari(satirlar):
    """Issue acilacak satirlar: yalniz kirmizi seviyede TETIK."""
    return [s for s in satirlar if s["durum"] == "TETIK" and s["seviye"] == "kirmizi"]


def issue_ac(cfg, satirlar):
    adaylar = issue_adaylari(satirlar)
    if not adaylar:
        print("Issue: kirmizi tetik yok")
        return
    if not TOKEN:
        print("Issue: GITHUB_TOKEN yok, atlandi")
        return
    acik = github_api(f"/repos/{REPO}/issues?state=open&labels={ISSUE_ETIKET}&per_page=100") or []
    acik_basliklar = [i.get("title", "") for i in acik]
    ad = {k: v["ad"] for k, v in cfg["senaryolar"].items()}
    for s in adaylar:
        on_ek = f"{ISSUE_ON_EK}: {s['id']} - "
        if any(b.startswith(on_ek) for b in acik_basliklar):
            print(f"Issue atlandi (acik var): {s['id']}")
            continue
        govde = (f"**Senaryo:** {ad.get(s['senaryo'], s['senaryo'])}\n\n"
                 f"**Gosterge:** {s['seri']} = {s['deger']:g} ({s['tarih']}), esik {s['esik']} ({s['yon']})\n\n"
                 f"**Gerekce:** {s['gerekce']}\n\n"
                 "Ayrinti: `data/senaryo_esik_durumu.md`. Esikler: `config/senaryo_esikleri.yml`.\n\n"
                 "Senaryo kartina not dusulmesi ve komite gundemi icin isarettir; islem karari degildir. "
                 "Gosterge esigin altina donunce issue elle kapatilir.\n\nSalt olcum, tavsiye degildir.")
        r = github_api(f"/repos/{REPO}/issues", "POST",
                       {"title": issue_basligi(s), "body": govde, "labels": [ISSUE_ETIKET]})
        print(f"ISSUE ACILDI: {s['id']}" if r else f"ISSUE ACILAMADI: {s['id']}")


def main():
    with open(CONFIG, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    endeks, evds = _oku(ENDEKS), _oku(EVDS)
    if endeks is None and evds is None:
        print("HATA: girdi dosyalari okunamadi; mevcut cikti korunuyor")
        sys.exit(1)
    uretim = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
    satirlar = kontrol(cfg, endeks, evds)
    with open(CIKTI_JSON, "w", encoding="utf-8") as f:
        json.dump({"uretim_utc": uretim, "kaynak_config": "config/senaryo_esikleri.yml",
                   "esikler": satirlar, "not": "Salt olcum, tavsiye degildir."}, f, ensure_ascii=False, indent=1)
    with open(CIKTI_MD, "w", encoding="utf-8") as f:
        f.write(md_yaz(cfg, satirlar, uretim))
    for s in satirlar:
        print(f"{s['durum']:8} {s['id']:14} {s['deger']} (esik {s['esik']})")
    if "--issue" in sys.argv[1:]:
        issue_ac(cfg, satirlar)


if __name__ == "__main__":
    main()
