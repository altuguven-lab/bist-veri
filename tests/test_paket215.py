"""paket215: bilanco tarihi duyarliligi, meta zorunlulugu, saat damgasi bicimi (sentetik veri, ag yok)."""
import datetime as dt
import glob
import json
import os
import re

import numpy as np
import pandas as pd

import geriye_asamali as ga
import geriye_p3 as g
import tarih_duyarlilik as t
import test_portfoyleri as tp
from test_paket214 import _sahte

# 31.12'den once yazilmis, meta verisi tasimayan betikler (kural 12 istisnasi). BU LISTEYE YENI AD EKLENMEZ.
ESKI = {"a4_pit.py", "aday_tablosu.py", "arastirma_defteri.py", "cikis_ailesi.py", "cikis_kurallari.py", "dip_swing.py", "fed_dolar_oncu.py",
        "h2_ileri.py", "likidite_test.py", "s1_yabanci.py", "sagkalim_pit_duyarlilik.py", "trend_bilanco.py"}


def test_yeni_olcum_meta_tasir():
    eksik = set()
    for f in glob.glob("*.py"):
        s = open(f, encoding="utf-8").read()
        if "deneme_ekle(" in s and "sonuc_meta" not in s:
            eksik.add(f)
    assert eksik <= ESKI, f"sonuc_meta kullanmayan yeni olcum: {sorted(eksik - ESKI)}"


def test_utcnow_kalmadi():
    for f in glob.glob("*.py"):
        s = open(f, encoding="utf-8").read()
        assert "utcnow(" not in s, f
        assert not re.search(r"now\((datetime\.|dt\.)*(UTC|timezone\.utc)\)\.isoformat\(\) \+ \"Z\"", s), f"{f}: '+00:00Z' bozuk damga"
    import saglik_kontrol as sk
    d = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None).isoformat() + "Z"
    assert abs(sk.yas_dakika(d)) < 1


def _kapt():
    k = {}
    for i in range(12):
        for y in (2021, 2022, 2023):
            for p, g_ in ((3, 40), (6, 45), (9, 38), (12, 60)):
                gun = g_ + i + (50 if y == 2023 else 0)
                k[(f"A{i}", f"{y}/{p:02d}")] = (t.donem_sonu(y, p) + dt.timedelta(days=gun)).isoformat()
    k.update({("FENER", d): "2022-08-09" for d in ("2021/12",)})
    return k


def test_gecikme_ve_tarihler():
    k = _kapt()
    G = t.gecikmeler(k)
    assert len(G) == 12 and "FENER" not in G and G["A0"][(2021, 3)] == 40
    assert max(t.havuz(G, 2018, 3)) <= 51 and min(t.havuz(G, 2023, 3)) >= 90      # ek sureli yil eski yillara tasinmaz
    r = t.tarihler(k, G, ["A0", "YENI"], range(2016, 2024), "GERCEKCI", np.random.default_rng(1))
    assert all(r[a] == v for a, v in k.items())                                   # bilinen tarih degismez
    g_ = [(dt.date.fromisoformat(r[("YENI", f"{y}/03")]) - t.donem_sonu(y, 3)).days for y in range(2016, 2023)]
    assert len(set(g_)) == 1 and 40 <= g_[0] <= 51                                # bagiscinin gecikme aliskanligi korunur
    kot = t.tarihler(k, G, ["YENI"], [2018], "KOTUMSER")
    assert (dt.date.fromisoformat(kot[("YENI", "2018/03")]) - t.donem_sonu(2018, 3)).days >= 50


def test_etiket():
    assert t.etiket(10, [8, 9, 9]) == "DAYANIKLI" and t.etiket(10, [2, 5, 9]) == "DUYARLI" and t.etiket(10, [-4, -1, 1]) == "ERIYOR"
    assert t.etiket(-1, [5, 5, 5]) == "KENAR_ZATEN_YOK" and t.etiket(10, [-9] + [9] * 5) == "DUYARLI"


def _kur(monkeypatch, tmp_path, etki=0.02):
    b = _sahte(monkeypatch, tmp_path, etki)
    monkeypatch.setattr(t, "CIKTI", str(tmp_path / "td"))
    monkeypatch.setenv("CEKIM", "2")
    k = {("Q%02d" % i, f"{y}/{p:02d}"): (t.donem_sonu(y, p) + dt.timedelta(days=45 + i)).isoformat()
         for i in range(20) for y in range(2021, 2027) for p in (3, 6, 9, 12) if (y, p) <= (2026, 9)}
    y = lambda a: {**b(a), "kapt": k}                                              # noqa: E731
    monkeypatch.setattr(ga, "baglam", y)
    return y


def test_onbellekli_secim_ana_motorla_ayni(monkeypatch, tmp_path):
    y = _kur(monkeypatch, tmp_path)
    cx = y(1)
    cx["ay_sonlari"] = cx["ay_sonlari"][:14]
    ana, _ = ga.aylik_tablo(cx, 0, None)
    asil = tp.ivme_pit
    with t.HamOnbellek():
        biz = t.secimler(cx, cx["kapt"])
    assert tp.ivme_pit is asil
    assert [(a["ds"], a["uygun"], a["P5"], a["P6"]) for a in biz] == [(a["ds"], a["uygun"], a["P5"], a["P6"]) for a in ana]


def test_uctan_uca_ve_bir_kez(monkeypatch, tmp_path):
    _kur(monkeypatch, tmp_path)
    assert t.main() == 0
    s = json.load(open(tmp_path / "td" / "sonuc.json"))
    d = s["donemler"]
    assert set(d["2021"]["senaryo"]) == {"MEVCUT", "KOTUMSER", "KAP_YOK", "GERCEKCI"} and "KAP_YOK" not in d["2016"]["senaryo"]
    assert d["2016"]["kap_tarihli_pay_pct"] < 5 and d["2021"]["kap_tarihli_pay_pct"] > 40
    assert d["2021"]["senaryo"]["MEVCUT"]["P5_fark"] > 0 and s["meta"]["code_commit"] and s["meta"]["source_hash"]
    z = os.path.getmtime(tmp_path / "td" / "sonuc.json")
    assert t.main() == 0 and os.path.getmtime(tmp_path / "td" / "sonuc.json") == z


def test_veri_eksikse_yazmaz(monkeypatch, tmp_path):
    y = _kur(monkeypatch, tmp_path)
    monkeypatch.setattr(ga, "baglam", lambda a: {**y(a), "fiyat_hatasi": 30})
    assert t.main() == 1 and not (tmp_path / "td").exists()


def test_gelecek_bilanco_gecmis_secimi_degistirmez(monkeypatch, tmp_path):
    """Nokta-zaman: secim gununden sonra aciklanan bilanco ve sonraki fiyatlar silinince secim ayni kalir."""
    y = _kur(monkeypatch, tmp_path)
    cx = y(1)
    cx["ay_sonlari"] = cx["ay_sonlari"][:4]
    once = t.secimler(cx, cx["kapt"])
    son = cx["ay_sonlari"][-1]
    cx["C"] = cx["C"].loc[:son]
    for f in glob.glob(str(tmp_path / "temel" / "*.json")):
        h = json.load(open(f))
        for b in h.values():
            for k in b["kalemler"].values():
                k["v"] = {d: v for d, v in k["v"].items() if t.donem_sonu(*map(int, d.split("/"))) <= son.date()}
        json.dump(h, open(f, "w"))
    assert t.secimler(cx, cx["kapt"]) == once
