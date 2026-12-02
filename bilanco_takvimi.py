"""
BILANCO TAKVIMI (18.08.2026) - SALT OKUMA, brifing girdisi

SORUN: Bu haftanin en buyuk dort fiyat hareketinin dordu de bilanco ya
da KAP kaynakliydi (MGROS %-9.2, BIMAS %+6.2, ASTOR %+9.9, ASTOR TEIAS
sozlesmesi) ve brifing hicbirini gormedi. Sebep: haber kanali bozuk
(KAP ham 100 / suzulen 0) ve "portfoy sembollerine haber yok" satiri
dunya hakkinda bilgi degil, boru hattinin ariza raporuydu.

COZUM: Bilanco tarihleri DETERMINISTIK. Arama sorgusuyla degil,
takvim dosyasiyla tasinir. Bu betik data/bilanco_takvimi.json'u okur
ve brifinge hazir iki sey uretir:
  1. Pencere: bugun/yarin aciklama bekleyenler, dun aciklayanlar
  2. RISK BAYRAGI: acik pozisyonlardan hangisi bilanco penceresinde

Ikincisi asil onemli olan. MGROS bir gunde %9.2 gosterdi; bilanco gunu
stop mesafesi ve pozisyon boyutu ayni olamaz. IP-1'de "olay oncesi
testere" zaafi zaten belgelenmisti - bu, o zaafin eksik girdisi.

KIRMIZI CIZGI: Pine'a dokunmaz, sinyal uretmez, karar dosyasina
yazmaz. Tek ciktisi data/denetim/bilanco_uyari.json ve stdout.

ONEMLI KURAL: takvim dosyasi TAHMIN TASIMAZ. Bilinmeyen tarih null
kalir ve bu betik onu "BILINMIYOR" olarak raporlar. Uydurulmus bir
tarih, tarihi olmamasindan daha kotudur - risk katmanini yanlis yone
kilitler ve yanlis guven verir.
"""
from json_atomik_yaz import atomik_json_yaz
import datetime
import json
import sys

TAKVIM_YOL = "data/bilanco_takvimi.json"
# 23.11 (paket56, kurul 21.11): gerceklesmis aciklama tarihleri KAP arsivinden (birincil) doldurulur.
KAP_YOL = "data/kap_finansal_rapor_tarihleri.json"
CEYREK = {"03": "Q1", "06": "Q2", "09": "Q3", "12": "Q4"}
PORTFOY_YOL = "data/portfoy.json"
CIKTI = "data/denetim/bilanco_uyari.json"

ONCE_GUN = 2   # kac gun onceden uyar
SONRA_GUN = 1  # kac gun sonrasina kadar "dun acikladi" say


def _tarih(s):
    return datetime.date.fromisoformat(s) if s else None


def _aktif_donem(takvim, bugun):
    """Bugune en yakin, henuz kapanmamis donem. Son tarihi gecmis
    donemler de raporlanir (gecikmis aciklama olabilir)."""
    adaylar = []
    for ad, d in takvim["donemler"].items():
        sk = _tarih(d.get("son_tarih_konsolide"))
        if sk is None or (bugun - sk).days <= 30:
            adaylar.append((ad, d))
    return adaylar


def kap_doldur(semboller):
    """KAP arsivindeki ilk finansal rapor bildirimi tarihini (TR yerel) ilgili _aciklama alanina yazar.
    Takvimdeki derleme tarihi farkliysa KAP esas alinir ve fark celiski olarak raporlanir.
    Takvim DOSYASI degismez; duzeltme yalniz bu kosunun ciktisinda gorunur."""
    try:
        with open(KAP_YOL, encoding="utf-8") as f:
            kayitlar = json.load(f).get("kayitlar", [])
    except Exception as e:
        print(f"UYARI: KAP arsivi okunamadi -> {e}", file=sys.stderr)
        return [], []
    ilk = {}
    for k in kayitlar:
        s, d, z = k.get("sembol"), k.get("donem") or "", (k.get("yayin_yerel") or "")[:10]
        if s not in semboller or "/" not in d or not z:
            continue
        yil, ay = d.split("/")
        alan = f"{yil}{CEYREK.get(ay, '')}_aciklama"
        if alan.endswith("_aciklama") and CEYREK.get(ay):
            if (s, alan) not in ilk or z < ilk[(s, alan)][0]:
                ilk[(s, alan)] = (z, k.get("disclosureIndex"))
    doldurulan, celiski = [], []
    for (s, alan), (z, idx) in sorted(ilk.items()):
        kayit = semboller[s]
        eski = kayit.get(alan)
        if eski == z:
            continue
        if alan not in kayit and not any(a.endswith("_aciklama") and a[:4] == alan[:4] for a in kayit):
            continue  # takvimin izlemedigi yil: dosyayi sisirme
        if eski and eski != z:
            celiski.append({"konu": f"{s} {alan[:-9]} aciklama tarihi",
                            "degerler": [f"takvim {eski}", f"KAP {z} (bildirim {idx})"], "esas": "KAP"})
        kayit[alan] = z
        kayit[alan[:-9] + "_kaynak"] = "KAP_ARSIV"
        doldurulan.append({"sembol": s, "donem": alan[:-9], "tarih": z, "onceki": eski, "kap_bildirim": idx})
    return doldurulan, celiski


def evren():
    """config/universe.yml symbols listesi (yalniz '- KOD' satirlari)."""
    try:
        out, bolum = [], None
        for l in open("config/universe.yml", encoding="utf-8"):
            if l and not l[0].isspace() and l.strip().endswith(":"):
                bolum = l.strip()[:-1]
            elif bolum == "symbols" and l.strip().startswith("- "):
                out.append(l.strip()[2:].split("#")[0].strip())
        return out
    except Exception:
        return []


def evren_tamamla(takvim, bugun):
    """01.12 (paket64, kurul 21.11 aksiyon 5): takvim dosyasinda olmayan evren hisseleri (TCELL, TRALT) ve
    henuz tanimlanmamis cari donem (2026Q4) yalniz BU KOSUNUN bellegine eklenir; tarih alanlari bos (null) acilir,
    boylece KAP arsivi doldurur. Takvim DOSYASI degismez ve TAHMIN TASIMAZ (son tarih uydurulmaz)."""
    eklenen_sembol, eklenen_donem = [], []
    semboller = takvim["semboller"]
    yil = bugun.year
    # bugunun ceyregi ve bir onceki ceyrek izlenir (Q4: donem sonu 31.12; son tarih bilinmiyor)
    cari = [f"{yil}Q{(bugun.month - 1) // 3 + 1}"]
    onceki_q = (bugun.month - 1) // 3
    cari.insert(0, f"{yil}Q{onceki_q}" if onceki_q else f"{yil - 1}Q4")
    for ad in cari:
        if ad not in takvim["donemler"]:
            ay = {"Q1": "03-31", "Q2": "06-30", "Q3": "09-30", "Q4": "12-31"}[ad[4:]]
            takvim["donemler"][ad] = {"donem_sonu": f"{ad[:4]}-{ay}", "son_tarih_konsolide": None,
                                      "dogrulama_durumu": "TANIMSIZ",
                                      "dogrulama_notu": "Kosu sirasinda eklendi (paket64); yasal son tarih birincil kaynaktan girilmeli."}
            eklenen_donem.append(ad)
    for s in evren():
        if s not in semboller:
            semboller[s] = {"sirket": None, "sektor": None, "kaynak": "BILINMIYOR",
                            "not": "Evrende var, takvim dosyasinda yok (kosu sirasinda eklendi, paket64)."}
            eklenen_sembol.append(s)
        for ad in cari:
            semboller[s].setdefault(f"{ad}_aciklama", None)
    return eklenen_sembol, eklenen_donem


def main():
    try:
        with open(TAKVIM_YOL, encoding="utf-8") as f:
            takvim = json.load(f)
    except Exception as e:
        print(f"HATA: takvim okunamadi -> {e}", file=sys.stderr)
        return
    _bugun = datetime.datetime.now(datetime.timezone.utc).date()
    eklenen_sembol, eklenen_donem = evren_tamamla(takvim, _bugun)

    try:
        with open(PORTFOY_YOL, encoding="utf-8") as f:
            acik = {p["sembol"] for p in json.load(f)["acik_pozisyonlar"]}
    except Exception:
        acik = set()
        print("UYARI: portfoy okunamadi - risk bayragi uretilmeyecek",
              file=sys.stderr)

    bugun = datetime.datetime.now(datetime.timezone.utc).date()
    semboller = takvim["semboller"]
    kap_doldurulan, kap_celiski = kap_doldur(semboller)

    bekleyen, aciklayan, bilinmeyen, risk = [], [], [], []

    for sembol, kayit in semboller.items():
        tarihler = {k: _tarih(v) for k, v in kayit.items()
                    if k.endswith("_aciklama")}
        gecerli = {k: t for k, t in tarihler.items() if t is not None}

        kaynak = kayit.get("kaynak", "BILINMIYOR")
        if kaynak == "BILINMIYOR" and any(v == "KAP_ARSIV" for k, v in kayit.items() if k.endswith("_kaynak")):
            kaynak = "KAP_ARSIV"

        if not gecerli:
            bilinmeyen.append({"sembol": sembol, "kaynak": kaynak})
            if sembol in acik:
                risk.append({"sembol": sembol, "durum": "TARIH BILINMIYOR",
                             "kaynak": kaynak,
                             "not": "acik pozisyon, bilanco tarihi yok"})
            continue

        for alan, t in gecerli.items():
            fark = (t - bugun).days
            donem = alan.replace("_aciklama", "")
            if 0 <= fark <= ONCE_GUN:
                bekleyen.append({"sembol": sembol, "donem": donem,
                                 "tarih": str(t), "gun_kaldi": fark,
                                 "kaynak": kaynak,
                                 "acik_pozisyon": sembol in acik})
                if sembol in acik:
                    risk.append({
                        "sembol": sembol, "durum": "BILANCO PENCERESI",
                        "tarih": str(t), "gun_kaldi": fark,
                        "kaynak": kaynak,
                        "not": "stop mesafesi ve pozisyon boyutu gozden "
                               "gecirilmeli (MGROS 12.08: bir gunde %-9.2)"
                               + (" | TARIH SADECE DERLEME - sirket revize "
                                  "edebilir" if kaynak == "DERLEME_BEKLENTI"
                                  else ""),
                    })
            elif -SONRA_GUN <= fark < 0:
                aciklayan.append({"sembol": sembol, "donem": donem,
                                  "tarih": str(t), "kaynak": kaynak,
                                  "not": kayit.get("not", ""),
                                  "acik_pozisyon": sembol in acik})

    # 23.11 (paket56): son tarihi gecmis donemde ne takvimde ne KAP arsivinde aciklama tarihi olmayanlar
    eksik_donem, temelde_var = [], []
    # 02.12 (paket67): KAP tarih arsivi bazi bildirimleri kaciriyor (EKGYO 2026/09). Temel veri (temel_carpan*.json
    # son_bilanco, Is Yatirim mali tablolari) o donemi iceriyorsa bilanco aciklanmistir: alarm yerine bilgi notu.
    temel_son = {}
    for yol in ("data/temel_carpan_bist100.json", "data/temel_carpan.json"):
        try:
            for s_, v_ in (json.load(open(yol, encoding="utf-8")).get("semboller") or {}).items():
                if v_.get("son_bilanco"):
                    temel_son[s_] = v_["son_bilanco"]
        except Exception:
            pass
    ay_q = {"Q1": "03", "Q2": "06", "Q3": "09", "Q4": "12"}
    for ad, d in takvim["donemler"].items():
        st = _tarih(d.get("son_tarih_konsolide"))
        if st and st < bugun:
            for s, kayit in semboller.items():
                if not kayit.get(f"{ad}_aciklama"):
                    donem_kodu = f"{ad[:4]}/{ay_q.get(ad[4:], '')}"
                    if temel_son.get(s, "") >= donem_kodu:
                        temelde_var.append({"sembol": s, "donem": ad, "temel_son_bilanco": temel_son[s],
                                            "not": "Bilanco temel veride var; KAP tarih arsivinde bildirim kaydi yok (tarih bilinmiyor)."})
                        continue
                    eksik_donem.append({"sembol": s, "donem": ad, "son_tarih": str(st),
                                        "not": "KAP arsivinde bildirim yok - KAP'ta elle kontrol edilmeli"})

    # Donem son tarihleri (evren geneli uyari)
    donem_uyari = []
    for ad, d in _aktif_donem(takvim, bugun):
        for alan in ("son_tarih_konsolide_olmayan", "son_tarih_konsolide"):
            t = _tarih(d.get(alan))
            if t and 0 <= (t - bugun).days <= 5:
                donem_uyari.append({"donem": ad, "tur": alan,
                                    "tarih": str(t),
                                    "gun_kaldi": (t - bugun).days})

    sonuc = {
        "zaman_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "bugun": str(bugun),
        "bekleyen": sorted(bekleyen, key=lambda x: x["gun_kaldi"]),
        "aciklayan": aciklayan,
        "donem_son_tarih_uyarisi": donem_uyari,
        "risk_bayragi": risk,
        "tarihi_bilinmeyen": sorted(bilinmeyen, key=lambda x: x["sembol"]),
        "celiskiler": [c for c in takvim.get("_celiskiler", [])
                       if not any(c.get("konu", "").startswith(f"{x['sembol']} {x['donem']} aciklama") for x in kap_doldurulan)]
                      + kap_celiski,
        "son_tarihi_gecmis_eksik": eksik_donem,
        "temel_veride_var_kap_tarihi_yok": temelde_var,
        "kap_doldurulan": kap_doldurulan,
        "kosu_sirasinda_eklenen": {"semboller": eklenen_sembol, "donemler": eklenen_donem,
                                   "not": "takvim dosyasina islenmesi gerekir (Baskan commit eder)"},
        "kapsama": {
            "toplam_sembol": len(semboller),
            "tarihi_olan": len(semboller) - len(bilinmeyen),
            "kapsama_pct": round(
                100 * (len(semboller) - len(bilinmeyen)) / len(semboller), 1),
            "celiskili": sum(1 for x in bilinmeyen
                             if x["kaynak"] == "CELISKILI"),
        },
    }
    atomik_json_yaz(CIKTI, sonuc)

    print(f"BILANCO TAKVIMI — {bugun}")
    print(f"Kapsama: {sonuc['kapsama']['tarihi_olan']}/"
          f"{sonuc['kapsama']['toplam_sembol']} sembolde tarih var "
          f"(%{sonuc['kapsama']['kapsama_pct']})")

    if donem_uyari:
        print("\nDONEM SON TARIHI YAKLASIYOR")
        for u in donem_uyari:
            print(f"  {u['donem']} {u['tur']}: {u['tarih']} "
                  f"({u['gun_kaldi']} gun)")

    if bekleyen:
        print("\nBILANCO BEKLEYENLER")
        for b in bekleyen:
            poz = " [ACIK POZISYON]" if b["acik_pozisyon"] else ""
            print(f"  {b['sembol']:7} {b['donem']} {b['tarih']} "
                  f"({b['gun_kaldi']} gun) [{b['kaynak']}]{poz}")
    else:
        print("\nBilanco bekleyen yok (bilinen tarihler icinde)")

    if aciklayan:
        print("\nDUN/BUGUN ACIKLAYANLAR")
        for a in aciklayan:
            print(f"  {a['sembol']:7} {a['donem']} {a['tarih']}"
                  f"{'  ' + a['not'] if a['not'] else ''}")

    if risk:
        print("\n*** RISK BAYRAGI — ACIK POZISYONLAR ***")
        for r in risk:
            print(f"  {r['sembol']:7} {r['durum']} — {r['not']}")

    if sonuc["kapsama"]["kapsama_pct"] < 50:
        print(f"\nUYARI: sembollerin %"
              f"{100 - sonuc['kapsama']['kapsama_pct']:.0f}'inde tarih YOK. "
              "Bu betigin sessizligi 'bilanco yok' ANLAMINA GELMEZ.")
        print("Tarihi bilinmeyenler: " + ", ".join(
            f"{x['sembol']}({x['kaynak']})"
            for x in sonuc["tarihi_bilinmeyen"]))

    if eksik_donem:
        print("\nSON TARIHI GECMIS, ACIKLAMA TARIHI YOK")
        for x in eksik_donem:
            print(f"  {x['sembol']:7} {x['donem']} (son tarih {x['son_tarih']})")

    if sonuc["celiskiler"]:
        print("\nCOZULMEMIS CELISKILER")
        for c in sonuc["celiskiler"]:
            print(f"  {c['konu']}: {' vs '.join(c['degerler'])}"
                  + (f"  -> {c['esas']} esas alindi" if c.get("esas") else ""))


if __name__ == "__main__":
    main()
