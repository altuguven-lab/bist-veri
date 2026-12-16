"""
FON PORTFOY OKUYUCUSU (16.12.2026, paket147). SALT VERI; sinyal/hukum/tavsiye uretmez.
Kaynak: portfoy yonetim sirketinin KENDI sitesi (KAP robots.txt otomatik isteklere HTTP 666 dondurdugu icin KAP kullanilmaz).
  Ak Portfoy: akportfoy.com.tr robots.txt "Allow: /" (16.12 elle bakis); fon sayfasindaki "Son Varlik Dagilim Raporu" baglantisi
  (AFT doc/6085 = Kasim-2026 raporu; ICZ doc/5953). Bicim KAP Portfoy Dagilim Raporu ile ayni; kap_fon_portfoy.ayristir kullanilir.
Her calismada robots.txt yeniden okunur; izin yoksa istek atilmaz. Rapor donemi (YYYY-AA) ilk kez gorulunce
data/fon_portfoy/<KOD>/<YYYY-AA>.json olarak saklanir (sonradan degistirilmez); bir onceki donemle agirlik degisimi hesaplanir.
Cikti: data/fon_portfoy.json / .md
16.12 (paket150): GitHub sunucularindan istekler surekli "Connection reset by peer" ile kesildi (3 calisma, 3'er deneme). Bunu sitenin
  erisim korumasi sayiyoruz ve zorlamiyoruz: otomatik indirme KAPALI (config otomatik_indirme: false). Rapor ayda bir elle indirilip
  data/fon_portfoy/girdi/<KOD>_<YYYY-AA>.pdf olarak yuklenir; betik ag istegi atmadan ayristirir.
"""
import datetime as dt
import glob
import html
import io
import json
import os
import re
import sys
import urllib.error
import urllib.request

import kap_fon_portfoy as kfp
from gorus_akisi import robots_izin

UA = "bist-veri/1.0 (kisisel arastirma amacli)"
KOK = "data/fon_portfoy"


def getir(url, deneme=3):
    """16.12 (paket148): ilk calismada URLError (ICZ) ve robots okunamadi (AFT) - gecici ag hatasi olabilir; 3 deneme, artan bekleme."""
    import time
    son = None
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as f:
                return f.read(), f.headers.get("Content-Type", "")
        except urllib.error.HTTPError:
            raise
        except Exception as e:                                         # noqa: BLE001
            son = e
            time.sleep(5 * (i + 1))
    raise son


def robots_tekrarli(url, okuyucu=None, deneme=3):
    import time
    for i in range(deneme):
        izin, acik = robots_izin(url, okuyucu)
        if izin != "OKUNAMADI" or okuyucu:
            return izin, acik
        time.sleep(5 * (i + 1))
    return izin, acik


def metne_cevir(ham, tip):
    if ham[:4] == b"%PDF" or "pdf" in (tip or "").lower():
        from pypdf import PdfReader
        return "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(ham)).pages)
    t = ham.decode("utf-8", errors="replace")
    return html.unescape(re.sub(r"<[^>]+>", " ", t))


def onceki_donem(kod, donem):
    yollar = sorted(p for p in glob.glob(f"{KOK}/{kod}/*.json") if os.path.basename(p)[:7] < donem)
    return json.load(open(yollar[-1], encoding="utf-8")) if yollar else None


GIRDI = "data/fon_portfoy/girdi"


def yerel_dosya(kod):
    """16.12 (paket150): kullanicinin yukledigi rapor (data/fon_portfoy/girdi/<KOD>_*.pdf); en yenisi (ada gore)."""
    d = sorted(glob.glob(f"{GIRDI}/{kod}_*.pdf") + glob.glob(f"{GIRDI}/{kod}_*.PDF"))
    return d[-1] if d else None


def fon_isle(f, okuyucu=None, getirici=getir, otomatik=True):
    kayit = {"kod": f["kod"], "ad": f["ad"], "rapor_url": f.get("rapor_url")}
    yerel = yerel_dosya(f["kod"])
    if yerel:
        ham, tip = open(yerel, "rb").read(), "application/pdf"
        kayit["kaynak"] = f"yerel yukleme {os.path.basename(yerel)} (Ak Portfoy sitesinden elle indirildi)"
    elif not otomatik:
        kayit["durum"] = "BEKLIYOR (otomatik indirme kapali; raporu data/fon_portfoy/girdi/ altina yukleyin)"
        return kayit
    else:
        if not f.get("rapor_url"):
            kayit["durum"] = "RAPOR_ADRESI_YOK"
            return kayit
        izin, acik = robots_tekrarli(f["rapor_url"], okuyucu)
        kayit["robots"] = f"{izin} ({acik})"
        if izin != "IZINLI":
            kayit["durum"] = "ISTENMEDI"
            return kayit
        try:
            ham, tip = getirici(f["rapor_url"])
        except Exception as e:                                         # noqa: BLE001
            kayit["durum"] = f"OKUNAMADI: {type(e).__name__}: {str(e)[:120]}"
            return kayit
    metin = metne_cevir(ham, tip)
    r = kfp.ayristir(metin)
    kayit.update({k: r[k] for k in ("donem", "toplam_deger", "satir_sayisi", "kapsama_pct", "durum")})
    kayit["hisse_fpd_pct"] = r.get("hisse_fpd_pct")
    kayit["icerik"] = {"tip": tip, "bayt": len(ham), "pdf": ham[:4] == b"%PDF", "metin_karakter": len(metin)}
    if r["durum"] != "OK" or not r["donem"]:
        # 16.12 (paket149): AFT Kasim raporu indirildi ama 0 satir ayristi; metin cikarimi bicimini gormek icin ornek yazilir
        os.makedirs("data/kesif", exist_ok=True)
        open(f"data/kesif/fon_portfoy_ornek_{f['kod']}.txt", "w", encoding="utf-8").write("\n".join(metin.splitlines()[:150]) + "\n")
        return kayit
    os.makedirs(f"{KOK}/{f['kod']}", exist_ok=True)
    yol = f"{KOK}/{f['kod']}/{r['donem']}.json"
    kayit["yeni_donem"] = not os.path.exists(yol)
    if kayit["yeni_donem"]:
        r["kaynak"] = kayit.get("kaynak") or f["rapor_url"]
        r["okuma_utc"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
        json.dump(r, open(yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    on = onceki_donem(f["kod"], r["donem"])
    kayit["ilk10"] = [{"kod": s["kod"], "pct": s["fpd_pct"]} for s in sorted(r["satirlar"], key=lambda s: -s["fpd_pct"])[:10]]
    if on:
        kayit["onceki_donem"] = on["donem"]
        kayit["degisim"] = kfp.degisim(on, r)
    return kayit


def md(out):
    L = ["# Fon portföyleri (portföy şirketinin kendi sitesi; aylık rapor)", "",
         f"Üretim {out['uretim_utc'][:16]} UTC. Bilgi katmanı; hisse sinyali ya da tavsiye değildir.", ""]
    for k in out["fonlar"]:
        L += [f"## {k['kod']} — {k['ad']}", "", f"- Durum: {k.get('durum')} · dönem {k.get('donem') or '-'} · satır {k.get('satir_sayisi', '-')} · "
              f"kapsama %{k.get('kapsama_pct', '-')} · hisse toplamı %{k.get('hisse_fpd_pct', '-')} (raporun hisse grup toplamıyla karşılaştırın) · "
              f"kaynak {k.get('kaynak') or 'site'} · robots {k.get('robots', '-')} · [rapor]({k.get('rapor_url')})"]
        if k.get("ilk10"):
            L.append("- İlk 10: " + ", ".join(f"{x['kod']} %{x['pct']}" for x in k["ilk10"]))
        d = k.get("degisim")
        if d:
            L.append(f"- {k['onceki_donem']} → {k['donem']}: giren " + (", ".join(f"{x['kod']} %{x['pct']}" for x in d["giren"]) or "yok")
                     + "; çıkan " + (", ".join(x["kod"] for x in d["cikan"]) or "yok"))
            L.append("- En çok artan: " + ", ".join(f"{x['kod']} {x['fark_puan']:+}" for x in d["en_cok_artan"] if x["fark_puan"] > 0)
                     + " · en çok azalan: " + ", ".join(f"{x['kod']} {x['fark_puan']:+}" for x in d["en_cok_azalan"] if x["fark_puan"] < 0))
        elif k.get("durum") == "OK":
            L.append("- Önceki dönem kaydı yok (ilk okuma); değişim bir sonraki raporla hesaplanır.")
        L.append("")
    return "\n".join(L)


def main():
    import yaml
    cfg = yaml.safe_load(open("config/fon_izleme.yml", encoding="utf-8"))
    import time
    fonlar = []
    for i, f in enumerate(cfg.get("fonlar") or []):
        if i and cfg.get("otomatik_indirme", False):
            time.sleep(20)   # 16.12 (paket149): ICZ isteginde "Connection reset by peer"; fonlar arasi bekleme
        fonlar.append(fon_isle(f, otomatik=bool(cfg.get("otomatik_indirme", False))))
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "fonlar": fonlar}
    os.makedirs("data", exist_ok=True)
    json.dump(out, open("data/fon_portfoy.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open("data/fon_portfoy.md", "w", encoding="utf-8").write(md(out) + "\n")
    print("Fon portfoy: " + "; ".join(f"{k['kod']} {k.get('durum')} {k.get('donem')} {k.get('satir_sayisi')} robots={k.get('robots')}" for k in fonlar))
    return 0


if __name__ == "__main__":
    sys.exit(main())
