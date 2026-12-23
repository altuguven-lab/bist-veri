"""
KAP BILDIRIM LISTESI - ELLE YUKLEME HATTI (17.12.2026, paket164). KAP'a otomatik istek ATILMAZ (config/kap_erisim.yml KAPALI).
Gozlem amaclidir, tavsiye degildir.

Altug KAP sitesinde bildirim listesini (gunluk ya da sorgu sonucu; en fazla 150 bildirim) "Excel" olarak indirip
data/kap_liste/girdi/ altina yukler (dosya adi serbest). Betik dosyayi okur (xlsx, xls ya da Excel uzantili HTML tablo),
basligi kendisi bulur, bildirimleri ayda bir arsiv dosyasina (data/kap_liste/arsiv/YYYY-MM.jsonl) tekrarsiz ekler ve
data/kap_liste/sonuc.md'de son 5 takvim gununu izlenen hisselere gore oneme isaretli listeler.
Izlenen: aday tablosunun son gunundeki ARASTIR + IZLE hisseleri, config/fon_krizi_baglantili.txt, config/kap_izleme.txt (varsa).
18.12 (paket177): KAP sayfasindan KOPYALA-YAPISTIR ile olusturulan Excel de okunur (Excel indirme dugmesi 10 bildirimle sinirli).
Bu bicimde tarih "Bugun"/"Dun" yazilir ve saat bir alt satirdadir; "Bugun" icin referans gun dosya adindaki tarihtir
(ornek KAP_18.12.2026.xlsx), yoksa dosyanin ILK goruldugu gun (TR saati) data/kap_liste/referans.json'a yazilir ve sonraki
calismalarda ayni gun kullanilir. "#" sutunu liste sira numarasidir, kalici bildirim no DEGILDIR (anahtara girmez).
Kod sutunu bossa (Devre Kesici gibi) kod "Ilgili Sirketler" sutunundan alinir. Devre kesici satirlari (konu "Devre Kesici"; Tip DKB =
Duzenleyici Kurum Bildirimi) arsive girer ama sonuc.md tablosunda yalniz izlenen hisseler icin gosterilir; digerleri sayi olarak ozetlenir.
Ayristirilamayan dosyada ilk 40 satir data/kesif/kap_liste_ornek.txt'ye yazilir; ayristirici ona gore duzeltilir.
"""
import datetime as dt
import glob
import html
import json
import os
import re
import sys

KOK = "data/kap_liste"
GIRDI, ARSIV = f"{KOK}/girdi", f"{KOK}/arsiv"
ALAN = {"ilgili": r"[İIi]lgili", "tip": r"^tip$", "tarih": r"tarih|yay[ıi]n|zaman", "kod": r"^kod|hisse|sembol|i[şs]lem kodu",
        "sirket": r"[şs]irket|[üu]nvan|kurulu[şs]|g[öo]nderen",
        "konu": r"konu|ba[şs]l[ıi]k|bildirim tipi|tip", "ozet": r"[öo]zet|a[çc][ıi]klama", "no": r"^no$|bildirim no|endeks|index|sira"}
ONEMLI = re.compile(r"[ÖO]zel Durum|Pay Al[ıi]m|Geri Al[ıi]m|Sermaye Art[ıi]r|Bedelsiz|Temett|K[âa]r Pay|Birle[şs]me|Devral|Sat[ıi]n Al|"
                    r"[İI]hale|S[öo]zle[şs]me|Yeni [İI][şs] [İI]li[şs]kisi|Haber ve S[öo]ylenti|Tedbir|SPK|Yasak|[İI]flas|Konkordato|"
                    r"Finansal Rapor|Kredi Derecelendirme|Dava|Ceza", re.I)


REFERANS = f"{KOK}/referans.json"
GORECELI = {"bugün": 0, "bugun": 0, "dün": 1, "dun": 1}
DEVRE = re.compile(r"Devre Kesici", re.I)
SAAT = re.compile(r"^(\d{1,2}):(\d{2})(?::\d{2})?$")


def _hucre(x):
    if isinstance(x, dt.time):
        return x.strftime("%H:%M")
    return html.unescape(re.sub(r"<[^>]+>", " ", str(x if x is not None else ""))).replace("\xa0", " ").strip()


def satirlar_oku(yol):
    ham = open(yol, "rb").read()
    if ham.lstrip()[:1] == b"<":                                       # Excel uzantili HTML tablo
        metin = ham.decode("utf-8", errors="replace")
        return [[_hucre(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S | re.I)]
                for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", metin, re.S | re.I)]
    if ham[:4] == b"PK\x03\x04":
        import openpyxl
        ws = openpyxl.load_workbook(yol, read_only=True, data_only=True).worksheets[0]
        return [[_hucre(c) for c in r] for r in ws.iter_rows(values_only=True)]
    import xlrd
    sh = xlrd.open_workbook(file_contents=ham).sheet_by_index(0)
    return [[_hucre(sh.cell_value(i, j)) for j in range(sh.ncols)] for i in range(sh.nrows)]


def baslik_bul(satirlar):
    for i, s in enumerate(satirlar[:30]):
        esl = {}
        for j, h in enumerate(s):
            for alan, d in ALAN.items():
                if alan not in esl and h and re.search(d, h, re.I):
                    esl[alan] = j
                    break
        if "tarih" in esl and ("sirket" in esl or "kod" in esl) and ("konu" in esl or "ozet" in esl):
            return i, esl
    return None, None


def tarih_norm(s, ref=None):
    s = s.strip()
    g = GORECELI.get(s.split()[0].lower()) if s else None
    if g is not None and ref:
        gun = (ref - dt.timedelta(days=g)).isoformat()
        m = re.search(r"(\d{1,2}):(\d{2})", s)
        return gun + (f"T{int(m.group(1)):02d}:{m.group(2)}" if m else "")
    for d in (r"(\d{2})[./](\d{2})[./](\d{4})(?:\s+(\d{2}):(\d{2}))?", r"(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{2}):(\d{2}))?"):
        m = re.search(d, s)
        if m:
            g = m.groups()
            y, a, gun = (g[2], g[1], g[0]) if len(g[0]) == 2 else (g[0], g[1], g[2])
            return f"{y}-{a}-{gun}" + (f"T{g[3]}:{g[4]}" if g[3] else "")
    return s


def ayristir(satirlar, ref=None):
    i, esl = baslik_bul(satirlar)
    if i is None:
        return None
    out = []
    for s in satirlar[i + 1:]:
        if not any(s):
            continue
        r = {a: (s[j] if j < len(s) else "") for a, j in esl.items()}
        m = SAAT.match(r.get("tarih", "") or "")
        if m and not (r.get("sirket") or r.get("kod")):                # kopya bicimi: saat bir alt satirda
            if out and "T" not in out[-1]["tarih"]:
                out[-1]["tarih"] += f"T{int(m.group(1)):02d}:{m.group(2)}"
            continue
        if not r.get("tarih") or not (r.get("sirket") or r.get("kod")):
            continue
        r["tarih"] = tarih_norm(r["tarih"], ref)
        if not re.match(r"\d{4}-\d{2}-\d{2}", r["tarih"]):              # "Bugun" ama referans yok -> atla
            continue
        ilg = r.pop("ilgili", "")
        if not r.get("kod") and ilg and ilg != "-":
            r["kod"] = ilg
        if not r.get("kod"):                                           # "ASELS / ASELSAN ..." ya da "ASELS, ..." bicimleri
            m = re.match(r"\s*([A-Z0-9]{3,6})(?:\s*[/,-]|\s+[A-ZÇĞİÖŞÜ])", r.get("sirket", ""))
            r["kod"] = m.group(1) if m else ""
        r["kod"] = ", ".join(re.findall(r"[A-Z0-9]{3,6}", r["kod"]))[:60]
        out.append(r)
    return out


def referans_gun(yol, kayit):
    ad = os.path.basename(yol)
    m = re.search(r"(\d{2})[._-](\d{2})[._-](\d{4})", ad) or None
    if m:
        return dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1))), "dosya adi"
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", ad)
    if m:
        return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3))), "dosya adi"
    if ad not in kayit:
        kayit[ad] = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=3)).date().isoformat()
    return dt.date.fromisoformat(kayit[ad]), "ilk gorulme gunu"


def anahtar(r):
    a = f"{r['tarih']}|{r.get('kod') or r.get('sirket')}|{r.get('konu') or r.get('ozet', '')[:80]}"
    if r.get("konu") and r.get("ozet"):                                # 18.12: ayni dakika+konu farkli ozet ayri bildirimdir
        a += f"|{r['ozet'][:80]}"
    return r.get("no") or a


def arsivle(bildirimler, kaynak):
    yeni = 0
    for ay in sorted({b["tarih"][:7] for b in bildirimler}):
        yol = f"{ARSIV}/{ay}.jsonl"
        os.makedirs(ARSIV, exist_ok=True)
        var = {json.loads(s)["anahtar"] for s in open(yol, encoding="utf-8")} if os.path.exists(yol) else set()
        with open(yol, "a", encoding="utf-8") as f:
            for b in bildirimler:
                if b["tarih"][:7] != ay:
                    continue
                a = anahtar(b)
                if a in var:
                    continue
                var.add(a)
                f.write(json.dumps({**b, "anahtar": a, "kaynak_dosya": kaynak, "teyit": "birincil (KAP listesi, elle indirildi)"},
                                   ensure_ascii=False) + "\n")
                yeni += 1
    return yeni


def izlenenler():
    out = {}
    try:
        f = sorted(glob.glob("data/aday_tablosu/gunluk/*.json"))[-1]
        d = json.load(open(f, encoding="utf-8"))
        for k in d.get("arastir") or []:
            out[k] = "aday ARASTIR"
        for r in d.get("satirlar", []):
            if r.get("durum") == "IZLE":
                out.setdefault(r["kod"], "aday IZLE")
    except Exception:                                                  # noqa: BLE001
        pass
    for yol, etiket in (("config/fon_krizi_baglantili.txt", "fon krizi"), ("config/kap_izleme.txt", "izleme listesi")):
        if os.path.exists(yol):
            for s in open(yol, encoding="utf-8"):
                k = s.split("#")[0].strip().split()
                if k:
                    out.setdefault(k[0], etiket)
    return out


def md(son, izl, durum, uyari):
    L = ["# KAP bildirim listesi (elle yuklenen KAP Excel'i; tavsiye degildir)", "",
         "**ISTEGE BAGLI (Altug karari, 23.12.2026; paket200):** Bu listenin duzenli yuklenmesi beklenmez. Eski ya da bos olmasi EKSIK DEGILDIR; "
         "brifing ve kurul 'KAP listesi yuklenmemis' uyarisi yazmaz, listeyi aksiyon ya da veri acigi saymaz (gorev metnindeki eski ifadenin yerine gecer). "
         "KAP basliklari ve hak kullanimi gunleri `data/kap_ikincil.md` dosyasindan (ikincil) verilir.", "",
         "Kaynak: kap.org.tr bildirim listesi, Altug tarafindan elle indirildi (birincil). Otomatik KAP istegi yok (config/kap_erisim.yml).", ""]
    L += [f"- {d}" for d in durum] + [f"⚠ {u}" for u in uyari] + [""]
    if not son:
        return "\n".join(L + ["Son 5 gune ait yuklenmis bildirim yok (istege bagli; eksiklik sayilmaz).", "", "Gozlem amaclidir, tavsiye degildir."]) + "\n"
    gizli = 0
    satir = []
    for b in son:
        kodlar = [k.strip() for k in (b.get("kod") or "").split(",") if k.strip()]
        iz = ", ".join(f"{k} ({izl[k]})" for k in kodlar if k in izl)
        if DEVRE.search(b.get("konu") or "") and not iz:            # 18.12 (177b): DKB = Duzenleyici Kurum Bildirimi; yalniz devre kesici gizlenir
            gizli += 1
            continue
        satir.append((b, iz))
    L += ["| Tarih | Kod | Sirket | Tip | Konu | Izlenen | Onemli |", "|---|---|---|---|---|---|---|"]
    for b, iz in satir:
        konu = b.get("konu") or b.get("ozet", "")[:80]
        L.append(f"| {b['tarih']} | {b.get('kod') or '-'} | {(b.get('sirket') or '')[:40]} | {b.get('tip') or '-'} | {konu[:70]} | {iz or '-'} | "
                 f"{'●' if ONEMLI.search(konu + ' ' + b.get('ozet', '')) else ''} |")
    if gizli:
        L += ["", f"Not: izlenmeyen hisselerde {gizli} pay bazinda devre kesici bildirimi tabloya alinmadi (arsivde duruyor)."]
    L += ["", "Gozlem amaclidir, tavsiye degildir."]
    return "\n".join(L) + "\n"


def main():
    durum, uyari = [], []
    try:
        kayit = json.load(open(REFERANS, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        kayit = {}
    for y in sorted(glob.glob(f"{GIRDI}/*")):
        if os.path.basename(y).upper().startswith("BENIOKU"):
            continue
        try:
            ref, ref_kaynak = referans_gun(y, kayit)
            b = ayristir(satirlar_oku(y), ref)
        except Exception as e:                                         # noqa: BLE001
            uyari.append(f"{os.path.basename(y)} okunamadi: {type(e).__name__}: {str(e)[:100]}")
            continue
        if not b:
            os.makedirs("data/kesif", exist_ok=True)
            try:
                ornek = satirlar_oku(y)[:40]
            except Exception:                                          # noqa: BLE001
                ornek = []
            open("data/kesif/kap_liste_ornek.txt", "w", encoding="utf-8").write("\n".join(" | ".join(s) for s in ornek))
            uyari.append(f"{os.path.basename(y)}: baslik satiri bulunamadi (AYRISTIRILAMADI); ilk 40 satir data/kesif/kap_liste_ornek.txt")
            continue
        n = arsivle(b, os.path.basename(y))
        durum.append(f"{os.path.basename(y)}: {len(b)} bildirim okundu, {n} yeni ({min(x['tarih'] for x in b)[:10]} - {max(x['tarih'] for x in b)[:10]}; "
                     f"Bugun/Dun referansi {ref.isoformat()}, {ref_kaynak})")
    if kayit:
        os.makedirs(KOK, exist_ok=True)
        json.dump(kayit, open(REFERANS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    tum = []
    for y in sorted(glob.glob(f"{ARSIV}/*.jsonl"))[-2:]:
        tum += [json.loads(s) for s in open(y, encoding="utf-8")]
    sinir = (dt.date.today() - dt.timedelta(days=5)).isoformat()
    son = sorted([b for b in tum if b["tarih"][:10] >= sinir], key=lambda b: b["tarih"], reverse=True)
    if tum and max(b["tarih"][:10] for b in tum) < (dt.date.today() - dt.timedelta(days=3)).isoformat():
        durum.append(f"Son yuklenen bildirim: {max(b['tarih'][:10] for b in tum)} (istege bagli; daha yenisi beklenmiyor)")
    os.makedirs(KOK, exist_ok=True)
    izl = izlenenler()
    open(f"{KOK}/sonuc.md", "w", encoding="utf-8").write(md(son, izl, durum, uyari))
    json.dump({"uretim_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M"), "durum": durum, "uyari": uyari, "son5gun": son},
              open(f"{KOK}/sonuc.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("KAP liste:", "; ".join(durum + uyari) or "yeni dosya yok", f"| son 5 gun {len(son)} bildirim")
    return 0


if __name__ == "__main__":
    sys.exit(main())
