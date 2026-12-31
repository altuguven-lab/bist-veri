#!/usr/bin/env python3
"""KAYIT BUTUNLUGU (04.12.2026, paket80): ileri donem kayitlari ve deneme kayitlari SONRADAN DEGISTIRILEMEZ.

Git gecmisindeki her ardisik surum ciftinde eski kayit listesi, yeni listenin basi olmali (yalniz ekleme). Bir kayit
silinmis ya da degistirilmisse cikis 1. Tam gecmis gerekir (actions/checkout fetch-depth: 0).
Kapsam: data/faktor_portfoy/secim_gecmisi*.json, data/test_portfoyleri/secim_gecmisi_*.json ('kayitlar'),
        data/*/deneme_kaydi.json ('denemeler'), data/test_portfoyleri/kurul/*.json (ilk commit'ten sonra degismez),
        data/oran_golge/hukumler.json ('hukumler'; paket84).
"""
import glob
import json
import subprocess
import sys

KAPSAM = [("data/faktor_portfoy/secim_gecmisi*.json", "kayitlar"), ("data/test_portfoyleri/secim_gecmisi_*.json", "kayitlar"),
          ("data/*/deneme_kaydi.json", "denemeler"), ("data/test_portfoyleri/kurul/*.json", None),
          ("data/oran_golge/hukumler.json", "hukumler"),          # 07.12 (paket84): oran golge hukumleri degismez
          ("data/aday_tablosu/gunluk/*.json", None)]              # 11.12 (paket126): gunluk aday kaydi ilk committen sonra degismez, silinmez


class KayitOkunamadi(RuntimeError):
    """31.12 (paket215): git gecmisi okunamadi (sig/kismi klon, eksik nesne). Denetim YAPILAMADI demektir; 'ihlal yok' DEGILDIR."""


def git(*a):
    r = subprocess.run(["git", *a], capture_output=True, text=True, timeout=120)
    if r.returncode:
        raise KayitOkunamadi(f"git {' '.join(a)[:120]}: {(r.stderr or '').strip()[:200]}")
    return r.stdout


def surum(h, yol):
    """h commit'indeki dosya metni. Dosya o commit'te yoksa '' (silinmis); varsa ama okunamiyorsa KayitOkunamadi."""
    r = subprocess.run(["git", "show", f"{h}:{yol}"], capture_output=True, text=True, timeout=120)
    if r.returncode == 0:
        return r.stdout
    if git("ls-tree", h, "--", yol).strip():
        raise KayitOkunamadi(f"{yol}: {h[:8]} surumu gecmiste var ama icerigi okunamiyor (eksik nesne)")
    return ""


def liste(metin, alan):
    try:
        d = json.loads(metin)
    except Exception:
        return None
    if alan is None:
        return [d]
    L = d.get(alan) if isinstance(d, dict) else d
    return L if isinstance(L, list) else None


def yalniz_ekleme(eski, yeni):
    """eski liste yeni listenin basi mi? (JSON esitligi)"""
    if eski is None or yeni is None:
        return True
    if len(yeni) < len(eski):
        return False
    return all(json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True) for a, b in zip(eski, yeni))


def istisnalar(yol_cfg="config/kayit_butunluk_istisna.json"):
    """10.12 (paket111, Altug onayi): nedeni yazili, bilinen gecmis ihlaller (tek tek commit). Yeni ihlal yine hata verir;
    istisna dosyasi kapsamindaki dosyalar listede ve raporda ayrica gosterilir."""
    try:
        return {(x["yol"], x["commit"][:8]) for x in json.load(open(yol_cfg, encoding="utf-8"))["istisnalar"]}
    except Exception:                                                  # noqa: BLE001
        return set()


ISTISNA = istisnalar()


def dosya_kontrol(yol, alan):
    """07.12 (paket86): bir surum okunamiyorsa (dosya silinmis ya da JSON bozuk) ve daha once gecerli bir surum varsa IHLAL.
    (Onceden bu surumler sessizce atlaniyordu; silme/bozma kontrolden kaciyordu.)"""
    hashler = git("log", "--format=%H", "--reverse", "--follow", "--", yol).split()
    hatalar, onceki = [], None
    for h in hashler:
        L = liste(surum(h, yol), alan)
        if L is None:
            if onceki is not None:
                hatalar.append(f"{yol}: {h[:8]} commit'inde dosya silinmis ya da okunamaz (bozuk JSON / alan yok)")
            continue
        if alan is None and onceki is not None and onceki != L:
            hatalar.append(f"{yol}: {h[:8]} commit'inde degistirilmis (kurul dosyasi sabit olmali)")
        elif alan is not None and not yalniz_ekleme(onceki, L) and (yol, h[:8]) not in ISTISNA:
            hatalar.append(f"{yol}: {h[:8]} commit'inde eski kayit silinmis/degistirilmis")
        onceki = L
    return len(hashler), hatalar


# 11.12 (paket128): aylik TV sinyal arsivi zamana gore sirali tutulur (araya ekleme olur) -> "yalniz ekleme" yerine ANAHTAR
# KUMESI kontrolu: bir surumde var olan hicbir sinyal sonraki surumde kaybolamaz. 02.11 (409f2ed9) yeniden yazimi bu kural
# yururluge girmeden once oldu ve tv_arsiv_kurtar.py ile geri alindi; kontrol YURURLUK tarihinden sonraki commit'lere uygulanir.
KAPSAM_KUME = [("data/arsiv/tv_alerts_*.json", "sinyaller"),
               ("data/golge/arsiv/tvgolge_*.json", "sinyaller")]     # 31.12 (paket217): golge arsivi
KUME_YURURLUK = "2026-12-11"


def _sinyal_anahtar(s):
    e = s.get("eventId") if isinstance(s, dict) else None
    return e if e and e != "?" else json.dumps([s.get("zaman_utc"), s.get("sembol"), s.get("sinyal")]) if isinstance(s, dict) else str(s)


def kume_kontrol(yol, alan, yururluk=KUME_YURURLUK):
    satirlar = [x.split(" ", 1) for x in git("log", "--format=%H %cI", "--reverse", "--", yol).splitlines() if x.strip()]
    hatalar, onceki = [], None
    for h, tarih in satirlar:
        L = liste(surum(h, yol), alan)
        k = None if L is None else {_sinyal_anahtar(s) for s in L}
        if tarih[:10] > yururluk and onceki is not None:
            if k is None:
                hatalar.append(f"{yol}: {h[:8]} commit'inde arsiv silinmis ya da okunamaz")
            elif not onceki <= k:
                hatalar.append(f"{yol}: {h[:8]} commit'inde {len(onceki - k)} sinyal arsivden dustu")
        onceki = k if k is not None else onceki
    return len(satirlar), hatalar


# 31.12 (paket216): sinyalin KENDISI de degisemez (fiyat, skor, karar...). Kume kontrolu yalniz silineni yakaliyordu. Kasim ve Aralik
# arsivlerinin butun surumleri 31.12'de tarandi, degisen kayit yok; Ekim'deki GUNLUK_OZET farklari yururlukten oncedir.
ICERIK_YURURLUK = "2026-12-31"


def icerikler(L):
    """{anahtar: {icerik, ...}}; ayni kimlikle iki farkli kayit varsa ikisi de tutulur."""
    out = {}
    for s in L or []:
        out.setdefault(_sinyal_anahtar(s), set()).add(json.dumps(s, sort_keys=True))
    return out


def icerik_kontrol(yol, alan, yururluk=ICERIK_YURURLUK):
    satirlar = [x.split(" ", 1) for x in git("log", "--format=%H %cI", "--reverse", "--", yol).splitlines() if x.strip()]
    # yururlukten onceki son surum baslangic noktasidir; daha eskileri okumaya gerek yok
    ilk = max([i for i, (_, t) in enumerate(satirlar) if t[:10] <= yururluk], default=0)
    hatalar, onceki = [], None
    for h, _ in satirlar[ilk:]:
        L = liste(surum(h, yol), alan)
        if L is None:
            continue                                                   # silinme/bozulma kume_kontrol'de raporlanir
        yeni = icerikler(L)
        if onceki is not None:
            deg = sorted(k for k, v in onceki.items() if k in yeni and not v <= yeni[k])
            if deg:
                hatalar.append(f"{yol}: {h[:8]} commit'inde {len(deg)} sinyalin icerigi degisti (orn. {deg[0]})")
        onceki = yeni
    return len(satirlar) - ilk, hatalar


# 15.12 (paket135): nokta-zaman uyelik gecmisi; bir ceyrek (donemler anahtari) sonraki surumde kaybolamaz.
KAPSAM_ANAHTAR = [("data/arsiv/endeks_uyelik_geri/bist100.json", "donemler")]
ANAHTAR_YURURLUK = "2026-12-15"


def anahtar_kontrol(yol, alan, yururluk=ANAHTAR_YURURLUK):
    satirlar = [x.split(" ", 1) for x in git("log", "--format=%H %cI", "--reverse", "--", yol).splitlines() if x.strip()]
    hatalar, onceki = [], None
    for h, tarih in satirlar:
        try:
            d = json.loads(surum(h, yol)).get(alan)
            k = set(d) if isinstance(d, dict) else None
        except Exception:                                              # noqa: BLE001
            k = None
        if onceki is not None and tarih[:10] >= yururluk:
            if k is None:
                hatalar.append(f"{yol}: {h[:8]} commit'inde dosya okunamaz ya da '{alan}' yok")
            elif not onceki <= k:
                hatalar.append(f"{yol}: {h[:8]} commit'inde {len(onceki - k)} {alan} anahtari kayboldu")
        onceki = k if k is not None else onceki
    return len(satirlar), hatalar


def main():
    try:
        return denetle()
    except KayitOkunamadi as e:
        print(f"HATA: denetim yapilamadi (ihlal yok demek DEGILDIR): {e}")
        return 1


def denetle():
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        print("UYARI: sig klon; tam gecmis icin fetch-depth: 0 gerekir")
        return 1
    toplam, hatalar = 0, []
    for desen, alan in KAPSAM:
        # 07.12 (paket86): calisma agacinda artik OLMAYAN (silinmis) dosyalar da git gecmisinden bulunur
        gecmis = {y for y in git("log", "--format=", "--name-only", "--", f":(glob){desen}").split() if y}
        for yol in sorted(set(glob.glob(desen)) | gecmis):
            n, h = dosya_kontrol(yol, alan)
            toplam += n
            hatalar += h
    for desen, alan in KAPSAM_KUME:
        gecmis = {y for y in git("log", "--format=", "--name-only", "--", f":(glob){desen}").split() if y}
        for yol in sorted(set(glob.glob(desen)) | gecmis):
            n, h = kume_kontrol(yol, alan)
            toplam += n
            hatalar += h
            hatalar += icerik_kontrol(yol, alan)[1]
    for yol, alan in KAPSAM_ANAHTAR:
        n, h = anahtar_kontrol(yol, alan)
        toplam += n
        hatalar += h
    if not toplam:
        print("HATA: hic surum incelenmedi; denetim yapilamadi")
        return 1
    print(f"Kayit butunlugu: {toplam} surum incelendi; ihlal: {len(hatalar)} | bilinen istisna (config/kayit_butunluk_istisna.json): {len(ISTISNA)}")
    for x in hatalar:
        print(" -", x)
    return 1 if hatalar else 0


if __name__ == "__main__":
    sys.exit(main())
