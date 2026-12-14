"""
H2 ILERI DONEM TEYIDI (11.12.2026, paket128). ON KAYIT: ON_KAYIT_H2_ILERI.md (ONAYLANDI degilse calismaz).
EVREN: ILERI  (her olay o gun canli calisan alarm; hisse secimi yok)
27.10 H2 tanimi (h_testleri.h2_alarm) aynen; yalniz pencere 28.10.2026 -> 60. islem gunu. Ara rapor hukme girmez.
Cikti: data/h2_ileri/sonuc.json, sonuc.md, deneme_kaydi.json (yalniz ekleme). TAVSIYE DEGILDIR.
"""
import os, re, json, hashlib
from datetime import datetime, timezone

ON_KAYIT = "ON_KAYIT_H2_ILERI.md"
CIKTI = "data/h2_ileri"
CSV = "data/alarm_karne_olaylar.csv"
BAS, N_GUN, MIN_GUN = "2026-10-28", 60, 40
ESKI_TURLER = ["P1_KALITELI_AL", "P2_ADAY", "P2_DIP_DONUS", "P3_RADAR", "P3_SKOR_AL", "P4_HAZIRLIK", "SEKTOR_ROTASYONU"]


def onayli(yol=ON_KAYIT):
    return os.path.exists(yol) and re.search(r"ONAYLANDI\s+\d{2}\.\d{2}\.\d{4}", open(yol, encoding="utf-8").read()) is not None


def pencere():
    from golge_kiyas import islem_gunleri, tatil_kumesi, son_tamamlanmis_seans
    tat = tatil_kumesi()
    gunler = islem_gunleri(BAS, "2027-06-30", tat)[:N_GUN]
    return gunler[0], gunler[-1], son_tamamlanmis_seans(datetime.now(timezone.utc), tat)


def hukum(a, gun_sayisi_tamam):
    t = a.get("tum") or {}
    if not gun_sayisi_tamam:
        return "BEKLIYOR"
    if (t.get("gun") or 0) < MIN_GUN:
        return "VERI_YETERSIZ"
    return a.get("hukum")


def main():
    if not onayli():
        print("H2_ILERI: ON_KAYIT_H2_ILERI.md ONAYLANDI degil; calismadi.")
        return 0
    from h_testleri import h2_alarm
    bas, son, bugun = pencere()
    tamam = bugun >= son
    kesim = son if tamam else bugun
    ana = h2_alarm(bas=bas, son=kesim, yol=CSV)
    h = hukum(ana, tamam)
    sha = hashlib.sha256(open(CSV, "rb").read()).hexdigest()[:12] if os.path.exists(CSV) else None
    s = {"uretim_utc": datetime.now(timezone.utc).isoformat(), "pencere": [bas, son], "veri_kesimi": kesim,
         "durum": "TAMAM" if tamam else "ARA_RAPOR", "hukum": h, "girdi_sha256_12": sha,
         "on_kayit_sha256_12": hashlib.sha256(open(ON_KAYIT, "rb").read()).hexdigest()[:12],
         "birincil": ana,
         "bilgi_eski_7_tur": h2_alarm(bas=bas, son=kesim, turler=ESKI_TURLER, yol=CSV),
         "bilgi_birlesik_temmuz": h2_alarm(son=kesim, yol=CSV),
         "bilgi_27_10": {"n": 670, "gun": 57, "ort": 0.123, "t": 0.98, "hukum": "ZAYIF"}}
    os.makedirs(CIKTI, exist_ok=True)
    if os.path.exists(f"{CIKTI}/sonuc.json"):
        try:
            if json.load(open(f"{CIKTI}/sonuc.json", encoding="utf-8")).get("durum") == "TAMAM":
                print("H2_ILERI: hukum zaten yazilmis; dokunulmadi.")
                return 0
        except Exception:                                              # noqa: BLE001
            pass
    json.dump(s, open(f"{CIKTI}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    open(f"{CIKTI}/sonuc.md", "w", encoding="utf-8").write(md(s))
    from arastirma_defteri import deneme_ekle, evren_bilgisi
    deneme_ekle(f"{CIKTI}/deneme_kaydi.json", ON_KAYIT, {"H2_ILERI": h}, guncelleme_utc=s["uretim_utc"],
                **evren_bilgisi("ILERI", veri_kesim_tarihi=kesim))
    print(f"H2_ILERI: {s['durum']} {h} {(ana.get('tum') or {})}")
    return 0


def md(s):
    t = (s["birincil"].get("tum") or {})
    L = ["# H2 ileri dönem teyidi (H2_ILERI)", "",
         f"Üretim {s['uretim_utc'][:16]} UTC | pencere {s['pencere'][0]} → {s['pencere'][1]} | veri kesimi {s['veri_kesimi']} | "
         f"girdi `{s['girdi_sha256_12']}` | ön kayıt `{s['on_kayit_sha256_12']}`", "",
         "Gözlem amaçlıdır, tavsiye değildir. Kurallar: ON_KAYIT_H2_ILERI.md.", ""]
    if s["durum"] != "TAMAM":
        L += ["**ARA RAPOR — hükme girmez; erken durdurma yapılmaz.**", ""]
    L += [f"**Hüküm: {s['hukum']}**", "",
          "| | olay | gün | ort. avantaj (puan) | t |", "|---|---|---|---|---|",
          f"| Birincil (tüm YUKARI) | {t.get('n')} | {t.get('gun')} | {t.get('ort')} | {t.get('t')} |"]
    for ad, k in (("Bilgi: 27.10'daki 7 tür", "bilgi_eski_7_tur"), ("Bilgi: Temmuz → kesim birleşik", "bilgi_birlesik_temmuz")):
        x = s[k].get("tum") or {}
        L.append(f"| {ad} | {x.get('n')} | {x.get('gun')} | {x.get('ort')} | {x.get('t')} |")
    b = s["bilgi_27_10"]
    L += [f"| 27.10 testi (görülmüş veri) | {b['n']} | {b['gun']} | {b['ort']} | {b['t']} |", "",
          "Pozitif avantaj: kapanışta girmek alarm fiyatından daha ucuz.", "",
          f"- Seans dilimi: {s['birincil'].get('seans_dilimi')}", f"- Tür: {s['birincil'].get('tur')}"]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    raise SystemExit(main())
