#!/usr/bin/env python3
"""
config/bist100_uyeler.txt OTOMATIK URETIMI + TEYIT (09.12.2026, paket104). SALT VERI; Pine'a dokunmaz, emir uretmez.
Neden: Elle (panel ekran goruntulerinden, 20.10) turetilen liste resmi listeyle 5 payda uyusmuyordu
  (listede olup resmide olmayan: CLEBI, KONTR, TSPOR, TUREX, YEOTK; resmide olup listede olmayan: ALARK, BERA, CVKMD, EUREN, PAHOL).
Birincil kaynak: Borsa Istanbul endeks agirlik dosyasi (data/arsiv/endeks_agirlik, veri_arsivi.py arsivler), XU100 satirlari.
  Ceyrek sonundaki "DUZELTME SONRASI" dosyasi ertesi donemin uyelerini verir.
Teyit (hepsi gecmeden dosya YAZILMAZ):
  T1 Birincil dosyada XU100 satiri tam 100 pay.
  T2 Ilgili donemin donemsel duyurusu (Borsa Istanbul, bist100_uyelik_geri.py onbellegi) ile tutarlilik: alinanlarin hepsi
     listede, cikarilanlarin hicbiri listede degil.
  T3 Donem basindan bugune donem ici cikis duyurulari (liste basliklari): listedeki bir payi etkileyen varsa yerine o donemin
     ilk yedegi konur ve "DONEM_ICI_UYGULANDI" yazilir (yedek sirasi resmi duyurudan); etkileyen yoksa liste aynen gecerli.
  T4 Gecmis kurulumla (data/arsiv/endeks_uyelik_geri/bist100.json) ayni donemde birebir esitlik.
Cikti: config/bist100_uyeler.txt (baslikta kaynak, tarih, teyit ozeti) + data/arsiv/endeks_uyelik_geri/config_teyit.json
"""
import csv
import datetime as dt
import glob
import gzip
import io
import json
import os
import sys

import bist100_uyelik_geri as bg

YOL = "config/bist100_uyeler.txt"
TEYIT = "data/arsiv/endeks_uyelik_geri/config_teyit.json"
ESKI_FARK_NOTU = ("# 09.12.2026 duzeltme: 20.10'da elle turetilen listede 5 hata vardi (CLEBI, KONTR, TSPOR, TUREX, YEOTK yerine "
                  "ALARK, BERA, CVKMD, EUREN, PAHOL). Bu tarihten itibaren dosya resmi kaynaktan otomatik uretilir; P3_E100 secimleri "
                  "bir sonraki dengelemeden itibaren duzeltilmis evrenle yapilir.")


def resmi_liste(kok="data/arsiv/endeks_agirlik"):
    """En YENI agirlik dosyasi: (dosya, veri tarihi, duzeltme sonrasi mi, {pay}, {pay: ad})."""
    dosyalar = sorted(glob.glob(f"{kok}/*.csv.gz"))
    if not dosyalar:
        return None, None, False, set(), {}
    ham = gzip.open(dosyalar[-1]).read().decode("utf-8-sig", errors="replace")
    uy, ad, tarih, sonrasi = set(), {}, None, False
    for s in list(csv.reader(io.StringIO(ham), delimiter=";"))[1:]:
        if len(s) > 10 and s[9].strip():
            ad.setdefault(s[9].split(".")[0].strip(), s[10].strip())     # tum endeks satirlari: donem ici basliklarini eslemek icin
        if len(s) > 10 and s[1].strip() == "XU100":
            k = s[9].split(".")[0].strip()
            uy.add(k)
            if not tarih:
                tarih, sonrasi = s[0].strip(), "AFTER ADJUSTMENT" in s[6].upper()
    return dosyalar[-1], tarih, sonrasi, uy, ad


def donem_duyurusu(q, gecmis):
    """Donemin duyurusu (onbellekten): bist100_uyelik_geri ciktisindaki kaynak_id -> ayrinti."""
    kid = ((gecmis.get("donemler") or {}).get(q) or {}).get("kaynak_id")
    if not kid:
        return None, None
    for f in sorted(glob.glob(f"{bg.HAM}/duyuru_{kid}*.html.gz")):
        a = bg.bist100_ayrinti(gzip.open(f).read().decode("utf-8", "replace"))
        if a:
            return a, kid
    return None, kid


def son_liste_sayfasi():
    f = sorted(glob.glob(f"{bg.HAM}/liste_*.html.gz"))
    return gzip.open(f[-1]).read().decode("utf-8", "replace") if f else ""


def teyit_et(uyeler, adlar, q, duyuru, duyurular, gecmis_uye, bugun):
    t = {}
    t["T1_100_pay"] = {"gecti": len(uyeler) == 100, "sayi": len(uyeler)}
    if duyuru:
        eksik_al = sorted(duyuru["al"] - uyeler)
        kalan_cik = sorted(duyuru["cik"] & uyeler)
        t["T2_donem_duyurusu"] = {"gecti": not eksik_al and not kalan_cik, "alinan": len(duyuru["al"]), "cikarilan": len(duyuru["cik"]),
                                  "listede_olmayan_alinan": eksik_al, "listede_kalan_cikarilan": kalan_cik}
    else:
        t["T2_donem_duyurusu"] = {"gecti": False, "not": "donem duyurusu onbellekte yok (once BIST100 Uyelik Geri calismali)"}
    bas = bg.ceyrek_bas(q).isoformat()
    olaylar, _ = bg.donem_ici_olaylar(duyurular, adlar)
    etkileyen = [o for o in olaylar if bas <= o[0] <= bugun and o[1] in uyeler]
    son = set(uyeler)
    uygulanan = []
    for tarih, kod, bas_ in etkileyen:
        y = next((x for x in (duyuru or {}).get("yedek", []) if x not in son), None)
        son = (son - {kod}) | ({y} if y else set())
        uygulanan.append(f"{tarih} {kod} cikti -> yedek {y}")
    t["T3_donem_ici"] = {"gecti": True, "donem_bas": bas, "listeyi_etkileyen": uygulanan or "yok",
                         "incelenen_cikis_olayi": len([o for o in olaylar if bas <= o[0] <= bugun])}
    if gecmis_uye is not None:
        t["T4_gecmis_kurulum"] = {"gecti": set(gecmis_uye) == set(uyeler), "fark": sorted(set(gecmis_uye) ^ set(uyeler))}
    else:
        t["T4_gecmis_kurulum"] = {"gecti": False, "not": "bist100.json yok"}
    return t, son, uygulanan


def yaz(son, kaynak, vt, q, t, uygulanan, simdi):
    bas = [f"# BIST 100 uyeleri - {q} donemi (resmi, otomatik). Uretim {simdi} UTC, bist100_config_uret.py. ELLE DUZENLEMEYIN.",
           f"# Birincil kaynak: Borsa Istanbul endeks agirlik dosyasi {os.path.basename(kaynak)} (veri tarihi {vt}, XU100).",
           "# Teyit: " + "; ".join(f"{k} {'GECTI' if v.get('gecti') else 'KALDI'}" for k, v in t.items()),
           "# Donem ici uygulanan: " + ("; ".join(uygulanan) if uygulanan else "yok"),
           ESKI_FARK_NOTU]
    with open(YOL, "w", encoding="utf-8") as f:
        f.write("\n".join(bas) + "\n" + "\n".join(sorted(son)) + "\n")


def gecis_listesi(gecmis, bugun):
    """21.12 (paket194): yeni ceyrek basladi ama o ceyregin agirlik dosyasi henuz yoksa, Borsa Istanbul donemsel degisiklik
    duyurusundan kurulan liste (bist100.json donemler[q], kesinlik DUYURU, 100 pay, bas <= bugun). Yoksa None."""
    q = f"{bugun[:4]}Q{(int(bugun[5:7]) - 1) // 3 + 1}"
    d = ((gecmis or {}).get("donemler") or {}).get(q) or {}
    u = d.get("uyeler") or []
    if len(u) == 100 and d.get("bas", "9") <= bugun and d.get("kaynak_id"):
        return q, set(u), d
    return None


def gecis_yaz(q, son, d, simdi, eski):
    bas = [f"# BIST 100 uyeleri - {q} donemi (GECIS: Borsa Istanbul donemsel degisiklik duyurusu {d.get('kaynak_id')}; agirlik dosyasi bekleniyor). "
           f"Uretim {simdi} UTC, bist100_config_uret.py. ELLE DUZENLEMEYIN.",
           f"# Kaynak: data/arsiv/endeks_uyelik_geri/bist100.json donemler[{q}] (kesinlik {d.get('kesinlik')}, alinan {d.get('alinan_sayi')}, "
           f"cikarilan {d.get('cikarilan_sayi')}). Agirlik dosyasi gelince olagan teyitle yeniden uretilir.",
           "# Teyit: T1_100_pay GECTI; T2_donem_duyurusu GECTI (duyuru listesi); T3/T4 agirlik dosyasiyla yapilacak",
           "# Donem ici uygulanan: yok", ESKI_FARK_NOTU]
    with open(YOL, "w", encoding="utf-8") as f:
        f.write("\n".join(bas) + "\n" + "\n".join(sorted(son)) + "\n")
    kayit = {"uretim_utc": simdi, "donem": q, "kaynak": f"duyuru {d.get('kaynak_id')} (gecis)", "veri_tarihi": None,
             "duyuru_id": d.get("kaynak_id"), "teyit": {"T1_100_pay": {"gecti": True}, "T2_donem_duyurusu": {"gecti": True, "kaynak": "duyuru"}},
             "hepsi_gecti": True, "gecis": True, "eski_listeye_gore": {"cikan": sorted(eski - son), "giren": sorted(son - eski)}}
    os.makedirs(os.path.dirname(TEYIT), exist_ok=True)
    json.dump(kayit, open(TEYIT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def main():
    kaynak, vt, ds, uyeler, adlar = resmi_liste()
    try:
        gecmis0 = json.load(open(f"{bg.CIKTI}/bist100.json", encoding="utf-8"))
    except FileNotFoundError:
        gecmis0 = {}
    bugun0 = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=3)).date().isoformat()
    gl = gecis_listesi(gecmis0, bugun0)
    q0 = bg.capa_ceyregi(vt, ds) if uyeler else None
    if gl and (q0 is None or q0 < gl[0]):                             # yeni ceyrek, agirlik dosyasi eski ya da yok
        try:
            eski = {l.strip().split()[0] for l in open(YOL, encoding="utf-8") if l.strip() and not l.startswith("#")}
        except FileNotFoundError:
            eski = set()
        gecis_yaz(gl[0], gl[1], gl[2], dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), eski)
        print(f"config/bist100_uyeler.txt: {gl[0]} GECIS (duyuru {gl[2].get('kaynak_id')}), 100 pay | cikan {sorted(eski - gl[1])} giren {sorted(gl[1] - eski)}")
        return 0
    if not uyeler:
        print("Resmi agirlik dosyasi yok; config degistirilmedi.")
        return 1
    q = bg.capa_ceyregi(vt, ds)
    try:
        gecmis = json.load(open(f"{bg.CIKTI}/bist100.json", encoding="utf-8"))
    except FileNotFoundError:
        gecmis = {}
    duyuru, kid = donem_duyurusu(q, gecmis)
    for k, v in ((duyuru or {}).get("adlar") or {}).items():
        adlar.setdefault(k, v)
    duyurular = bg.liste_ayristir(son_liste_sayfasi())
    gu = ((gecmis.get("donemler") or {}).get(q) or {}).get("uyeler")
    bugun = dt.date.today().isoformat()
    t, son, uygulanan = teyit_et(uyeler, adlar, q, duyuru, duyurular, gu, bugun)
    simdi = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M")
    hepsi = all(v.get("gecti") for v in t.values())
    try:
        eski = {l.strip().split()[0] for l in open(YOL, encoding="utf-8") if l.strip() and not l.startswith("#")}
    except FileNotFoundError:
        eski = set()
    kayit = {"uretim_utc": simdi, "donem": q, "kaynak": kaynak, "veri_tarihi": vt, "duyuru_id": kid, "teyit": t,
             "hepsi_gecti": hepsi, "eski_listeye_gore": {"cikan": sorted(eski - son), "giren": sorted(son - eski)}}
    os.makedirs(os.path.dirname(TEYIT), exist_ok=True)
    json.dump(kayit, open(TEYIT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if not hepsi:
        print("TEYIT KALDI; config degistirilmedi: " + json.dumps({k: v for k, v in t.items() if not v.get("gecti")}, ensure_ascii=False))
        return 1
    yaz(son, kaynak, vt, q, t, uygulanan, simdi)
    print(f"config/bist100_uyeler.txt: {q}, {len(son)} pay, teyit GECTI | eski listeye gore cikan {sorted(eski - son)} giren {sorted(son - eski)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
