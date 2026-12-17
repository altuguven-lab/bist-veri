"""
KESIF - KAP FON BILDIRIMLERI (16.12.2026, paket143). Tek seferlik, elle tetiklenir (workflow_dispatch). Veri toplamaz, rapor yazar.
Soru: Fonlarin aylik "Portfoy Dagilim Raporu" bildirimleri nasil listelenir? (Sirket bildirim API'si fon bildirimlerini
icermiyor; fon bildirim sayfasindaki tablo tarayicida betikle doluyor.) Yontem, tahmin edilmis adres DENEMEZ:
  0) www.kap.org.tr robots.txt okunur; yasak/okunamaz ise HICBIR istek atilmaz.
  1) Fon bildirim sayfasinin HTML'indeki <script src> dosyalari (ayni alan) indirilir; icindeki "/api/..." yol dizgileri
     listelenir (sayfanin kendi kullandigi uc noktalar).
  2) Fon bilgi sayfasindaki bir Bildirim/<no> sayfasi acilir: baslik ve ek dosya (api/file/download/<id>) baglantilari.
  3) Bilinen bir ek (AFT Temmuz-2025, 16.12 aramasinda bulundu) indirilir ve kap_fon_portfoy.ayristir ile denenir.
  4) Yatirim fonlari listesi sayfasinda izlenecek fon kodlarinin (config/fon_izleme.yml) sayfa baglantilari aranir.
Her istek arasi 1,5 sn. Cikti: data/kesif/kap_fon_kesif.json / .md ve data/kesif/kap_fon_ornek.txt (ekin ilk 80 satiri).
"""
import io
import json
import os
import re
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gorus_akisi import robots_izin            # noqa: E402
import kap_fon_portfoy as kfp                  # noqa: E402

KOK = "https://www.kap.org.tr"
UA = "bist-veri/1.0 (kisisel arastirma amacli; kesif)"
FON_BILDIRIM = KOK + "/tr/fon-bildirimleri/aft-ak-portfoy-yeni-teknolojiler-yabanci-hisse-senedi-fonu"
BILDIRIM = KOK + "/tr/Bildirim/1678829"
EK = KOK + "/tr/api/file/download/4028328c98455aeb01988560c34767ed"
FON_LISTE = KOK + "/tr/YatirimFonlari/YF"
BEKLE = 1.5
CIKTI = "data/kesif/kap_fon_kesif"


def getir(url, ikili=False):
    import kap_erisim                           # 17.12 (paket164)
    kap_erisim.kontrol(url)
    time.sleep(BEKLE)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as f:
            ham = f.read()
            return f.status, (ham if ikili else ham.decode("utf-8", errors="replace")), None
    except Exception as e:                                             # noqa: BLE001
        return getattr(e, "code", None), None, f"{type(e).__name__}: {str(e)[:120]}"


def main():
    import kap_erisim                           # 17.12 (paket164): KAP erisim kapisi
    if kap_erisim.durdur("Kesif KAP fon"):
        return 0
    import yaml
    out = {"adimlar": {}}
    durum, aciklama = robots_izin(KOK + "/tr/fon-bildirimleri/x")
    out["robots"] = {"durum": durum, "aciklama": aciklama}
    # 16.12 (paket146): robots.txt'in kendisi de kaydedilir (ilk calismada sonuc commit'e girmedi, neden gorulemedi).
    # Mevcut KAP okuyuculari (fetch_kap.py /tr/api/..., kap_pdf_ozet.py /tr/api/BildirimPdf) icin de izin durumu yazilir.
    kod_r, metin_r, hata_r = getir(KOK + "/robots.txt")
    out["robots_txt"] = {"http": kod_r, "hata": hata_r, "ilk_satirlar": (metin_r or "").splitlines()[:40]}
    out["mevcut_okuyucular_izin"] = {y: robots_izin(KOK + y)[0] for y in
                                     ("/tr/api/disclosure/members/", "/tr/api/BildirimPdf/1", "/tr/api/file/download/x", "/tr/Bildirim/1")}
    print("robots:", out["robots"], out["robots_txt"].get("http"), out["mevcut_okuyucular_izin"])
    if durum != "IZINLI":
        out["sonuc"] = "robots.txt izin vermedi ya da okunamadi; istek atilmadi"
        return yaz(out)
    # 1) betik dosyalarindaki api yollari
    kod, html, hata = getir(FON_BILDIRIM)
    a1 = {"url": FON_BILDIRIM, "http": kod, "hata": hata}
    if html:
        srcs = sorted(set(re.findall(r'<script[^>]+src="([^"]+)"', html)))
        a1["script_sayisi"] = len(srcs)
        yollar = set(re.findall(r'["\'](/(?:tr/|en/)?api/[A-Za-z0-9_/{}$.\-]+)', html))
        for s in srcs[:15]:
            u = s if s.startswith("http") else KOK + s
            if not u.startswith(KOK):
                continue
            k2, js, h2 = getir(u)
            if js:
                yollar |= set(re.findall(r'["\'`](/(?:tr/|en/)?api/[A-Za-z0-9_/{}$.\-]+)', js))
                yollar |= set(re.findall(r'["\'`](api/[A-Za-z0-9_/{}$.\-]+)', js))
        a1["api_yollari"] = sorted(yollar)[:200]
        a1["fon_ile_ilgili"] = [y for y in sorted(yollar) if re.search(r"fund|fon|disclosure|bildirim", y, re.I)]
    out["adimlar"]["1_betik_api_yollari"] = a1
    # 2) bildirim sayfasi ve ekleri
    kod, html, hata = getir(BILDIRIM)
    a2 = {"url": BILDIRIM, "http": kod, "hata": hata}
    if html:
        a2["baslik"] = re.sub(r"\s+", " ", (re.search(r"<title>(.*?)</title>", html, re.S) or [None, ""])[1]).strip()[:150]
        a2["portfoy_dagilim_geciyor"] = "Portföy Dağılım" in html or "PORTFÖY DAĞILIM" in html
        a2["ek_dosyalar"] = sorted(set(re.findall(r"api/file/download/([0-9a-f]{32})", html)))[:10]
    out["adimlar"]["2_bildirim_sayfasi"] = a2
    # 3) bilinen ek: ayristirma denemesi
    kod, ham, hata = getir(EK, ikili=True)
    a3 = {"url": EK, "http": kod, "hata": hata}
    if ham:
        try:
            from pypdf import PdfReader
            metin = "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(ham)).pages)
            os.makedirs("data/kesif", exist_ok=True)
            open("data/kesif/kap_fon_ornek.txt", "w", encoding="utf-8").write("\n".join(metin.splitlines()[:80]) + "\n")
            r = kfp.ayristir(metin)
            a3.update({"sayfa": len(PdfReader(io.BytesIO(ham)).pages), "durum": r["durum"], "donem": r["donem"],
                       "toplam_deger": r["toplam_deger"], "satir_sayisi": r["satir_sayisi"], "kapsama_pct": r["kapsama_pct"],
                       "ilk_satirlar": r["satirlar"][:3]})
        except Exception as e:                                         # noqa: BLE001
            a3["ayristirma_hatasi"] = f"{type(e).__name__}: {str(e)[:120]}"
    out["adimlar"]["3_ek_ayristirma"] = a3
    # 4) fon listesinde izlenecek kodlarin sayfalari
    kodlar = [f["kod"] for f in (yaml.safe_load(open("config/fon_izleme.yml", encoding="utf-8")).get("fonlar") or [])]
    kod, html, hata = getir(FON_LISTE)
    a4 = {"url": FON_LISTE, "http": kod, "hata": hata, "bulunan": {}}
    if html:
        for k in kodlar:
            m = re.search(rf'href="([^"]*fon-bilgileri/[^"]+)"[^>]*>\s*{k}\s*<', html) or \
                re.search(rf'{k}\s*</[^>]+>\s*<[^>]+>\s*<a[^>]+href="([^"]*fon-bilgileri/[^"]+)"', html)
            a4["bulunan"][k] = m.group(1) if m else None
    out["adimlar"]["4_fon_listesi"] = a4
    return yaz(out)


def yaz(out):
    os.makedirs("data/kesif", exist_ok=True)
    json.dump(out, open(CIKTI + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Keşif: KAP fon bildirimleri", "", f"robots.txt: {out['robots']['durum']} ({out['robots']['aciklama']})",
         f"Mevcut KAP okuyucularının yolları için izin: {out.get('mevcut_okuyucular_izin')}", "",
         "robots.txt ilk satırlar:", "```", *((out.get("robots_txt") or {}).get("ilk_satirlar") or []), "```", ""]
    if out.get("sonuc"):
        L.append(out["sonuc"])
    for ad, a in (out.get("adimlar") or {}).items():
        L += [f"## {ad}", "", "```", json.dumps(a, ensure_ascii=False, indent=1)[:3000], "```", ""]
    open(CIKTI + ".md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("Kesif bitti:", {k: (v.get("http"), v.get("hata")) for k, v in (out.get("adimlar") or {}).items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
