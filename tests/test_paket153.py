import yakalama as Y

G = [f"2026-11-{d:02d}" for d in range(1, 31)] + [f"2026-12-{d:02d}" for d in range(1, 31)]


def _seri(fn):
    """fn(kod, i) -> kapanis; acilis = onceki kapanis."""
    uy = ["X"] + [f"U{i}" for i in range(25)]
    s = {}
    for i, g in enumerate(G):
        s[g] = {k: (fn(k, i - 1) if i else fn(k, 0), fn(k, i), 1.0) for k in uy}
    return s, {"donemler": {"2026Q4": {"uyeler": uy[1:]}}}


def test_ozdeslik_ve_zamanlama():
    # piyasa duz; X 30. gunde dip yapiyor -> 30. gun girisi kaydirilmis girislerden iyi (Z > 0)
    s, u = _seri(lambda k, i: 100.0 if k != "X" else 80.0 + abs(i - 30))
    o = Y.olay_ayristir(s, G, u, "X", 30, 35, "C")
    assert o["olgun"] and abs(o["R"] - (o["P"] + o["S"] + o["Z"])) < 1e-6
    assert o["Z"] > 0 and o["tavan"] >= o["R"]


def test_olgun_degilse_sayilmaz():
    s, u = _seri(lambda k, i: 100.0)
    o = Y.olay_ayristir(s, G, u, "X", 52, 57, "C")          # +10 kaydirma veri disi
    assert o == {"olgun": False}


def test_ozet_hukum_kurali():
    olay = [{"olgun": True, "kod": f"K{i}", "olgunluk_gunu": G[-1], "giris": G[i % 40], "R": 1.0, "P": 0.0, "S": 0.0, "Z": 1.0, "tavan": 2.0, "yakalama": 0.5,
             "kaydirilmis": {str(j): 0.0 for j in range(1, 21)}} for i in range(60)]
    for i, o in enumerate(olay):
        o["Z"] = 1.0 + (i % 3) * 0.1
        o["R"] = o["Z"]
    assert Y.ozet(olay, "ADAY", False)["hukum"].startswith("BILGI")
    assert Y.ozet(olay, "ADAY", True)["hukum"] == "ZAMANLAMA_KATKISI_VAR"
    assert Y.ozet(olay[:10], "ADAY", True)["hukum"] == "BEKLIYOR"
    assert Y.ozet([{"olgun": False}], "P2a", True) == {"olay": 0, "bekleyen": 1, "olculemez": 0, "hukum": "VERI_YOK"}   # paket169


def test_ilk_hukum_sabit(tmp_path):
    import json
    y = tmp_path / "s.json"
    json.dump({"ozet": {"ADAY": {"hukum": "ZAMANLAMA_KATKISI_VAR", "hukum_ilk_utc": "2027-03-01T18:20"}}}, open(y, "w"))
    s = Y.sabitle({"uretim_utc": "x", "ozet": {"ADAY": {"hukum": "ZAMANLAMA_KATKISI_YOK"}}}, str(y))
    assert s["ozet"]["ADAY"]["hukum"] == "ZAMANLAMA_KATKISI_VAR" and s["ozet"]["ADAY"]["guncel_hukum_bilgi"] == "ZAMANLAMA_KATKISI_YOK"
