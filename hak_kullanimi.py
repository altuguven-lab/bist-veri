"""HAK KULLANIMI GUNLERI (14.12.2026, paket129; kurul W50 K3) - SALT VERI, sinyal ya da hukum uretmez.
Kaynak: data/arsiv/kap/YYYY/MM/DD.json.gz icindeki Borsa Istanbul "BISTECH Pay Piyasasi Alim Satim Sistemi Duyurusu" / ozet
"Hak Kullanimi" bildirimleri. Bu bildirim hak kullanim (temettu, bedelsiz, bedelli) gunu SABAHI yayimlanir; bildirim gunu = hak
kullanim gunu kabul edilir. Fiyat bazli (temettu duzeltmesiz) getirilerde o gun sahte dusus gorunur; alarm karnesi bu gunleri bayraklar.
"""
import glob, gzip, json, os, re
from collections import defaultdict

KOK = "data/arsiv/kap"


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
    return {k: sorted(v) for k, v in out.items()}


if __name__ == "__main__":
    g = hak_kullanim_gunleri()
    print(len(g), "sembol;", sum(map(len, g.values())), "gun; ornek TCELL:", g.get("TCELL", [])[-3:], "FROTO:", g.get("FROTO", [])[-3:])
