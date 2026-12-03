"""h10d_eslestirilmis.py sentetik veri testleri (ag erisimi yok, fiyat sonucu gorulmez)."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import h10d_eslestirilmis as h  # noqa: E402


def _panel(n_gun=700, n_hisse=60, tohum=1, kalici=None, olay_sicrama=None):
    rng = np.random.default_rng(tohum)
    takvim = pd.bdate_range("2023-01-02", periods=n_gun)
    kodlar = [f"S{i:02d}" for i in range(n_hisse)]
    r = rng.normal(0, 0.015, (n_gun, n_hisse))
    if kalici:
        for k in kalici:
            r[:, kodlar.index(k)] += 0.003            # her donemde kiyasi gecen hisse (ozellik)
    olaylar = []
    for j, i0 in enumerate(range(200, n_gun - 20, 3)):
        sec = [kodlar[(j * 5 + m) % n_hisse] for m in range(5)] if not kalici else list(kalici)
        if olay_sicrama:
            for s in sec:
                r[i0:i0 + 10, kodlar.index(s)] += olay_sicrama / 10
        olaylar.append({"tarih": str(takvim[i0].date()), "yayin_utc": f"{takvim[i0].date()}T05:00:00+00:00",
                        "artan": [], "azalan": [], "surekli_artan": [[s, 5] for s in sec], "ayristi": True})
    C = pd.DataFrame(100 * np.exp(np.cumsum(r, axis=0)), index=takvim, columns=kodlar)
    O = C.shift(1).fillna(100.0)
    uyelik = {"2023-01-01": {"XU100": kodlar}}
    return C, O, takvim, olaylar, uyelik


def test_hisse_ozelligi_h10d_sifira_yakin():
    C, O, takvim, kay, uy = _panel(kalici=["S01", "S02", "S03", "S04", "S05"])
    G, _ = h.olaylar(kay, uy, set(), C, O, takvim)
    assert abs(G["h10d"].mean()) < 1.0


def test_zamanlama_etkisi_iki_testte_de_pozitif():
    C, O, takvim, kay, uy = _panel(olay_sicrama=0.05)
    G, S = h.olaylar(kay, uy, set(), C, O, takvim)
    assert G["h10d"].mean() > 3 and G["h10e"].mean() > 3
    assert S["eslesme_z_fark"].notna().all()


def test_etki_yoksa_kenar_yok():
    C, O, takvim, kay, uy = _panel(tohum=7)
    G, _ = h.olaylar(kay, uy, set(), C, O, takvim)
    t = h.testler(G)
    assert t["H10D"]["hukum"] in ("KENAR_YOK", "VERI_YETERSIZ", "ZAYIF")
    assert abs(G["h10e"].mean()) < 1.0


def test_asama2_asama1_acmazsa_baslatilmaz():
    # 03.12 (paket73): Asama 1 Asama 2'yi acmadiysa hukum BASLATILMADI (rakamlar yalniz bilgi)
    import pandas as pd
    tarih = pd.Series([f"2027-0{1 + i // 28}-{1 + i % 28:02d}" for i in range(70)])
    G = pd.DataFrame({"tarih": tarih, "h10e": [1.0 + (i % 3) * 0.1 for i in range(70)], "h10d": 0.0})
    a = h.asama2(G, "2026-12-03", acik=False)
    assert a["hukum"] == "BASLATILMADI" and a["bilgi_hukum"] in ("GECTI", "KENAR_YOK", "BEKLIYOR")
    assert h.asama2(G, "2026-12-03", acik=True)["hukum"] == "GECTI"
