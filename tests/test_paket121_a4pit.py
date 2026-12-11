import numpy as np
import pandas as pd

import a4_pit as A


def _seri(degerler):
    g = pd.bdate_range("2026-01-01", periods=len(degerler))
    return pd.Series(degerler, index=g, dtype=float)


def test_kilitli():
    assert A.kilitli(90.0, 90.0, 100.0)
    assert not A.kilitli(90.0, 95.0, 100.0)          # gun ici toparlandi -> satilabilir


def test_stop_kilit_kayar():
    # t=20 sinyal; giris t+1 acilis 100; t+2 kapanis cokuyor -> ertesi (t+3) acilis taban kilidi -> t+4 acilisa kayar
    n = 40
    c = [100.0] * n
    c[22] = 60.0
    o = [100.0] * n
    hi = [100.0] * n
    o[23], hi[23] = 54.0, 54.0                        # t+3: onceki kapanis 60, -%10 kilit
    c[23] = 54.0
    o[24], hi[24] = 50.0, 52.0                        # t+4: kilitsiz
    C, O, H = _seri(c), _seri(o), _seri(hi)
    islem = A.stoplu(C, O, H, 20, 100.0, islem=True)
    eski = A.stoplu(C, O, H, 20, 100.0, islem=False)
    assert abs(eski - (54 / 100 - 1)) < 1e-12 and abs(islem - (50 / 100 - 1)) < 1e-12


def test_onaysiz_calismaz(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "ON_KAYIT", str(tmp_path / "yok.md"))
    assert A.main() == 0
