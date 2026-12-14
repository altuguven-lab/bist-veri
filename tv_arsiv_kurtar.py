"""TV SINYAL ARSIVI KURTARMA (11.12.2026, paket128) - SALT VERI KORUMA; Pine'a, sinyal mantigina dokunmaz. Tekrar calistirilabilir.
Bulgu: 02.11.2026 10:15 TSI 'Sinyal arsivi 2026-10' commit'i (409f2ed9; repo hesabiyla, Actions disi - eski ay sonu yazicisi)
data/arsiv/tv_alerts_2026_10.json'u o anki son ~100 sinyalle YENIDEN YAZDI: 1245 -> 373 kayit. 01-22.10 sinyallerinin cogu
arsivden dustu (alarm_karne, P2, aday tablosu ve H2 gibi alarm tabanli olcumler bu gunleri eksik gordu).
Cozum: her aylik arsiv dosyasinin TUM git surumlerindeki kayitlar birlestirilir; anahtari (eventId, yoksa zaman|sembol|sinyal)
HICBIR guncel arsiv dosyasinda olmayan kayit, kendi ayinin dosyasina eklenir. Var olan kayda dokunulmaz, silme yoktur.
Tam git gecmisi gerekir (Actions: fetch-depth 0). Rapor: data/arsiv/kurtarma_raporu.json
"""
import json, glob, subprocess, collections, sys
from datetime import datetime, timezone

from tv_arsiv_birlestir import anahtar


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, timeout=300).stdout


def gecmis_kayitlar(yol):
    for h in git("log", "--format=%H", "--", yol).split():
        try:
            yield h, json.loads(git("show", f"{h}:{yol}")).get("sinyaller") or []
        except Exception:                                              # noqa: BLE001
            continue


def main(yaz=True):
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        print("HATA: sig klon; fetch-depth: 0 gerekir")
        return 2
    dosyalar = sorted(glob.glob("data/arsiv/tv_alerts_*.json"))
    guncel = {y: json.load(open(y, encoding="utf-8")) for y in dosyalar}
    var = {anahtar(s) for d in guncel.values() for s in d.get("sinyaller", [])}
    bulunan, kaynak = {}, {}
    for y in dosyalar:
        for h, L in gecmis_kayitlar(y):
            for s in L:
                k = anahtar(s)
                if k not in var and k not in bulunan:
                    bulunan[k], kaynak[k] = s, f"{y}@{h[:8]}"
    ay_ekle = collections.defaultdict(list)
    for k, s in bulunan.items():
        z = str(s.get("zaman_utc") or "")
        if len(z) >= 7:
            ay_ekle[z[:7]].append(s)
    rapor = {"uretim_utc": datetime.now(timezone.utc).isoformat(), "eklenen_toplam": sum(map(len, ay_ekle.values())),
             "ay": {}, "kaynak_commit": dict(collections.Counter(v.split("@")[1] for v in kaynak.values())),
             "gun": dict(sorted(collections.Counter(str(s.get("zaman_utc"))[:10] for s in bulunan.values()).items()))}
    for ay, L in sorted(ay_ekle.items()):
        yol = f"data/arsiv/tv_alerts_{ay.replace('-', '_')}.json"
        a = guncel.get(yol) or {"ay": ay, "sinyaller": []}
        once = len(a.get("sinyaller", []))
        sirali = sorted(a.get("sinyaller", []) + L, key=lambda s: s.get("zaman_utc", ""))
        a.update({"ay": ay, "sinyal_sayisi": len(sirali), "sinyaller": sirali, "kurtarma_utc": rapor["uretim_utc"]})
        rapor["ay"][ay] = {"once": once, "eklenen": len(L), "sonra": len(sirali)}
        if yaz:
            json.dump(a, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if yaz and rapor["eklenen_toplam"]:
        json.dump(rapor, open("data/arsiv/kurtarma_raporu.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: rapor[k] for k in ("eklenen_toplam", "ay", "kaynak_commit")}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(yaz="--kuru" not in sys.argv))
