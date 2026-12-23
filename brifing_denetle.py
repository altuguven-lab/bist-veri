#!/usr/bin/env python3
"""Brifing ve kurul taslagini gondermeden once bicim kurallarina gore denetler (paket201, 23.12.2026).

Ag kullanmaz, dosya degistirmez. Yalniz BICIM ve YASAK IFADE olcer; icerigin dogrulugunu KANITLAMAZ.
Kullanim: python3 brifing_denetle.py --tur sabah taslak.md
Cikis kodu: 0 = HATA yok, 1 = en az bir HATA, 2 = calistirilamadi.
"""
import argparse
import re
import sys

ISARET = "✅◐⛔✖🕒"
KAPANIS = "gözlem amaçlıdır, tavsiye değildir"

ORTAK = {
    "KANIT YOK satırı": r"kanıt yok",
    "jeopolitik bölümü": r"jeopolitik",
}
UCLU = {
    "Teyit edilemeyenler başlığı": r"teyit edilemeyenler",
    "(i) Teyitsiz": r"teyitsiz",
    "(ii) İkincil kaynaklı": r"\(ii\)\W*ikincil",
    "(iii) Kalıcı kapsam dışı": r"kalıcı kapsam dışı",
    "karşı görüş": r"karşı(?:t)? görüş",
}
ZORUNLU = {
    "sabah": {**ORTAK, **UCLU, "Dünden devreden": r"dünden devreden", "kurum kümeleri": r"kurum kümeleri",
              "bilanço satırı": r"bilanço", "akşam denetimi": r"akşam denetimi", "CDS": r"\bcds\b"},
    "ogle": {**ORTAK, **UCLU},
    "ogle_kisa": dict(ORTAK),
    "kurul": {**ORTAK, **UCLU, "Şeytanın Avukatı": r"şeytanın avukatı", "Teyit Denetçisi satırı": r"teyit denetçisi",
              "kırmızı takım": r"kırmızı takım", "sabit getiri masası": r"sabit getiri", "aksiyon tablosu": r"aksiyon"},
}
# Desenler kucuk harfle yazilir; metin kucuk() ile Turkce kurala gore kucultulur.
YASAK = [
    (r"\bkap (?:birincil )?listesi\b.{0,80}?yüklenme", "KAP listesi isteğe bağlıdır; eksiklik diye yazılmaz (23.12)"),
    (r"portföy kaydı\b.{0,60}?(?:eski|bayat|gün\)|güncelleme)", "Pozisyon takibi kapalı (23.12); portföy uyarısı yazılmaz"),
    (r"pipedream hattı sessiz", "Pipedream devre dışı; sessizliği sorun değildir (11.12)"),
    (r"(?:duyuru|haber|gelişme) görmedim", "Bakılmayan şey 'görmedim' diye yazılmaz (18.11)"),
]
DENENMEDI = re.compile(r"\bdenenmedi|\baçmadım|\baranmadı|websearch yapılmadı|arama yapılmadı", re.I)
NEDEN = re.compile(r"çıkmadı|açılamadı|bulunamadı|okunamadı|\byok\b|hata|aşımı|unreachable|\b[45]\d\d\b")
SIZINTI = [
    (r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}", "GitHub anahtarı"),
    (r"sk-[A-Za-z0-9-]{20,}", "API anahtarı"),
    (r"https?://[^\s)]*(?:workers\.dev|m\.pipedream\.net)[^\s)]*", "webhook adresi"),
    (r"(?:token|secret|api[_-]?key)\s*[=:]\s*[A-Za-z0-9_\-]{16,}", "anahtar/token"),
]


def kucuk(s):
    return s.replace("İ", "i").replace("I", "ı").lower()


def satirlar(metin):
    return [(i, s.strip()) for i, s in enumerate(metin.replace("\\_", "_").splitlines(), 1) if s.strip()]


def denetle(metin, tur):
    """[(seviye, satir_no, aciklama)] dondurur."""
    if tur not in ZORUNLU:
        raise ValueError(f"bilinmeyen tur: {tur}")
    S = satirlar(metin)
    if not S:
        return [("HATA", 0, "taslak boş")]
    b = []
    kmetin = kucuk(metin)
    for ad, k in ZORUNLU[tur].items():
        if not re.search(k, kmetin):
            b.append(("HATA", 0, f"zorunlu bölüm yok: {ad}"))
    son = kucuk(S[-1][1]).strip(" .*_")
    if son != KAPANIS:
        b.append(("HATA", S[-1][0], "son satır kapanış cümlesi değil"))
    for no, s in S:
        ks = kucuk(s)
        for k, neden in YASAK:
            if re.search(k, ks):
                # kurul tutanagi eski brifingleri alintilayarak denetler: orada uyari yeter
                b.append(("UYARI" if tur == "kurul" else "HATA", no, neden))
        for k, ad in SIZINTI:
            if re.search(k, s, re.I):
                b.append(("HATA", no, f"gizli bilgi olabilir: {ad} (değer yazdırılmadı)"))
        for c in re.split(r"(?<=[^\d]\.)\s+|;\s+", s):  # cumle duzeyi: baska cumledeki 'denenmedi' sayilmaz
            if "✖" not in c:
                continue
            if DENENMEDI.search(kucuk(c)):
                b.append(("HATA", no, "✖ ile 'denenmedi' aynı cümlede: ✖ yalnız gerçekten denenen için"))
            elif not (re.search(r"✖\W*\w[^✖]{5,}", c) or NEDEN.search(ks)):
                b.append(("HATA", no, "✖ var, neden yok"))
    if tur == "ogle_kisa" and len(S) > 10:
        b.append(("UYARI", 0, f"kısa brifing {len(S)} satır (sınır 8 + başlık)"))
    if tur in ("sabah", "ogle", "kurul"):
        cip = [no for no, s in S if re.search(r"%\s?\d|\d\s?(?:TL|USD|bp)\b", s) and not any(c in s for c in ISARET)
               and "](" not in s and not s.startswith("|")]
        if len(cip) > 5:
            b.append(("UYARI", cip[0], f"{len(cip)} satırda rakam var, işaret yok (satır {', '.join(map(str, cip[:8]))}...); "
                                       "bölüm başlığındaki işaret kapsamıyorsa ekle"))
    return b


def main(argv=None):
    a = argparse.ArgumentParser(description="Brifing/kurul taslagi bicim denetimi")
    a.add_argument("dosya")
    a.add_argument("--tur", required=True, choices=sorted(ZORUNLU))
    a = a.parse_args(argv)
    try:
        metin = open(a.dosya, encoding="utf-8").read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"CALISTIRILAMADI: {e}")
        return 2
    b = denetle(metin, a.tur)
    for sev, no, ac in b:
        print(f"{sev}{f' satır {no}' if no else ''}: {ac}")
    h = sum(1 for x in b if x[0] == "HATA")
    print(f"SONUC: {h} HATA, {len(b) - h} UYARI ({a.tur}). Bu denetim içeriğin doğruluğunu kanıtlamaz.")
    return 1 if h else 0


if __name__ == "__main__":
    sys.exit(main())
