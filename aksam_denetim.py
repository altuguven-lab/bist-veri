#!/usr/bin/env python3
"""AKSAM DENETIMI (betik) - 01.12.2026, paket65.

Neden: 19:47'deki model tabanli "Aksam denetimi" gorevi kaldirildi; mekanik kontroller bu betige tasindi.
Sonuc sabah brifinginde okunur (data/denetim/aksam_denetim.md / .json).

Denetlenen gun: TR saatiyle 19:30'dan sonra calisirsa BUGUN, once calisirsa (GitHub schedule gecikmesi,
gece/sabah yedegi) bir onceki ISLEM GUNU. Boylece gecikmeli kosu yanlis gunu denetlemez.

Yaptiklari (yalniz okur; tek yazdigi kendi cikti dosyalaridir):
 1. Cloudflare zamanli tetikleri: cloudflare/cloudflare_kopru.js ZAMANLI (+ Cuma ZAMANLI_CUMA) tablosundaki her
    (slot, tur) icin, o turu dinleyen workflow'un repository_dispatch calismasi slottan sonraki 10 dk icinde
    basladi mi, sonucu ne (OK / HATA / EKSIK / BEKLIYOR).
 2. Gunun basarisiz calismalari: workflow adi, saat, basarisiz adim (jobs API), baglanti.
 3. Kopru commit'leri (11.12.2026: Pipedream 08.12'den beri devre disi; tek kopru Cloudflare):
    "TV sinyal: CF <n> kayit" (ana hat; islem gununde 0 ise SORUN), "Piyasa gunluk: CF".
    Eski bicim "TV sinyal: <SEMBOL> <TUR>" yalniz bilgi icin sayilir (beklenen 0).
 4. GUNLUK_OZET kapsamasi (data/gunluk_ozet_kapsama.json) ve alarm sayimi (aylik arsiv, eventId tekil).
 5. Portfoy kaydi yasi (data/portfoy.json).
 6. Hazirlik dosyasi (brifing_on_kontrol.py ciktisi, workflow bu betikten once data/denetim/aksam/ altina uretir):
    dosya tazeligi, celiskiler, erisilemeyen kaynaklar.
Ag: yalniz api.github.com (GITHUB_TOKEN ile). Ag yoksa ilgili bolum "okunamadi" yazar, betik dusmez.
Salt veri; yatirim tavsiyesi degildir.
"""
import datetime as dt
import glob
import json
import os
import re
import sys
import urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY", "altuguven-lab/bist-veri")
TR = dt.timezone(dt.timedelta(hours=3))
SIMDI = dt.datetime.now(dt.timezone.utc)
CIKTI = "data/denetim"
PENCERE_DK = 10


def oku(yol):
    try:
        with open(yol, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def tatiller():
    try:
        return set(re.findall(r'date:\s*"?(\d{4}-\d{2}-\d{2})', open("config/market_calendar.yml", encoding="utf-8").read()))
    except Exception:
        return set()


TATIL = tatiller()


def is_gunu(g):
    return g.weekday() < 5 and g.isoformat() not in TATIL


def denetim_gunu():
    yerel = SIMDI.astimezone(TR)
    g = yerel.date()
    if yerel.hour * 60 + yerel.minute < 19 * 60 + 30:
        g -= dt.timedelta(days=1)
    while not is_gunu(g):
        g -= dt.timedelta(days=1)
    return g


def api(yol):
    url = yol if yol.startswith("http") else f"https://api.github.com/repos/{REPO}/{yol}"
    h = {"Accept": "application/vnd.github+json", "User-Agent": "aksam-denetim"}
    if os.environ.get("GITHUB_TOKEN"):
        h["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
        return json.load(r)


def zaman(s):
    try:
        return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except Exception:
        return None


def cf_tablolari():
    """cloudflare_kopru.js icindeki ZAMANLI ve ZAMANLI_CUMA tablolarini {ad: {"SS:DD": [tur,...]}} olarak okur."""
    out = {}
    try:
        js = open("cloudflare/cloudflare_kopru.js", encoding="utf-8").read()
    except Exception:
        return out
    for ad in ("ZAMANLI", "ZAMANLI_CUMA"):
        m = re.search(r"export const %s = \{(.*?)\n\};" % ad, js, re.S)
        if not m:
            continue
        t = {}
        for s, liste in re.findall(r'"(\d\d:\d\d)":\s*\[([^\]]*)\]', m.group(1)):
            t[s] = re.findall(r'"([a-z0-9_]+)"', liste)
        out[ad] = t
    return out


def dinleyenler():
    """repository_dispatch turu -> workflow adlari (name: satiri)."""
    out = {}
    for yol in glob.glob(".github/workflows/*.yml"):
        try:
            y = open(yol, encoding="utf-8").read()
        except Exception:
            continue
        ad = re.search(r"^name:\s*(.+)$", y, re.M)
        ad = ad.group(1).strip().strip('"\'') if ad else os.path.basename(yol)
        m = re.search(r"repository_dispatch:\s*\n\s*types:\s*\[([^\]]*)\]", y)
        if m:
            for tur in re.findall(r"[a-z0-9_]+", m.group(1)):
                out.setdefault(tur, []).append(ad)
    return out


def calismalar(gun):
    bas = dt.datetime.combine(gun, dt.time(0, 0), TR).astimezone(dt.timezone.utc)
    bit = bas + dt.timedelta(days=1)
    L, sayfa = [], 1
    while sayfa <= 10:
        d = api(f"actions/runs?per_page=100&page={sayfa}&created={bas:%Y-%m-%dT%H:%M:%SZ}..{bit:%Y-%m-%dT%H:%M:%SZ}")
        r = d.get("workflow_runs") or []
        L += r
        if len(r) < 100:
            break
        sayfa += 1
    return L


def basarisiz_adim(run_id):
    try:
        for j in api(f"actions/runs/{run_id}/jobs").get("jobs") or []:
            for s in j.get("steps") or []:
                if s.get("conclusion") == "failure":
                    return f"{j.get('name')} / {s.get('name')}"
    except Exception as e:
        return f"adim okunamadi ({type(e).__name__})"
    return None


def kopru_commitleri(gun):
    bas = dt.datetime.combine(gun, dt.time(0, 0), TR)
    bit = bas + dt.timedelta(days=1)
    try:
        cikti = os.popen(f'git log --since="{bas.isoformat()}" --until="{bit.isoformat()}" --format=%s').read().splitlines()
    except Exception:
        return None
    cf = [s for s in cikti if s.startswith("TV sinyal: CF ")]
    pd = [s for s in cikti if s.startswith("TV sinyal: ") and not s.startswith("TV sinyal: CF ")]
    pg = [s for s in cikti if s.startswith("Piyasa gunluk: CF")]
    return {"eski_bicim_tv_sinyal": len(pd), "cloudflare_tv_sinyal": len(cf),
            "cloudflare_kayit": sum(int(m.group(1)) for s in cf for m in [re.search(r"CF (\d+)", s)] if m),
            "piyasa_gunluk_cf": len(pg), "toplam_commit": len(cikti)}


def main():
    gun = denetim_gunu()
    sonuc = {"uretim_utc": SIMDI.isoformat(), "uretim_tr": SIMDI.astimezone(TR).strftime("%Y-%m-%d %H:%M"),
             "denetlenen_gun": gun.isoformat(), "not": "Yalniz okur. Salt veri, tavsiye degildir."}

    # 1-2. Calismalar
    try:
        runs = calismalar(gun)
        sonuc["calisma_sayisi"] = len(runs)
    except Exception as e:
        runs = None
        sonuc["calisma_hatasi"] = f"GitHub API okunamadi: {type(e).__name__}: {e}"

    slotlar = []
    if runs is not None:
        tab = cf_tablolari()
        dinle = dinleyenler()
        beklenen = dict(tab.get("ZAMANLI", {}))
        if gun.weekday() == 4:
            for s, t in tab.get("ZAMANLI_CUMA", {}).items():
                beklenen[s] = beklenen.get(s, []) + t
        rd = [r for r in runs if r.get("event") == "repository_dispatch"]
        for s in sorted(beklenen):
            sh, sm = map(int, s.split(":"))
            slot = dt.datetime.combine(gun, dt.time(sh, sm), dt.timezone.utc)
            for tur in beklenen[s]:
                wf = dinle.get(tur, [])
                k = {"slot_utc": s, "slot_tr": slot.astimezone(TR).strftime("%H:%M"), "tur": tur, "workflow": wf}
                if not wf:
                    k["durum"] = "DINLEYEN_YOK"
                elif slot > SIMDI:
                    k["durum"] = "BEKLIYOR"
                else:
                    eslesen = [r for r in rd if r.get("name") in wf and zaman(r.get("created_at"))
                               and slot <= zaman(r["created_at"]) <= slot + dt.timedelta(minutes=PENCERE_DK)]
                    if not eslesen:
                        k["durum"] = "EKSIK"
                    else:
                        r = eslesen[0]
                        k["baslangic_tr"] = zaman(r["created_at"]).astimezone(TR).strftime("%H:%M")
                        k["sonuc"] = r.get("conclusion") or r.get("status")
                        k["durum"] = "OK" if r.get("conclusion") == "success" else ("CALISIYOR" if not r.get("conclusion") else "HATA")
                        k["link"] = r.get("html_url")
                slotlar.append(k)
        sonuc["cf_slotlari"] = slotlar
        sonuc["cf_ozet"] = {d: sum(x["durum"] == d for x in slotlar) for d in sorted({x["durum"] for x in slotlar})}

        bas = [r for r in runs if r.get("conclusion") == "failure"]
        sonuc["basarisiz"] = [{"workflow": r.get("name"), "event": r.get("event"),
                               "saat_tr": zaman(r["created_at"]).astimezone(TR).strftime("%H:%M") if zaman(r.get("created_at")) else None,
                               "adim": basarisiz_adim(r["id"]), "link": r.get("html_url")} for r in bas[:30]]
        sch = {}
        for r in runs:
            if r.get("event") in ("schedule", "workflow_run"):
                anah = f"{r.get('name')} ({r.get('event')})"
                sch[anah] = sch.get(anah, 0) + 1
        sonuc["schedule_ve_workflow_run"] = dict(sorted(sch.items()))

    # 3. Kopru commit'leri
    sonuc["kopru_commitleri"] = kopru_commitleri(gun)

    # 4. Kapsama ve alarm sayimi
    kap = (oku("data/gunluk_ozet_kapsama.json") or {}).get("gunler", {}).get(gun.isoformat())
    sonuc["gunluk_ozet_kapsama"] = ({k: kap.get(k) for k in ("durum", "beklenen", "gelen", "eksik", "ana_surum", "denetim_tr")}
                                   if kap else "kayit yok (kapsama denetimi henuz calismamis olabilir)")
    hz = oku(os.path.join(CIKTI, "aksam", "brifing_hazirlik.json")) or {}
    al = (hz.get("resmi_maddeler") or {}).get("alarm_sayimi") or {}
    sonuc["alarm_sayimi"] = al.get("bugun") if al.get("bugun", {}).get("tarih") == gun.isoformat() else \
        (al.get("onceki_is_gunu") if al.get("onceki_is_gunu", {}).get("tarih") == gun.isoformat() else None)

    # 5. Portfoy kaydi
    pf = oku("data/portfoy.json") or {}
    z = zaman(pf.get("son_guncelleme_utc") or "")
    sonuc["portfoy"] = {"son_guncelleme_utc": pf.get("son_guncelleme_utc"),
                        "yas_gun": (SIMDI - z).days if z else None,
                        "uyari": "7 gunden eski" if z and (SIMDI - z).days > 7 else None}

    # 6. Hazirlik ozeti
    sonuc["hazirlik"] = {"bayat_ya_da_yok": [t for t in hz.get("tazelik") or [] if t.get("durum") in ("BAYAT", "YOK", "ZAMAN_ALANI_YOK")],
                         "acik_celiskiler": [c for c in hz.get("celiskiler") or [] if c.get("durum") == "acik"],
                         "erisilemeyen": hz.get("erisilemeyen") or [],
                         "hedef_fiyat_tuhaf": ((hz.get("resmi_maddeler") or {}).get("hedef_fiyat_tuhaf") or {}).get("kayitlar", []),
                         "bilanco_son_tarihi_gecmis": ((hz.get("resmi_maddeler") or {}).get("bilanco") or {}).get("son_tarihi_gecmis_eksik")}

    os.makedirs(CIKTI, exist_ok=True)
    json.dump(sonuc, open(os.path.join(CIKTI, "aksam_denetim.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(CIKTI, "aksam_denetim.md"), "w", encoding="utf-8").write(md(sonuc))
    print(f"Tamam: {gun} denetlendi; slot ozeti {sonuc.get('cf_ozet')}; basarisiz {len(sonuc.get('basarisiz') or [])}")


def md(s):
    L = [f"# Akşam denetimi — {s['denetlenen_gun']} (üretim {s['uretim_tr']} TR)", "",
         "Betik çıktısı (aksam_denetim.py). Yalnız okur. Salt veri, tavsiye değildir.", ""]
    if s.get("calisma_hatasi"):
        L += [f"- ✖ {s['calisma_hatasi']}", ""]
    else:
        L += [f"## (a) Cloudflare zamanlı tetikleri: {s.get('cf_ozet')}", ""]
        sorun = [x for x in s.get("cf_slotlari") or [] if x["durum"] not in ("OK", "BEKLIYOR")]
        L += [f"- {x['slot_tr']} {x['tur']} → {', '.join(x['workflow']) or '-'}: **{x['durum']}**"
              + (f" ({x.get('sonuc')}, {x.get('baslangic_tr')}) [çalışma]({x['link']})" if x.get("link") else "") for x in sorun] or ["- Sorun yok."]
        L += ["", f"## (b) Başarısız çalışmalar ({len(s.get('basarisiz') or [])})", ""]
        L += [f"- {b['saat_tr']} {b['workflow']} ({b['event']}): {b['adim'] or '-'} [çalışma]({b['link']})" for b in s.get("basarisiz") or []] or ["- (yok)"]
        if s.get("schedule_ve_workflow_run"):
            L += ["", "Bilgi: schedule / workflow_run çalışmaları: " + ", ".join(f"{k} {v}" for k, v in s["schedule_ve_workflow_run"].items())]
    k = s.get("kopru_commitleri") or {}
    L += ["", "## (c) Köprü ve alarmlar", "",
          f"- Köprü commit'leri (Cloudflare tek köprü; Pipedream 08.12'den beri kapalı): TV sinyal CF {k.get('cloudflare_tv_sinyal')} commit / {k.get('cloudflare_kayit')} kayıt"
          + (" ⚠ işlem gününde 0: köprü ya da TradingView alarmları kontrol edilmeli" if k and not k.get('cloudflare_tv_sinyal') else "")
          + f", Piyasa günlük CF {k.get('piyasa_gunluk_cf')}"
          + (f", eski biçim TV sinyal {k.get('eski_bicim_tv_sinyal')} (beklenen 0)" if k.get('eski_bicim_tv_sinyal') else ""),
          f"- GUNLUK_OZET kapsaması: {s.get('gunluk_ozet_kapsama')}"]
    a = s.get("alarm_sayimi")
    L.append(f"- Alarm sayımı (aylık arşiv, eventId tekil): {a['toplam']} (GUNLUK_OZET hariç), " + ", ".join(f"{t} {n}" for t, n in sorted(a["sinyal"].items()))
             if a else "- Alarm sayımı: hazırlık dosyasında bu gün yok")
    p = s["portfoy"]
    L += [f"- Portföy kaydı: son güncelleme {p['son_guncelleme_utc']} ({p['yas_gun']} gün)" + (" ⚠ 7 günden eski" if p.get("uyari") else ""), "",
          "## (d) Veri tazeliği ve tutarlılık (brifing_on_kontrol.py, akşam)", ""]
    h = s["hazirlik"]
    L += [f"- Bayat/yok: {t['ad']} (son {t.get('uretim_tr', '-')})" for t in h["bayat_ya_da_yok"]] or ["- Bayat dosya yok."]
    L += [f"- Açık çelişki: {c['konu']}: {c['a']} ↔ {c['b']}" for c in h["acik_celiskiler"]]
    L += [f"- Erişilemeyen: {e['kaynak']}: {e['neden']}" for e in h["erisilemeyen"]]
    L += [f"- Hedef/fiyat oranı tuhaf: {t['sembol']} {t['kurum']} {t['tarih']} (oran {t['oran']})" for t in h["hedef_fiyat_tuhaf"]]
    if h.get("bilanco_son_tarihi_gecmis"):
        L.append(f"- Bilanço son tarihi geçmiş, açıklama yok: {[(x.get('sembol'), x.get('donem')) for x in h['bilanco_son_tarihi_gecmis']]}")
    L += ["", "Gözlem amaçlıdır, tavsiye değildir.", ""]
    return "\n".join(L)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"HATA: {type(e).__name__}: {e}", file=sys.stderr)
        sys.exit(1)
