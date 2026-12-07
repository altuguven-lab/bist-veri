#!/usr/bin/env python3
"""RESMI SEKTOR HARITASI (07.12.2026, paket83). SALT VERI; birincil kaynak Borsa Istanbul.

Kaynak: Borsa Istanbul endeks agirlik dosyasi (endeks_agirlik_ds_genel.csv; veri_arsivi.py her degisiklikte
data/arsiv/endeks_agirlik/YYYY-MM-DD.csv.gz olarak arsivler). Dosyada BIST sektor endekslerinin (XBANK, XHOLD, XELKT ...)
uyeleri vardir. paket80'deki sektor_dogrulama "resmi uyelik depoda yok" varsaymisti; bu YANLISTI.

Kural: her pay, uyesi oldugu EN ALT duzey sektor endeksine atanir (ALT_SEKTOR sirasi; ilk eslesen). Alt sektoru olmayan
pay ana sektore (XUSIN/XUMAL/XUHIZ/XUTEK) duser; hicbiri yoksa "Bilinmiyor".
Onemli: h4_bilanco_surprizi.SEKTOR100 on kayitlidir ("sonuc gorulduktan sonra degistirilmez"); P5-P8 sektor sinirlari
ONU kullanmaya devam eder. Bu harita yeni calismalar (cikis ailesi, F1 ileri kayit) ve dogrulama icindir.

Cikti: data/arsiv/endeks_agirlik/sektor_resmi/harita.json (pay -> sektor endeksi + kaynak dosya tarihi), karsilastirma.json/md (SEKTOR100'e gore)
"""
import csv
import glob
import gzip
import io
import json
import os

CIKTI = "data/arsiv/endeks_agirlik/sektor_resmi"   # veri_arsivi_gunluk is akisi data/arsiv'i commit eder
# En alt duzey sektor endeksleri (BIST siniflamasi). Sira onemli: bir pay iki alt endekste ise ilk eslesen.
ALT_SEKTOR = {
    "XBANK": "Banka", "XSGRT": "Sigorta", "XFINK": "Finansal Kiralama Faktoring", "XAKUR": "Araci Kurumlar",
    "XGSYO": "Girisim Sermayesi YO", "XGMYO": "GYO", "XHOLD": "Holding ve Yatirim",
    "XELKT": "Elektrik", "XMADN": "Madencilik", "XMANA": "Metal Ana", "XMESY": "Metal Esya Makina",
    "XKMYA": "Kimya Petrol Plastik", "XGIDA": "Gida Icecek", "XTAST": "Tas Toprak", "XTEKS": "Tekstil Deri",
    "XKAGT": "Orman Kagit Basim", "XINSA": "Insaat", "XPTIC": "Perakende Ticaret", "XTTIC": "Toptan Ticaret",
    "XULAS": "Ulastirma", "XILTM": "Iletisim", "XBLSM": "Bilisim", "XSPOR": "Spor", "XKNKL": "Konaklama",
    "XTRZM": "Turizm", "XTCRT": "Ticaret",
}
ANA_SEKTOR = {"XUSIN": "Sinai (alt sektor yok)", "XUMAL": "Mali (alt sektor yok)", "XUHIZ": "Hizmetler (alt sektor yok)",
              "XUTEK": "Teknoloji (alt sektor yok)"}
# SEKTOR100 gruplarinin resmi karsiliklari (yalniz karsilastirma icin). Holding yapisi farki ayri sinif.
ESDEGER = {
    "Banka": {"XBANK"}, "FinansDiger": {"XSGRT", "XAKUR", "XFINK"}, "Holding": {"XHOLD"}, "Ulastirma": {"XULAS"},
    "Otomotiv": {"XMESY"}, "Dayanikli": {"XMESY"}, "Savunma": {"XMESY", "XBLSM"}, "Metal": {"XMANA"},
    "Madencilik": {"XMADN"}, "Enerji": {"XELKT"}, "Kimya": {"XKMYA"}, "Cimento": {"XTAST"}, "Insaat": {"XINSA"},
    "GYO": {"XGMYO"}, "Perakende": {"XPTIC"}, "Gida": {"XGIDA"}, "Telekom": {"XILTM"}, "Saglik": set(), "Spor": {"XSPOR"},
}


def son_dosya(kok="data/arsiv/endeks_agirlik"):
    d = sorted(glob.glob(f"{kok}/*.csv.gz"))
    return d[-1] if d else None


def uyelikler(yol):
    """{pay: set(endeks kodlari)}, veri tarihi (dosyadaki TARIH)."""
    acici = gzip.open if yol.endswith(".gz") else open
    with acici(yol, "rb") as f:
        metin = f.read().decode("utf-8", errors="replace")
    uy, tarih = {}, None
    for r in csv.reader(io.StringIO(metin), delimiter=";"):
        if len(r) < 10 or not r[1].startswith("X") or r[1] in ("INDEX CODE",):
            continue
        pay = r[9].split(".")[0].strip()
        if not pay or pay.upper() in ("PAY KODU", "EQUITY CODE"):
            continue
        uy.setdefault(pay, set()).add(r[1].strip())
        tarih = tarih or r[0].strip()
    return uy, tarih


def harita_kur(uy):
    out = {}
    for pay, e in uy.items():
        alt = next((k for k in ALT_SEKTOR if k in e), None)
        if alt:
            out[pay] = {"endeks": alt, "sektor": ALT_SEKTOR[alt]}
            continue
        ana = next((k for k in ANA_SEKTOR if k in e), None)
        out[pay] = {"endeks": ana, "sektor": ANA_SEKTOR[ana]} if ana else {"endeks": None, "sektor": "Bilinmiyor"}
    return out


def karsilastir(harita, eski):
    """eski: {pay: grup} (SEKTOR100). Siniflar: uyumlu, holding_yapisi, resmi_farkli, resmi_alt_sektor_yok, resmi_kayit_yok."""
    satir = []
    for pay, g in sorted(eski.items(), key=lambda t: (t[1], t[0])):
        r = harita.get(pay)
        if not r:
            sinif = "resmi_kayit_yok"
        elif r["endeks"] in ESDEGER.get(g, set()):
            sinif = "uyumlu"
        elif r["endeks"] == "XHOLD":
            sinif = "holding_yapisi"
        elif r["endeks"] in ANA_SEKTOR or r["endeks"] is None:
            sinif = "resmi_alt_sektor_yok"
        else:
            sinif = "resmi_farkli"
        satir.append({"pay": pay, "harita": g, "resmi_endeks": (r or {}).get("endeks"), "resmi_sektor": (r or {}).get("sektor"),
                      "sinif": sinif})
    return satir


def resmi_harita(kok="."):
    """Diger betikler icin: {pay: sektor adi} (en yeni arsiv dosyasi). Dosya yoksa bos."""
    yol = os.path.join(kok, CIKTI, "harita.json")
    try:
        return {p: v["sektor"] for p, v in json.load(open(yol, encoding="utf-8"))["harita"].items()}
    except Exception:
        return {}


def main():
    yol = son_dosya()
    if not yol:
        print("endeks agirlik arsivi yok")
        return 1
    uy, tarih = uyelikler(yol)
    H = harita_kur(uy)
    os.makedirs(CIKTI, exist_ok=True)
    json.dump({"kaynak": "Borsa Istanbul endeks agirlik dosyasi (birincil)", "dosya": os.path.basename(yol), "veri_tarihi": tarih,
               "pay_sayisi": len(H), "harita": dict(sorted(H.items()))},
              open(f"{CIKTI}/harita.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from h4_bilanco_surprizi import SEKTOR100
    K = karsilastir(H, dict(SEKTOR100))
    from collections import Counter
    say = Counter(r["sinif"] for r in K)
    json.dump({"veri_tarihi": tarih, "sayim": dict(say), "tablo": K}, open(f"{CIKTI}/karsilastirma.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    L = ["# Resmi sektor haritasi ve on kayitli harita (SEKTOR100) karsilastirmasi", "",
         f"Kaynak: Borsa Istanbul endeks agirlik dosyasi, veri tarihi {tarih} ({os.path.basename(yol)}). {len(H)} pay.", "",
         f"Sayim: {dict(say)}", "",
         "- uyumlu: harita grubu resmi alt sektorle ayni (Otomotiv/Dayanikli/Savunma resmi siniflamada 'Metal Esya Makina' altindadir)",
         "- holding_yapisi: BIST payi Holding ve Yatirim'da siniflar, harita faaliyet alanini kullanmis (gelenek farki)",
         "- resmi_farkli: resmi alt sektor baska (harita hatasi adayi)",
         "- resmi_alt_sektor_yok / resmi_kayit_yok: dosyada alt sektor uyeligi yok", "",
         "| Pay | Harita (SEKTOR100) | Resmi endeks | Resmi sektor | Sinif |", "|---|---|---|---|---|"]
    for r in K:
        if r["sinif"] != "uyumlu":
            L.append(f"| {r['pay']} | {r['harita']} | {r['resmi_endeks']} | {r['resmi_sektor']} | {r['sinif']} |")
    L += ["", "SEKTOR100 on kayitlidir; P5-P8 sektor sinirlari onu kullanmaya devam eder. Yeni calismalar bu resmi haritayi kullanir.",
          "Gozlem amaclidir, tavsiye degildir.", ""]
    open(f"{CIKTI}/karsilastirma.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
