"""paket213: donem oncesi faiz aranmaz; donem icinde eksik ay varsa sessizce doldurulmaz."""
import numpy as np
import pandas as pd
import pytest

import dip_swing as d


def test_donem_oncesi_sifir_donem_ici_eksik_hata():
    idx = pd.DatetimeIndex(["2015-06-01", "2015-12-31", "2016-01-04", "2016-01-05"])
    assert np.allclose(d.nakit_serisi(idx, {(2015, 12): 36.5}), [0, 0, 0.001, 0.001])
    with pytest.raises(KeyError):
        d.nakit_serisi(pd.DatetimeIndex(["2016-02-01"]), {(2015, 12): 36.5})
