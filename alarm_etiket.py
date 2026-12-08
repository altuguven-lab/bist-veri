#!/usr/bin/env python3
"""ALARM ETIKETI (07.12.2026, paket83). SALT GOSTERIM KURALI; Pine'a, karne hukum kurallarina ve olcume dokunmaz.

Neden: alarm karnesinde kenari kanitlanmamis turler (KENAR_YOK, YETERSIZ_ORNEK) Telegram'da ve brifingde "GIRIS"/"CIKIS"
diye, yani islem sinyali gibi gorunuyordu. Bu betik her tura karnedeki hukmune gore bir ETIKET verir:
    KALITELI                      -> AKSIYON  (kenar kanitli; GIRIS turunde ayrica portfoy kiyasi KATKI_VAR gerekir - paket84)
    ADAY                          -> IZLE     (isaret dogru ama anlamli degil)
    KENAR_YOK, TERS, YETERSIZ_ORNEK, karnede yok -> BILGI (islem sinyali sayilmaz)
Ayrica SPK suzgeci (spk_suzgec.py gercek_para_haric: manipulasyon/bilgi suistimali gerekceli yaptirim, suc duyurusu,
fon krizi listesi, kapsam disi) alarm evrenine uygulanir: bu sembollerdeki alarm hangi turde olursa olsun BILGI sayilir.

Gecmis etki (betimleyici, hukum degildir): karnedeki olaylardan, alarm GUNUNDE SPK penceresinde olan sembollerin olaylari
cikarilinca tur basina net T+3 ortalamasi nasil degisiyor (nokta-zaman; o gun bilinen bultenlerle).

Girdi : data/alarm_karne.json, data/alarm_karne_olaylar.csv, data/spk_tedbir/arsiv.json (+ kurum taramasi son bultenleri;
        suzgec bellekte spk_suzgec.hesapla ile; yedek data/spk_tedbir/suzgec.json)
Cikti : data/alarm_etiket.json (Cloudflare kopru bu dosyayi okuyup Telegram metnine etiket ekler), data/alarm_etiket.md
"""
import csv
import datetime as dt
import json
import os
import statistics

CIKTI = "data/alarm_etiket.json"
ETIKET = {"KALITELI": "AKSIYON", "ADAY": "IZLE"}          # digerleri BILGI
ACIKLAMA = {"AKSIYON": "kenar kanitli (karne KALITELI)", "IZLE": "isaret dogru, anlamli degil (karne ADAY)",
            "BILGI": "islem sinyali sayilmaz (karnede kenar kaniti yok)"}


def oku(yol, varsayilan=None):
    try:
        return json.load(open(yol, encoding="utf-8"))
    except Exception:
        return varsayilan


AL_KARAR = ["AL", "ADAY AL", "ERKEN AL"]      # portfoy_kiyas.AL_KARAR ile ayni (P2b kapsami)


def p2_hukmu(pk):
    """07.12 (paket84/86): portfoy kiyasi Asama B hukmu. Donus: (izin, ayrinti, karar_kosulu).
    P2a KATKI_VAR -> butun giris alarmlari (karar_kosulu None); yalniz P2b KATKI_VAR -> yalniz karari AL/ADAY AL/ERKEN AL olan
    giris alarmlari (P2b'nin kapsami); ikisi de degilse izin yok."""
    h = ((pk or {}).get("asama_B") or {}).get("hukum")
    if not isinstance(h, dict):
        return False, h, None
    ayr = {k: (v or {}).get("hukum") for k, v in h.items()}
    if ayr.get("P2a") == "KATKI_VAR":
        return True, ayr, None
    if ayr.get("P2b") == "KATKI_VAR":
        return True, ayr, list(AL_KARAR)
    return False, ayr, None


def tur_etiketleri(karne, p2_katki=False, karar_kosulu=None):
    """07.12 (paket84): GIRIS (YUKARI) turunde AKSIYON icin karne KALITELI + portfoy kiyasi KATKI_VAR gerekir
    (ARASTIRMA_CERCEVESI kural 8); KALITELI ama P2 hukmu yoksa IZLE. CIKIS/RISK (ASAGI) turleri acik pozisyonun risk
    uyarisidir: KALITELI ise AKSIYON (P2'ye bagli degil)."""
    out = {}
    for tur, r in ((karne or {}).get("turler") or {}).items():
        h = r.get("hukum")
        e = ETIKET.get(h, "BILGI")
        if e == "AKSIYON" and r.get("yon") != "ASAGI" and not p2_katki:
            e = "IZLE"
        n3 = r.get("net_T3") or {}
        kk = karar_kosulu if (e == "AKSIYON" and r.get("yon") != "ASAGI") else None
        out[tur] = {"etiket": e, "aksiyon_karar_kosulu": kk, "hukum": h, "yon": r.get("yon"), "olay": r.get("olay"), "net_T3": n3.get("ort"), "t_kume": n3.get("t_kume"),
                    "aciklama": ACIKLAMA[e] + (" - giris icin P2 KATKI_VAR bekleniyor" if h == "KALITELI" and e == "IZLE" else "")}
    return out


def sembol_suzgeci(sz):
    """{sembol: [gerekce...]} gercek para suzgecinde hariç olanlar."""
    if not sz:
        return {}
    yap = sz.get("yaptirimli_90g") or {}
    out = {}
    for s in sz.get("gercek_para_haric") or []:
        g = set()
        for x in yap.get(s) or []:
            if isinstance(x, str):                      # paket81 bicimi: "2026/73 suc_duyurusu"
                if "suc_duyurusu" in x:
                    g.add("suc_duyurusu")
                continue
            g |= set(x.get("gerekce") or [])
            if "suc_duyurusu" in (x.get("tur") or ""):
                g.add("suc_duyurusu")
        out[s] = sorted(g) or ["fon_krizi_ya_da_kapsam_disi_listesi"]
    return out


def gecmis_etki(olay_csv, kayitlar, karne_turleri):
    """Tur basina: butun olaylar vs alarm gununde SPK penceresindeki semboller cikarilmis olaylar (net T+3 ortalamasi)."""
    import spk_suzgec
    try:
        satirlar = list(csv.DictReader(open(olay_csv, encoding="utf-8")))
    except OSError:
        return {}
    pencere = {}
    out = {}
    for r in satirlar:
        g = r.get("taban_gun")
        if not g:
            continue
        if g not in pencere:
            # 07.12 (paket84): nokta-zaman; alarm gunu yayimlanan bulten (aksam) o gunun alarmina bilinmez -> ayni_gun=False
            yap, _ = spk_suzgec.suz(kayitlar, dt.date.fromisoformat(g), ayni_gun=False)
            agir = {k for k, v in yap.items() if any(set(x["gerekce"]) & spk_suzgec.AGIR or "suc_duyurusu" in x["tur"] for x in v)}
            pencere[g] = agir
        try:
            n3 = float(r.get("net_T3"))
        except (TypeError, ValueError):
            continue
        o = out.setdefault(r["sinyal"], {"tum": [], "suzgecli": [], "cikarilan": 0})
        o["tum"].append(n3)
        if r["sembol"] in pencere[g]:
            o["cikarilan"] += 1
        else:
            o["suzgecli"].append(n3)
    son = {}
    for tur, o in out.items():
        if tur not in karne_turleri:
            continue
        son[tur] = {"olay": len(o["tum"]), "cikarilan": o["cikarilan"],
                    "net_T3_tum": round(statistics.mean(o["tum"]), 3) if o["tum"] else None,
                    "net_T3_suzgecli": round(statistics.mean(o["suzgecli"]), 3) if o["suzgecli"] else None}
    return son


def main():
    karne = oku("data/alarm_karne.json", {})
    import spk_suzgec
    # 07.12 (paket83b): suzgec bellekte, guncel kodla hesaplanir (kurum taramasinin suzgec.json'u bayat/eski bicimde olabilir;
    # o dosyaya bu is akisi yazmaz). Hesaplanamazsa dosyaya dusulur.
    try:
        sz = spk_suzgec.hesapla()
    except Exception as e:
        print(f"UYARI: suzgec hesaplanamadi ({type(e).__name__}: {e}); suzgec.json kullaniliyor")
        sz = oku("data/spk_tedbir/suzgec.json", {})
    kayitlar = spk_suzgec.bulten_kayitlari()
    p2_katki, p2_ayrinti, karar_kosulu = p2_hukmu(oku("data/portfoy_kiyas/sonuc.json", {}))
    T = tur_etiketleri(karne, p2_katki, karar_kosulu)
    S = sembol_suzgeci(sz)
    G = gecmis_etki("data/alarm_karne_olaylar.csv", kayitlar, set(T))
    out = {"uretim_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "karne_uretim_utc": karne.get("uretim_utc"),
           "suzgec_tarih": sz.get("tarih"), "p2_hukum": p2_ayrinti, "kural": {"KALITELI": "AKSIYON (giris turunde ayrica P2 KATKI_VAR)", "ADAY": "IZLE", "diger": "BILGI",
                                                       "spk_suzgeci": "sembol gercek_para_haric ise her tur BILGI"},
           "turler": T, "semboller_haric": S, "gecmis_etki": G,
           "not": "Gosterim kurali; karne hukmu ve Pine degismez. Gozlem amaclidir, tavsiye degildir."}
    os.makedirs("data", exist_ok=True)
    json.dump(out, open(CIKTI, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    L = ["# Alarm etiketleri (karne hukmune gore)", "",
         f"Karne {karne.get('uretim_utc')} · SPK suzgeci {sz.get('tarih')} · portfoy kiyasi (P2) {p2_ayrinti}.",
         "Kural: KALITELI -> AKSIYON (giris turunde ayrica P2 KATKI_VAR; yoksa IZLE), ADAY -> IZLE, digerleri BILGI.", "",
         "| Tur | Etiket | Karne hukmu | Olay | Net T+3 | t (kume) | SPK penceresi disarida: olay / net T+3 |", "|---|---|---|---|---|---|---|"]
    for tur, r in sorted(T.items(), key=lambda t: ({"AKSIYON": 0, "IZLE": 1}.get(t[1]["etiket"], 2), t[0])):
        g = G.get(tur) or {}
        L.append(f"| {tur} | **{r['etiket']}** | {r['hukum']} | {r['olay']} | {r['net_T3']} | {r['t_kume']} | "
                 f"-{g.get('cikarilan', 0)} / {g.get('net_T3_suzgecli')} |")
    L += ["", f"## SPK suzgecinde olan semboller (alarm verirlerse BILGI): {len(S)}", "",
          ", ".join(sorted(S)) or "-", "", out["not"], ""]
    open("data/alarm_etiket.md", "w", encoding="utf-8").write("\n".join(L))
    print("\n".join(L))
    return out


if __name__ == "__main__":
    main()
