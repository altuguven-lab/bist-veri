"""test_portfoyleri.py testleri (sentetik, ag yok)."""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import test_portfoyleri as tp  # noqa: E402

SEK = {"B1": "Banka", "B2": "Banka", "B3": "Banka", "H1": "Holding", "H2": "Holding", "H3": "Holding",
       "S1": "Enerji", "S2": "Enerji", "S3": "Enerji", "S4": "Gida", "S5": "Metal", "S6": "Kimya", "S7": "Spor"}


def test_sec_sinirlari():
    skor = pd.Series({s: 1 - i / 20 for i, s in enumerate(SEK)})
    s = tp.sec(skor, SEK)
    gr = [SEK[x] for x in s]
    assert len(s) == 10 and max(gr.count(g) for g in set(gr)) <= 2
    assert sum(g in ("Banka", "Holding") for g in gr) <= 4


def test_kurul_uygun_olmayan_atilir_yerine_konmaz(tmp_path, monkeypatch):
    monkeypatch.setattr(tp, "CIKTI", str(tmp_path))
    os.makedirs(tmp_path / "kurul")
    json.dump({"secilen": [{"sembol": "B1"}, {"sembol": "B2"}, {"sembol": "B3"}, {"sembol": "XX"}, {"sembol": "S4"}]},
              open(tmp_path / "kurul" / "2026-12.json", "w"))
    sec, bilgi = tp.kurul_secimi("2026-12", list(SEK), SEK)
    assert sec == ["B1", "B2", "S4"]
    assert {a["sembol"] for a in bilgi["atilan"]} == {"B3", "XX"}
    sec2, bilgi2 = tp.kurul_secimi("2027-01", list(SEK), SEK)
    assert sec2 is None and "yok" in bilgi2["durum"]


def test_konsensus_skoru_revizyon_ve_potansiyel(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    os.makedirs("data/konsensus")
    gun0 = {s: {"numberOfAnalystOpinions": 5, "targetMeanPrice": 100, "currentPrice": 80, "forwardEps": 10} for s in ("A", "B", "C")}
    gun1 = {"A": {"numberOfAnalystOpinions": 5, "targetMeanPrice": 120, "currentPrice": 80, "forwardEps": 12},
            "B": {"numberOfAnalystOpinions": 5, "targetMeanPrice": 90, "currentPrice": 80, "forwardEps": 9},
            "C": {"numberOfAnalystOpinions": 2, "targetMeanPrice": 200, "currentPrice": 80, "forwardEps": 20}}
    json.dump({"2026-11-01": gun0, "2026-12-02": gun1}, open("data/konsensus/2026-12.json", "w"))
    sk, bilgi = tp.konsensus_skor(["A", "B", "C"], pd.Timestamp("2026-12-02").date())
    assert bilgi["durum"] == "OK" and "C" not in sk.index          # 3'ten az analist
    assert sk["A"] > sk["B"]


def test_uygunluk_hacim_ve_liste(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    os.makedirs("config")
    open("config/kapsam_disi.txt", "w").write("# x\nS1\n")
    open("config/fon_krizi_baglantili.txt", "w").write("S2\n")
    T = {s: {"oz_tl": 1.0} for s in ("S1", "S2", "S3", "S4")}
    T["S4"]["oz_tl"] = -1.0
    u, n = tp.uygun_evren(["S1", "S2", "S3", "S4", "S5"], T, hacim={"S3": 60.0, "S4": 80.0, "S5": 100.0})
    assert u == ["S3"]
    assert "kapsam" in n["S1"] and "kapsam" in n["S2"]
    assert "ozkaynak" in n["S4"] and "temel" in n["S5"]
    u2, n2 = tp.uygun_evren(["S3"], T, hacim={"S3": 10.0})
    assert u2 == [] and "hacim" in n2["S3"]
