"""HAK KULLANIMI GUNLERI (14.12.2026, paket129; kurul W50 K3) - SALT VERI, sinyal ya da hukum uretmez.
Kaynak: data/arsiv/kap/YYYY/MM/DD.json.gz icindeki Borsa Istanbul "BISTECH Pay Piyasasi Alim Satim Sistemi Duyurusu" / ozet
"Hak Kullanimi" bildirimleri. Bu bildirim hak kullanim (temettu, bedelsiz, bedelli) gunu SABAHI yayimlanir; bildirim gunu = hak
kullanim gunu kabul edilir. Fiyat bazli (temettu duzeltmesiz) getirilerde o gun sahte dusus gorunur; alarm karnesi bu gunleri bayraklar.

21.12.2026 (paket184; kurul 19.12 K2): KAP okuyuculari 17.12'de durduruldu (config/kap_erisim.yml KAPALI); data/arsiv/kap 17.12'de kaldi.
Ikinci kaynak: elle yuklenen KAP listesi arsivi data/kap_liste/arsiv/YYYY-MM.jsonl (kap_liste.py). Ayni kural: sirket Borsa Istanbul,
ozet "Hak Kullanimi" iceriyor, bildirim gunu = hak kullanim gunu. kapsam(): KAP listesinin kapsadigi gunler; bu gunlerin disinda
(liste yuklenmemis gunler) "hak kullanimi yok" DENEMEZ - karne kapsam disi gunleri ayrica sayar.

23.12.2026 (paket200): ucuncu kaynak data/hak_yahoo.json (hak_yahoo.py; temettu ve bedelsiz, ikincil). YALNIZ 17.12.2026 ve sonrasi icin
eklenir; KAP doneminin gunleri degismez.
"""
import datetime, glob, gzip, json, os, re
from collections import defaultdict

KOK = "data/arsiv/kap"
LISTE_KOK = "data/kap_liste/arsiv"
YAHOO = "data/hak_yahoo.json"
YAHOO_BAS = "2026-12-17"


def _katla(x):
    return str(x or "").lower().replace("İ", "i").replace("ı", "i").replace("i̇", "i")


def _tarih(s):
    m = re.match(r"(\d{2})\.(\d{2})\.(\d{4})", str(s or ""))
    return f"{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else None


def hak_kullanim_gunleri(kok=KOK):
    """{sembol: [YYYY-MM-DD, ...]} (sirali, tekil)."""
    out = defaultdict(set)
    for yol in sorted(glob.glob(os.path.join(kok, "*", "*", "*.json.gz"))):
        try:
            d = json.load(gzip.open(yol))
        except Exception:                                              # noqa: BLE001
            continue
        for b in d.get("bildirimler") or []:
            if "BORSA" not in str(b.get("kapTitle", "")).upper():
                continue
            ozet = str(b.get("summary", "")).lower().replace("İ", "i").replace("ı", "i")
            if "hak kullanim" not in ozet:
                continue
            g = _tarih(b.get("publishDate"))
            for s in re.split(r"[,\s]+", str(b.get("relatedStocks") or "")):
                s = s.strip().upper()
                if s and g:
                    out[s].add(g)
    for k, v in liste_gunleri().items():                               # 21.12 (paket184): 17.12 sonrasi elle yuklenen KAP listesi
        out[k] |= set(v)
    for k, v in yahoo_gunleri().items():                               # 23.12 (paket200)
        out[k] |= v
    return {k: sorted(v) for k, v in out.items()}


def liste_gunleri(kok=LISTE_KOK):
    out = defaultdict(set)
    for yol in sorted(glob.glob(os.path.join(kok, "*.jsonl"))):
        for satir in open(yol, encoding="utf-8"):
            try:
                b = json.loads(satir)
            except Exception:                                          # noqa: BLE001
                continue
            if "borsa" not in _katla(b.get("sirket")) or "hak kullanim" not in _katla(b.get("ozet")):
                continue
            g = (b.get("tarih") or "")[:10]
            for s in re.split(r"[,\s]+", str(b.get("kod") or "")):
                s = s.strip().upper()
                if s and len(g) == 10:
                    out[s].add(g)
    return out


def yahoo_gunleri(yol=None):
    try:
        d = json.load(open(yol or YAHOO, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return {}
    out = {k: {o["gun"] for o in ol if o["gun"] >= YAHOO_BAS} for k, ol in (d.get("olaylar") or {}).items()}
    return {k: v for k, v in out.items() if v}


def yahoo_kapsam(yol=None):
    """Yahoo okumasinin kapsadigi gunler (17.12.2026 .. kapsam_son)."""
    try:
        son = json.load(open(yol or YAHOO, encoding="utf-8")).get("kapsam_son")
        a, b = datetime.date.fromisoformat(YAHOO_BAS), datetime.date.fromisoformat(son)
    except Exception:                                                  # noqa: BLE001
        return set()
    return {(a + datetime.timedelta(days=i)).isoformat() for i in range((b - a).days + 1)}


def kapsam(kok_arsiv=KOK, kok_liste=LISTE_KOK, yahoo=None):
    """Hak kullanimi bilgisinin bulundugu gunler: KAP arsivi dosya gunleri + KAP listesi kayit gunleri. Donus (gunler kumesi, son gun)."""
    g = set()
    for yol in glob.glob(os.path.join(kok_arsiv, "*", "*", "*.json.gz")):
        p = yol.replace("\\", "/").split("/")
        g.add(f"{p[-3]}-{p[-2]}-{p[-1][:2]}")
    for yol in glob.glob(os.path.join(kok_liste, "*.jsonl")):
        for satir in open(yol, encoding="utf-8"):
            try:
                g.add(json.loads(satir).get("tarih", "")[:10])
            except Exception:                                          # noqa: BLE001
                continue
    g.discard("")
    g |= yahoo_kapsam(yahoo)
    return g, (max(g) if g else None)


if __name__ == "__main__":
    g = hak_kullanim_gunleri()
    print(len(g), "sembol;", sum(map(len, g.values())), "gun; ornek TCELL:", g.get("TCELL", [])[-3:], "FROTO:", g.get("FROTO", [])[-3:])
