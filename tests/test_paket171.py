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


def test_on_kayitlar_taslak():
    for y in ("ON_KAYIT_FTA.md", "ON_KAYIT_POZ_AZALT.md"):
        assert "**Durum: TASLAK 17.12.2026**" in open(y, encoding="utf-8").read()
