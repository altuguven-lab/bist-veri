"""KESIF - FON EVRENI (16.12.2026, paket151). Tek seferlik, yalniz elle tetiklenir. Bilgi toplar, sinyal uretmez.

Amac: config/fon_izleme.yml'deki evren kuralini (her portfoy yonetim sirketinden en buyuk hisse senedi yogun fon, ilk 10-15)
uygulayabilmek icin uc soruyu birincil kaynaktan yanitlamak:
  A) Portfoy yonetim sirketlerinin internet adresleri -> SPK "Surekli Bilgilendirme" sayfasindan (adres tahmini yok).
  B) Her sirket sitesine otomatik erisim acik mi -> robots.txt + ana sayfaya TEK istek (zorlama yok, tekrar yok).
  C) Fon buyuklugu siralamasi hangi kaynaktan -> SPK aylik istatistik bulteni (.xls, sayfadaki en yeni baglanti) icerik ozeti
     ve SPK "Portfoy Degerleri Web Servisi" (ws.spk.gov.tr) yardim sayfasi (robots izin verirse).
Erisim kurali: robots.txt OKUNAMADI/YASAK ise o adrese istek atilmaz. HTTP 403/666, baglanti kesme vb. koruma sayilir, tekrar denenmez.
Ciktilar: data/kesif/fon_evreni_kesif.json/.md, data/kesif/spk_bulten_ozet.txt, data/kesif/spk_ws_yardim.txt
"""
import datetime as dt
import html
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from gorus_akisi import UA, robots_izin, temiz

KOK = "data/kesif"
PYS_SAYFA = "https://spk.gov.tr/kurumlar/portfoy-yonetim-sirketleri/surekli-bilgilendirme"
BULTEN_SAYFA = "https://spk.gov.tr/istatistikler/aylik-istatistik-bultenleri/{yil}-yili-istatistik-bultenleri"
WS_YARDIM = "https://ws.spk.gov.tr/help/index.html"
ANAHTAR = re.compile(r"hisse senedi yo[gğ]un|kurucu|portf[oö]y y[oö]netim|yat[ıi]r[ıi]m fon", re.I)


def iste(url, timeout=15, azami=4_000_000):
    """(durum, govde_bytes, icerik_tipi). Tek deneme; hata ayrintisi durumda."""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=timeout) as f:
            return f"HTTP {f.status}", f.read(azami), f.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        return f"HTTP {e.code}", b"", ""
    except Exception as e:                                             # noqa: BLE001
        return f"{type(e).__name__}: {str(e)[:100]}", b"", ""


def baglantilar(metin, taban):
    out = []
    for href, ic in re.findall(r'<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>', metin, re.S | re.I):
        out.append({"href": urllib.parse.urljoin(taban, html.unescape(href)), "metin": temiz(ic)[:120]})
    return out


def pys_siteleri(metin):
    """SPK sayfasindaki dis baglantilar (spk/gov.tr disi, sosyal medya disi) = sirket siteleri."""
    disla = re.compile(r"spk\.gov\.tr|cmb\.gov\.tr|\.gov\.tr|facebook|twitter|x\.com|instagram|linkedin|youtube|teknofest|kap\.org|mkk\.com|"
                       r"borsaistanbul|takasbank|tspb|tdub|spl\.com|ytm\.gov|gefas", re.I)
    gorulen, out = set(), []
    for b in baglantilar(metin, PYS_SAYFA):
        p = urllib.parse.urlparse(b["href"])
        if p.scheme not in ("http", "https") or disla.search(p.netloc) or p.netloc in gorulen:
            continue
        gorulen.add(p.netloc)
        out.append({"ad": b["metin"], "site": f"{p.scheme}://{p.netloc}/"})
    return out


def site_erisim(site, okuyucu=None, istek=iste):
    izin, acik = robots_izin(site, okuyucu)
    k = {"robots": izin, "robots_aciklama": acik}
    if izin != "IZINLI":
        k["ana_sayfa"] = "ISTENMEDI"
        return k
    durum, govde, _ = istek(site, azami=200_000)
    k["ana_sayfa"] = durum
    k["erisim"] = "ACIK" if durum.startswith("HTTP 2") and govde else "KAPALI"
    return k


def bulten_ozet(ham, satir_siniri=12, eslesme_siniri=250):
    import xlrd
    kitap = xlrd.open_workbook(file_contents=ham)
    satirlar, eslesen = [], 0
    for sh in kitap.sheets():
        satirlar.append(f"=== SAYFA: {sh.name} ({sh.nrows} satir x {sh.ncols} sutun)")
        for r in range(sh.nrows):
            hucre = [str(sh.cell_value(r, c)).strip() for c in range(sh.ncols)]
            metin = " | ".join(h for h in hucre if h)
            if not metin:
                continue
            if r < satir_siniri or (ANAHTAR.search(metin) and eslesen < eslesme_siniri):
                if r >= satir_siniri:
                    eslesen += 1
                satirlar.append(f"{r:4d}: {metin[:400]}")
    return [s.name for s in kitap.sheets()], "\n".join(satirlar)


def main():
    os.makedirs(KOK, exist_ok=True)
    simdi = dt.datetime.now(dt.timezone.utc)
    out = {"zaman_utc": simdi.isoformat(timespec="seconds"), "not": "kesif; sinyal degil"}

    # A + B
    izin, acik = robots_izin(PYS_SAYFA)
    out["pys_sayfasi"] = {"url": PYS_SAYFA, "robots": f"{izin} ({acik})"}
    siteler = []
    if izin == "IZINLI":
        durum, govde, _ = iste(PYS_SAYFA)
        out["pys_sayfasi"]["durum"] = durum
        siteler = pys_siteleri(govde.decode("utf-8", errors="replace"))
    for i, s in enumerate(siteler):
        if i:
            time.sleep(2)
        s.update(site_erisim(s["site"]))
        print("site:", s["ad"][:40], s["site"], s["robots"], s.get("ana_sayfa"), flush=True)
    out["siteler"] = siteler

    # C1: SPK aylik bulten
    bul = {}
    for yil in (simdi.year, simdi.year - 1):
        sayfa = BULTEN_SAYFA.format(yil=yil)
        izin, acik = robots_izin(sayfa)
        if izin != "IZINLI":
            bul = {"sayfa": sayfa, "robots": f"{izin} ({acik})"}
            break
        durum, govde, _ = iste(sayfa)
        linkler = [b["href"] for b in baglantilar(govde.decode("utf-8", errors="replace"), sayfa)
                   if re.search(r"Aylik_istatistik_bulteni_\d{4}_\d{2}\.xlsx?$", b["href"], re.I)]
        if linkler:
            son = max(linkler, key=lambda u: re.search(r"(\d{4})_(\d{2})", u).groups())
            bul = {"sayfa": sayfa, "son_bulten": son}
            d2, ham, tip = iste(son, timeout=40, azami=30_000_000)
            bul["indirme"] = d2
            if ham:
                try:
                    sayfalar, ozet = bulten_ozet(ham)
                    bul["sayfalar"] = sayfalar
                    open(f"{KOK}/spk_bulten_ozet.txt", "w", encoding="utf-8").write(f"KAYNAK: {son}\n{ozet}\n")
                except Exception as e:                                 # noqa: BLE001
                    bul["ayristirma"] = f"{type(e).__name__}: {str(e)[:120]}"
            break
        bul = {"sayfa": sayfa, "durum": durum, "not": "bulten baglantisi bulunamadi"}
    out["spk_bulten"] = bul

    # C2: SPK web servisi yardim sayfasi
    izin, acik = robots_izin(WS_YARDIM)
    ws = {"url": WS_YARDIM, "robots": f"{izin} ({acik})"}
    if izin == "IZINLI":
        durum, govde, tip = iste(WS_YARDIM)
        ws["durum"], ws["tip"] = durum, tip
        if govde:
            metin = govde.decode("utf-8", errors="replace")
            ws["baglantilar"] = [b["href"] for b in baglantilar(metin, WS_YARDIM)][:200]
            ws["betik_kaynaklari"] = re.findall(r'(?:src|url)\s*[:=]\s*["\']([^"\']+)["\']', metin)[:50]
            open(f"{KOK}/spk_ws_yardim.txt", "w", encoding="utf-8").write(
                f"KAYNAK: {WS_YARDIM}\n--- METIN ---\n{temiz(metin)[:20000]}\n--- HAM (ilk 8000) ---\n{metin[:8000]}\n")
    out["spk_ws"] = ws

    json.dump(out, open(f"{KOK}/fon_evreni_kesif.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    acik_n = sum(1 for s in siteler if s.get("erisim") == "ACIK")
    md = [f"# Kesif - fon evreni ({out['zaman_utc']})", "",
          f"PYS sayfasi: {out['pys_sayfasi']}", f"Sirket sitesi: {len(siteler)} | otomatik erisim acik: {acik_n}", "",
          "| Sirket | Site | robots | Ana sayfa |", "|---|---|---|---|"]
    md += [f"| {s['ad'][:50]} | {s['site']} | {s['robots']} | {s.get('ana_sayfa')} |" for s in siteler]
    md += ["", f"SPK bulten: {json.dumps(bul, ensure_ascii=False)}", f"SPK web servisi: {json.dumps({k: v for k, v in ws.items() if k != 'baglantilar'}, ensure_ascii=False)}"]
    open(f"{KOK}/fon_evreni_kesif.md", "w", encoding="utf-8").write("\n".join(md) + "\n")
    print(f"Kesif fon evreni: {len(siteler)} site, {acik_n} acik; bulten={bul.get('indirme') or bul}; ws={ws.get('durum') or ws['robots']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
