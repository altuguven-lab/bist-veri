"""
KAP FON PORTFOY DAGILIM RAPORU AYRISTIRICISI (16.12.2026, paket143). SALT VERI; sinyal/hukum/tavsiye uretmez.
Altug 16.12: "pozisyon verisi gerektirmeyen KAP fon portfoy okuyucusu". Fonlarin aylik "Portfoy Dagilim Raporu" ekleri
(kap.org.tr/tr/api/file/download/<id>) metne cevrilir ve menkul kiymet satirlari ayristirilir.
Bicim 16.12'de AFT Temmuz-2025 ekinden dogrulandi (WebFetch ozeti): satir sirasi
  <kod ve borsa> <doviz> <unvan> <ISIN> <nominal> <birim alis fiyati> <alis tarihi GG/AA/YY> <birim fiyat> <toplam deger>
  <grup %> <FPD %> <FTD %>   ; sayilar Turk bicimi (1.234,56); toplam satiri "FON PORTFÖY DEĞERİ 13.058.137.984,12 100,00".
Unvanlar satirlara bolunebildigi icin metin tek satira birlestirilir ve ISIN'den sonraki 8 alan kalipla yakalanir.
Bu modulde AG ISTEGI YOKTUR; listeleme ve indirme kesif_kap_fon.py sonucuna gore eklenecek (paket144).
"""
import re

SAYI = r"-?\d{1,3}(?:\.\d{3})*(?:,\d+)?"
YUZDE = r"-?\d+(?:,\d+)?"
ISIN = r"[A-Z]{2}[A-Z0-9]{9}\d"
# 16.12 (paket147): ISIN istege bagli - Ak Portfoy Kasim-2026 raporunda bazi satirlarda ISIN yok (ADI US, ANT US).
SATIR = re.compile(rf"(?:({ISIN})\s+)?({SAYI})\s+({SAYI})\s+(\d{{2}}/\d{{2}}/\d{{2}})\s+({SAYI})\s+({SAYI})\s+({YUZDE})\s+({YUZDE})\s+({YUZDE})")
TOPLAM = re.compile(rf"FON PORTF[ÖO]Y DE[ĞG]ER[İI]\s+({SAYI})")
# 16.12 (paket154): Ak Portfoy sitesindeki rapor (pypdf metni) bicimi - gercek AFT/ICZ Kasim-2026 dosyalarindan dogrulandi:
#   <kod> [borsa kodu | unvan...] <nominal> <birim alis> <GG/AA/YY> <birim fiyat> <toplam deger> <grup %> <FPD %><DOVIZ> [<8 hane sozlesme no>] <FTD %>[ISIN]
#   Doviz FPD'ye, ISIN FTD'ye bitisik gelir; ISIN uzun unvanli satirlarda bir sonraki satira kayar. Toplam: "<deger>FON PORTFÖY DEĞERİ 100,00".
SATIR_AKP = re.compile(rf"({SAYI})\s+({SAYI})\s+(\d{{2}}/\d{{2}}/\d{{2}})\s+({SAYI})\s+({SAYI})\s+({YUZDE})\s+({YUZDE})(?:TL|TRY|USD|EUR|GBP|CHF|JPY)\s+"
                       rf"(?:\d{{8}}\s+)?({YUZDE})\s*({ISIN})?")
TOPLAM_AKP = re.compile(rf"({SAYI})\s*FON PORTF[ÖO]Y DE[ĞG]ER[İI]\s+100,00")
DONEM = re.compile(r"(\d{4})\s*-\s*(\d{1,2})\.\s*Ayl[ıi]k Bildirim")
AY_YIL = re.compile(r"\b(Ocak|Şubat|Mart|Nisan|Mayıs|Haziran|Temmuz|Ağustos|Eylül|Ekim|Kasım|Aralık)-(\d{4})\b")
AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
BOLUM = re.compile(r"(ISIN KODU|Hisse Türk|Hisse Yabancı|\b(?:H[İI]SSE (?:SENETLER[İI]|YABANCI))|DEVLET TAHV[İI]L[İI]|ÖZEL SEKTÖR|TERS[- ]REPO|D[İI]ĞER|YATIRIM FONU|EUROBOND|K[İI]RA SERT[İI]F[İI]KASI|VADEL[İI] MEVDUAT)\b")


def sayi(s):
    return float(s.replace(".", "").replace(",", "."))


def _kod_unvan(on_metin):
    """ISIN'den onceki parca: '... ADBE US ADOBE SYSTEMS INC USD' -> ('ADBE US', 'ADOBE SYSTEMS INC'). Bolum basliklari atilir."""
    p = BOLUM.split(on_metin)[-1].strip() if BOLUM.search(on_metin) else on_metin.strip()
    p = re.sub(r"\bGRUP TOPLAMI\b.*$", "", p).strip()
    t = p.split()
    if not t:
        return None, None
    kod = t[0]
    i = 1
    PIYASA = ("US", "GY", "LN", "GR", "FP", "NA", "SW", "JP", "HK", "CN", "E", "TI", "LI", "KS", "TT")
    # 16.12 (paket154): sayfa basinda onceki satirin unvan artigi ('CORP META US FACEBOOK') -> ilk '<KOD> <PIYASA>' cifti esas alinir
    for j in range(len(t) - 1):
        if t[j + 1] in PIYASA and re.fullmatch(r"[A-Z0-9.]{1,8}", t[j]):
            kod, i = f"{t[j]} {t[j + 1]}", j + 2
            break
    unvan = " ".join(x for x in t[i:] if x not in ("USD", "EUR", "TRY", "TL", "GBP", "CHF", "JPY"))
    return kod, unvan[:80] or None


DOVIZ = ("USD", "EUR", "GBP", "CHF", "JPY", "TRY")


def turle(x):
    """16.12 (paket154): satir turu. ISIN 'TRY...' = yatirim fonu payi; ISIN yok ve kod/unvan doviz = doviz bakiyesi; ISIN var = hisse."""
    isin = x.get("isin") or ""
    if isin.startswith("TRY"):
        x["tur"] = "fon"
        m = re.search(r"\bT[üu]rk\s+([A-Z]{3})\b", f"{x.get('kod') or ''} {x.get('unvan') or ''}") or re.match(r"([A-Z]{3})\b", x.get("kod") or "")
        x["kod"] = m.group(1) if m else x.get("kod")
    elif not isin:
        x["tur"] = "doviz" if any(d in f"{x.get('kod')} {x.get('unvan')}" for d in DOVIZ) else "diger"
    else:
        x["tur"] = "hisse"
    return x


def birlestir(satirlar):
    """Ayni ISIN'in birden cok satiri (ör. ay sonunda takasi bekleyen satis: negatif nominal) tek satirda toplanir."""
    out, idx = [], {}
    for x in satirlar:
        a = x.get("isin") or None
        if a and a in idx:
            y = out[idx[a]]
            for k in ("nominal", "deger", "grup_pct", "fpd_pct", "ftd_pct"):
                y[k] = round(y[k] + x[k], 6)
            y["birlesen_satir"] = y.get("birlesen_satir", 1) + 1
        else:
            if a:
                idx[a] = len(out)
            out.append(dict(x))
    return out


def ayristir(metin):
    """Metinden {donem, toplam_deger, satirlar[], kapsama} dondurur. Kapsama = satir degerleri toplami / fon portfoy degeri."""
    duz = re.sub(r"\s+", " ", metin or "")
    satirlar, onceki_son = [], 0
    akp = list(SATIR_AKP.finditer(duz))
    for m in akp:                                       # 16.12 (paket154): Ak Portfoy site bicimi
        kod, unvan = _kod_unvan(duz[onceki_son:m.start()][-160:])
        onceki_son = m.end()
        satirlar.append({"kod": kod, "unvan": unvan, "isin": m.group(9), "nominal": sayi(m.group(1)),
                         "alis_fiyati": sayi(m.group(2)), "alis_tarihi": m.group(3), "fiyat": sayi(m.group(4)),
                         "deger": sayi(m.group(5)), "grup_pct": sayi(m.group(6)), "fpd_pct": sayi(m.group(7)), "ftd_pct": sayi(m.group(8))})
    if akp:
        # doviz bakiyesi / tanimsiz satirlar atilir (agirlik ~0; sutun kaymasi nedeniyle kod guvenilmez)
        satirlar = birlestir([x for x in map(turle, satirlar) if x["tur"] in ("hisse", "fon")])
    for m in ([] if akp else SATIR.finditer(duz)):
        kod, unvan = _kod_unvan(duz[onceki_son:m.start()][-160:])
        onceki_son = m.end()
        satirlar.append({"kod": kod, "unvan": unvan, "isin": m.group(1), "nominal": sayi(m.group(2)),
                         "alis_fiyati": sayi(m.group(3)), "alis_tarihi": m.group(4), "fiyat": sayi(m.group(5)),
                         "deger": sayi(m.group(6)), "grup_pct": sayi(m.group(7)), "fpd_pct": sayi(m.group(8)), "ftd_pct": sayi(m.group(9))})
    t = TOPLAM_AKP.search(duz) or TOPLAM.search(duz)
    toplam = sayi(t.group(1)) if t else None
    d = DONEM.search(duz)
    if d:
        donem = f"{d.group(1)}-{int(d.group(2)):02d}"
    else:
        a = AY_YIL.search(duz)
        donem = f"{a.group(2)}-{AYLAR.index(a.group(1)) + 1:02d}" if a else None
    kapsama = round(sum(s["deger"] for s in satirlar) / toplam * 100, 1) if toplam and satirlar else None
    hisse_pct = round(sum(s["fpd_pct"] for s in satirlar if s.get("tur") == "hisse"), 2) if any(s.get("tur") for s in satirlar) else None
    return {"donem": donem, "toplam_deger": toplam, "satir_sayisi": len(satirlar), "kapsama_pct": kapsama, "hisse_fpd_pct": hisse_pct,
            "satirlar": satirlar,
            "durum": "OK" if satirlar and toplam else ("TOPLAM_YOK" if satirlar else "SATIR_YOK")}


def degisim(onceki, simdi):
    """Iki ayin satirlarindan ISIN bazinda FPD agirlik degisimi: yeni giren, cikan, en cok artan/azalan."""
    a = {s.get("isin") or s.get("kod"): s for s in onceki.get("satirlar") or []}
    b = {s.get("isin") or s.get("kod"): s for s in simdi.get("satirlar") or []}
    giren = [b[i] for i in b if i not in a]
    cikan = [a[i] for i in a if i not in b]
    ortak = [{"isin": b[i].get("isin"), "kod": b[i]["kod"], "onceki_pct": a[i]["fpd_pct"], "simdi_pct": b[i]["fpd_pct"],
              "fark_puan": round(b[i]["fpd_pct"] - a[i]["fpd_pct"], 2)} for i in b if i in a]
    ortak.sort(key=lambda x: x["fark_puan"])
    return {"giren": [{"kod": s["kod"], "isin": s.get("isin"), "pct": s["fpd_pct"]} for s in giren],
            "cikan": [{"kod": s["kod"], "isin": s.get("isin"), "onceki_pct": s["fpd_pct"]} for s in cikan],
            "en_cok_azalan": ortak[:5], "en_cok_artan": list(reversed(ortak[-5:]))}
