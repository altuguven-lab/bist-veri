#!/usr/bin/env python3
"""SINYAL HATTI UCTAN UCA IZLEME (07.12.2026, paket85). SALT OLCUM; Pine, kopru ve alarm kurallarina dokunmaz.

Her eventId icin ayni kimlikle uc an (dis inceleme, 07.12):
  bar_bitis   : eventId icindeki barTime + interval (TradingView alarm bari kapanisi)
  kabul       : kayittaki zaman_utc (Cloudflare Worker'in alarmi aldigi an)
  github      : eventId'nin data/tv_alerts_latest.json'a ILK girdigi commit'in zamani (git gecmisi)
Kabul olcutleri (rapor):
  tekrar teslim  : ayni eventId FARKLI kabul zamaniyla birden cok kayitta mi (kopru KV'si tekrarini engellemeli)
  gec teslim     : kabul - bar_bitis > 5 dk olanlar (ozgun sinyal zamani korunuyor mu: bar_bitis eventId'den gelir)
  kayip          : GUNLUK_OZET kapsamasi (gunluk_ozet_kapsama.py) ayrica; burada github'a hic ulasmayan eventId olcülemez
  yazim gecikmesi: github - kabul (KV -> GitHub aktarimi, zamanli tetik ~2 dk)
Kapsam: son GUN_SAYISI gunun Cloudflare kayitlari (kopru = cloudflare-v1). Google Sheets / Pipedream / Telegram teslimi
bu depoda gorunmez; olculmez.
Cikti: data/alarm_zamanlama/izleme/sonuc.json, sonuc.md (alarm_zamanlama.py sonunda calisir; fetch-depth 0 gerekir)
"""
import datetime as dt
import json
import os
import statistics
import subprocess

CIKTI = "data/alarm_zamanlama/izleme"     # Paket83 Olcum is akisi data/alarm_zamanlama'yi commit eder
YOL = "data/tv_alerts_latest.json"
GUN_SAYISI = int(os.environ.get("IZLEME_GUN", "30"))
GEC_SN = 300


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, timeout=300).stdout


def zaman(s):
    try:
        return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def ilk_gorulme(gun_sayisi=GUN_SAYISI):
    """{eventId: ilk commit zamani} - son gun_sayisi gunun commit'leri, eskiden yeniye (git cat-file --batch)."""
    bas = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=gun_sayisi)).isoformat()
    satir = git("log", "--reverse", f"--since={bas}", "--format=%H %cI", "--", YOL).split("\n")
    commitler = [s.split() for s in satir if s.strip()]
    if not commitler:
        return {}, 0
    p = subprocess.Popen(["git", "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    ilk = {}
    for h, t in commitler:
        p.stdin.write(f"{h}:{YOL}\n".encode())
        p.stdin.flush()
        bas_satir = p.stdout.readline().split()
        if len(bas_satir) < 3 or bas_satir[1] != b"blob":
            continue
        n = int(bas_satir[2])
        veri = p.stdout.read(n)
        p.stdout.read(1)
        try:
            d = json.loads(veri)
        except Exception:
            continue
        ct = zaman(t)
        for r in d.get("sinyal_gecmisi") or []:
            e = r.get("eventId")
            if e and e not in ilk:
                ilk[e] = ct
    p.stdin.close()
    p.wait()
    return ilk, len(commitler)


def kayitlar(gun_sayisi=GUN_SAYISI):
    import glob
    sinir = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=gun_sayisi)
    out = []
    kaynak = sorted(glob.glob("data/arsiv/tv_alerts_*.json"))
    for y in kaynak:
        out += (json.load(open(y, encoding="utf-8")).get("sinyaller") or [])
    try:
        out += json.load(open(YOL, encoding="utf-8")).get("sinyal_gecmisi") or []
    except Exception:
        pass
    tek = {}
    for r in out:                    # arsiv ile latest ayni kaydi iki kez tasir: (eventId, zaman_utc) ile tekillestir
        tek[(r.get("eventId"), r.get("zaman_utc"))] = r
    return [r for r in tek.values() if r.get("kopru") == "cloudflare-v1" and (zaman(r.get("zaman_utc")) or sinir) >= sinir]


def bar_bitis(r):
    e = str(r.get("eventId") or "").split("|")
    if len(e) < 4:
        return None
    b = zaman(e[-1])
    try:
        return b + dt.timedelta(minutes=int(float(r.get("interval") or e[1])))
    except (TypeError, ValueError):
        return None


def ozet(v):
    v = sorted(x for x in v if x is not None)
    if not v:
        return None
    q = lambda p: round(v[min(len(v) - 1, int(p * (len(v) - 1)))], 1)    # noqa: E731
    return {"n": len(v), "medyan": round(statistics.median(v), 1), "p90": q(0.9), "p99": q(0.99), "maks": round(v[-1], 1)}


def main():
    R = kayitlar()
    ilk, ncommit = ilk_gorulme()
    from collections import Counter
    sayim = Counter(r.get("eventId") for r in R)
    tekil = {}
    for r in R:
        tekil.setdefault(r.get("eventId"), r)
    bar_kabul, kabul_gh, gec = [], [], []
    for e, r in tekil.items():
        k, b, g = zaman(r.get("zaman_utc")), bar_bitis(r), ilk.get(e)
        if k and b:
            s = (k - b).total_seconds()
            bar_kabul.append(s)
            if s > GEC_SN:
                gec.append({"eventId": e, "gecikme_sn": round(s), "sinyal": r.get("sinyal")})
        if k and g:
            kabul_gh.append((g - k).total_seconds())
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "gun": GUN_SAYISI, "commit_incelenen": ncommit,
           "kayit": len(R), "tekil_eventId": len(tekil), "tekrar_eventId": sum(1 for v in sayim.values() if v > 1),
           "github_eslesen": sum(1 for e in tekil if e in ilk),
           "bar_bitis_to_kabul_sn": ozet(bar_kabul), "kabul_to_github_sn": ozet(kabul_gh),
           "gec_teslim_5dk": len(gec), "gec_ornek": sorted(gec, key=lambda x: -x["gecikme_sn"])[:10],
           "not": "Sheets/Pipedream/Telegram teslimi bu depoda gorunmez. Hic GitHub'a ulasmayan alarm burada olculemez; "
                  "gunluk kayip icin GUNLUK_OZET kapsamasi (gunluk_ozet_kapsama.py) kullanilir."}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(out, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    f = lambda o: "-" if not o else f"n {o['n']} · medyan {o['medyan']} · p90 {o['p90']} · p99 {o['p99']} · maks {o['maks']}"   # noqa: E731
    L = ["# Sinyal hatti uctan uca izleme (eventId)", "",
         f"Son {GUN_SAYISI} gun, Cloudflare kayitlari: {out['kayit']} kayit, {out['tekil_eventId']} tekil eventId; "
         f"tekrar eden eventId {out['tekrar_eventId']}; git'te eslesen {out['github_eslesen']} ({ncommit} commit).", "",
         f"- Bar kapanisi -> Worker kabulu (sn): {f(out['bar_bitis_to_kabul_sn'])}",
         f"- Worker kabulu -> GitHub commit (sn): {f(out['kabul_to_github_sn'])}",
         f"- 5 dakikadan gec teslim: {out['gec_teslim_5dk']}", "", out["not"], "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
