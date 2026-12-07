"""paket84 (07.12.2026): olcum butunlugu - SPK nokta-zaman, oran golge muhasebesi ve degismez hukum, model kapisi, AKSIYON kurali."""
import datetime as dt
import json
import os
import sys

import numpy as np
import pandas as pd

KOK = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, KOK)

import alarm_etiket as ae  # noqa: E402
import model_kapilari as mk  # noqa: E402
import oran_golge as og  # noqa: E402
import spk_suzgec as sz  # noqa: E402


# ---------------------------------------------------------------- SPK nokta-zaman
def _b(no, tarih, kod, tur="islem_yasagi+tedbir", sure=None, ger="islem_bazli_manipulasyon"):
    return {"bulten_no": no, "tarih": tarih, "karar_kodlari": {tur: [kod]}, "kod_gerekce": {kod: {"gerekce": [ger], "sure_ay": sure}}}


def test_gelecek_bulten_gecmis_sonucu_degistirmez():
    gecmis = [_b("2026/1", "2026-03-01", "AAAA", sure=6)]
    gun = dt.date(2026, 4, 1)
    once, _ = sz.suz(gecmis, gun)
    sonra, _ = sz.suz(gecmis + [_b("2026/9", "2026-05-01", "BBBB", sure=3), _b("2026/10", "2026-06-01", "CCCC", sure=3),
                                _b("2026/11", "2026-07-01", "DDDD", sure=3)], gun)
    assert once == sonra and "BBBB" not in sonra


def test_varsayilan_sure_ayni_bilinen_kumeden():
    # bugune kadar bilinen tek sureli tedbir 3 ay; gelecekte 6 aylar cok olsa da suresiz tedbire 3 ay uygulanir
    K = [_b("2026/1", "2026-01-05", "AAAA", sure=3), _b("2026/2", "2026-02-02", "BBBB", sure=None)] + \
        [_b(f"2026/{i}", "2026-09-01", f"X{i:03d}", sure=6) for i in range(3, 8)]
    yap, _ = sz.suz(K, dt.date(2026, 5, 20))         # 02-02 + 90 gun < 05-20 < 02-02 + 180 gun
    assert "BBBB" not in yap
    assert sz.ampirik_tedbir_suresi(sz.bilinen_bultenler(K, dt.date(2026, 5, 20))) == 3


def test_ayni_gun_bulten_gun_ici_alarma_bilinmez():
    K = [_b("2026/5", "2026-03-05", "AAAA", sure=6)]
    assert "AAAA" in sz.suz(K, dt.date(2026, 3, 5))[0]
    assert "AAAA" not in sz.suz(K, dt.date(2026, 3, 5), ayni_gun=False)[0]


# ---------------------------------------------------------------- oran golge
def _veri(n=300, tohum=1):
    r = np.random.default_rng(tohum)
    idx = pd.bdate_range("2026-12-01", periods=n)
    c = pd.Series(100 * np.cumprod(1 + r.normal(0, 0.015, n)), index=idx)
    o = c.shift(1).fillna(100) * (1 + r.normal(0, 0.003, n))
    return pd.DataFrame({"Open": o, "Close": c}), pd.Series(0.0004, index=idx)


def test_oranlar_kayit_tarihinde_son_bilinen_ile_baslar():
    K = [{"uretim_utc": "2026-11-03T18:00:00+00:00", "hisse_orani": 0.9}, {"uretim_utc": "2026-12-03T18:30:00+00:00", "hisse_orani": 0.376},
         {"uretim_utc": "2027-01-04T18:30:00+00:00", "hisse_orani": {"hisse_orani": 0.5}}]
    assert og.oranlar_kur(K, "2026-12-07") == {"2026-12-07": 0.376, "2027-01-04": 0.5}


def test_muhasebe_geriye_test_ile_ayni_ve_kayma_var():
    import geriye_p3 as g3
    xu, gf = _veri()
    oranlar = {"2026-12-07": 0.4, "2027-01-04": 0.8}
    D = og.simule(xu, gf, oranlar, "2026-12-07")
    bas = int(xu.index.searchsorted(pd.Timestamp("2026-12-07"), side="right")) - 1
    ref = g3.endeks_oranli(xu, xu.index, gf, bas, len(xu) - 1, oranlar)
    assert np.allclose(D["ORAN"].values, (ref / ref.iat[0]).values)
    assert D["NAKIT"].iat[0] == 1.0 and D["ORAN"].iat[0] == 1.0
    # gunluk sabit agirlik (eski yontem) ile ayni DEGIL: kayma ve gercek islem maliyeti fark yaratir
    r = xu["Close"].pct_change().iloc[bas + 1:]
    w = pd.Series(np.where(r.index < pd.Timestamp("2027-01-05"), 0.4, 0.8), index=r.index)
    eski = np.cumprod(1 + w * r + (1 - w) * gf.iloc[bas:-1].values)
    assert not np.allclose(D["ORAN"].values[1:], eski.values, rtol=1e-6)


def test_hukum_ilk_120_seansta_sabitlenir(tmp_path):
    xu, gf = _veri(400)
    D = og.simule(xu, gf, {"2026-12-07": 0.5}, "2026-12-07")
    yol = str(tmp_path / "h.json")
    meta = {"on_kayit_sha256": "x", "kayit_tarihi": "2026-12-07", "yontem": 2}
    assert og.hukumleri_yaz(D.iloc[:100], meta, yol) == []
    H1 = og.hukumleri_yaz(D.iloc[:150], meta, yol)
    assert [h["bakis"] for h in H1] == [120] and H1[0]["olcu"]["gun"] == 120
    H2 = og.hukumleri_yaz(D, meta, yol)                     # daha cok veri: 120 hukmu degismez, 250 eklenir
    assert H2[0] == H1[0] and [h["bakis"] for h in H2] == [120, 250]
    assert og.hukumleri_yaz(D, meta, yol) == H2


# ---------------------------------------------------------------- model kapisi
def test_kapi4_elle_hukum_acmaz_ve_sonuc_dosyasina_bagli(tmp_path):
    m = {"id": "X", "ileri_hukum": "GECTI"}
    assert mk.ileri_hukum_oku(m, str(tmp_path))[2] == "ileri sonuc dosyasi tanimli degil"
    (tmp_path / "ok.md").write_text("on kayit")
    sha = mk.sha256(str(tmp_path / "ok.md"))
    os.makedirs(tmp_path / "d")
    json.dump({"guncel_olcu": {"gun": 130}, "hukumler": [{"bakis": 120, "hukum": "ILERI_TEYIT", "on_kayit_sha256": sha, "olcu": {"gun": 120}}]},
              open(tmp_path / "d/s.json", "w"))
    m2 = {"id": "X", "ileri_sonuc": "d/s.json", "on_kayit": "ok.md", "ileri_gecer": ["ILERI_TEYIT"]}
    assert mk.ileri_hukum_oku(m2, str(tmp_path)) == ("ILERI_TEYIT", 130, None)
    (tmp_path / "ok.md").write_text("degisti")
    assert mk.ileri_hukum_oku(m2, str(tmp_path))[2].startswith("hukmun on kayit parmak izi")


def test_tatiller_dusulur():
    t = mk.tatiller(KOK)
    assert isinstance(t, list)


# ---------------------------------------------------------------- AKSIYON kurali
def test_aksiyon_giriste_p2_ister_cikista_istemez():
    karne = {"turler": {"G": {"hukum": "KALITELI", "yon": "YUKARI", "net_T3": {}}, "C": {"hukum": "KALITELI", "yon": "ASAGI", "net_T3": {}}}}
    T = ae.tur_etiketleri(karne, p2_katki=False)
    assert T["G"]["etiket"] == "IZLE" and T["C"]["etiket"] == "AKSIYON"
    assert ae.tur_etiketleri(karne, p2_katki=True)["G"]["etiket"] == "AKSIYON"
    assert ae.p2_hukmu({"asama_B": {"hukum": {"P2a": {"hukum": "KATKI_YOK"}, "P2b": {"hukum": "KATKI_VAR"}, "P3": {"hukum": "KATKI_VAR"}}}})[0]
    assert not ae.p2_hukmu({"asama_B": {"hukum": "BASLAMADI"}})[0]


# ---------------------------------------------------------------- TUIK eski veri
def test_tuik_liste_okunamazsa_son_basarili_korunur(tmp_path, monkeypatch):
    import tuik_bulten as tb
    monkeypatch.chdir(tmp_path)
    os.makedirs("data")
    json.dump({"uretim_utc": "2026-12-01T10:00:00+00:00", "bultenler": [{"press_no": "1", "baslik": "TUFE", "url": "u", "icerik_durum": "OK"}]},
              open(tb.CIKTI, "w"))
    monkeypatch.setattr(tb, "izinli", lambda u: True)

    def hata(*a, **k):
        raise TimeoutError("zaman asimi")
    monkeypatch.setattr(tb, "getir", hata)
    monkeypatch.setattr(tb, "md_yaz", lambda out: None)
    tb.main()
    d = json.load(open(tb.CIKTI))
    assert d["veri_durumu"] == "ESKI_VERI" and d["son_basarili_liste_utc"] == "2026-12-01T10:00:00+00:00" and len(d["bultenler"]) == 1
