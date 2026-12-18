"""paket182 (18.12.2026): FTA deneyi EK1 - resmi kume kilidi, RS20'yi koruyan plasebo, ortak eksik fiyat kurali; kabul testleri."""
import datetime as dt
import json

import numpy as np

import fta_kiyas as F

SIMDI = dt.datetime(2027, 6, 1, 12, 0, tzinfo=dt.timezone.utc)


def _veri(n_gun=80, eksik=None, gec=None):
    """n_gun islem gunu; her gun havuz: AAA(A=1, rs 5), BBB(rs 9), CCC(rs 9, BBB ile esit), DDD(rs 1). AAA her gun +%1 ustun."""
    gun = [(dt.date(2027, 1, 1) + dt.timedelta(days=i)).isoformat() for i in range(n_gun + 12)]
    rng = np.random.default_rng(1)
    seri = {}
    for i, g in enumerate(gun):
        seri[g] = {}
        for kod in ("AAA", "BBB", "CCC", "DDD"):
            p = 100 * (1.001 if kod == "AAA" else 1.0) ** i * (1 + rng.normal(0, 0.002))
            seri[g][kod] = (p, p, 1e6)
    if eksik:
        for g, kod in eksik:
            seri[g].pop(kod, None)
    sat = [{"kod": "AAA", "F": 1, "T": 1, "A": 1, "C": 0, "neden": [], "rs20_puan": 5},
           {"kod": "CCC", "F": 1, "T": 1, "A": 0, "C": 0, "neden": [], "rs20_puan": 9},
           {"kod": "BBB", "F": 1, "T": 1, "A": 0, "C": 0, "neden": [], "rs20_puan": 9},
           {"kod": "DDD", "F": 1, "T": 1, "A": 0, "C": 0, "neden": [], "rs20_puan": 1}]
    kayit = {g: {"gun": g, "satirlar": sat, "veri_kesimi": g + "T15:00", "yayin": ("GEC_YAYIN" if gec and g in gec else "ZAMANINDA")}
             for g in gun[:n_gun]}
    return seri, kayit, gun


def _resmi(kayit, seri, tmp_path, ad="r.json"):
    s = F.olc(kayit, seri)
    return F.resmi_hukum(s, seri, "2026-12-17", "2026-12-18", "2026-12-11", SIMDI, yol=str(tmp_path / ad), kok_gunluk=str(tmp_path), n=200)


def test_59_60_61_gun_kilidi(tmp_path):
    seri, kayit, gun = _veri(80)
    k59 = dict(list(kayit.items())[:59])
    r, yeni = _resmi(k59, seri, tmp_path)
    assert r is None and not yeni                                                   # 59: hukum yok
    k60 = dict(list(kayit.items())[:60])
    r60, yeni = _resmi(k60, seri, tmp_path)
    assert yeni and r60["olculen_gun"] == 60 and r60["son_gun"] == gun[59]
    k61 = dict(list(kayit.items())[:61])
    r61, yeni = _resmi(k61, seri, tmp_path)
    assert not yeni and r61 == r60                                                  # 61. gun ilk hukmu degistirmez


def test_tek_seferde_62_gun_ile_adim_adim_ayni(tmp_path):
    seri, kayit, gun = _veri(80)
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    toplu, _ = _resmi(dict(list(kayit.items())[:62]), seri, tmp_path / "a")
    for n in (58, 59, 60, 61, 62):                                                   # farkli guncelleme sirasi
        adim, _ = _resmi(dict(list(kayit.items())[:n]), seri, tmp_path / "b")
    assert toplu == adim and toplu["ilk_gun"] == gun[0] and toplu["son_gun"] == gun[59]


def test_gec_yayin_dislanir():
    seri, kayit, gun = _veri(30, gec={_ for _ in []})
    seri, kayit, gun = _veri(30, gec={gun[3]})
    say = {}
    s = F.olc(kayit, seri, sayac=say)
    assert gun[3] not in [r["gun"] for r in s] and say["gec_yayin"] == 1


def test_bir_kolda_eksik_fiyat_gunu_iki_kol_icin_dislar():
    seri, kayit, gun = _veri(30)
    seri, kayit, gun = _veri(30, eksik=[(gun[5 + 10], "BBB")])                        # gun 5'in d+10 kapanisinda BBB yok
    say = {}
    s = F.olc(kayit, seri, sayac=say)
    assert gun[5] not in [r["gun"] for r in s] and say["fiyat_eksik"] >= 1
    assert all(r["k_fta_fiili"] == r["k_ft_fiili"] == r["k"] for r in s)           # fiili adetler esit


def test_rs20_esitliginde_kod_alfabetik():
    _, kayit, gun = _veri(5)
    fta, ft = F.gun_satiri(kayit[gun[0]])
    assert [r["kod"] for r in ft] == ["BBB", "CCC", "DDD"]                          # BBB ve CCC rs 9: alfabetik


def test_plasebo_yalniz_etiketi_degistirir_rs20_secimini_korur():
    havuz = [("AAA", 5.0), ("BBB", 9.0), ("CCC", 9.0), ("DDD", 1.0)]
    getiri = {"AAA": 1.0, "BBB": 0.0, "CCC": 5.0, "DDD": -3.0}
    # A = DDD ise: A grubu DDD, B grubundan RS20'ye gore ilk 1 = BBB (rs 9, alfabetik) -> -3 - 0
    assert F.sec_fark(havuz, {"DDD"}, getiri) == (-3.0, 1)
    v = F.olasi_farklar(havuz, 1, getiri)
    assert sorted(v) == sorted([1.0 - 0.0, 0.0 - 5.0, 5.0 - 0.0, -3.0 - 0.0])       # her dagilimda B'nin en iyi RS20'si
    getiri["BBB"] = None
    assert F.sec_fark(havuz, {"AAA"}, getiri) == (None, 1)                          # eksik fiyat -> dagilim dislanir


def test_plasebo_gercek_ustunlukte_kucuk_p():
    seri, kayit, gun = _veri(70)
    s = F.olc(kayit, seri)
    ort = float(np.mean([r["fark"] for r in s]))
    assert ort > 0 and F.plasebo(s, seri, ort, n=500) < 0.05


def test_ek1_onaysiz_hukum_yazilmaz(tmp_path):
    seri, kayit, _ = _veri(70)
    s = F.olc(kayit, seri)
    r, yeni = F.resmi_hukum(s, seri, "2026-12-17", None, "2026-12-11", SIMDI, yol=str(tmp_path / "x.json"), n=50)
    assert r is None and not yeni and not (tmp_path / "x.json").exists()


def test_18_ay_olculemedi(tmp_path):
    seri, kayit, _ = _veri(20)
    s = F.olc(kayit, seri)
    gec = dt.datetime(2028, 7, 1, tzinfo=dt.timezone.utc)
    r, yeni = F.resmi_hukum(s, seri, "2026-12-17", "2026-12-18", "2026-12-11", gec, yol=str(tmp_path / "o.json"), n=50)
    assert yeni and r["hukum"] == "OLCULEMEDI"


def test_ek1_dosyasi_ve_kural_surumu():
    import re
    t = open("ON_KAYIT_FTA_EK1.md", encoding="utf-8").read()
    assert re.search(r"^\*\*Durum: (TASLAK|ONAYLANDI) \d{2}\.\d{2}\.\d{4}\*\*", t, re.M)
    assert "EK1" in F.KURAL_SURUM


def test_guc_simulasyonu_sentetik():
    import pandas as pd
    import fta_guc as G
    rng = np.random.default_rng(3)
    T, S = 400, 60
    C = pd.DataFrame(100 * np.exp(np.cumsum(rng.normal(0, 0.02, (T, S)), 0)), index=pd.bdate_range("2024-01-02", periods=T))
    O = C.shift(1).fillna(C)
    s, b = G.simule(C, O, [(5, 1), (3, 1), (4, 0)], n_sim=30, perm=100, deltalar=(0.0, 5.0))
    assert s[0]["yol"] > 0 and s[1]["oran"] > s[0]["oran"]                         # etki eklenince karar orani artar
    assert "esik" in G.md({"uretim_utc": "x", "perm": 100, "yapi": [], "sonuc": s}).lower()


def test_guc_is_akisi():
    t = open(".github/workflows/fta_guc.yml", encoding="utf-8").read()
    assert "fta_guc.py" in t and "workflow_dispatch" in t and "data/fta_kiyas/guc.md" in t


# ---------------- yakalama: gec gelen fiyat kumeyi degistirmez; karar kumesi sabit ----------------
def _yo(kod, gun, durum):
    return {"kimlik": f"{kod}|{gun}", "kod": kod, "kayit_gunu": gun, "giris": gun, "olgun": durum == "OLGUN", "durum": durum,
            "olgunluk_gunu": gun, "R": 1.0, "P": 0.0, "S": 0.0, "Z": 1.0, "tavan": 2.0, "yakalama": 0.5}


def test_yakalama_gec_fiyat_olculemezi_geri_almaz(tmp_path, monkeypatch):
    import yakalama as Y
    monkeypatch.setitem(Y.MIN_OLAY, "ADAY", 3)
    g = ["2027-01-01", "2027-01-02", "2027-01-03", "2027-01-04"]
    yol = str(tmp_path / "durum.json")
    t1 = [_yo("A", g[0], "OLCULEMEZ"), _yo("B", g[1], "OLGUN"), _yo("C", g[2], "OLGUN"), _yo("D", g[3], "OLGUN")]
    assert Y.kalici_durum(t1, yol=yol, simdi="x") == 1
    k1 = [o["kod"] for o in Y.karar_kumesi(t1, "ADAY")]
    t2 = [_yo("A", g[0], "OLGUN")] + [_yo(k, gg, "OLGUN") for k, gg in zip("BCD", g[1:])]   # A'nin fiyati sonradan geldi
    Y.kalici_durum(t2, yol=yol, simdi="y")
    assert t2[0]["durum"] == "OLCULEMEZ" and t2[0]["gec_fiyat_yok_sayildi"]
    assert [o["kod"] for o in Y.karar_kumesi(t2, "ADAY")] == k1 == ["B", "C", "D"]


def test_yakalama_sabitle_karar_kumesini_korur(tmp_path):
    import yakalama as Y
    onceki = {"ozet": {"ADAY": {"hukum": "ZAMANLAMA_KATKISI_YOK", "hukum_ilk_utc": "t0", "karar_kumesi": {"olay": ["A|1", "B|2"]}}}}
    p = tmp_path / "s.json"
    p.write_text(json.dumps(onceki))
    yeni = {"uretim_utc": "t1", "ozet": {"ADAY": {"hukum": "ZAMANLAMA_KATKISI_VAR", "karar_kumesi": {"olay": ["B|2", "C|3"]}}}}
    Y.sabitle(yeni, str(p))
    o = yeni["ozet"]["ADAY"]
    assert o["hukum"] == "ZAMANLAMA_KATKISI_YOK" and o["karar_kumesi"]["olay"] == ["A|1", "B|2"]
    assert o["guncel_karar_kumesi_bilgi"]["olay"] == ["B|2", "C|3"]


# ---------------- ADAY_TAKVIM: atlanan resmi bakis (82 -> 84 sicramasi; kucuk planda 14 -> 16) ----------------
def test_takvim_atlanan_bakis_gun_gun_ile_ayni(monkeypatch, tmp_path):
    import aday_tablosu as A
    import ardisik_karar as ak
    import test_paket169 as T169
    plan = dict(ak.PLANLAR)
    plan["ADAY_TAKVIM"] = {"N": 40, "bakislar": [15, 27, 40], "alfa": 0.025, "birim": "aktif gun", "beyhude": False}
    monkeypatch.setattr(ak, "PLANLAR", plan)
    monkeypatch.setattr(ak, "_SINIR", {})
    monkeypatch.setattr(ak, "onayli", lambda *a, **k: True)
    gun, seri, kay, yz, sek = T169._veri()

    def aktif(t):
        A._ADV.clear(); A._TK_VEK.clear()
        s_t = {g: seri[g] for g in gun[:t]}
        return A.takvim_olcum({g: k for g, k in kay.items() if g in s_t}, s_t, sek, yz=yz)["aktif_gun"]

    t14 = next(t for t in range(12, len(gun)) if aktif(t) == 14)
    t16 = next(t for t in range(t14, len(gun)) if aktif(t) >= 16)
    gg, atla = tmp_path / "gungun", tmp_path / "atla"
    for t in range(12, t16 + 1):
        T169._calistir(gun, seri, kay, yz, sek, t, str(gg))
    for t in list(range(12, t14 + 1)) + [t16]:                                  # 15. aktif gun bakisi kacirildi
        T169._calistir(gun, seri, kay, yz, sek, t, str(atla))
    a, b = T169._kayitlar(gg), T169._kayitlar(atla)
    ia = next(r for r in a if r["bakis_n"] == 15)
    ib = next(r for r in b if r["bakis_n"] == 15)
    assert ia == ib                                   # ayni veri kumesi (parmak izi), z, plasebo ek kosulu, karar


def test_aday_is_akisi_fta_dosyalarini_dar_yolla_yayinlar():
    t = open(".github/workflows/aday_tablosu.yml", encoding="utf-8").read()
    assert "data/fta_kiyas/resmi_hukum.json" in t and " data/fta_kiyas " not in t
