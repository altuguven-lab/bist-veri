#!/usr/bin/env python3
"""
PIT ENVANTERI (11.12.2026, paket115; dis inceleme: "geriye donuk aday siralamalarinda tarihsel uyelik varsayilan olsun").
Salt denetim: her data/<klasor>/deneme_kaydi.json icin o klasore yazan betikleri bulur ve hangi evrenle calistigini siniflar:
  PIT          : data/arsiv/endeks_uyelik_geri/bist100.json ya da data/endeks_uyelik/donemsel.json (o tarihteki gercek uyeler)
  BUGUNKU_LISTE: config/bist100_uyeler.txt (bugunku uyeler -> hayatta kalma yanliligi)
  SABIT_EVREN  : evren_oku() / sabit sembol listesi (bugun secilmis hisseler -> ayni yanlilik)
  BILINMIYOR
Hukumler degistirilmez; olumlu tarihsel hukumler (GECTI, TARIHSEL_TEYIT, KATKI_VAR, ZAYIF) PIT disi evrenle alindiysa isaretlenir.
Olcek icin: data/sagkalim_pit/sonuc.json (bugunku liste ile PIT arasi esit agirlikli yillik fark).
Cikti: data/pit_envanter/pit_envanter.json, pit_envanter.md
"""
import glob
import json
import os
import re

OLUMLU = {"GECTI", "TARIHSEL_TEYIT", "KATKI_VAR", "ZAYIF", "GECTI_ZAYIF"}
CIKTI = "data/pit_envanter"
YURURLUK = None
try:
    _m = json.load(open("config/kural13_mevcut.json", encoding="utf-8"))
    MEVCUT, MEVCUT_SAYI = set(_m["klasorler"]), _m.get("kayit_sayisi", {})
except Exception:                                                      # noqa: BLE001
    MEVCUT, MEVCUT_SAYI = set(), {}
EK_AILELER = [   # 11.12: yaml ile sayilan aileler (deneme_kaydi.json yok); olumlu tarihsel sonuc elle yazilir, kaynak gosterilir
    {"klasor": "aday_sinyaller (ADAY)", "betikler": ["aday_sinyaller.py"], "deneme": None,
     "olumlu": {"A4": "risk adayi (kuyruk kaybi iyilesmesi; data/aday_sinyaller)"},
     "pit_teyit": {"yol": "data/a4_pit/deneme_kaydi.json", "anahtar": "A4_PIT"},
     "not": "A1-A4 tarihsel kesif sabit 32 hisseyle; ileri olcum ayni evrenle (ileri donemde yanlilik yok, sonuc buyuk hisselere ozgu)"},
]


# 11.12 (paket128): deneme_kaydi klasoru icin PIT/ileri tekrari. Tekrar kesin hukum verdiyse (olumlu ya da olumsuz) isaret kalkar:
# sonuc artik bugunku listeye dayanmiyor. Bekleyen tekrar isareti kaldirmaz.
PIT_TEYIT = {"h_testleri": {"yol": "data/h2_ileri/deneme_kaydi.json", "anahtar": "H2_ILERI", "kapsar": ["H2"]}}
BEKLEYEN = {None, "BEKLIYOR", "ARA_RAPOR", "BASLATILMADI", "VERI_YETERSIZ"}


def evren_sinifi(kod):
    if re.search(r"^EVREN:\s*ILERI", kod, re.M):                     # 11.12 paket128: betik basliginda beyan (canli olay, secim yok)
        return "ILERI"
    if re.search(r"endeks_uyelik_geri/bist100\.json|endeks_uyelik/donemsel\.json|sagkalim_pit_duyarlilik", kod):
        return "PIT"
    if "bist100_uyeler.txt" in kod:
        return "BUGUNKU_LISTE"
    if re.search(r"evren_oku\(|SEMBOLLER\s*=|config/semboller|radar_sembol", kod):
        return "SABIT_EVREN"
    if re.search(r"XU030|XU100|\^XU", kod):
        return "ENDEKS"                  # hisse evreni yok; yalniz endeks (hayatta kalma yanliligi soz konusu degil)
    return "BILINMIYOR"


def yazanlar(klasor, betikler):
    out = []
    for b, kod in betikler.items():
        if re.search(rf"data/{re.escape(klasor)}\b", kod) and re.search(r"deneme_kaydi|json\.dump|to_csv|\.write\(", kod) \
                and not b.startswith(("brifing_", "arastirma_defteri", "hafta_", "saglik_")):
            out.append(b)
    return sorted(out)


def hukumler(yol):
    try:
        d = json.load(open(yol, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return {}
    h = {}
    for x in d.get("denemeler", []):
        for k, v in (x.get("hukum") or {}).items() if isinstance(x.get("hukum"), dict) else []:
            h[k] = v
    return h


def kural13_yururluk(yol="ARASTIRMA_CERCEVESI.md"):
    """Kural 13 satirinda 'ONAYLANDI GG.AA.YYYY' varsa o tarih (ISO); TASLAK ise None."""
    import datetime as _dt
    try:
        for satir in open(yol, encoding="utf-8"):
            if satir.lstrip().startswith("13.") and "Nokta-zaman evren" in satir:
                m = re.search(r"ONAYLANDI\s+(\d{2})\.(\d{2})\.(\d{4})", satir)
                return _dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat() if m else None
    except Exception:                                                  # noqa: BLE001
        return None
    return None


def ilk_commit_tarihi(yol):
    import subprocess
    try:
        out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cs", "--", yol], capture_output=True, text=True,
                             timeout=20).stdout.split()
        return out[-1] if out else None
    except Exception:                                                  # noqa: BLE001
        return None


def main():
    global YURURLUK
    YURURLUK = kural13_yururluk()
    betikler = {}
    for b in glob.glob("*.py"):
        if b.startswith("test_") or b == os.path.basename(__file__):
            continue
        try:
            betikler[b] = open(b, encoding="utf-8").read()
        except Exception:                                              # noqa: BLE001
            continue
    satir = []
    for yol in sorted(glob.glob("data/*/deneme_kaydi.json")):
        klasor = yol.split("/")[1]
        yz = yazanlar(klasor, betikler)
        siniflar = sorted({evren_sinifi(betikler[b]) for b in yz}) or ["BILINMIYOR"]
        temiz = [x for x in siniflar if x not in ("BILINMIYOR",)]
        if temiz == ["ILERI"]:
            evren = "ILERI"
        elif "PIT" in temiz and set(temiz) <= {"PIT", "ENDEKS"}:
            evren = "PIT"
        elif temiz == ["ENDEKS"]:
            evren = "ENDEKS"
        else:
            evren = "+".join(x for x in temiz if x != "ENDEKS") or "BILINMIYOR"
        h = hukumler(yol)
        try:
            from arastirma_defteri import kayit_say
            n_def = kayit_say(json.load(open(yol, encoding="utf-8")).get("denemeler", []))[0]
        except Exception:                                              # noqa: BLE001
            n_def = len(h)
        olumlu = {k: v for k, v in h.items() if v in OLUMLU}
        ilk = ilk_commit_tarihi(yol)
        # 11.12b: Actions sig klonda (fetch-depth 1) ilk commit tarihi son commit'i gosterir -> yururlukteki klasor listesi esas
        # 11.12 (paket120; kurul P1): muafiyet KAYIT duzeyinde. Yururlukteki kayit sayisindan sonraki her kayit evren_turu
        # PIT/ENDEKS tasimali (betik metninden siniflama tek basina kanit degil). Yeni klasorde tum kayitlar tabidir.
        try:
            kayitlar = json.load(open(yol, encoding="utf-8")).get("denemeler", [])
        except Exception:                                              # noqa: BLE001
            kayitlar = []
        yeni_kayit = kayitlar[MEVCUT_SAYI.get(klasor, 0):] if YURURLUK else []
        k13_kayit = [x.get("deneme_id") or f"#{i}" for i, x in enumerate(yeni_kayit, MEVCUT_SAYI.get(klasor, 0))
                     if x.get("evren_turu") not in ("PIT", "ENDEKS", "ILERI")]
        k13 = bool(k13_kayit)
        pt, teyit, kalan = PIT_TEYIT.get(klasor), None, dict(olumlu)
        if pt:
            teyit = hukumler(pt["yol"]).get(pt["anahtar"])
            if teyit not in BEKLEYEN:
                for k_ in pt["kapsar"]:
                    kalan.pop(k_, None)
        satir.append({"klasor": klasor, "betikler": yz, "evren": evren, "deneme": n_def, "olumlu": olumlu, "ilk_kayit": ilk,
                      "kural13": k13, "kural13_kayitlar": k13_kayit,
                      **({"pit_tekrari": f"{pt['anahtar']}={teyit}"} if pt else {}),
                      "isaret": bool(kalan) and evren not in ("PIT", "ENDEKS", "ILERI")})
    # deneme_kaydi.json'u olmayan (defterde yaml ile sayilan) ama tarihsel olumlu sonucu olan aileler: elle eklenir
    for ek in EK_AILELER:
        sn = sorted({evren_sinifi(betikler[x]) for x in ek["betikler"] if x in betikler}) or ["BILINMIYOR"]
        evren = "+".join(x for x in sn if x not in ("BILINMIYOR", "ENDEKS")) or sn[0]
        teyit = None
        if ek.get("pit_teyit"):                  # 11.12 paket122: PIT ile tekrarlanmis olumlu sonuc isaretten cikar
            teyit = hukumler(ek["pit_teyit"]["yol"]).get(ek["pit_teyit"]["anahtar"])
        not_ = ek["not"] + (f"; PIT tekrari {ek['pit_teyit']['anahtar']}={teyit}" if teyit else "")
        satir.append({"klasor": ek["klasor"], "betikler": ek["betikler"], "evren": evren, "deneme": ek.get("deneme"),
                      "olumlu": ek["olumlu"], "pit_tekrari": teyit,
                      "isaret": bool(ek["olumlu"]) and evren not in ("PIT", "ENDEKS") and teyit not in OLUMLU, "not": not_})
    try:
        sp = json.load(open("data/sagkalim_pit/sonuc.json", encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        sp = None
    s = {"klasor_sayisi": len(satir), "pit": sum(r["evren"] == "PIT" for r in satir), "endeks": sum(r["evren"] == "ENDEKS" for r in satir),
         "isaretli": [r["klasor"] for r in satir if r["isaret"]], "kural13_yururluk": YURURLUK,
         "kural13_ihlal": [r["klasor"] for r in satir if r.get("kural13")], "satirlar": satir,
         "sagkalim_olcegi": (sp or {}).get("E") if isinstance(sp, dict) else None}
    os.makedirs(CIKTI, exist_ok=True)
    json.dump(s, open(f"{CIKTI}/pit_envanter.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# PIT envanteri (salt denetim; hukum degistirmez)", "",
         f"{s['klasor_sayisi']} deneme klasoru; o tarihteki gercek uyelerle (PIT) calisan: {s['pit']}; yalniz endeks: {s['endeks']}. "
         "Olumlu tarihsel hukmu PIT disi evrenle alinanlar ISARETLI.",
         f"Kural 13 yururluk: {YURURLUK or 'TASLAK (yururlukte degil)'} | yururlukten sonra eklenip evren_turu PIT/ENDEKS/ILERI olmayan kayit: "
         f"{', '.join(s['kural13_ihlal']) or '-'}", "",
         "| Klasor | Evren | Deneme | Olumlu hukum | Isaret | Betik |", "|---|---|---|---|---|---|"]
    for r in satir:
        L.append(f"| {r['klasor']}{' *' if r.get('not') else ''} | {r['evren']} | {r['deneme']} | {', '.join(f'{k}={v}' for k, v in r['olumlu'].items()) or '-'}{(' (tekrar: ' + str(r['pit_tekrari']) + ')') if r.get('pit_tekrari') else ''} | "
                 f"{'**EVET**' if r['isaret'] else ''} | {', '.join(r['betikler'][:3])} |")
    L += ["", "* elle eklenen aile: " + "; ".join(f"{r['klasor']}: {r['not']}" for r in satir if r.get("not")),
          "", "Not: ileri donem olcumleri (her gun o gunun listesiyle secim) tanim geregi nokta-zamandir; BUGUNKU_LISTE riski "
          "yalniz GECMIS veride bugunku listeyle yapilan testler icindir. Siniflama betik metninden otomatik cikarilir; yaklasiktir.",
          "", "Kural (dis inceleme 10.12): yeni geriye donuk testlerde PIT evren varsayilandir; BUGUNKU_LISTE/SABIT_EVREN ile alinmis "
          "olumlu sonuc, PIT ile tekrarlanmadan karar dayanagi yapilmaz. Tekrar YENI deneme sayilir.", "",
          "Gozlem amaclidir, tavsiye degildir."]
    open(f"{CIKTI}/pit_envanter.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"PIT envanteri: {s['klasor_sayisi']} klasor, PIT {s['pit']}, isaretli {s['isaretli']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
