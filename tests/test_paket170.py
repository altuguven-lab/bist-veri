"""paket170 (17.12.2026): 2x2 denetimi - A' kontrol kolu, iki olcek, w kaynagi; P2a surum farki (islem duzeyi)."""
import numpy as np
import pandas as pd

import p2_2x2 as X


def _seri(n=80, tohum=1):
    rng = np.random.default_rng(tohum)
    tak = pd.bdate_range("2026-07-01", periods=n)
    xu = pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.01, n))), index=tak)
    C = pd.DataFrame({k: 100 * np.exp(np.cumsum(rng.normal(0.001, 0.015, n))) for k in ("AAA", "BBB")}, index=tak)
    gf = pd.Series(0.0015, index=tak)
    return tak, xu, C, gf


def test_a_ussu_ayni_gunlerde_dengelenir():
    tak, xu, C, gf = _seri()
    tut = [["AAA"] if i % 7 < 3 else (["AAA", "BBB"] if i % 7 < 5 else []) for i in range(len(tak) - 1)]
    gunler = set()
    Cn, dolgu, deng = X.sabit_secim(C, xu, gf, tut, 0, len(tak) - 1, 0.226, 0.00125, gunler_out=gunler)
    assert len(gunler) == deng and deng > 3
    A = X.sabit_pasif(xu, gf, 0, len(tak) - 1, 0.226, 0.00125)
    Ap = X.sabit_pasif(xu, gf, 0, len(tak) - 1, 0.226, 0.00125, dengele_gunleri=gunler)
    assert len(Ap) == len(A) and not np.allclose(A, Ap)
    # dengeleme yoksa (bos kume) A' hic dengelenmez: XU payi kayar
    A_hic = X.sabit_pasif(xu, gf, 0, len(tak) - 1, 0.226, 0.0, dengele_gunleri=set())
    h = 0.226 * np.cumprod([1] + [xu.iat[i] / xu.iat[i - 1] for i in range(1, len(tak))])[-1]
    n = 0.774 * (1.0015 ** (len(tak) - 1))
    assert abs(A_hic[-1] - (h + n)) < 1e-9


def test_md_iki_olcek_ve_w_kaynagi():
    t = {"seans": 10, "w": 0.226, "ort_dinamik_pay": 0.2667, "toplam_pct": {"A": 1, "B": 2, "C": 3, "D": 4},
         "karsit": {"C-A secim (sabit pay)": {"toplam_fark_puan": 1.9, "nw_t": 0.5, "bilesik_fark_puan": 2.0}},
         "C_xu030_dolgu_gun": 0, "C_dengeleme": 5,
         "A_ayni_gun": {"Ap_toplam_pct": 1.2, "dengeleme": 5, "C_Ap_toplam_fark_puan": 1.7, "C_Ap_nw_t": 0.4, "C_Ap_bilesik_fark_puan": 1.8,
                        "A_Ap_bilesik_fark_puan": -0.2}}
    m = "\n".join(X.md(t))
    assert "Bilesik getiri farki" in m and "C-A'" in m and "w kaynagi" in m and "0.2667" in m


def test_p2a_fark_islem_duzeyi():
    import p2a_fark as F
    e = pd.DataFrame([{"sembol": "AAA", "sinyal": "P2_ADAY", "giris": "2026-10-02", "cikis": "2026-10-09", "neden": "x", "getiri_pct": 1.0},
                      {"sembol": "BBB", "sinyal": "P1_AL", "giris": "2026-09-01", "cikis": "2026-09-05", "neden": "x", "getiri_pct": 2.0}])
    y = pd.DataFrame([{"sembol": "AAA", "sinyal": "P2_ADAY", "giris": "2026-10-02", "cikis": "2026-10-09", "neden": "x", "getiri_pct": 1.5},
                      {"sembol": "CCC", "sinyal": "P3_SKOR_AL", "giris": "2026-10-06", "cikis": "2026-10-10", "neden": "x", "getiri_pct": -1.0}])
    ae = pd.DataFrame([{"sembol": "AAA", "sinyal": "P2_ADAY", "zaman_utc": "2026-10-01T15:00:00Z"}])
    se, sy, deg, kaynak = F.karsilastir(e, y, ae)
    assert list(se["sembol"]) == ["BBB"] and list(sy["sembol"]) == ["CCC"] and len(deg) == 1
    assert kaynak(sy.iloc[0]) == "eski arsivde YOK (kurtarilan alarm)"
    assert kaynak(e.iloc[0]) == "eski arsivde VAR"
