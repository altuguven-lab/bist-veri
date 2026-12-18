"""paket171 (17.12.2026): POZ_AZALT golge (koru / yari / cik) ve F+T / F+T+A sepet karsilastirmasi (bilgi)."""
import numpy as np
import pandas as pd

import portfoy_kiyas as pk
import poz_azalt_golge as PG


def _panel(n=30):
    tak = pd.bdate_range("2026-09-01", periods=n)
    x = np.r_[np.full(6, 100.0), np.linspace(100, 130, n - 6)]            # POZ_AZALT'tan sonra yukselir
    C = pd.DataFrame({"XXX": x, "YYY": np.full(n, 50.0)}, index=tak)
    O = C.copy()
    gf = pd.Series(0.0, index=tak)
    g = lambda i: str(tak[i].date())
    alarm = pd.DataFrame([{"sembol": "XXX", "sinyal": "P2_ADAY", "taban_gun": g(2), "zaman_utc": g(2) + "T15:00:00Z", "karar": "AL"},
                          {"sembol": "XXX", "sinyal": "POZ_AZALT", "taban_gun": g(5), "zaman_utc": g(5) + "T15:00:00Z", "karar": ""},
                          {"sembol": "XXX", "sinyal": "POZ_AZALT", "taban_gun": g(7), "zaman_utc": g(7) + "T15:00:00Z", "karar": ""}])
    return tak, C, O, gf, alarm


def test_cik_varsayilan_degismez():
    tak, C, O, gf, alarm = _panel()
    n0, i0 = pk.p2(alarm, C, O, tak, gf, 1, len(tak) - 1, {})
    n1, i1 = pk.p2(alarm, C, O, tak, gf, 1, len(tak) - 1, {}, poz_azalt="cik")
    assert np.allclose(n0.values, n1.values) and len(i0) == len(i1) == 1 and i0.iloc[0]["cikis_sinyali"] == "POZ_AZALT"


def test_uc_kural_sirasi():
    tak, C, O, gf, alarm = _panel()
    t = PG.tablo(pk, alarm, C, O, tak, gf, 1, len(tak) - 1, {})
    k = t["kurallar"]
    assert k["koru"]["toplam_pct"] > k["yari"]["toplam_pct"] > k["cik"]["toplam_pct"]
    assert k["cik"]["poz_azalt_olay"] == 1 and k["koru"]["poz_azalt_olay"] == 2       # cik'ta pozisyon ilk olayda kapandi
    assert t["olaylar"] and t["olaylar"][0]["koru_eksi_cik_pct"] > 0
    _, iy = pk.p2(alarm, C, O, tak, gf, 1, len(tak) - 1, {}, poz_azalt="yari")
    assert list(iy["neden"]).count("poz_azalt_yari") == 1                               # ikinci POZ_AZALT yok sayildi
    assert "koru - cik" in "\n".join(PG.md(t, "test")).replace("'", "")


def test_fta_gun_satiri_ve_olcum():
    import fta_kiyas as F
    gun = [f"2027-01-{d:02d}" for d in range(1, 29)]
    seri = {g: {k: (100.0 + (i if k == "AAA" else 0), 100.5 + (i if k == "AAA" else 0), 1e6) for k in ("AAA", "BBB", "CCC")}
            for i, g in enumerate(gun)}
    sat = [{"kod": "AAA", "F": 1, "T": 1, "A": 1, "C": 0, "neden": [], "rs20_puan": 5},
           {"kod": "BBB", "F": 1, "T": 1, "A": 0, "C": 0, "neden": [], "rs20_puan": 9},
           {"kod": "CCC", "F": 1, "T": 1, "A": 0, "C": 0, "neden": ["SPK"], "rs20_puan": 20}]
    kay = {gun[2]: {"gun": gun[2], "satirlar": sat}, gun[3]: {"gun": gun[3], "satirlar": sat[1:]}}
    fta, ft = F.gun_satiri(kay[gun[2]])
    assert [r["kod"] for r in fta] == ["AAA"] and [r["kod"] for r in ft] == ["BBB"]          # SPK vetolu CCC disarida
    say = {}
    s = F.olc(kay, seri, sayac=say)
    assert len(s) == 1 and s[0]["fark"] > 0 and say.get("fta_yok") == 1
    assert F.plasebo(s * 10, seri, s[0]["fark"], n=50) is not None


def test_on_kayitlar_durum_satiri():
    import re
    for y in ("ON_KAYIT_FTA.md", "ON_KAYIT_POZ_AZALT.md"):
        assert re.search(r"^\*\*Durum: (TASLAK|ONAYLANDI) \d{2}\.\d{2}\.\d{4}\*\*", open(y, encoding="utf-8").read(), re.M)


def _olay(i, fark, kapali=True):
    g = f"2027-01-{1 + i // 2:02d}"
    return {"gun": g, "sembol": f"S{i}", "cik_cikis": g, "cik_fiyat": 100.0, "koru_cikis": "2027-02-27", "koru_fiyat": 100 * (1 + fark / 100),
            "koru_neden": "zaman_stopu", "koru_eksi_cik_pct": fark}


def test_poz_azalt_hukum_kurallari():
    idx = pd.bdate_range("2027-01-01", "2027-03-31")
    navs = {"cik": pd.Series(np.linspace(1, 1.05, len(idx)), index=idx), "koru": pd.Series(np.linspace(1, 1.08, len(idx)), index=idx)}
    oo = [_olay(i, 1.0 + (i % 3) * 0.2) for i in range(45)]
    t = {"olaylar": oo, "_tum_olaylar": [(o["gun"], o["sembol"]) for o in oo]}
    assert PG.hukum(t, navs, False)["hukum"].startswith("BILGI")
    h = PG.hukum(t, navs, True)
    assert h["hukum"] == "KORU_LEHINE" and h["olay"] == 40 and len(h["karar_kumesi"]) == 40
    t2 = {"olaylar": oo[1:], "_tum_olaylar": t["_tum_olaylar"]}                     # ilk olay henuz kapanmadi
    assert PG.hukum(t2, navs, True)["hukum"] == "BEKLIYOR"
    t3 = {"olaylar": [dict(o, koru_eksi_cik_pct=-o["koru_eksi_cik_pct"]) for o in oo], "_tum_olaylar": t["_tum_olaylar"]}
    assert PG.hukum(t3, navs, True)["hukum"] == "CIK_LEHINE"
    assert PG.hukum({"olaylar": oo[:10], "_tum_olaylar": t["_tum_olaylar"][:10]}, navs, True)["hukum"] == "BEKLIYOR"


def test_poz_azalt_hukum_sabit(tmp_path):
    y = tmp_path / "h.json"
    a = PG.sabitle({"hukum": "CIK_LEHINE", "olay": 40}, str(y))
    b = PG.sabitle({"hukum": "KORU_LEHINE", "olay": 40}, str(y))
    assert a["hukum"] == "CIK_LEHINE" and b["hukum"] == "CIK_LEHINE" and b["guncel_bilgi"] == "KORU_LEHINE" and b["sabit"]
