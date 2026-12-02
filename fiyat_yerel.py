"""Yerel fiyat paneli (Yahoo erisimi olmayan ortam icin): 60 dk arsiv (2023-12 -> 2026-11-03) gun sonu + gunluk arsiv (27.10 ->)."""
import gzip, json, glob, os
import pandas as pd

def panel(semboller, kok="."):
    C = {}
    for s in semboller:
        yol = f"{kok}/data/arsiv/intraday60_geri/{s}.json.gz"
        if not os.path.exists(yol):
            continue
        b = json.load(gzip.open(yol))
        df = pd.DataFrame(b, columns=["t", "o", "h", "l", "c", "v"])
        df["g"] = df["t"].str[:10]
        C[s] = df.groupby("g")["c"].last()
    gun = {}
    for yol in sorted(glob.glob(f"{kok}/data/arsiv/gunluk/*/*/*.json.gz")):
        p = yol.split("/")
        g = f"{p[-3]}-{p[-2]}-{p[-1][:2]}"
        v = json.load(gzip.open(yol)).get("veri") or {}
        gun[g] = {s: x[3] for s, x in v.items() if s in semboller and isinstance(x, list) and len(x) > 3}
    G = pd.DataFrame(gun).T
    P = pd.DataFrame(C)
    P.index = pd.to_datetime(P.index); G.index = pd.to_datetime(G.index)
    P = G.combine_first(P) if len(P) else G   # gunluk arsiv (tam gun) oncelikli; 60 dk son bar yarim gun olabilir
    return P.sort_index()
