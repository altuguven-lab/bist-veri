"""paket191 (21.12.2026): golge islem defteri KURAL. Sanal para; gozlem amaclidir, tavsiye degildir."""
import datetime as dt
import json

import golge_defter as G

GUNLER = [f"2026-12-{d:02d}" for d in (1, 2, 3, 4, 7, 8, 9, 10, 11, 14, 15, 16, 17, 18, 21, 22, 23, 24, 25, 28, 29, 30, 31)]


def seri_kur(fiyat):
    """fiyat(gun_indeksi, kod) -> (acilis, kapanis); hacim yuksek (kayma %0,05)."""
    s = {}
    for i, g in enumerate(GUNLER):
        s[g] = {}
        for kod in ("AAA", "BBB", "CCC", "DDD"):
            a, k = fiyat(i, kod)
            s[g][kod] = (a, max(a, k), min(a, k), k, 1e8)
    return s


def calis(tmp_path, seri, aday, baslangic="2026-12-14", simdi=dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc)):
    G.BASLANGIC_KARAR = baslangic
    sektor = {"AAA": "S1", "BBB": "S1", "CCC": "S2", "DDD": "S3"}
    return G.calistir(seri, sektor, kok=str(tmp_path), simdi=simdi, aday_oku=lambda g: aday.get(g))


def islemler(tmp_path):
    return [json.loads(x) for x in open(tmp_path / "islemler.jsonl", encoding="utf-8")]


def test_plan_giris_sektor_ve_zaman_cikisi(tmp_path):
    seri = seri_kur(lambda i, k: (100 + i, 100 + i))           # surekli yukselen: iptal = 20 gun once, mesafe > %2
    aday = {"2026-12-14": {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": ["AAA", "BBB", "CCC"]}}
    d = calis(tmp_path, seri, aday)
    p = json.load(open(tmp_path / "plan" / "2026-12-14.json"))
    assert [e["kod"] for e in p["emirler"]] == ["AAA", "CCC"] and p["atlananlar"][0]["neden"].startswith("SEKTOR_SINIRI")
    t = islemler(tmp_path)
    al = [x for x in t if x["tur"] == "AL"]
    assert [x["gun"] for x in al] == ["2026-12-15", "2026-12-15"]
    sat = [x for x in t if x["tur"] == "SAT"]
    assert {x["gun"] for x in sat} == {"2026-12-28"} and all(x["neden"] == "ZAMAN" for x in sat)   # 14.12 + 10 islem gunu
    e = p["emirler"][0]
    assert abs(e["hedef_tl"] - min(0.01 * 1e6 / (e["mesafe_pct"] / 100), 0.25e6)) < 1
    assert d["pozisyonlar"] == {}


def test_bosluk_ve_tavan_atlanir(tmp_path):
    def f(i, k):
        if i == GUNLER.index("2026-12-15"):
            return ({"AAA": 104.0, "CCC": 112.0}.get(k, 101.0), 101.0)
        return (100 - 20 + i * 1.5, 100 - 20 + i * 1.5) if i < 9 else (100.0, 100.0)
    seri = seri_kur(f)
    aday = {"2026-12-14": {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": ["AAA", "CCC", "DDD"]}}
    calis(tmp_path, seri, aday)
    t = {x.get("kod"): x for x in islemler(tmp_path) if x["tur"] in ("ATLANDI", "AL")}
    assert t["AAA"]["neden"] == "ATLANDI_BOSLUK" and t["CCC"]["neden"] == "ATLANDI_TAVAN" and t["DDD"]["tur"] == "AL"


def test_iptal_ertesi_acilis(tmp_path):
    def f(i, k):
        if i <= 9:
            return (80 + i * 2, 80 + i * 2)                         # 14.12 kapanis 98, iptal 80 (mesafe %22,5)
        if i == 10:
            return (98, 79)                                         # 15.12 kapanis iptalin altinda
        return (78, 78)
    seri = seri_kur(f)
    aday = {"2026-12-11": {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": ["DDD"]}}
    seri["2026-12-11"]["DDD"] = (98.0, 98.0, 98.0, 98.0, 1e8)
    calis(tmp_path, seri, aday, baslangic="2026-12-11")
    t = [x for x in islemler(tmp_path) if x.get("kod") == "DDD"]
    assert [x["tur"] for x in t] == ["AL", "IPTAL_ISARETI", "SAT"] and t[2]["gun"] == "2026-12-16" and t[2]["neden"] == "IPTAL"


def test_gec_plan_ve_veri_eksik(tmp_path):
    seri = seri_kur(lambda i, k: (100 + i, 100 + i))
    aday = {"2026-12-14": {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": ["AAA"]},
            "2026-12-15": {"durum": "VERI_EKSIK", "yayin": "ZAMANINDA", "arastir": []}}
    calis(tmp_path, seri, aday, simdi=dt.datetime(2026, 12, 15, 8, tzinfo=dt.timezone.utc))   # 11:00 TR, 15.12 acilisindan sonra
    t = islemler(tmp_path)
    assert t[0]["tur"] == "PLAN_GEC" and not [x for x in t if x["tur"] == "AL"]
    p2 = json.load(open(tmp_path / "plan" / "2026-12-15.json"))
    assert p2["emirler"] == [] and "VERI_EKSIK" in p2["atlananlar"][0]["neden"]


def test_tekrar_calisma_idempotent(tmp_path):
    seri = seri_kur(lambda i, k: (100 + i, 100 + i))
    aday = {"2026-12-14": {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": ["AAA"]}}
    calis(tmp_path, seri, aday)
    n = len(islemler(tmp_path))
    d = calis(tmp_path, seri, aday)
    assert len(islemler(tmp_path)) == n and len(d["deger"]) == len([g for g in GUNLER if g >= "2026-12-14"])


def test_baslangic_ve_kurallar_belgesi():
    import importlib
    importlib.reload(G)
    assert G.BASLANGIC_KARAR == "2026-12-21" and G.SERMAYE == 1_000_000
    t = open("GOLGE_DEFTER_KURALLARI.md", encoding="utf-8").read()
    assert "sürüm 1" in t and "%1" in t and "1,03" in t
