"""paket216: arsivdeki alarmin icerigi degisemez; skor kalibrasyon tablosu."""
import json
import os
import subprocess

import numpy as np

import alarm_karne as ak
import kayit_butunluk as kb


def _depo(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    def g(*a, gun="2027-01-05"):
        ort = {**os.environ, "GIT_AUTHOR_DATE": f"{gun}T10:00:00Z", "GIT_COMMITTER_DATE": f"{gun}T10:00:00Z", "GIT_CONFIG_GLOBAL": os.devnull}
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *a], check=True,
                              capture_output=True, text=True, env=ort).stdout.strip()

    def kaydet(L, gun):
        (tmp_path / "a.json").write_text(json.dumps({"sinyaller": L}))
        g("add", "a.json")
        g("commit", "-qm", "x", gun=gun)
        return g("rev-parse", "HEAD")[:8]
    g("init", "-q")
    return kaydet


def test_icerik_degisimi_yakalanir(tmp_path, monkeypatch):
    k = _depo(tmp_path, monkeypatch)
    A, B = {"eventId": "A", "fiyat": "10", "skor": "30"}, {"eventId": "B", "fiyat": "20", "skor": "40"}
    k([{**A, "skor": "99"}], "2026-12-20")
    k([A], "2026-12-30")                                                 # yururlukten once: sayilmaz
    k([B, A], "2027-01-04")                                              # araya ekleme ve sira degisimi serbest
    k([dict(reversed(list(A.items()))), B], "2027-01-05")                # alan sirasi onemsiz
    assert kb.icerik_kontrol("a.json", "sinyaller") == (3, [])
    h = k([{**A, "skor": "80"}, B], "2027-01-06")
    n, L = kb.icerik_kontrol("a.json", "sinyaller")
    assert len(L) == 1 and h in L[0] and "1 sinyalin" in L[0]
    assert kb.kume_kontrol("a.json", "sinyaller")[1] == []               # eski denetim bunu gormuyordu


def test_yeni_ay_dosyasi_ilk_surumden_baslar(tmp_path, monkeypatch):
    k = _depo(tmp_path, monkeypatch)
    k([{"eventId": "A", "fiyat": "1"}], "2027-02-01")
    k([{"eventId": "A", "fiyat": "2"}], "2027-02-02")
    assert len(kb.icerik_kontrol("a.json", "sinyaller")[1]) == 1


def _olay(rng, i, etki):
    s = float(rng.uniform(0, 100))
    r = etki * (s - 50) / 10 + rng.normal(0, 2)
    return {"sembol": f"H{i % 12}", "taban_gun": f"2026-{1 + i // 12 // 28:02d}-{1 + i // 12 % 28:02d}", "sinyal": "P3_SKOR_AL",
            "zaman_utc": f"{i:06d}", "skor": s, "rel_T5": r, "rel_T10": r}


def test_kalibrasyon_iliski_var_ve_yok():
    rng = np.random.default_rng(1)
    var = ak.skor_kalibrasyonu([_olay(rng, i, 1.0) for i in range(960)])
    yok = ak.skor_kalibrasyonu([_olay(rng, i, 0.0) for i in range(960)])
    assert var["gunluk_sira_iliskisi"]["T5"]["t"] > 10 and var["bant"]["70+"]["T5"]["ort"] > 2 > var["bant"]["0-20"]["T5"]["ort"]
    assert abs(yok["gunluk_sira_iliskisi"]["T5"]["t"]) < 3
    assert sum(b["olay"] for b in var["bant"].values()) == var["olay"] == 960


def test_kalibrasyon_ilk_alarm_ve_bosluklar():
    o = {"sembol": "A", "taban_gun": "2026-12-01", "sinyal": "P3_SKOR_AL", "rel_T5": 1.0, "rel_T10": None}
    s = ak.skor_kalibrasyonu([{**o, "zaman_utc": "2", "skor": 80}, {**o, "zaman_utc": "1", "skor": 25}, {**o, "zaman_utc": "0", "skor": None},
                              {**o, "zaman_utc": "0", "skor": 90, "sinyal": "ACIL_CIK"}])
    assert s["olay"] == 1 and s["skorsuz_alarm"] == 1 and s["bant"]["20-30"]["T5"]["ort"] == 1.0 and s["bant"]["20-30"]["T10"] == {"n": 0}
    assert ak.skor_kalibrasyonu([])["olay"] == 0
    assert ak.skor_guvenli([{"sinyal": "P3_SKOR_AL", "skor": 5}]) is None     # bozuk olay karneyi durdurmaz


def test_gercek_karne_dosyasiyla_rapor():
    import pandas as pd
    d = pd.read_csv("data/alarm_karne_olaylar.csv", low_memory=False)
    out = json.load(open("data/alarm_karne.json", encoding="utf-8"))
    out["skor_kalibrasyonu"] = ak.skor_kalibrasyonu(d.astype(object).where(d.notna(), None).to_dict("records"))
    m = ak.md_rapor(out)
    assert "## Skor kalibrasyonu" in m and "| 70+ |" in m and "sira iliskisi T10" in m
    out.pop("skor_kalibrasyonu")
    assert "## Skor kalibrasyonu" not in ak.md_rapor(out)
