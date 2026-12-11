import datetime as dt
import json

import numpy as np
import pandas as pd

import s1_yabanci as S

ORNEK = """2026 YILI EKİM AYI YABANCI YATIRIMCI İŞLEMLERİ
YILDIZ PAZAR
AKBNK.E AKBANK T.A.Ş. 1.272.065.594 84.840.874.281 1.721.224.041 1.307.255.454 87.149.103.716 1.768.331.659
THYAO.E TÜRK HAVA YOLLARI A.O 234.296.568 64.107.554.125 1.300.309.290 249.608.871 68.171.193.090 1.382.379.539
TOPLAM 1 2 3 4 5 6
"""


def test_pdf_ayristir():
    donem, t = S.pdf_ayristir(ORNEK)
    assert donem == (2026, 10)
    assert t["THYAO"] == (1300309290.0, 1382379539.0)
    assert set(t) == {"AKBNK", "THYAO"}


def test_onay_tarihi(tmp_path):
    f = tmp_path / "o.md"
    f.write_text("Durum: TASLAK")
    assert S.onay_tarihi(str(f)) is None
    f.write_text("Durum: ONAYLANDI 11.12.2026")
    assert S.onay_tarihi(str(f)) == dt.date(2026, 12, 11)


def _evren(n=60, gun=700, tohum=5):
    rng = np.random.default_rng(tohum)
    g = pd.bdate_range("2019-01-01", periods=gun)
    kod = [f"K{i:02d}" for i in range(n)]
    R = rng.normal(0, 0.015, (gun, n))
    P = pd.DataFrame(100 * np.exp(np.cumsum(R, axis=0)), index=g, columns=kod)
    q = {f"{y}Q{k}": {"uyeler": kod} for y in range(2019, 2023) for k in range(1, 5)}
    m = S.uyelik_maskesi(g, q, kod)
    sektor = {k: f"S{i % 5}" for i, k in enumerate(kod)}
    return P, m, sektor, kod


def test_s1a_sinyal_varsa_pozitif():
    P, m, sektor, kod = _evren()
    aylik = {}
    for j, ay in enumerate(pd.date_range("2019-03-01", periods=20, freq="MS")):
        yayim = (ay + pd.offsets.MonthEnd(0) + pd.Timedelta(days=10)).to_pydatetime()
        i = S.sonraki_seans(P.index, yayim.date())
        if i is None or i + 25 >= len(P):
            continue
        iyi = kod[(j * 7) % 60: (j * 7) % 60 + 12] if (j * 7) % 60 + 12 <= 60 else kod[:12]
        tablo = {k: ((3.0, 1.0) if k in iyi else (1.0, 1.0 + 0.01 * int(k[1:]))) for k in kod}
        for k in iyi:                                               # gelecekte iyi getiri enjekte
            P.iloc[i + 1:, P.columns.get_loc(k)] *= 1.03
        aylik[(ay.year, ay.month)] = {"yayim": yayim, "idx": j, "tablo": tablo}
    k = S.s1a_donemler(P, m, aylik, sektor)
    x = [r["h10"] for r in k if r.get("h10") is not None]
    assert len(x) >= 15 and np.mean(x) > 1.0
    assert all("q5" not in r for r in k)                            # pay listesi yazilmaz (varsayilan)


def test_s1h_calisir_ve_isaret():
    P, m, sektor, kod = _evren(gun=1400)
    g = pd.date_range("2018-01-05", P.index[-1], freq="W-FRI")
    akim = pd.Series(np.random.default_rng(1).normal(0, 100, len(g)), index=g)
    k = S.s1h_donemler(P, m, akim, sektor)
    assert k and all(abs(r["z"]) > S.Z_ESIK for r in k)


def test_hukum_kurallari():
    assert S.hukum({"n": 20, "t": 2.5}, 0.01, 0.2) == "TARIHSEL_TEYIT"
    assert S.hukum({"n": 20, "t": 2.5}, 0.20, 0.2) == "KENAR_YOK"
    assert S.hukum({"n": 20, "t": -2.1, "brut_t": -2.1}, 0.5, -0.1) == "TERS"
    assert S.hukum({"n": 20, "t": -2.1, "brut_t": 0.3}, 0.5, -0.1) == "KENAR_YOK"   # yalniz maliyet
    assert S.hukum({"n": 5, "t": 3}, 0.0, 1) == "VERI_YETERSIZ"


def test_onaysiz_calismaz(monkeypatch, tmp_path):
    monkeypatch.setattr(S, "ON_KAYIT", str(tmp_path / "yok.md"))
    monkeypatch.setattr(S, "onay_tarihi", lambda yol=None: None)
    assert S.main() == 0


def test_java_sargi_coz():
    pdf = b"%PDF-1.4 icerik %%EOF"
    sar = b"\xac\xed\x00\x05ur\x00\x02[B\xac\xf3\x17\xf8\x06\x08T\xe0\x02\x00\x00xp" + len(pdf).to_bytes(4, "big") + pdf
    assert S.java_sargi_coz(sar) == pdf


def test_e_eksiz_kod_satiri():
    d, t = S.pdf_ayristir("2022 YILI OCAK AYINDA\nAKBNK AKBANK T.A.Ş. 1.272 84.840 1.721.224.041 1.307 87.149 1.768.331.659\n"
                          "TOPLAM 1.000 2.000 3.000 4.000 5.000 6.000")
    assert d == (2022, 1) and set(t) == {"AKBNK"}


def test_virgul_binlik_ve_yapisik_ad():
    d, t = S.pdf_ayristir("2021 YILI KASIM AYINDA\n"
                          "BIMAS.E BİM BİRLEŞİK MAĞAZALAR A.Ş. 12,345,678 1,234,567,890 123,456,789 23,456,789 2,345,678,901 234,567,890\n"
                          "ADESE.E ADESE ALIŞVERİŞ TİCARET A.Ş1.1,234,567 12,345,678 1,234,567 12,345,678 23,456,789 2,345,678")
    assert t["BIMAS"] == (123456789.0, 234567890.0)
    assert t["ADESE"] == (1234567.0, 2345678.0)


def test_mutabakat():
    metin = ("2021 YILI KASIM AYINDA\nYILDIZ PAZAR\nAAAA A.S. 1 2 100,000 1 2 50,000\nBBBB B A.S. 1 2 300,000 1 2 150,000\n"
             "TOPLAM 1 2 400,000 1 2 200,000\nANA PAZAR\nCCCC C A.S. 1 2 50,000 1 2 10,000\nTOPLAM 1 2 50,000 1 2 10,000\n"
             "GENEL TOPLAM 1 2 460,000 1 2 215,000")
    d, t = S.pdf_ayristir(metin)
    assert "GENEL" not in t and set(t) == {"AAAA", "BBBB", "CCCC"}
    m = S.mutabakat(metin, t)
    assert m["bicim"] == "virgul" and m["bolum"] == 2 and m["bolum_tutan"] == 2 and m["oran_alis"] == 1.0
