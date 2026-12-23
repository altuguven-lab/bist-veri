"""paket196 (23.12.2026): golge defter kiyasi (golge_defter_kiyas.py). Gozlem amaclidir, tavsiye degildir."""
import datetime as dt
import json

import golge_defter as G
import golge_defter_kiyas as Y
import pytest
from test_paket191 import GUNLER, seri_kur

D = GUNLER
UY = {"2026Q4": {"uyeler": [f"U{j:02d}" for j in range(30)]}, "2027Q1": {"uyeler": [f"U{j:02d}" for j in range(30)]}}


@pytest.fixture(autouse=True)
def _baslangic(monkeypatch):
    monkeypatch.setattr(G, "BASLANGIC_KARAR", D[0])


def _seri():
    s = seri_kur(lambda i, k: (100 + i, 100 + i))
    for i, g in enumerate(s):
        for j in range(30):
            s[g][f"U{j:02d}"] = (100.0 + i, 101.0 + i, 99.0, 100.0 + i, 1e8)
    return s


def _satir(gun, kod, karar, w=None, yaz=None, n=2):
    return {"satir": n, "gun": gun, "yazilma": yaz or dt.datetime.fromisoformat(f"{gun}T21:13"), "kod": kod, "karar": karar, "agirlik": w, "fiyat": None}


def _calis(tmp_path, satirlar, aday=None, seri=None):
    seri = seri or _seri()
    gunler = list(seri)
    iyi, red = Y.ele(satirlar, gunler)
    kay = aday or {g: {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": ["AAA"], "izle": ["BBB", "U01"]} for g in gunler}
    d, ih = Y.claude_isle(iyi, seri, gunler, {}, str(tmp_path), kay.get, lambda g: 36.5, UY)
    return d, ih, red, Y.islemler(str(tmp_path)), iyi


def test_kural_motoruyla_birebir(tmp_path):
    """Ayni emir (ayni TL hedef) KURAL ve CLAUDE yolundan ayni dolumu, ayni zaman cikisini ve ayni ozsermayeyi verir."""
    seri = _seri()
    kay = {D[5]: {"durum": "TAMAM", "yayin": "ZAMANINDA", "arastir": ["AAA"]}}
    k = G.calistir(seri, {}, kok=str(tmp_path / "k"), simdi=dt.datetime(2026, 1, 1, tzinfo=dt.timezone.utc), aday_oku=kay.get,
                   faiz_bul=lambda g: 36.5, uyelik=UY)
    plan = json.load(open(tmp_path / "k" / "plan" / f"{D[5]}.json"))
    assert plan["emirler"]
    w = plan["emirler"][0]["hedef_tl"] / plan["ozsermaye"] * 100
    d, ih, red, isl, _ = _calis(tmp_path / "c", [_satir(D[5], "AAA", "AL", w)], aday=kay, seri=seri)
    assert not ih and not red
    assert d["deger"][-1]["ozsermaye"] == pytest.approx(k["deger"][-1]["ozsermaye"], abs=0.02)
    assert [x["tur"] for x in isl] == [x["tur"] for x in Y.islemler(str(tmp_path / "k"))]


def test_gec_ve_saatsiz_satir_uygulanmaz(tmp_path):
    gec = _satir(D[0], "AAA", "AL", 10, yaz=dt.datetime.fromisoformat(f"{D[1]}T09:40"))
    saatsiz = dict(_satir(D[0], "AAA", "AL", 10), yazilma=None)
    d, _, red, isl, iyi = _calis(tmp_path, [gec, saatsiz])
    assert [r["neden"] for r in red] == ["GEC_YAZILDI", "YAZILMA_SAATI_YOK"] and not isl and not iyi


def test_duzeltme_son_satir(tmp_path):
    d, _, _, isl, _ = _calis(tmp_path, [_satir(D[0], "AAA", "AL", 10), _satir(D[0], "AAA", "ALMA", yaz=dt.datetime.fromisoformat(f"{D[0]}T22:00"))])
    assert not isl


def test_cik_ertesi_acilista_satar(tmp_path):
    d, ih, _, isl, _ = _calis(tmp_path, [_satir(D[0], "AAA", "AL", 10), _satir(D[2], "AAA", "ÇIK")])
    s = [x for x in isl if x["tur"] == "SAT"]
    assert not ih and len(s) == 1 and s[0]["gun"] == D[3] and s[0]["neden"] == "CIK" and s[0]["fiyat_ham"] == _seri()[D[3]]["AAA"][0]


def test_sinirlar(tmp_path):
    _, ih, _, isl, _ = _calis(tmp_path, [_satir(D[0], "AAA", "AL", 26), _satir(D[0], "BBB", "AL", 5), _satir(D[0], "U01", "AL", 5),
                                         _satir(D[0], "U02", "AL", 5)])
    n = {k: v for _, k, v in ih}
    assert n["AAA"].startswith("AGIRLIK_GECERSIZ") and n["U01"] == "IZLE_SINIRI" and n["U02"] == "LISTEDE_YOK"
    assert [x["kod"] for x in isl if x["tur"] == "AL"] == ["BBB"]


def test_karar_yok_gunu():
    kay = {D[0]: {"durum": "TAMAM"}, D[1]: {"durum": "VERI_EKSIK"}, D[2]: {"durum": "TAMAM"}}
    simdi = dt.datetime.fromisoformat(f"{D[3]}T09:39")
    assert Y.karar_yok({}, D[:3], kay.get, simdi) == ([D[0], D[2]], [D[0]], [D[2]])


def test_sheets_hucreleri_ve_bos_sayfa(tmp_path):
    y = tmp_path / "k.json"
    json.dump({"value": {"rows": {"1": Y.SUTUN}}}, open(y, "w"))
    assert Y.satir_oku(str(y)) == []
    json.dump({"rows": {"10": [{"date": D[1]}, f"{D[1]} 21:13", "aaa", "AL", {"number": 0.135, "shown": "%13,50"}, "1.234,50"],
                        "2": [{"date": D[0]}, {"dateTime": f"{D[0]}T21:13:00"}, "BBB", "AL", 12.5], "1": Y.SUTUN}}, open(y, "w"))
    a, b = Y.satir_oku(str(y))
    assert a["kod"] == "BBB" and a["agirlik"] == 12.5 and a["yazilma"].hour == 21
    assert b["kod"] == "AAA" and b["agirlik"] == pytest.approx(13.5) and b["fiyat"] == 1234.5


def test_ertesi_islem_tatil():
    assert Y.ertesi_islem("2026-12-31", [], {"2027-01-01"}) == "2027-01-04"
