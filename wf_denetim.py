#!/usr/bin/env python3
"""Workflow yazma denetimi (04.12.2026, paket78). SALT OKUMA: hicbir dosyayi degistirmez.

Her workflow icin: contents yetkisi, concurrency grubu, `git add` ile yazdigi yollar, `-X theirs` kullanimi.
Ayni dosyayi `git add` eden iki workflow AYNI concurrency grubunda degilse "kesin cakisma" sayilir; biri digerinin klasorunu
ekliyorsa "olasi cakisma" (klasoru ekleyen betigin o dosyayi gercekten yazip yazmadigi buradan bilinemez; bilgi amaclidir).
`-X theirs` yalniz gercek cakismada devreye girer; cakisma riski olmayan workflow'da zararsizdir, riskli olanda sessiz veri
kaybi demektir. Cikti: data/denetim/wf_denetim.json ve .md. Cikis kodu: kesin cakisma varsa 1 (CI bu durumda kirmizi olur).
"""
import glob
import json
import os
import re
import sys

import yaml

CIKTI = "data/denetim"


def yorumsuz(metin):
    """Kabuk yorumlarini (# ...) at; YAML'daki tirnak icindeki # nadirdir, workflow'larimizda yok."""
    return "\n".join(re.sub(r"(^|\s)#.*$", "", x) for x in metin.splitlines())


def yollar(metin):
    """`git add ...` satirlarindaki yollar (bayraklar, yonlendirmeler, kabuk degiskenleri ve yorumlar haric)."""
    out = set()
    for m in re.finditer(r"git add ([^\n;&|]+)", yorumsuz(metin)):
        for p in m.group(1).split():
            p = p.strip("'\"")
            if not p or p.startswith("-") or "$" in p or p in (".", "*") or p[0].isdigit() or ">" in p:
                continue
            out.add(p.rstrip("/"))
    # 11.12 (paket117): `for y in A B C; do [ -e "$y" ] && git add "$y"; done` kalibi (dar yol yazimi) da okunur;
    # onceki surum "$y" degiskenini atladigi icin bu kalibi kullanan is akislarini KORMUS sayiyordu.
    for m in re.finditer(r"for\s+(\w+)\s+in\s+([^;\n]+);\s*do[^\n]*?git add\s+\"?\$\{?\1\}?\"?", yorumsuz(metin)):
        for p in m.group(2).split():
            p = p.strip("'\"")
            if p and not p.startswith("-") and "$" not in p:
                out.add(p.rstrip("/"))
    # 11.12 (paket117): ortak yayin adimi `bash yayinla.sh "mesaj" yol1 yol2 ...`
    for m in re.finditer(r"bash\s+yayinla\.sh\s+(\"[^\"]*\"|'[^']*'|\S+)\s+([^\n;&|]+)", yorumsuz(metin)):
        for p in m.group(2).split():
            p = p.strip("'\"")
            if p and not p.startswith("-") and "$" not in p:
                out.add(p.rstrip("/"))
    return out


def kapsar(a, b):
    """Iki yol ayni dosyaya dokunabilir mi (esit ya da biri digerinin klasoru; glob fnmatch ile).
    11.12 (paket117): eski surum glob'u yalniz on ek olarak karsilastiriyordu (data/ma*_tarama.json ~ data/makro_*.json
    gibi yanlis 'olasi' cakismalar)."""
    import fnmatch
    if "*" not in a and "*" not in b:
        return a == b or a.startswith(b + "/") or b.startswith(a + "/")
    if fnmatch.fnmatch(b, a) or fnmatch.fnmatch(a, b):
        return True
    for g, x in ((a, b), (b, a)):
        if "*" in g and "*" not in x:
            sabit = g.split("*")[0]
            k = sabit.rsplit("/", 1)[0] if "/" in sabit else ""
            if x == k or k.startswith(x + "/"):                   # x, glob'un klasorunu ya da bir ustunu kapsiyor
                return True
            if x.startswith(k + "/"):                              # x glob klasorunun icinde bir alt klasor/dosya
                ilk = k + "/" + x[len(k) + 1:].split("/")[0]
                return fnmatch.fnmatch(ilk, g)
    return False


def oku(yol):
    metin = open(yol, encoding="utf-8").read()
    y = yaml.safe_load(metin) or {}
    con = y.get("concurrency")
    grup = con.get("group") if isinstance(con, dict) else con
    izin = y.get("permissions") or {}
    yaz = (izin == "write-all") or (isinstance(izin, dict) and izin.get("contents") == "write")
    return {"ad": os.path.basename(yol), "yazar": bool(yaz), "grup": grup, "yollar": sorted(yollar(metin)),
            "x_theirs": "-X theirs" in yorumsuz(metin), "push": "git push" in yorumsuz(metin)}


def denetle(dosyalar):
    W = [oku(f) for f in sorted(dosyalar)]
    riskli = []
    for i, a in enumerate(W):
        for b in W[i + 1:]:
            if a["grup"] and a["grup"] == b["grup"]:
                continue
            kesin = sorted(set(a["yollar"]) & set(b["yollar"]))
            olasi = sorted({f"{p}~{q}" for p in a["yollar"] for q in b["yollar"] if p != q and kapsar(p, q)})
            if kesin or olasi:
                riskli.append({"a": a["ad"], "b": b["ad"], "grup_a": a["grup"], "grup_b": b["grup"],
                               "tur": "kesin" if kesin else "olasi", "ortak": kesin or olasi,
                               "x_theirs": [w["ad"] for w in (a, b) if w["x_theirs"]]})
    ozet = {"workflow": len(W), "yazan": sum(w["yazar"] for w in W), "push": sum(w["push"] for w in W),
            "concurrency": sum(bool(w["grup"]) for w in W), "x_theirs": sum(w["x_theirs"] for w in W),
            "kesin_cakisma": sum(r["tur"] == "kesin" for r in riskli), "olasi_cakisma": sum(r["tur"] == "olasi" for r in riskli)}
    return ozet, riskli, W


def main():
    ozet, riskli, W = denetle(glob.glob(".github/workflows/*.yml") + glob.glob(".github/workflows/*.yaml"))
    os.makedirs(CIKTI, exist_ok=True)
    json.dump({"ozet": ozet, "riskli": riskli, "workflowlar": W}, open(f"{CIKTI}/wf_denetim.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    L = ["# Workflow yazma denetimi", "", json.dumps(ozet, ensure_ascii=False), "", "| Tur | A | B | Ortak yol | Grup A | Grup B | -X theirs |", "|---|---|---|---|---|---|---|"]
    for r in sorted(riskli, key=lambda r: r["tur"]):
        L.append(f"| {r['tur']} | {r['a']} | {r['b']} | {', '.join(r['ortak'][:3])} | {r['grup_a']} | {r['grup_b']} | {', '.join(r['x_theirs'])} |")
    open(f"{CIKTI}/wf_denetim.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L))
    return 1 if ozet["kesin_cakisma"] else 0


if __name__ == "__main__":
    sys.exit(main())
