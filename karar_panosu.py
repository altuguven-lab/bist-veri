"""
KARAR PANOSU (15.12.2026, paket134) - SALT BILGI. Acik testlerin tek tablo halinde nerede oldugu ve en erken ne zaman karar
verebilecegi. Kaynak dosyalari okur, hesap yapmaz (grup-ardisik durum testlerin kendi sonuc dosyalarindan gelir).
Cikti: data/karar_panosu.md / .json; brifing_on_kontrol.py ayni ozeti hazirlik dosyasina koyar.
"""
import json, os, datetime as dt

import ardisik_karar as ak


def oku(yol):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return None


def _gunler(bas, n):
    """bas gununden itibaren n. islem gunu (bas dahil 1)."""
    try:
        from golge_kiyas import islem_gunleri, tatil_kumesi
        L = islem_gunleri(bas, (dt.date.fromisoformat(bas) + dt.timedelta(days=n * 2 + 30)).isoformat(), tatil_kumesi())
        return L[n - 1] if 0 < n <= len(L) else None
    except Exception:                                                  # noqa: BLE001
        return None


def satirlar():
    out = []
    # aday tablosu: olculen gun n; n. olculebilir gun = (onay sonrasi ilk kayit gunu + n-1 seans) + 10 seans
    s = oku("data/aday_tablosu/sonuc.json") or {}
    oz = s.get("ozet") or {}
    a = oz.get("ardisik") or ak.test_karari("ADAY_TABLOSU", oz.get("nw_t"), oz.get("olculen_gun") or 0)
    ilk = "2026-12-11"
    tahmin = lambda n: _gunler(ilk, n + 10)                            # noqa: E731
    out.append({"test": "Aday tablosu", "olcu": f"{oz.get('olculen_gun', 0)}/60 olculen gun", "z": oz.get("nw_t"),
                "durum": oz.get("hukum", "BEKLIYOR"), "ardisik": a.get("durum"), "sonraki_esik": a.get("sonraki_esik"),
                "kosullu_guc": a.get("kosullu_guc"),
                "ilk_karar_imkani": tahmin(15), "sabit_hukum": tahmin(60), "onayli": a.get("onayli")})
    # H2
    h = oku("data/h2_ileri/sonuc.json") or {}
    a = h.get("ardisik") or {}
    if not a and h.get("veri_kesimi"):                                 # eski bicim sonuc: ardisik durumu buradan hesapla
        try:
            from golge_kiyas import islem_gunleri, tatil_kumesi
            n = len(islem_gunleri("2026-10-28", h["veri_kesimi"], tatil_kumesi()))
            tt = (h.get("birincil") or {}).get("tum") or {}
            a = ak.test_karari("H2_ILERI", tt.get("t"), n, ek_kosul=(tt.get("ort") or 0) > 0.10)
        except Exception:                                              # noqa: BLE001
            a = {}
    out.append({"test": "H2 (kapanis girisi)", "olcu": f"{a.get('n', '?')}/60 islem gunu", "z": (h.get("birincil") or {}).get("tum", {}).get("t"),
                "durum": h.get("hukum", "BEKLIYOR"), "ardisik": a.get("durum"), "sonraki_esik": a.get("sonraki_esik", a.get("esik")),
                "kosullu_guc": a.get("kosullu_guc"), "ilk_karar_imkani": "2026-12-19 (Cumartesi raporu)", "sabit_hukum": "2027-01-21",
                "onayli": a.get("onayli")})
    # P2
    p = oku("data/portfoy_kiyas/sonuc.json") or {}
    hb = (p.get("asama_B") or {}).get("hukum") or {}
    bas = p.get("kayit_tarihi")
    for k in ("P2a", "P2b", "P3"):
        v = hb.get(k) or {}
        a = v.get("ardisik") or {}
        out.append({"test": f"P2 / {k}", "olcu": f"{a.get('n', v.get('gun', '?'))}/120 islem gunu", "z": a.get("z"),
                    "durum": v.get("hukum", "BEKLIYOR"), "ardisik": a.get("durum"), "sonraki_esik": a.get("sonraki_esik"),
                    "kosullu_guc": a.get("kosullu_guc"),
                    "ilk_karar_imkani": _gunler(bas, 41) if bas else None, "sabit_hukum": _gunler(bas, 121) if bas else None,
                    "onayli": a.get("onayli")})
    # H14 (zaten grup-ardisik)
    h14 = oku("data/h14/ara_bakis.json") or {}
    son = (h14.get("bakislar") or [{}])[-1]
    for ad, v in (son.get("sonuc") or {}).items():
        out.append({"test": f"H14 / {ad}", "olcu": f"{v.get('farkli_gun', v.get('G', '?'))} gun", "z": v.get("t_kume") or v.get("t"),
                    "durum": v.get("durum"), "ardisik": "haftalik (kendi on kaydi)", "sonraki_esik": None, "kosullu_guc": None,
                    "ilk_karar_imkani": "her Cuma aksami / Cumartesi", "sabit_hukum": "2027-04-30", "onayli": True})
    # H6 (aylik sayim): GECTI hala mumkun mu?
    g = oku("data/h6/golge.json") or {}
    pf = [g["aylar"][m].get("performans") for m in sorted(g.get("aylar") or {})]
    tamam = [x for x in pf if x]
    for grp in ("G1", "G2"):
        pos = sum(1 for x in tamam if (x.get(grp) or {}).get("net_ew", 0) > 0)
        kalan = 12 - len(tamam)
        out.append({"test": f"H6 gölge / {grp}", "olcu": f"{len(tamam)}/12 ay", "z": None,
                    "durum": (g.get("hukum") or {}).get("durum"),
                    "ardisik": "GECTI imkansiz" if pos + kalan < 7 else f"GECTI icin kalan {kalan} ayin en az {max(0, 7 - pos)}'i pozitif olmali",
                    "sonraki_esik": None, "kosullu_guc": None, "ilk_karar_imkani": "-", "sabit_hukum": "2027-11", "onayli": True})
    return out


def md(sat, onay):
    L = ["# Karar panosu (acik testler)", "",
         f"Uretim {dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M')} UTC. Grup-ardisik kural (ON_KAYIT_ARDISIK.md): "
         + ("**ONAYLI** - erken hukum ve beyhudelik resmi bakislarda gecerli." if onay else "TASLAK - asagidaki ardisik durumlar yalniz bilgi."),
         "Gozlem amaclidir, tavsiye degildir. Hicbir satir alim-satim sinyali degildir.", "",
         "| Test | Ilerleme | z | Hukum | Ardisik durum | Sonraki esik (z) | Kosullu guc | En erken karar imkani | Sabit kuralla hukum |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in sat:
        L.append(f"| {r['test']} | {r['olcu']} | {r['z'] if r['z'] is not None else '-'} | {r['durum']} | {r['ardisik']} | "
                 f"{r['sonraki_esik'] if r['sonraki_esik'] is not None else '-'} | {r['kosullu_guc'] if r['kosullu_guc'] is not None else '-'} | "
                 f"{r['ilk_karar_imkani'] or '-'} | {r['sabit_hukum'] or '-'} |")
    L += ["", "Kosullu guc: tasarim etkisi kalan surede gerceklesirse sonda esigi asma olasiligi. Resmi bakista %10'un altindaysa (bilgi orani >= 1/3) "
          "test BEYHUDE diye durur (onayliysa)."]
    return "\n".join(L) + "\n"


def main():
    sat = satirlar()
    onay = ak.onayli()
    os.makedirs("data", exist_ok=True)
    json.dump({"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "ardisik_onayli": onay, "testler": sat},
              open("data/karar_panosu.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    open("data/karar_panosu.md", "w", encoding="utf-8").write(md(sat, onay))
    return sat


if __name__ == "__main__":
    for r in main():
        print(r)
