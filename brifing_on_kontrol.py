"""
BRIFING ON KONTROLU (30.11.2026, paket62) - SALT VERI, TAVSIYE DEGILDIR.

Neden: 30.11 sabah ve ogle brifinglerinin "Teyitsiz" listesi iki tur maddeyle doluydu:
  1) Brifing ortaminin acamadigi resmi sayfalar (WebFetch izin kurali, "PROVENANCE_REQUIRED"). Bu sayfalarin
     cogunun ozeti depoda zaten vardi ya da GitHub Actions'ta okunabiliyor.
  2) Gercek olmayan "celiskiler": arama motorunun eski kopyasi (PPK sayfasi), farkli tanimli seriler (EVDS aylik
     BIS politika faizi <-> PPK karari) ve farkli vade kontratlari (Brent gunluk kapanis <-> 15 dk son bar).
Bu betik brifingden ONCE, yalniz depodaki dosyalari okuyarak (ag erisimi yok) tek bir hazirlik dosyasi uretir:
  - her resmi madde icin deger, kaynak ve kaynagin kendi saati,
  - dosya tazeligi (is gunu ve tatil hesabiyla),
  - bilinen celiskiler ve hangi kuralla cozuldugu (cozulemeyenler "acik"),
  - erisilemeyen kaynaklar (gercek neden ile).
Brifing "Teyitsiz" listesini bu dosyanin `acik_maddeler` alanindan baslatir; kendi bulduklarini ekler.

Kullanim:  python3 brifing_on_kontrol.py [--cikti KLASOR]   (varsayilan: data/)
Cikti:     brifing_hazirlik.json, brifing_hazirlik.md
"""
import argparse
import datetime as dt
import glob
import json
import os
import re

TR = dt.timezone(dt.timedelta(hours=3))
SIMDI = dt.datetime.now(dt.timezone.utc)
BUGUN_TR = SIMDI.astimezone(TR).date()

CELISKI_KURALLARI = [
    "Celiski ancak iki deger AYNI tarihe/ana ve AYNI tanima aitse yazilir (ayni gun kapanisi, ayni seri, ayni kontrat).",
    "Arama motoru ozeti (snippet) tek basina celiski kaynagi olamaz; sayfanin kendi tarihi gorulmeden kullanilmaz.",
    "Oncelik: depodaki birincil kayit (kurumun kendi sayfasindan Actions ile okunmus) > TCMB EVDS > haber sitesi.",
    "Politika faizi icin esas data/tcmb_ppk.json (PPK duyuru metni). EVDS TP.BISPOLFAIZ.TUR aylik BIS serisidir; farki celiski degil tanim farkidir.",
    "Kapanista borsaistanbul.com (bist_resmi), kurda TCMB gosterge kuru esastir; Yahoo gecikmeli akistir ve yalniz gun ici seyir icin kullanilir.",
    "endeks_intraday.json'da degisim_guvenilir=false olan gostergenin degisim yuzdesi tek basina yazilmaz; uyari ve son bara gore degisim birlikte verilir.",
    "Tanim/zaman farkindan dogan fark 'cozuldu' diye yazilir ve Teyitsiz'e girmez.",
]


def oku(yol):
    try:
        with open(yol, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def xu100_haftalik(gecmis, son_gun=None):
    """14.12 (paket129; kurul W50): 'haftalik' XU100 degisiminin tabani TANIMLI: son resmi kapanis / BIR ONCEKI TAKVIM HAFTASININ
    son islem gunu resmi kapanisi (bist_resmi_gecmis.json). 09.12 brifinginde taban belirsizdi (-%4,27 yazildi, dogrusu -%2,36)."""
    import datetime as _d
    gunler = sorted(g for g in gecmis if (gecmis[g] or {}).get("XU100", {}).get("son"))
    if son_gun:
        gunler = [g for g in gunler if g <= str(son_gun)[:10]] or gunler
    if len(gunler) < 2:
        return None
    son = gunler[-1]
    hafta = _d.date.fromisoformat(son).isocalendar()[:2]
    onceki = [g for g in gunler if _d.date.fromisoformat(g).isocalendar()[:2] < hafta]
    if not onceki:
        return None
    t, a, b = onceki[-1], gecmis[onceki[-1]]["XU100"]["son"], gecmis[son]["XU100"]["son"]
    return {"son_gun": son, "son": round(b, 2), "taban_gun": t, "taban": round(a, 2), "degisim_yuzde": round((b / a - 1) * 100, 2),
            "tanim": "son resmi kapanis / onceki haftanin son islem gunu resmi kapanisi (borsaistanbul.com, depo)"}


def zaman(s):
    """ISO metin -> UTC datetime (saat dilimi yoksa UTC kabul)."""
    if not s:
        return None
    try:
        s = s.replace("Z", "+00:00")
        z = dt.datetime.fromisoformat(s)
        return z if z.tzinfo else z.replace(tzinfo=dt.timezone.utc)
    except Exception:
        try:
            return dt.datetime.fromisoformat(s[:10]).replace(tzinfo=TR)
        except Exception:
            return None


def tatiller():
    t = set()
    try:
        for m in re.finditer(r'date:\s*"?(\d{4}-\d{2}-\d{2})', open("config/market_calendar.yml", encoding="utf-8").read()):
            t.add(m.group(1))
    except Exception:
        pass
    return t


TATIL = tatiller()


def is_gunu(g):
    return g.weekday() < 5 and g.isoformat() not in TATIL


def izinli_yas_saat(baz_saat, uretim):
    """Baz yas sinirina, uretim gunu (dahil) ile bugun arasindaki is gunu olmayan her gun icin 24 saat eklenir.
    (Cuma kapanisini Cumartesi gecesi okuyan dosya Pazartesi ogleden sonra bayat sayilmasin.)"""
    ek, g = 0, uretim.astimezone(TR).date()
    while g <= BUGUN_TR:
        if not is_gunu(g):
            ek += 24
        g += dt.timedelta(days=1)
    return baz_saat + ek


def tazelik(ad, yol, alan_bul, baz_saat):
    d = oku(yol)
    if d is None:
        return {"dosya": yol, "ad": ad, "durum": "YOK"}
    try:
        u = zaman(alan_bul(d))
    except Exception:
        u = None
    if not u:
        return {"dosya": yol, "ad": ad, "durum": "ZAMAN_ALANI_YOK"}
    yas = (SIMDI - u).total_seconds() / 3600
    izin = izinli_yas_saat(baz_saat, u)
    return {"dosya": yol, "ad": ad, "uretim_tr": u.astimezone(TR).strftime("%Y-%m-%d %H:%M"), "yas_saat": round(yas, 1),
            "izin_saat": izin, "durum": "GUNCEL" if yas <= izin else "BAYAT"}


def tr_tarih(s):
    """'30-11-2026' -> '2026-11-30'"""
    m = re.match(r"(\d{1,2})-(\d{1,2})-(\d{4})", s or "")
    return f"{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}" if m else s


# 07.12 (paket83): alarm etiketi (alarm_etiket.py; karne hukmune gore AKSIYON / IZLE / BILGI) ve SPK suzgecindeki semboller
_ET = None
SUZGEC_SEMBOL = {}


def alarm_etiketleri():
    global _ET, SUZGEC_SEMBOL
    if _ET is None:
        d = oku("data/alarm_etiket.json") or {}
        _ET = {t: v.get("etiket") for t, v in (d.get("turler") or {}).items()}
        SUZGEC_SEMBOL = d.get("semboller_haric") or {}
    return _ET


def etiketli_ozet(sinyal_say):
    """{'AKSIYON': 'X 2', 'IZLE': 'IC_STOP 3', 'BILGI': '...'} - karnede olmayan tur BILGI sayilir."""
    et = alarm_etiketleri()
    grup = {}
    for k, v in sorted(sinyal_say.items()):
        grup.setdefault(et.get(k, "BILGI"), []).append(f"{k} {v}")
    return {g: ", ".join(grup.get(g, [])) or "-" for g in ("AKSIYON", "IZLE", "BILGI")}


def alarm_sayimi():
    """01.12 (paket64): alarm sayimi tv_alerts_latest.json'un ~200 kayitlik penceresinden DEGIL, aylik arsivden
    (data/arsiv/tv_alerts_YYYY_MM.json) + latest birlesimiyle, eventId ile tekillestirilerek yapilir.
    Gun = TR takvim gunu. 'karar' alani giris motorunun o anki durumudur; cikis alarmlarinda da gonderilir (celiski degil)."""
    alarm_etiketleri()
    kay = {}
    aylar = {BUGUN_TR.strftime("%Y_%m"), (BUGUN_TR.replace(day=1) - dt.timedelta(days=1)).strftime("%Y_%m")}
    kaynaklar = []
    for ay in sorted(aylar):
        d = oku(f"data/arsiv/tv_alerts_{ay}.json")
        if d:
            kaynaklar.append(f"arsiv {ay} (son birlestirme {d.get('son_birlestirme_utc')})")
            for r in d.get("sinyaller") or []:
                kay[r.get("eventId") or json.dumps(r, sort_keys=True)] = r
    lt = oku("data/tv_alerts_latest.json") or {}
    for r in lt.get("sinyal_gecmisi") or []:
        kay[r.get("eventId") or json.dumps(r, sort_keys=True)] = r
    kaynaklar.append(f"latest (son guncelleme {lt.get('son_guncelleme_utc')})")
    onceki = BUGUN_TR - dt.timedelta(days=1)
    while not is_gunu(onceki):
        onceki -= dt.timedelta(days=1)
    gunler = {onceki.isoformat(): "onceki_is_gunu", BUGUN_TR.isoformat(): "bugun"}
    out = {v: {"tarih": k, "toplam": 0, "sinyal": {}, "sinyal_karar": {}} for k, v in gunler.items()}
    son = None
    for r in kay.values():
        z = zaman(r.get("zaman_utc"))
        if not z:
            continue
        son = max(son, z) if son else z
        g = z.astimezone(TR).date().isoformat()
        if g in gunler:
            o = out[gunler[g]]
            if r.get("sinyal") == "GUNLUK_OZET":
                o["gunluk_ozet"] = o.get("gunluk_ozet", 0) + 1
                continue
            o["toplam"] += 1
            sg, kr = r.get("sinyal") or "?", r.get("karar") or "?"
            if r.get("sembol") in SUZGEC_SEMBOL:
                o.setdefault("suzgec_alarm", {})
                o["suzgec_alarm"][f"{r.get('sembol')} {sg}"] = o["suzgec_alarm"].get(f"{r.get('sembol')} {sg}", 0) + 1
            o["sinyal"][sg] = o["sinyal"].get(sg, 0) + 1
            o["sinyal_karar"][f"{sg} / {kr}"] = o["sinyal_karar"].get(f"{sg} / {kr}", 0) + 1
    out["son_alarm_tr"] = son.astimezone(TR).strftime("%Y-%m-%d %H:%M") if son else None
    out["tekil_kayit"] = len(kay)
    out["kaynaklar"] = kaynaklar
    out["not"] = "Sayim aylik arsiv + latest, eventId tekil. 'karar' giris motorunun durumudur; cikis alarmlarinda celiski sayilmaz."
    return out


def son_kapanislar():
    """En yeni gunluk arsiv dosyasi (data/arsiv/gunluk/YYYY/MM/DD.json.gz) -> {sembol: kapanis}, tarih."""
    import glob, gzip
    for yol in sorted(glob.glob("data/arsiv/gunluk/*/*/*.json.gz"), reverse=True)[:3]:
        try:
            d = json.load(gzip.open(yol, "rt", encoding="utf-8"))
            v = d.get("veri") or {}
            if v:
                p = yol.split("/")
                return {s: x[3] for s, x in v.items() if isinstance(x, list) and len(x) > 3 and x[3]}, f"{p[-3]}-{p[-2]}-{p[-1][:2]}"
        except Exception:
            continue
    return {}, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cikti", default="data")
    a = ap.parse_args()

    taze = [
        tazelik("TCMB yayin akisi", "data/tcmb_yayin.json", lambda d: d["uretim_utc"], 8),
        tazelik("TCMB duyuru metinleri", "data/tcmb_duyuru.json", lambda d: d["uretim_utc"], 8),
        tazelik("TCMB PPK karar gecmisi", "data/tcmb_ppk.json", lambda d: d["uretim_utc"], 8),
        tazelik("TCMB EVDS (kur, politika faizi)", "data/tcmb_evds_veri.json", lambda d: d["cekim_zamani_utc"], 26),
        tazelik("Kurum taramasi (SPK/Takasbank/TSPB/BIST)", "data/kurum_taramasi.json", lambda d: d["uretim_utc"], 26),
        tazelik("KAP PDF ozetleri", "data/kap_pdf_ozet.json", lambda d: d["uretim_utc"], 26),
        tazelik("Arastirma akisi", "data/arastirma_akisi.json", lambda d: d["uretim_utc"], 26),
        tazelik("Kurum kumesi", "data/kurum_kumesi.json", lambda d: d["uretim_utc"], 26),
        tazelik("TUIK takvimi", "data/tuik_takvim.json", lambda d: d["uretim_utc"], 26),
        tazelik("TUIK bultenleri", "data/tuik_bulten.json", lambda d: d["uretim_utc"], 26),
        tazelik("TCMB faiz tablolari", "data/tcmb_faiz_tablolari.json", lambda d: d["uretim_utc"], 26),
        tazelik("Resmi Gazete fihristi", "data/resmi_gazete.json", lambda d: d["uretim_utc"] + ("" if "+" in d["uretim_utc"] else "+00:00"), 26),
        tazelik("Endeks/kur (Yahoo)", "data/endeks_intraday.json", lambda d: d["guncelleme_zamani_utc"], 18),
        tazelik("BIST resmi", "data/bist_resmi.json", lambda d: d["uretim_utc"], 26),
        tazelik("TL tahvil", "data/piyasa_gunluk.json", lambda d: d["son_guncelleme_utc"], 26),
        tazelik("Likidite panosu (haftalik)", "data/likidite/pano.json", lambda d: d["uretim_utc"], 24 * 8),
        tazelik("Takvim (takvim.json)", "data/takvim.json", lambda d: d["guncelleme"] + "T12:00:00+03:00", 24 * 7),
    ]
    if os.path.exists("data/kurum_notlari.json"):                       # 18.12 (paket179): ilk Actions calismasindan sonra izlenir
        taze.append(tazelik("Kurum notlari", "data/kurum_notlari.json",
                            lambda d: d["uretim_utc"] + ("" if "+" in d["uretim_utc"] else "+00:00"), 26))
    kg = oku("data/kuresel_gosterge.json") or {}
    for b in ("asya", "avrupa", "amerika"):
        x = kg.get(b) or {}
        t = tazelik(f"Kuresel {b}", "data/kuresel_gosterge.json", lambda d, b=b: d[b]["guncelleme_zamani_utc"], 26)
        t["onceki_gun"] = bool(x.get("onceki_gun"))
        t["uyari"] = x.get("uyari")
        taze.append(t)

    resmi, celiski, erisilemeyen = {}, [], []

    # --- TCMB duyurulari ---
    yedi = (BUGUN_TR - dt.timedelta(days=7)).isoformat()
    duy = oku("data/tcmb_duyuru.json")
    if duy:
        L = []
        for v in duy.get("kayitlar", {}).values():
            if (v.get("tarih") or "") < yedi:
                continue
            al = v.get("alanlar") or {}
            L.append({"duyuru_no": v.get("duyuru_no"), "tarih": v.get("tarih"), "saat": v.get("saat"), "baslik": v.get("baslik"),
                      "link": v.get("link"), "durum": v.get("durum"), "hata": v.get("hata"), "ppk": v.get("ppk"),
                      "yuzdeler": [{"deger": y["deger"], "baglam": y["baglam"][:160]} for y in al.get("yuzdeler", [])[:8]],
                      "tutarlar": [{"deger": y["deger"], "birim": y.get("birim"), "baglam": y["baglam"][:160]} for y in al.get("tutarlar", [])[:6]],
                      "yururluk": al.get("yururluk_ifadeleri", [])[:3],
                      "teyit": "✅ tcmb.gov.tr (depo, Actions okumasi)" if v.get("durum") == "OK" else "✖ " + str(v.get("durum"))})
            if v.get("durum") != "OK":
                erisilemeyen.append({"kaynak": f"TCMB duyuru {v.get('duyuru_no') or v.get('baslik')}", "neden": v.get("hata") or v.get("durum")})
        resmi["tcmb_duyurulari_7gun"] = L
    else:
        ty = oku("data/tcmb_yayin.json") or {}
        resmi["tcmb_duyurulari_7gun"] = [{"baslik": y["baslik"], "tarih": y["tarih"], "link": y["link"], "durum": "METIN_DEPODA_YOK"}
                                        for y in ty.get("son_7_gun_yayinlar", []) if y["akis"] in ("Basin Duyurulari", "PPK Kararlari")]

    # --- Politika faizi ---
    ppk = oku("data/tcmb_ppk.json") or {}
    evds = oku("data/tcmb_evds_veri.json") or {}
    ev = [x for x in evds.get("politika_faiz_kayitlar") or [] if x.get("TP_BISPOLFAIZ_TUR")]
    ev_son = {"donem": ev[-1]["Tarih"], "deger": float(ev[-1]["TP_BISPOLFAIZ_TUR"]), "seri": "TP.BISPOLFAIZ.TUR (aylik, BIS)"} if ev else None
    sk = ppk.get("son_karar")
    resmi["politika_faizi"] = {"ppk_son_karar": sk, "evds_aylik": ev_son,
                               "esas": "ppk_son_karar" if sk else "yok (PPK metni depoda yok)"}
    if sk and ev_son and sk.get("politika_faizi") is not None and abs(sk["politika_faizi"] - ev_son["deger"]) > 1e-9:
        celiski.append({"konu": "Politika faizi", "a": f"PPK {sk['tarih']} ({sk.get('duyuru_no')}): %{sk['politika_faizi']:g}",
                        "b": f"EVDS {ev_son['donem']}: %{ev_son['deger']:g} (aylik BIS serisi)",
                        "karar": f"Esas PPK metni: %{sk['politika_faizi']:g}. Fark tanim farki (aylik seri).", "durum": "cozuldu"})
    elif not sk:
        celiski.append({"konu": "Politika faizi", "a": f"EVDS {ev_son['donem']}: %{ev_son['deger']:g}" if ev_son else "EVDS yok",
                        "b": "PPK karar metni depoda yok", "karar": "PPK metni tcmb_yayin.py ile gelene kadar EVDS 'aylik seri' notuyla verilir.",
                        "durum": "acik"})
    # 03.12 (paket66): TCMB faiz tablolari (Actions, tcmb_faiz_tablolari.py). Brifing ortami bu sayfalari acamiyor.
    ft = oku("data/tcmb_faiz_tablolari.json")
    if ft:
        sf = ft.get("sayfalar") or {}
        resmi["politika_faizi"]["faiz_tablolari"] = {
            "uretim_tr": ft.get("uretim_tr"), "durum": ft.get("durum"),
            "son": {ad_: (v_.get("ozet") or {}).get("son") for ad_, v_ in sf.items()},
            "eski_okuma": {ad_: v_.get("ozet_kaynagi") == "son_basarili" for ad_, v_ in sf.items()},
            "reeskont_eski": (sf.get("reeskont_avans") or {}).get("ozet_kaynagi") == "son_basarili",
            "ppk_karsilastirma": ft.get("ppk_karsilastirma"),
            "teyit": "✅ tcmb.gov.tr faiz tablolari (depo, Actions okumasi)"}
        pk = ft.get("ppk_karsilastirma") or {}
        if pk.get("durum") == "FARK_VAR":
            celiski.append({"konu": "Politika faizi (tablo)", "a": f"TCMB faiz tablolari: {pk.get('farklar')}",
                            "b": f"PPK {pk.get('ppk_tarih')} ({pk.get('ppk_duyuru_no')})",
                            "karar": "Iki deger yan yana verilir; tablo sayfasi elle kontrol edilmeli.", "durum": "acik"})
        for sayfa_adi, sk_ in sf.items():
            if sk_.get("durum") != "OK":
                erisilemeyen.append({"kaynak": f"TCMB faiz tablosu {sayfa_adi} (Actions)", "neden": sk_.get("hata") or sk_.get("durum")})

    # 03.12 (paket66): TUIK bultenleri (Actions, tuik_bulten.py). Bugunun bulteni icerikle okunduysa ✅ depo.
    tb = oku("data/tuik_bulten.json")
    if tb:
        resmi["tuik_bulten"] = {"uretim_tr": tb.get("uretim_tr"), "liste_durum": tb.get("liste_durum"),
                                "icerik_durum": tb.get("icerik_durum"), "notlar": tb.get("notlar"),
                                # 07.12 (paket84): son basarili liste zamani ve veri durumu (ESKI_VERI ise yeni uretim saati veri saati degildir)
                                "veri_durumu": tb.get("veri_durumu"), "son_basarili_liste_utc": tb.get("son_basarili_liste_utc"),
                                "son_basarisiz_deneme_utc": tb.get("son_basarisiz_deneme_utc"),
                                "bultenler": [{k: b.get(k) for k in ("baslik", "donem", "url", "icerik_durum", "degerler")}
                                              for b in (tb.get("bultenler") or [])[:8]],
                                "teyit": "✅ TUIK (depo, Actions okumasi); icerik_durum OK degilse degerler ◐ haberden"}

    # --- TCMB gosterge kuru ---
    dk = [x for x in evds.get("doviz_kayitlar") or [] if x.get("USD_satis")]
    resmi["tcmb_gosterge_kur"] = ({"tarih": tr_tarih(dk[-1]["Tarih"]), **{k: dk[-1].get(k) for k in ("USD_alis", "USD_satis", "EUR_alis", "EUR_satis")},
                                   "kaynak": "TCMB EVDS TP.DK.*", "teyit": "✅ depo"} if dk else None)

    # --- SPK, kurum taramasi ---
    kt = oku("data/kurum_taramasi.json") or {}
    for k in kt.get("kaynaklar") or []:
        if k.get("durum") != "OK":
            erisilemeyen.append({"kaynak": f"kurum_taramasi/{k.get('kaynak')}", "neden": k.get("hata") or k.get("durum")})
        if k.get("kaynak") == "spk_bulten":
            sb = k.get("son_bulten_ozet") or {}
            son = (k.get("son_7_gun") or [{}])[0]
            resmi["spk_bulten"] = {"bulten_no": sb.get("bulten_no") or son.get("bulten_no"), "tarih": son.get("tarih"), "pdf": son.get("url"),
                                   "durum": sb.get("durum"), "metin_yetersiz": sb.get("metin_yetersiz"),
                                   "karar_turleri": sb.get("karar_turleri"), "bist100_gecen": sb.get("bist100_gecen"),
                                   "kontrol_tr": k.get("kontrol_tr"), "teyit": "✅ spk.gov.tr (depo, Actions okumasi)"}
    yarin = (BUGUN_TR + dt.timedelta(days=1)).isoformat()
    ileri_takvim = []
    for m in kt.get("kontrol_edilemeyenler") or []:
        t = re.search(r"(\d{4}-\d{2}-\d{2})", m)
        if t and t.group(1) > yarin:
            ileri_takvim.append(m)          # ileri tarihli takvim maddesi: bugunun acigi degil, haftalik bakim listesi
        else:
            erisilemeyen.append({"kaynak": "kurum_taramasi/kontrol_edilemeyen", "neden": m})
    resmi["ileri_tarihli_teyitsiz_takvim"] = ileri_takvim

    # --- KAP PDF ---
    kp = oku("data/kap_pdf_ozet.json") or {}
    if kp:
        if kp.get("durum") != "OK":
            erisilemeyen.append({"kaynak": "KAP PDF ozet", "neden": kp.get("durum")})
        dun = (BUGUN_TR - dt.timedelta(days=1)).strftime("%d.%m.%Y")
        bugun = BUGUN_TR.strftime("%d.%m.%Y")
        hk = []
        for v in (kp.get("kayitlar") or {}).values():
            if not (v.get("zaman") or "").startswith((bugun, dun)):
                continue
            metin = json.dumps(v, ensure_ascii=False).lower()
            if any(s in metin for s in ("hak kullan", "temettü", "kar payı", "kâr payı", "bedelsiz", "sermaye artırımı")):
                hk.append({"zaman": v.get("zaman"), "kodlar": v.get("kodlar"), "konu": v.get("konu"), "id": v.get("id"), "url": v.get("url"),
                           "alanlar": v.get("alanlar")})   # 03.12: tur, brut_kar_payi_tl, odeme_tarihi
            if v.get("durum") not in ("OK", None):
                erisilemeyen.append({"kaynak": f"KAP {v.get('id')}", "neden": v.get("durum")})
        resmi["kap_pdf"] = {"uretim_tr": kp.get("uretim_tr"), "durum": kp.get("durum"), "secilen": kp.get("secilen"),
                            "hata": kp.get("hata"), "hak_kullanimi_adaylari_24s": hk[:15]}

    # --- BIST resmi kapanis ve Yahoo karsilastirmasi ---
    br = oku("data/bist_resmi.json") or {}
    ei = oku("data/endeks_intraday.json") or {}
    g = ei.get("gostergeler") or {}
    x100 = (br.get("endeksler") or {}).get("XU100") or {}
    resmi["xu100_haftalik"] = xu100_haftalik(oku("data/bist_resmi_gecmis.json") or {}, br.get("veri_tarihi"))
    resmi["bist_resmi"] = {"veri_tarihi": br.get("veri_tarihi"), "okuma_notu": br.get("okuma_notu"), "XU100": x100.get("son"),
                           "XU100_degisim": x100.get("degisim_yuzde"), "durum": br.get("durum"), "teyit": "✅ borsaistanbul.com (depo)"}
    if br.get("durum") not in ("OK", None):
        erisilemeyen.append({"kaynak": "borsaistanbul.com (bist_resmi)", "neden": br.get("hata") or br.get("durum")})
    # 01.12 (paket63): bist_resmi endeks kayitlarindaki uyarilar (ör. XU030 degisim_yaklasik_sifir) brifinge tasinir
    for ad, e in (br.get("endeksler") or {}).items():
        if isinstance(e, dict) and e.get("uyari"):
            resmi.setdefault("bist_resmi_uyarilari", []).append({"endeks": ad, "son": e.get("son"),
                                                                 "degisim_yuzde": e.get("degisim_yuzde"), "uyari": e["uyari"]})
            yy = g.get(ad) or {}
            celiski.append({"konu": f"{ad} {br.get('veri_tarihi')} resmi degisim", "a": f"borsaistanbul.com %{e.get('degisim_yuzde')}",
                            "b": f"Yahoo %{yy.get('degisim_yuzde')} (son {yy.get('son')})" if yy else "Yahoo yok",
                            "karar": "Kaynak onceki kapanisi tekrar vermis olabilir; resmi degisim yazilmaz, ertesi gunun resmi kaydiyla kontrol edilir.",
                            "durum": "acik"})
    y = g.get("XU100") or {}
    if x100.get("son") and y.get("onceki_kapanis") and y.get("onceki_kapanis_tarihi") == br.get("veri_tarihi"):
        fark = (y["onceki_kapanis"] / x100["son"] - 1) * 100
        if abs(fark) > 0.3:
            celiski.append({"konu": f"XU100 {br.get('veri_tarihi')} kapanisi", "a": f"borsaistanbul.com {x100['son']:.2f}",
                            "b": f"Yahoo onceki kapanis {y['onceki_kapanis']}", "karar": "Esas borsaistanbul.com; Yahoo yuzdesi buna gore okunur.",
                            "durum": "cozuldu"})

    # --- USDTRY: TCMB <-> Yahoo (zaman farki yazilir) ---
    u = g.get("USDTRY") or {}
    if dk and u.get("son"):
        tc = dk[-1]["USD_satis"]
        fark = (u["son"] / tc - 1) * 100
        if abs(fark) > 0.5:
            celiski.append({"konu": "USDTRY", "a": f"TCMB gosterge USD satis {tc} ({tr_tarih(dk[-1]['Tarih'])} 15:30)",
                            "b": f"Yahoo {u['son']} ({u.get('bar_zamani')})", "karar": "Farkli zaman: kur icin TCMB esas; Yahoo gun ici seyir.",
                            "durum": "cozuldu" if tr_tarih(dk[-1]["Tarih"]) != BUGUN_TR.isoformat() else "acik"})

    # --- Endeks uyarilari (vade gecisi vb.) ---
    resmi["endeks_uyarilari"] = []
    for ad, v in g.items():
        if v.get("uyari") or v.get("degisim_guvenilir") is False:
            resmi["endeks_uyarilari"].append({"gosterge": ad, "kod": v.get("kod"), "degisim_yuzde": v.get("degisim_yuzde"),
                                              "degisim_guvenilir": v.get("degisim_guvenilir", True),
                                              "son_bara_gore_yuzde": v.get("degisim_son_bara_gore_yuzde"), "uyari": v.get("uyari")})
            if v.get("degisim_guvenilir") is False:
                celiski.append({"konu": f"{ad} onceki kapanis", "a": f"onceki_kapanis {v.get('onceki_kapanis')} ({v.get('onceki_kapanis_kaynak')})",
                                "b": f"onceki gun son bar {(v.get('onceki_gun_son_bar') or {}).get('deger')}",
                                "karar": f"Vade/kontrat farki olasi; yuzde tek basina yazilmaz, son bara gore %{v.get('degisim_son_bara_gore_yuzde')} birlikte verilir.",
                                "durum": "cozuldu"})

    # --- Ayni kurum + ayni hisse icin farkli hedef (7 gun) ---
    ak = oku("data/arastirma_akisi.json") or {}
    for kd, dv in (ak.get("kaynak_durumu") or {}).items():
        if (dv or {}).get("durum") != "OK":
            erisilemeyen.append({"kaynak": f"arastirma/{kd}", "neden": (dv or {}).get("hata") or (dv or {}).get("durum")})
    grup = {}
    for r in ak.get("kayitlar_7gun") or []:
        if r.get("hedef_tl") and r.get("kurum") and r.get("semboller"):
            for s in r["semboller"]:
                grup.setdefault((r["kurum"], s), set()).add((r["hedef_tl"], r.get("tarih")))
    for (kurum, s), hs in grup.items():
        if len({h for h, _ in hs}) > 1:
            sirali = sorted(hs, key=lambda x: x[1] or "")
            celiski.append({"konu": f"{s} hedef ({kurum})", "a": ", ".join(f"{h} TL ({t})" for h, t in sirali), "b": "ayni kurum, 7 gun",
                            "karar": "Tarihler farkliysa revizyon (sonuncusu esas); ayni gunse kaynak farki - kurumun raporuna bakilir.",
                            "durum": "cozuldu" if len({t for _, t in sirali}) == len(sirali) else "acik"})

    # --- 01.12 (paket64): hedef/fiyat orani tuhaf kayitlar (birim, bolunme ya da sembol eslestirme hatasi adayi) ---
    kapanis, kap_tarih = son_kapanislar()
    tuhaf = []
    for r in ak.get("kayitlar_7gun") or []:
        for s in r.get("semboller") or []:
            f = kapanis.get(s)
            if r.get("hedef_tl") and f:
                oran = r["hedef_tl"] / f
                if oran > 2.2 or oran < 0.6:
                    tuhaf.append({"sembol": s, "kurum": r.get("kurum"), "tarih": r.get("tarih"), "hedef_tl": r["hedef_tl"],
                                  "kapanis": round(f, 2), "kapanis_tarihi": kap_tarih, "oran": round(oran, 2), "link": r.get("link")})
    resmi["hedef_fiyat_tuhaf"] = {"esik": "hedef/kapanis > 2,2 ya da < 0,6", "kapanis_kaynagi": f"gunluk arsiv {kap_tarih}",
                                  "kayitlar": tuhaf,
                                  "kural": "Bu kayitlar brifingde hedef olarak yazilmaz; 'olasi birim/bolunme/eslestirme hatasi, kaynaga bakilmali' notuyla Ikincil kaynakli listesine girer."}

    # --- 01.12 (paket64): alarm sayimi (aylik arsiv) ---
    resmi["alarm_sayimi"] = alarm_sayimi()

    # --- 01.12 (paket64): SPK bultenleri (son 7 gun, her biri ayri ozet) ---
    for k in kt.get("kaynaklar") or []:
        if k.get("kaynak") == "spk_bulten" and k.get("bulten_ozetleri"):
            resmi["spk_bulten_ozetleri"] = [{"bulten_no": no, "durum": (o or {}).get("durum"), "karar_turleri": (o or {}).get("karar_turleri"),
                                             "bist100_gecen": (o or {}).get("bist100_gecen"), "metin_yetersiz": (o or {}).get("metin_yetersiz")}
                                            for no, o in sorted(k["bulten_ozetleri"].items(), reverse=True)]

    # --- 04.12 (paket81): SPK suzgeci ve duzenleme takvimi (spk_suzgec.py ciktisi) ---
    sz = oku("data/spk_tedbir/suzgec.json")
    if sz:
        resmi["spk_suzgec"] = {"tarih": sz.get("tarih"), "takvim": sz.get("takvim"), "yaptirimli_90g": sorted(sz.get("yaptirimli_90g") or {}),
                               "gercek_para_haric_spk": sorted(set(sz.get("yaptirimli_90g") or {}) - set(sz.get("yalniz_uyari") or [])),
                               "pay_satis_14g": sorted(sz.get("pay_satis_14g") or {}), "secim_uyarilari": sz.get("secim_uyarilari"),
                               "teyit": "✅ depo (spk.gov.tr bultenleri, Actions okumasi); takvim maddelerinin teyidi satirinda"}
        for t in sz.get("takvim") or []:
            if t.get("kalan_gun", 99) <= 30 and t.get("teyit") != "birincil":
                erisilemeyen.append({"kaynak": f"duzenleme takvimi {t.get('id')}", "neden": f"{t.get('tarih')} - birincil kaynakla teyit edilmedi"})

    # --- 01.12 (paket64): bilanco uyarisi (bilanco_takvimi.py ciktisi) ---
    bu = oku("data/denetim/bilanco_uyari.json")
    if bu:
        resmi["bilanco"] = {"zaman_utc": bu.get("zaman_utc"), "kapsama": bu.get("kapsama"),
                            "bekleyen": bu.get("bekleyen"), "son_tarihi_gecmis_eksik": bu.get("son_tarihi_gecmis_eksik"),
                            "risk_bayragi": bu.get("risk_bayragi"), "kosu_sirasinda_eklenen": bu.get("kosu_sirasinda_eklenen"),
                            "teyit": "✅ depo (bilanco_takvimi.py; tarihler KAP arsivinden dolduruldu)"}
        for x in bu.get("son_tarihi_gecmis_eksik") or []:
            erisilemeyen.append({"kaynak": f"bilanco {x.get('sembol')} {x.get('donem')}",
                                 "neden": f"yasal son tarih {x.get('son_tarih')} gecti, KAP arsivinde aciklama yok"})

    # --- Bugunun takvimi ---
    ty = oku("data/tcmb_yayin.json") or {}
    tk = oku("data/takvim.json") or {}
    bg = BUGUN_TR.isoformat()
    takvim_bugun = [{"saat": o.get("saat"), "olay": o.get("ad"), "kaynak": "TCMB Veri Yayimlama Takvimi ✅"}
                    for o in ty.get("gelecek_14_gun_takvim") or [] if o.get("tarih") == bg]
    for o in tk.get("olaylar") or []:
        if o.get("tarih") == bg:
            takvim_bugun.append({"saat": o.get("saat_tr"), "olay": o.get("olay"), "kaynak": f"takvim.json ({o.get('teyit')})", "link": o.get("kaynak")})
    # 01.12 (paket63): TUIK takvimi (Actions, tuik_takvim.py). takvim.json'daki "bekliyor/kismi" TUIK maddesi ayni gun
    # TUIK takviminde varsa teyitli sayilir.
    tu = oku("data/tuik_takvim.json") or {}
    resmi["tuik_takvim"] = {"durum": tu.get("durum"), "uretim_utc": tu.get("uretim_utc"),
                            "yakin_olaylar": [o for o in tu.get("olaylar") or [] if o["tarih"] <= (BUGUN_TR + dt.timedelta(days=7)).isoformat()]}
    tuik_bugun = [o for o in tu.get("olaylar") or [] if o.get("tarih") == bg]
    for o in tuik_bugun:
        takvim_bugun.append({"saat": o.get("saat"), "olay": o.get("ad"), "kaynak": "TÜİK takvimi ✅ (depo)", "link": o.get("kaynak")})

    def tuik_teyitli(olay):
        sozler = [w for w in re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü]{4,}", olay or "") if w.lower() not in ("tuik", "istatistikleri", "ekim", "kasim", "kasım")]
        return any(sum(w.lower() in (x.get("ad") or "").lower() for w in sozler) >= 1 for x in tuik_bugun)
    for o in takvim_bugun:
        if ("bekliyor" in o["kaynak"] or "kismi" in o["kaynak"]) and re.search(r"TU[İI]K", o.get("olay") or "", re.I) and tuik_teyitli(o["olay"]):
            o["kaynak"] += " → TÜİK takviminde var ✅"
            o["teyit_tuik"] = True
    if tu and tu.get("durum") != "OK":
        erisilemeyen.append({"kaynak": "TÜİK takvimi (Actions)", "neden": f"durum {tu.get('durum')} (ayristirici kesif asamasinda)"})
    resmi["takvim_bugun"] = sorted(takvim_bugun, key=lambda x: x.get("saat") or "99")
    for k, v in (ty.get("kaynak_durumu") or {}).items():
        if (v or {}).get("durum") not in ("OK", None):
            erisilemeyen.append({"kaynak": f"tcmb_yayin/{k}", "neden": (v or {}).get("hata") or (v or {}).get("durum")})

    # 01.12 (paket63): kurum_taramasi'nin takvim maddeleri: gecmis tarihliler ve TUIK takviminde gorulenler acik sayilmaz
    def takvim_maddesi_kapandi(e):
        if e["kaynak"] != "kurum_taramasi/kontrol_edilemeyen":
            return False
        t = re.search(r"(\d{4}-\d{2}-\d{2})", str(e["neden"]))
        if t and t.group(1) < bg:
            return True
        return bool(t and t.group(1) == bg and re.search(r"TU[İI]K", str(e["neden"]), re.I) and tuik_teyitli(str(e["neden"])))
    resmi["kapanan_takvim_maddeleri"] = [e["neden"] for e in erisilemeyen if takvim_maddesi_kapandi(e)]
    erisilemeyen = [e for e in erisilemeyen if not takvim_maddesi_kapandi(e)]
    acik = [f"{c['konu']}: {c['a']} ↔ {c['b']}" for c in celiski if c["durum"] == "acik"]
    acik += [f"{e['kaynak']}: {e['neden']}" for e in erisilemeyen]
    acik += [f"Bayat dosya: {t['ad']} (son uretim {t['uretim_tr']})" if t.get("uretim_tr") else f"Dosya yok/okunamadi: {t['ad']} ({t['dosya']})"
             for t in taze if t["durum"] in ("BAYAT", "YOK", "ZAMAN_ALANI_YOK")]
    acik += [f"Takvim teyitsiz: {o['olay']} ({o['kaynak']})" for o in resmi["takvim_bugun"]
             if ("bekliyor" in o["kaynak"] or "kismi" in o["kaynak"]) and not o.get("teyit_tuik") and not any((o["olay"] or "")[:30] in x for x in acik)]

    out = {"uretim_utc": SIMDI.isoformat(), "uretim_tr": SIMDI.astimezone(TR).strftime("%Y-%m-%d %H:%M"), "bugun": bg,
           "is_gunu": is_gunu(BUGUN_TR), "tazelik": taze, "resmi_maddeler": resmi, "celiskiler": celiski,
           "erisilemeyen": erisilemeyen, "acik_maddeler": acik, "celiski_kurallari": CELISKI_KURALLARI,
           "not": "Yalniz depo dosyalarindan uretilir (ag erisimi yok). Salt veri, tavsiye degildir."}
    os.makedirs(a.cikti, exist_ok=True)
    json.dump(out, open(os.path.join(a.cikti, "brifing_hazirlik.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    L = [f"# Brifing hazırlık ({out['uretim_tr']} TR)", "", "Yalnız depo dosyalarından üretildi. Salt veri, tavsiye değildir.", "",
         "## Açık maddeler (Teyitsiz listesinin başlangıcı)", ""] + ([f"- {x}" for x in acik] or ["- (yok)"]) + \
        ["", "## Çelişkiler ve kararlar", "", "| Konu | A | B | Karar | Durum |", "|---|---|---|---|---|"] + \
        [f"| {c['konu']} | {c['a']} | {c['b']} | {c['karar']} | {c['durum']} |" for c in celiski] + \
        ["", "## Dosya tazeliği", "", "| Kaynak | Üretim (TR) | Yaş (sa) | İzin (sa) | Durum |", "|---|---|---|---|---|"] + \
        [f"| {t['ad']} | {t.get('uretim_tr', '-')} | {t.get('yas_saat', '-')} | {t.get('izin_saat', '-')} | {t['durum']}"
         f"{' (önceki gün)' if t.get('onceki_gun') else ''} |" for t in taze] + ["", "## TCMB duyuruları (son 7 gün)", ""]
    for d in resmi.get("tcmb_duyurulari_7gun") or []:
        oran = "; ".join(f"%{y['deger']:g}" for y in d.get("yuzdeler") or [] if y.get("deger") is not None)
        L.append(f"- {d.get('tarih')} {d.get('duyuru_no') or ''} [{d.get('baslik')}]({d.get('link')}) · {d.get('teyit', d.get('durum'))}"
                 + (f" · oranlar: {oran}" if oran else ""))
    ma = oku("data/makro_aktivite.json")                              # 15.12 (paket136): makro ruzgar (bilgi)
    if ma:
        L += ["", "## Makro rüzgâr (gerçekleşen faaliyet; bilgi, sinyal değildir)", "",
              f"- Üretim {str(ma.get('uretim_utc'))[:16]} UTC (TCMB EVDS ✅). Yıllık = aynı haftanın bir yıl öncesine göre; ivme = son 4 hafta ort. − önceki 4 hafta (puan)."] + \
             [f"- {r['ad']} ({r.get('son_donem')}): yıllık %{r.get('yillik_nominal_pct')}, 4 hafta ort. %{r.get('yillik_4hafta_ort_pct')}, "
              f"ivme {r.get('ivme_puan')}, reel %{r.get('yillik_reel_4hafta_pct')} · {', '.join(r.get('hisseler') or [])}"
              if r.get("durum") == "OK" else f"- {r['ad']}: {r.get('durum')}" for r in ma.get("seriler") or []]
    mb = oku("data/makro_beklenti.json")                              # 16.12 (paket137): beklentiler ve surprizler (bilgi)
    if mb:
        L += ["", "## Beklentiler ve sürprizler (anket; bilgi, sinyal değildir)", "",
              f"- Üretim {str(mb.get('uretim_utc'))[:16]} UTC (TCMB EVDS ✅). Revizyon = son anket − önceki anket."]
        L += [f"- {r['ad']} ({r.get('son_donem')}): {r.get('son')} (önceki {r.get('onceki')}, revizyon {r.get('revizyon')})"
              for r in mb.get("beklenti") or [] if r.get("durum") == "OK" and r.get("konu") in ("faiz", "enflasyon", "buyume", "enflasyon_sektorel")]
        d = mb.get("dagilim") or {}
        if d.get("durum") == "OK":
            L.append(f"- Hanehalkı dağılımı ({d['son_donem']}): medyan %{d['medyan_aralik']}, %50+ bekleyen %{d['pay_50_ve_ustu']}")
        if mb.get("ima_faiz"):
            im = mb["ima_faiz"]
            L.append(f"- İlk PPK beklentisi %{im.get('ilk_toplanti_beklenti_pct')} vs politika faizi %{im.get('politika_faizi_pct')} → "
                     f"{im.get('beklenen_degisim_bp')} bp; fiili fonlama %{im.get('fonlama_pct')} (fonlama − politika {im.get('fonlama_politika_farki_bp')} bp)")
        if mb.get("surpriz"):
            sp = mb["surpriz"][-1]
            L.append(f"- Son TÜFE sürprizi {sp['ay']}: gerçekleşen %{sp['gerceklesen']} − beklenti %{sp['beklenti']} = {sp['surpriz_puan']} puan")
        L += [f"- {r['ad']} ({r['son_donem']}): yıllık %{r.get('yillik_pct', '-')}"
              + (f", 12 ay farkı {r.get('fark_12ay_puan')} puan" if r.get("tur") == "oran" else "")
              for r in mb.get("gerceklesen") or [] if r.get("durum") == "OK"]
    vr = oku("data/vadeli_reel_faiz.json")                            # 16.12 (paket140): vadeli kurdan piyasa faizi (bilgi)
    if vr and vr.get("durum") == "OK":
        g_, t_ = vr.get("gosterge") or {}, vr.get("tasima_primi") or {}
        L += ["", "## Piyasanın fiyatladığı faiz ve reel faiz (VİOP USD/TRY; bilgi, sinyal değildir)", "",
              f"- VİOP {vr['gun']} (Borsa İstanbul ✅); spot {vr['spot']}; USD faizi %{vr['usd_faizi_pct']} ({vr['usd_kaynak']}).",
              f"- Likit gösterge vade {g_.get('vade')}: piyasa TL faizi %{g_.get('ima_tl_faizi_pct')}; reel faiz " +
              ", ".join(f"{k.replace('_', ' ')} %{v}" for k, v in (g_.get("reel_faiz_pct") or {}).items()),
              f"- Taşıma primi: vadeli yıllık değer kaybı %{t_.get('vadeli_ima_yillik_deger_kaybi_pct')} vs anket %{t_.get('anket_ima_deger_kaybi_pct')} "
              f"→ {t_.get('fark_puan')} puan. Vadeli kur beklenen kur değildir."]
    sg = oku("data/sabit_getiri.json")                                # 16.12 (paket141): sabit getiri, stopaj sonrasi (bilgi)
    if sg:
        L += ["", "## Sabit getiri karşılaştırması (stopaj sonrası; ölçüm, tavsiye değildir)", "",
              f"- Üretim {str(sg.get('uretim_utc'))[:16]} UTC; ayrıntı data/sabit_getiri.md."] + [f"- ⚠ {u}" for u in sg.get("uyarilar") or []]
        for ad_, sira in (sg.get("siralama") or {}).items():
            L.append(f"- {ad_} senaryosunda TL net sıralama: " + " > ".join(sira[:4]))
        L += [f"- {r['ad']}: net yıllık %{r['net_yillik_pct']}; başabaş değer kaybı %{r['basabas_deger_kaybi_pct']}"
              for r in sg.get("araclar") or [] if r.get("basabas_deger_kaybi_pct") is not None][:3]
    ga = oku("data/gorus_akisi.json")                                 # 16.12 (paket138): gorus akisi (Katman B)
    if ga:
        ks = ga.get("kaynaklar") or []
        L += ["", "## Görüş akışı (ekonomist, düşünce kuruluşu, uluslararası kurum, sektör bültenleri; bilgi)", "",
              f"- Üretim {str(ga.get('uretim_utc'))[:16]} UTC. robots.txt izinli {sum(1 for k in ks if k.get('robots') == 'IZINLI')}/{len(ks)}; "
              "⛔ olanlar: " + (", ".join(f"{k['ad']} ({k['robots']})" for k in ks if k.get("robots") in ("YASAK", "OKUNAMADI")) or "yok")
              + "; haber sorgusuyla izlenenler (◐): " + (", ".join(k["ad"] for k in ks if k.get("robots") == "DEVRE_DISI") or "yok")
              + "; sayfası okunamayan: " + (", ".join(k["ad"] for k in ks if k.get("robots") == "IZINLI" and k.get("sayfa") != "OK") or "yok")]
        L += [f"- [{o.get('ekonomist') or o['kaynak']}] {o.get('tarih') or '-'} [{o['baslik']}]({o['link']}) · {o['teyit']}"
              + (f" · konu: {', '.join(o['konular'])}" if o.get("konular") else "") for o in (ga.get("yeni") or [])[:15]]
        L.append("- Brifing kuralı: her makro başlıkta en az bir karşı görüş verilir; bulunamazsa 'karşı görüş bulunamadı' yazılır.")
    try:                                                               # 15.12 (paket134): karar panosu
        import karar_panosu
        kp = karar_panosu.satirlar()
        L += ["", "## Karar panosu (açık testler; ölçüm, işlem önerisi değildir)", ""] + \
             [f"- {r['test']}: {r['olcu']}, hüküm {r['durum']}, ardışık {r['ardisik']}, en erken karar {r['ilk_karar_imkani'] or '-'}, "
              f"sabit kuralla {r['sabit_hukum'] or '-'}" for r in kp]
    except Exception as e:                                             # noqa: BLE001
        L += ["", f"- Karar panosu okunamadı: {str(e)[:80]}"]
    xh = resmi.get("xu100_haftalik")
    if xh:
        L += ["", "## XU100 haftalık (tanımlı taban)", "",
              f"- {xh['son_gun']} {xh['son']} / {xh['taban_gun']} {xh['taban']}: %{xh['degisim_yuzde']} ({xh['tanim']}). "
              "Brifingde 'haftalık' yalnız bu tanımla yazılır."]
    pf = resmi["politika_faizi"]
    L += ["", "## Politika faizi", "",
          f"- PPK son karar: {pf['ppk_son_karar']}" if pf["ppk_son_karar"] else "- PPK karar metni depoda yok",
          f"- EVDS (aylık BIS serisi): {pf['evds_aylik']}"]
    if pf.get("faiz_tablolari"):
        fz = pf["faiz_tablolari"]
        L += [f"- TCMB faiz tabloları ({fz['uretim_tr']}, {fz['durum']}): " +
              "; ".join(f"{ad_} {s_['tarih']} alma {s_.get('borc_alma')} / verme {s_.get('borc_verme')}" for ad_, s_ in fz["son"].items() if s_) +
              f" · PPK ile: {(fz.get('ppk_karsilastirma') or {}).get('durum')}"]
        ra = (fz.get("son") or {}).get("reeskont_avans")
        if ra:                                                         # 18.12 (paket176)
            L += [f"- Reeskont / avans (TCMB tablosu, yürürlük {ra.get('tarih')}): %{ra.get('reeskont')} / %{ra.get('avans')} ✅"
                  + (" (son başarılı okuma)" if fz.get("reeskont_eski") else "")]
        eski = [a for a, v in (fz.get("eski_okuma") or {}).items() if v]
        if eski:
            L += [f"- ⚠ Bu çalışmada okunamayan tablolar son başarılı okumadan verildi: {', '.join(eski)}"]
    rg = oku("data/resmi_gazete.json")
    if rg and rg.get("gunler"):                                        # 18.12 (paket176): Resmi Gazete (Actions, birincil)
        L += ["", f"## Resmî Gazete — piyasa ile ilgili başlıklar (son 3 gün; ✅ resmigazete.gov.tr fihristi, depo {rg.get('uretim_utc')} UTC)", ""]
        for g in rg["gunler"][:4]:
            if g["gun"] < (BUGUN_TR - dt.timedelta(days=3)).isoformat():
                continue
            on = [o for o in g["ogeler"] if o.get("onemli")]
            sk = " hesaplandı" if g.get("sayi_kaynagi") == "hesaplandi" else ""
            L.append(f"- **{g['gun']}{g.get('ek', '')}** (sayı {g.get('sayi') or '?'}{sk}): " + ("" if on else "ilgili başlık yok"))
            for o in on:                                               # 18.12 (paket178): kurum + metinden kisa alinti
                ic = o.get("icerik") or {}
                L.append(f"  - [{o['baslik'].lstrip('– ').strip()[:140]}]({o['link']})" + (f" — {o['kurum']}" if o.get("kurum") else ""))
                if ic.get("yururluk"):
                    L.append(f"    - Yürürlük: {ic['yururluk'][:220]}")
                for alinti in (ic.get("alinti") or [])[:3]:              # paket180: 'a' (argparse) golgelenmesin
                    L.append(f"    - {alinti[:220]}")
                if not ic or ic.get("durum") != 200:
                    L.append("    - (metin depoda yok ◐; yalnız başlık)")
        L += ["- İşaretleme: başlık ya da yayımlayan kurum (TCMB, BDDK, SPK, Hazine ve Maliye, TMSF, EPDK ...) eşleşmesi. "
              "Alıntılar metinden otomatik seçilir (oran/tutar/tarih cümleleri); yorum ve piyasa etkisi brifingde ayrıca ◐ olarak yazılır."]
    kn = oku("data/kurum_notlari.json")
    if kn and kn.get("notlar"):                                        # 18.12 (paket179): kurum notlari (birincil sayfa, Actions)
        L += ["", f"## Kurum notları (birincil sayfa özeti; ✅ Actions okuması, depo {kn.get('uretim_utc')} UTC)", ""]
        for r in kn["notlar"][:10]:
            if r.get("durum") != "OK":
                L.append(f"- {r.get('akis_tarihi') or r.get('sayfa_tarihi') or '?'} {r.get('kurum')}: [{r['baslik'][:110]}]({r['link']}) · okunamadı ({r.get('durum')})")
                continue
            L.append(f"- {r.get('akis_tarihi') or r.get('sayfa_tarihi') or '?'} {r.get('kurum')}: [{r['baslik'][:110]}]({r['link']}) · sayfa tarihi "
                     f"{r.get('sayfa_tarihi') or 'bulunamadı'}" + (f" · özet: {r['kurum_ozeti'][:200]}" if r.get("kurum_ozeti") else ""))
            L += [f"  - {c}" for c in (r.get("rakamli_cumleler") or [])[:3]]
        L += ["- Brifing ortamından kurum sayfaları açılmaz (PROVENANCE_REQUIRED); bu satırlar ✅ birincil (Actions okuması) sayılır."]
    if resmi.get("tuik_bulten"):
        tbm = resmi["tuik_bulten"]
        L += ["", f"## TÜİK bültenleri ({tbm['uretim_tr']}; liste {tbm['liste_durum']}, içerik {tbm['icerik_durum']})", "",
              f"- Veri durumu: {tbm.get('veri_durumu') or '-'} · son başarılı liste: {tbm.get('son_basarili_liste_utc') or '-'}"
              + (f" · son başarısız deneme: {tbm['son_basarisiz_deneme_utc']}" if tbm.get("son_basarisiz_deneme_utc") else "")]
        for b in tbm["bultenler"]:
            d = b.get("degerler") or {}
            L.append(f"- [{b['baslik']} {b.get('donem') or ''}]({b['url']}) · {b.get('icerik_durum')}"
                     + (f" · aylık %{d.get('aylik_yuzde')}, yıllık %{d.get('yillik_yuzde')}" if d.get("aylik_yuzde") is not None else ""))
    L += ["", "## Alarm sayımı (aylık arşiv, eventId tekil)", ""]
    al = resmi["alarm_sayimi"]
    for anah in ("onceki_is_gunu", "bugun"):
        o = al[anah]
        L.append(f"- {o['tarih']} ({anah}): {o['toplam']} alarm (GUNLUK_OZET hariç: {o.get('gunluk_ozet', 0)})")
        eo = etiketli_ozet(o["sinyal"])
        L.append(f"  - AKSİYON (karne KALİTELİ): {eo['AKSIYON']} · İZLE (karne ADAY): {eo['IZLE']}")
        L.append(f"  - BİLGİ (işlem sinyali sayılmaz): {eo['BILGI']}")
        if o.get("suzgec_alarm"):
            L.append(f"  - SPK süzgecindeki sembollerde alarm (BİLGİ): {', '.join(f'{k} {v}' for k, v in sorted(o['suzgec_alarm'].items()))}")
    L += [f"- Son alarm: {al['son_alarm_tr']} TR · tekil kayıt {al['tekil_kayit']}", f"- Not: {al['not']}",
          "- Etiket kuralı (alarm_etiket.py): karne KALİTELİ → AKSİYON (giriş türünde ayrıca portföy kıyası KATKI_VAR; yoksa İZLE), "
          "ADAY → İZLE, diğerleri BİLGİ; SPK süzgecindeki sembolde her tür BİLGİ.", "",
          "## Hedef/fiyat oranı tuhaf kayıtlar (hedef olarak yazılmaz)", ""] + \
        ([f"- {t['sembol']} {t['kurum']} {t['tarih']}: hedef {t['hedef_tl']} / kapanış {t['kapanis']} = {t['oran']}" for t in resmi["hedef_fiyat_tuhaf"]["kayitlar"]] or ["- (yok)"])
    # 09.12 (paket98): aday sinyal ailesi - golge ve ileri donem (ARASTIRMA_CERCEVESI kural 7c: yalniz bilgi)
    ai, ag = oku("data/aday_sinyaller/ileri.json"), oku("data/aday_sinyaller/golge.json")
    if ai or ag:
        L += ["", "## Aday sinyaller (gölge; işlem kararı için kullanılmaz)", ""]
        if ai:
            for ad in ("A4", "A2"):
                x = ai.get(ad) or {}
                L.append(f"- {ad}: ileri dönem {x.get('donem', 0)}/25 dönem · hüküm {(x.get('hukum') or {}).get('hukum', 'bekliyor')}")
        if ag and ag.get("hisseler"):
            ilk = list(ag["hisseler"].items())[:5]
            L.append(f"- {ag.get('kural')} stop mesafesi en geniş 5 hisse ({ag.get('uretim_tarihi')}): " +
                     ", ".join(f"{k} %{v['stop_mesafe_yuzde']}" for k, v in ilk))
    # 09.12 (paket99): likidite panosu (ON_KAYIT_LIKIDITE; kural 7 istisnasi c: yalniz olcum)
    lk = oku("data/likidite/pano.json")
    if lk:
        L += ["", "## Likidite (ölçüm; işlem kararı için kullanılmaz)", "",
              f"- Hafta {lk.get('hafta')}: bileşik z {lk.get('z_bilesik')} → {lk.get('rejim')} (TR {lk.get('z_TR')}, küresel {lk.get('z_KURESEL')}; "
              f"{lk.get('bilesen_sayisi')} bileşen) · üretim {lk.get('uretim_utc')} UTC"]
        uc = sorted([b for b in lk.get("bilesenler") or [] if b.get("z") is not None], key=lambda b: abs(b["z"]), reverse=True)[:3]
        if uc:
            L.append("- En güçlü 3 bileşen (işaretli z): " + ", ".join(f"{b['kod']} {b['z']:+}" for b in uc))
        if lk.get("hatalar"):
            L.append(f"- Çekilemeyen: {', '.join(lk['hatalar'])} (◐ eksik bileşenle)")
    # 11.12 (paket125; Ek 11.12-B ONAYLANDI): aday tablosu brifinge girer, KANIT YOK uyarisiyla (Altug talimati: kanit gelene kadar
    # her brifingde kanitin olmadigi acikca yazilir). Hukum GECTI olmadikca baslik ve uyari degismez.
    at = oku("data/aday_tablosu/sonuc.json")
    if at:
        oz = at.get("ozet") or {}
        gunler = sorted(glob.glob("data/aday_tablosu/gunluk/*.json"))
        son = oku(gunler[-1]) if gunler else None
        kanit = oz.get("hukum") == "GECTI"
        aa = oku("data/alarm_anlik.json")                              # 21.12 (paket190, C3): bugunun alarmlari -> simdi (bilgi)
        if aa and aa.get("alarmlar"):
            L += ["", f"## Alarm → şimdi ({aa.get('gun')}; son bar {str(aa.get('son_bar'))[11:16]}, Yahoo gecikmeli ◐; bilgi, KANIT YOK)", ""]
            for r in aa["alarmlar"][:15]:
                L.append(f"- {r['saat_tr']} {r['kod']} {r['sinyal']} ({r['karar'] or '-'}): alarm {r['alarm_fiyat']}"
                         + ("" if r["alarmda_gun_ici_pct"] is None else f" (gün içi %{r['alarmda_gun_ici_pct']:+.2f})")
                         + ("" if r["alarmdan_pct"] is None else f" → şimdi %{r['alarmdan_pct']:+.2f}"))
        ab = oku("data/acilis_boslugu.json")                           # 21.12 (paket190, C2): acilis boslugu kor noktasi (bilgi)
        if ab and ab.get("ozet"):
            z = ab["ozet"]
            L += ["", f"- Açılış boşluğu (son {ab.get('gun_sayisi')} gün, |boşluk| ≥ %{ab.get('esik_pct')}): yukarı {z['yukari']}, bunların "
                  f"{z['yukari_pine_disinda']}'i Pine evreni dışında; evrendekilerin {z['yukari_evrende_ayni_gun_giris_alarmi']}/{z['yukari_pine_evreninde']}'inde "
                  f"aynı gün giriş alarmı. Yukarı boşluk ort. %{z['yukari_ort_bosluk']}, açılıştan kapanışa ort. %{z['yukari_ort_gun_ici']}."]
        L += ["", "## Aday tablosu (gölge, ölçümde; işlem önerisi değildir)", "",
              (f"- Hüküm GEÇTİ ({oz.get('olculen_gun')} gün). İşlem yetkisi yine kural 11'e (P2, V163.3) bağlı." if kanit else
               f"- **KANIT YOK:** bu liste henüz doğrulanmadı ({oz.get('olculen_gun', 0)}/{oz.get('gereken_gun', 60)} gün ölçüldü, hüküm "
               f"{oz.get('hukum', 'BEKLIYOR')}). Yalnız inceleme sırası; alım/satım gerekçesi olarak kullanılamaz.")]
        if son:
            try:
                from aday_tablosu import onay_tarihi
                ot = onay_tarihi()
            except Exception:                                          # noqa: BLE001
                ot = None
            onc = " (onay öncesi seans; hükme girmez)" if ot and son.get("gun", "") < ot else ""
            if son.get("durum") == "VERI_EKSIK":
                L.append(f"- {son.get('gun')}: **VERİ EKSİK** ({'; '.join(son.get('eksik') or [])}); bu gün liste yayımlanmaz ve hükme girmez.")
            L += [] if son.get("durum") == "VERI_EKSIK" else [f"- {son.get('gun')}{onc} (veri kesimi {son.get('veri_kesimi')}): ARAŞTIR {', '.join(son.get('arastir') or []) or '(boş)'} · "
                  f"İZLE {', '.join((son.get('izle') or [])[:8]) or '-'}"]
            cel = [r["kod"] for r in son.get("satirlar", []) if r.get("C") and r.get("skor", 0) >= 2]
            if cel:
                L.append(f"- Çelişkili (güçlü görünen ama aynı gün risk/çıkış sinyali olan): {', '.join(cel)}")
        gk = oku("data/aday_golge_kol/sonuc.json")                     # 21.12 (paket190): golge kollar (C4/C5), bilgi
        if gk and gk.get("son"):
            L.append(f"- Gölge kollar ({gk.get('son_gun')}; ön kayıt {gk.get('on_kayit') or 'TASLAK'}, KANIT YOK): "
                     f"KAPSAM {', '.join(gk['son'].get('KAPSAM') or []) or '(boş)'} · ICSTOPSUZ {', '.join(gk['son'].get('ICSTOPSUZ') or []) or '(boş)'}")
        gd = oku("data/golge_defter/kural/durum.json")                 # 21.12 (paket194): golge islem defteri KURAL (sanal para)
        if gd and gd.get("deger"):
            sd = gd["deger"][-1]
            pz = ", ".join(f"{k} (giriş {p['giris_gun']}, %{(p['adet'] * p['son_fiyat'] / p['maliyet_tl'] - 1) * 100:+.1f})"
                           for k, p in (gd.get("pozisyonlar") or {}).items()) or "pozisyon yok"
            pl = oku(f"data/golge_defter/kural/plan/{gd.get('son_islenen_gun')}.json") or {}
            L.append(f"- Gölge defter KURAL (sanal 1 mn TL, KANIT YOK; {sd['gun']}): özsermaye {sd['ozsermaye']:,.0f} TL (%{sd['getiri_pct']:+.2f}, "
                     f"nakit faizi {sd.get('faiz_tl', 0):,.0f} TL; pasif ikiz {sd.get('ikiz_ozsermaye', 0):,.0f} TL, seçimin katkısı "
                     f"{sd['ozsermaye'] - sd.get('ikiz_ozsermaye', sd['ozsermaye']):+,.0f} TL) · {pz} · yarınki plan: "
                     + (", ".join(f"{e['kod']} %{e['agirlik_pct']}" for e in pl.get("emirler", [])) or "emir yok"))
        gt = oku("data/geri_test/uzun.json")                           # 21.12 (paket192-193): geri test ozeti (bilgi)
        if gt and (gt.get("sonuc") or {}).get("TEMEL"):
            z = gt["sonuc"]["TEMEL"]["ozet"]
            L.append(f"- Geri test 2015–2026 (yalnız fiyat vekili, {str(gt.get('uretim_utc'))[:10]}): yıllık %{z.get('yillik_bilesik_pct')} "
                     f"(BIST 100 eşit %{z.get('bist100_esit_yillik_bilesik_pct')}); işlem başına piyasaya göre fark ort. %{z.get('ort_fazla_pct')}, "
                     f"t {z.get('fazla_t_aylik_kume')} — " + ("seçimin üstünlüğü gösterilemedi." if abs(z.get('fazla_t_aylik_kume') or 0) < 2 else "|t| ≥ 2 (geri test, kanıt değil)."))
        kt = oku("data/aday_tablosu/kart.json")                        # 18.12 (paket183): aday karti + islem masasi (bilgi)
        if kt and kt.get("kartlar"):
            son_gun = max(k["gun"] for k in kt["kartlar"])
            L += ["", f"### Aday kartları ({son_gun}; bilgi, ölçüme girmez, KANIT YOK; kayma ve tez iptali VARSAYIM)", ""]
            for k in [k for k in kt["kartlar"] if k["gun"] == son_gun]:
                L.append(f"- **{k['kod']}** ({k['gerekce'].get('kombinasyon')}): RS20 {k['rs20_puan']} (sıra {k['rs20_sira']}/{k['evren']}), "
                         f"sektöre göre {k['sektore_gore_fark']} · likidite {k['likidite_20g_mn_tl']} mn TL ({k['likidite_dilimi']}) · "
                         f"karar fiyatı {k['karar_fiyati_d_kapanis']} · tez iptal {k['tez_iptal_seviyesi']}")
            tavan = [f"{k['gun']} {k['kod']} (%{kt['masa'][k['anahtar']].get('acilis_boslugu_pct')})" for k in kt["kartlar"]
                     if (kt.get("masa", {}).get(k["anahtar"]) or {}).get("limit_riski")]
            if tavan:
                L.append(f"- Son 10 günde d+1 açılışı limitte olan aday (işlem gerçekleşmeyebilirdi): {', '.join(tavan)}")
        bi = oku("data/aday_tablosu/bilgi.json")                       # 18.12 (paket181): salt bilgi katmani, olcume girmez
        if bi and bi.get("satirlar"):
            L += ["", f"### Adaylar için son 5 gün KAP / Resmî Gazete (bilgi katmanı; ölçüme girmez, KANIT YOK; {bi.get('uretim_utc')} UTC)", ""]
            for r in bi["satirlar"]:
                kap = [f"{b['tarih'][:16]} {b.get('konu') or ''}"[:90] for b in sorted(r["kap"], key=lambda x: x["tarih"], reverse=True)[:3]]
                rg = sorted({b["baslik"][:60] for b in r["resmi_gazete"]})[:3]
                ik = len(r["kap_ikincil"])
                if kap or rg or ik:
                    L.append(f"- **{r['kod']}** ({r['durum']}): " + "; ".join(
                        ([f"KAP ✅ {', '.join(kap)}"] if kap else []) + ([f"KAP ikincil ◐ {ik} başlık"] if ik else []) +
                        ([f"RG sektör ◐ {' | '.join(rg)}"] if rg else [])))
            bos = [r["kod"] for r in bi["satirlar"] if not (r["kap"] or r["resmi_gazete"] or r["kap_ikincil"])]
            if bos:
                L.append(f"- Son 5 günde kayıt yok: {', '.join(bos)} (KAP listesi son kayıt {bi.get('kap_liste_son_kayit') or '-'}; "
                         "liste yüklenmediyse 'kayıt yok' bilgi eksikliğidir)")
    if resmi.get("spk_bulten_ozetleri"):
        L += ["", "## SPK bültenleri (son 7 gün)", ""] + [f"- {b['bulten_no']}: {b['durum']} · karar türleri {b['karar_turleri']} · BIST100 geçen {b['bist100_gecen']}"
                                                         for b in resmi["spk_bulten_ozetleri"]]
    if resmi.get("spk_suzgec"):
        sz = resmi["spk_suzgec"]
        L += ["", "## Düzenleme takvimi ve SPK süzgeci (spk_suzgec.py)", ""] + \
            [f"- {t['tarih']} ({t['kalan_gun']} gün): {t['olay']} · etki: {t['etki']} · teyit: {t['teyit']}" for t in sz["takvim"] or []] + \
            [f"- SPK yaptırım bölümlerinde geçen (90 gün ya da tedbir süresi): {', '.join(sz['yaptirimli_90g']) or '-'}",
             f"- Gerçek para süzgecinde hariç (manipülasyon/bilgi suistimali gerekçeli ya da suç duyurusu): {', '.join(sz.get('gercek_para_haric_spk') or []) or '-'}",
             f"- Pay satış bilgi formu (14 gün): {', '.join(sz['pay_satis_14g']) or '-'}",
             f"- Son seçimlerde uyarı: {sz['secim_uyarilari'] or '-'}"]
    if resmi.get("bilanco"):
        bb = resmi["bilanco"]
        L += ["", "## Bilanço (bilanco_uyari.json)", "", f"- Kapsama: {bb['kapsama']}",
              f"- Son tarihi geçmiş, açıklama yok: {[(x.get('sembol'), x.get('donem')) for x in bb['son_tarihi_gecmis_eksik'] or []]}",
              f"- Bekleyen: {len(bb['bekleyen'] or [])} kayıt"]
    L += ["", "## İleri tarihli teyitsiz takvim maddeleri (haftalık bakım; bugünün açığı değil)", ""] + \
        ([f"- {m}" for m in resmi.get("ileri_tarihli_teyitsiz_takvim") or []] or ["- (yok)"]) + ["", "## Çelişki kuralları", ""] + [f"- {k}" for k in CELISKI_KURALLARI] + \
        ["", "Gözlem amaçlıdır, tavsiye değildir."]
    open(os.path.join(a.cikti, "brifing_hazirlik.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
    print(f"Tamam: {len(acik)} acik madde, {len(celiski)} celiski ({sum(c['durum'] == 'acik' for c in celiski)} acik)")


if __name__ == "__main__":
    main()
