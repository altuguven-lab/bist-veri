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
    from arastirma_defteri import durum_onay_tarihi          # 14.12 (paket132): yalniz Durum satiri
    return durum_onay_tarihi(yol) is not None


def pencere():
    from golge_kiyas import islem_gunleri, tatil_kumesi, son_tamamlanmis_seans
    tat = tatil_kumesi()
    gunler = islem_gunleri(BAS, "2027-06-30", tat)[:N_GUN]
    return gunler[0], gunler[-1], son_tamamlanmis_seans(datetime.now(timezone.utc), tat)


def arsiv_kapsami():
    """Girdi CSV'sinde aylik YUKARI olay sayisi ve son arsiv kurtarma ozeti."""
    out = {}
    try:
        import pandas as pd
        d = pd.read_csv(CSV)
        d = d[d["yon"] == "YUKARI"]
        out["aylik_yukari_olay"] = {k: int(v) for k, v in d.groupby(d["taban_gun"].astype(str).str[:7]).size().items()}
    except Exception as e:                                             # noqa: BLE001
        out["hata"] = str(e)[:100]
    try:
        k = json.load(open("data/arsiv/kurtarma_raporu.json", encoding="utf-8"))
        out["son_kurtarma"] = {"utc": k.get("uretim_utc"), "eklenen": k.get("eklenen_toplam"), "ay": k.get("ay")}
    except Exception:                                                  # noqa: BLE001
        pass
    return out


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
    # 15.12 (paket134): grup-ardisik (ON_KAYIT_ARDISIK.md). n = pencerede kesime kadar gecen islem gunu.
    import ardisik_karar as ak
    from golge_kiyas import islem_gunleri, tatil_kumesi
    n_gun = len(islem_gunleri(bas, kesim, tatil_kumesi()))
    tt = ana.get("tum") or {}
    # 16.12 (paket152): resmi bakis kaydi (data/ardisik/H2_ILERI.jsonl). Atlanan bakis, pencerenin ilk b islem gunu kesimiyle yeniden kurulur.
    gunler = islem_gunleri(bas, kesim, tatil_kumesi())

    def _onek(o):
        return (h2_alarm(bas=bas, son=o[-1], yol=CSV).get("tum") or {}) if o else {}
    ard = ak.kayitli_karar("H2_ILERI", tt.get("t"), n_gun, ek_kosul=(tt.get("ort") or 0) > 0.10, gozlem=gunler,
                           z_fn=lambda o: _onek(o).get("t"), ek_fn=lambda o: (_onek(o).get("ort") or 0) > 0.10, veri_kesimi=str(kesim), tarihler=gunler)
    if ard.get("onayli"):
        if ard.get("durum") in ("ERKEN_GECTI", "SON_GECTI"):
            h = "GECTI" + (" (erken)" if ard["durum"] == "ERKEN_GECTI" else "")
            tamam = True
        elif ard.get("durum") == "BEYHUDE":
            h = "ZAYIF (erken, beyhude)" if (tt.get("ort") or 0) > 0 else "ELENDI (erken, beyhude)"
            tamam = True
        elif ard.get("durum") == "SON_GECMEDI" and h == "GECTI":
            h = "ZAYIF"                                               # ardisik son esik (2,49) sabit esigin (2,39) ustunde
    sha = hashlib.sha256(open(CSV, "rb").read()).hexdigest()[:12] if os.path.exists(CSV) else None
    s = {"uretim_utc": datetime.now(timezone.utc).isoformat(), "pencere": [bas, son], "veri_kesimi": kesim,
         "durum": "TAMAM" if tamam else "ARA_RAPOR", "hukum": h, "girdi_sha256_12": sha, "ardisik": ard,
         "on_kayit_sha256_12": hashlib.sha256(open(ON_KAYIT, "rb").read()).hexdigest()[:12],
         "birincil": ana,
         "bilgi_eski_7_tur": h2_alarm(bas=bas, son=kesim, turler=ESKI_TURLER, yol=CSV),
         "bilgi_birlesik_temmuz": h2_alarm(son=kesim, yol=CSV),
         "bilgi_27_10": {"n": 670, "gun": 57, "ort": 0.123, "t": 0.98, "hukum": "ZAYIF"},
         # 14.12 (paket132; dis inceleme): pencere parcalari ve arsiv kapsami (bilgi; hukum tum pencere)
         "bilgi_parca": {"tarihsel_tekrar_28.10-11.12": h2_alarm(bas=bas, son=min(kesim, "2026-12-11"), yol=CSV),
                         "ileri_12.12-": h2_alarm(bas="2026-12-12", son=kesim, yol=CSV) if kesim >= "2026-12-12" else None},
         "arsiv_kapsami": arsiv_kapsami()}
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
    a_ = s.get("ardisik") or {}
    L += [f"**Hüküm: {s['hukum']}**", "",
          f"Grup-ardışık ({'ONAYLI' if a_.get('onayli') else 'bilgi; ON_KAYIT_ARDISIK onaysız'}): {a_.get('n')}/{a_.get('N')} işlem günü, durum {a_.get('durum')}, "
          f"bu/sonraki bakışın eşiği z ≥ {a_.get('esik', a_.get('sonraki_esik'))}, koşullu güç {a_.get('kosullu_guc')}.", "",
          "| | olay | gün | ort. avantaj (puan) | t |", "|---|---|---|---|---|",
          f"| Birincil (tüm YUKARI) | {t.get('n')} | {t.get('gun')} | {t.get('ort')} | {t.get('t')} |"]
    for ad, k in (("Bilgi: 27.10'daki 7 tür", "bilgi_eski_7_tur"), ("Bilgi: Temmuz → kesim birleşik", "bilgi_birlesik_temmuz")):
        x = s[k].get("tum") or {}
        L.append(f"| {ad} | {x.get('n')} | {x.get('gun')} | {x.get('ort')} | {x.get('t')} |")
    b = s["bilgi_27_10"]
    for ad, x in (s.get("bilgi_parca") or {}).items():
        x = (x or {}).get("tum") or {}
        L.append(f"| Bilgi: {ad.replace('_', ' ')} | {x.get('n')} | {x.get('gun')} | {x.get('ort')} | {x.get('t')} |")
    L += [f"| 27.10 testi (görülmüş veri) | {b['n']} | {b['gun']} | {b['ort']} | {b['t']} |", "",
          f"Arşiv kapsamı: {s.get('arsiv_kapsami')}", "",
          "Pozitif avantaj: kapanışta girmek alarm fiyatından daha ucuz.", "",
          f"- Seans dilimi: {s['birincil'].get('seans_dilimi')}", f"- Tür: {s['birincil'].get('tur')}"]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    raise SystemExit(main())
