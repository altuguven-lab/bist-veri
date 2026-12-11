import golge_oztest as G


def _k(sinyal, gun="2026-12-11", eid=None, **ek):
    bar = f"{gun}T16:00:00Z"
    d = {"sembol": "OZTEST", "sinyal": sinyal, "bar_kapanis_utc": bar, "zaman_utc": f"{gun}T16:00:05.000Z",
         "eventId": eid or f"OZTEST|15|{sinyal}|{bar}"}
    d.update(ek)
    return d


TEL = "acil:1/1/0/0|poz:1/1/0/0|gercek_kayip:0|gercek_bekleyen:0"


def test_tam_gun():
    k = [_k("ACIL_CIK"), _k("POZ_AZALT"), _k("GUNLUK_OZET", risk_tel=TEL)]
    v = G.degerlendir(k, ["2026-12-11"])["2026-12-11"]
    assert v["durum"] == "TAM" and v["kabul_gecikme_sn_maks"] == 5.0


def test_eksik_olay_ve_t4b():
    k = [_k("ACIL_CIK"), _k("GUNLUK_OZET", risk_tel=TEL)]
    v = G.degerlendir(k, ["2026-12-11"])["2026-12-11"]
    assert v["durum"] == "EKSIK" and v["eksik_olay"] == ["POZ_AZALT"]
    assert v["t4b_fark"] == [{"sinyal": "POZ_AZALT", "pine_gonderdi": 1, "arsive_ulasan": 0}]


def test_hic_kayit_yok_gun():
    assert G.degerlendir([], ["2026-12-14"])["2026-12-14"]["durum"] == "EKSIK"
