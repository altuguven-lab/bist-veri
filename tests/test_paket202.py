"""paket202 (23.12.2026): MP2 = MP1 + yalniz haber karari. Kapi, sure, sinir, maliyet ve olcum. Tavsiye degildir."""
import datetime as dt
import json

import pytest

import model_portfoy_mp2 as Z
import model_portfoy_takip as M

GUN = [g.isoformat() for g in (dt.date(2026, 11, 2) + dt.timedelta(days=i) for i in range(60)) if g.weekday() < 5]
UY = {"2026Q4": {"uyeler": [f"U{j:02d}" for j in range(40)]}}
IKI = "https://a.com/1 https://www.b.com/2"


def seri(yol=None):
    s = {}
    for i, g in enumerate(GUN):
        s[g] = {f"U{j:02d}": (100, 100, 100, 100.0, 1e8) for j in range(40)}
        for k in ("AAA", "BBB"):
            c = yol(i) if yol else 100 + 3 * ((i * 7) % 5)
            o = yol(i - 1) if yol and i else c
            s[g][k] = (float(o), max(o, c), min(o, c), float(c), 1e8)
    return s


P = {"ad": "MP1", "giris_gun": GUN[0], "sermaye": 1_000_000, "hisse_orani": 0.4, "hedef_puan": 20, "agirlik": {"AAA": 0.5, "BBB": 0.5}}


def faiz(_g):
    return 36.5


def tet(makro=0, piyasa=0):
    return {"makro": {"yon": makro}, "piyasa": {"yon": piyasa}}


def sat(i, durus, alan="", kaynak="", hisse="", p=50, saat="21:20"):
    return {"satir": i + 2, "gun": GUN[i], "yazilma": dt.datetime.fromisoformat(f"{GUN[i]}T{saat}"), "durus": durus, "alan": alan, "hisse": hisse,
            "kaynak": kaynak, "gerekce": "", "p": p}


def coz(satirlar, tetikler):
    iyi, red = Z.ele(satirlar, GUN, GUN[0])
    plan, olay, red2 = Z.duruslari_coz(iyi, GUN, {GUN[i]: t for i, t in tetikler.items()}, {"AAA", "BBB"})
    return [plan[g][0] for g in GUN], olay, [r["neden"] for r in red + red2], plan


def test_karar_yoksa_mp1_ile_birebir():
    s = seri()
    for ek in ({}, {"duzeltmeler": [{"gun": GUN[5], "kod": "AAA", "carpan": 2.0, "temettu_tl": 1.0}]}):
        p = dict(P, **ek)
        a, b = M.hesapla(p, s, UY, faiz), Z.yurut(p, s, faiz, {})
        assert [x["toplam"] for x in a["seyir"]] == [x["toplam"] for x in b["seyir"]] and not b["islem"]


def test_dususte_savunma_yukseliste_atak_kazandirir_tersi_kaybettirir():
    for egim, iyi, kotu in ((-1.0, "SAVUNMA", "ATAK"), (1.0, "ATAK", "SAVUNMA")):
        s = seri(lambda i: 100 + egim * max(i, 0))
        t = {d: Z.yurut(P, s, faiz, {g: (d, frozenset()) for g in GUN[3:]})["seyir"][-1]["toplam"] for d in Z.CARPAN}
        assert t[iyi] > t["NORMAL"] > t[kotu]


def test_uygulama_ertesi_acilista_ve_maliyetli():
    s = seri(lambda i: 100.0)
    r = Z.yurut(P, s, lambda g: 0, {GUN[3]: ("SAVUNMA", frozenset())})            # yalniz bir gun savunma: git ve don
    assert {x["gun"] for x in r["islem"]} == {GUN[4], GUN[5]} and r["maliyet"] > 0
    t = [x["toplam"] for x in r["seyir"]]
    assert t[3] - t[-1] == pytest.approx(r["maliyet"], abs=0.05) and t[3] > t[4] > t[5]


def test_gelecek_bilgisi_kullanilmaz():
    a, b = seri(), seri()
    for k in ("AAA", "BBB"):
        b[GUN[10]][k] = (55.0, 60.0, 50.0, 55.0, 1e8)
    plan = {g: ("SAVUNMA", frozenset()) for g in GUN[4:]}
    x, y = Z.yurut(P, a, faiz, plan)["seyir"], Z.yurut(P, b, faiz, plan)["seyir"]
    assert [i["toplam"] for i in x[:10]] == [i["toplam"] for i in y[:10]]


@pytest.mark.parametrize("satir,tetik,neden", [
    (sat(2, "SAVUNMA", "MAKRO"), tet(), "MAKRO_ESIK_ASILMADI"),
    (sat(2, "ATAK", "MAKRO"), tet(makro=-1), "MAKRO_ESIK_ASILMADI"),
    (sat(2, "SAVUNMA", "ASKERİ", IKI), tet(), "PIYASA_TEYIDI_YOK"),
    (sat(2, "SAVUNMA", "ASKERİ", "https://a.com/1 https://www.a.com/2"), tet(piyasa=-1), "IKI_BAGIMSIZ_KAYNAK_YOK"),
    (sat(2, "SAVUNMA", "SİYASİ", "https://a.com https://resmigazete.gov.tr.sahte.com/x"), tet(), "RESMI_KAYNAK_YOK"),
    (sat(2, "SAVUNMA"), tet(makro=-1), "ALAN_YOK"),
    (sat(2, "SAVUNMA", "MAKRO"), None, "TETIK_DOSYASI_YOK"),
])
def test_kapi_kapaliysa_durus_degismez(satir, tetik, neden):
    d, olay, red, _ = coz([satir], {2: tetik} if tetik else {})
    assert set(d) == {"NORMAL"} and red == [neden] and not olay


@pytest.mark.parametrize("satir,tetik", [
    (sat(2, "SAVUNMA", "MAKRO"), tet(makro=-1)), (sat(2, "SAVUNMA", "ASKERİ", IKI), tet(piyasa=-1)),
    (sat(2, "SAVUNMA", "SİYASİ", "https://www.resmigazete.gov.tr/x"), tet()), (sat(2, "SAVUNMA", "SİYASİ", "data/resmi_gazete.md"), tet())])
def test_kapi_aciksa_sure_dolunca_normale_doner(satir, tetik):
    d, olay, red, _ = coz([satir], {2: tetik})
    assert not red and d[1] == "NORMAL" and d[2:12] == ["SAVUNMA"] * 10 and d[12] == "NORMAL" and olay[-1]["neden"] == "SURE_DOLDU"


def test_uzatma_erken_donus_ve_aylik_sinir():
    t = {i: tet(makro=-1) for i in range(25)}
    d, _, red, _ = coz([sat(1, "SAVUNMA", "MAKRO"), sat(3, "SAVUNMA"), sat(8, "SAVUNMA", "MAKRO")], t)
    assert not red and d[17] == "SAVUNMA" and d[18] == "NORMAL"                   # uzatma gunu 8'den 10 gun
    d, _, red, _ = coz([sat(1, "SAVUNMA", "MAKRO"), sat(2, "NORMAL"), sat(3, "SAVUNMA", "MAKRO"), sat(4, "NORMAL"), sat(5, "SAVUNMA", "MAKRO")], t)
    assert d[1:6] == ["SAVUNMA", "NORMAL", "SAVUNMA", "NORMAL", "NORMAL"] and red == ["AYLIK_SINIR"]


def test_gec_erken_ve_ikinci_satir():
    gec = dict(sat(2, "NORMAL"), yazilma=dt.datetime.fromisoformat(GUN[3] + "T09:40"))
    _, _, red, _ = coz([gec, sat(4, "NORMAL", saat="15:00"), sat(5, "NORMAL"), sat(5, "NORMAL")], {})
    assert red == ["GEC_YAZILDI", "KAPANISTAN_ONCE_YAZILDI", "GUN_ZATEN_YAZILDI"]


def test_sirket_cikisi_ve_geri_alis():
    _, olay, red, plan = coz([sat(1, "NORMAL", kaynak="data/kurum_taramasi.json", hisse="ÇIK AAA"), sat(2, "NORMAL", hisse="ÇIK BBB", kaynak="https://a.com"),
                              sat(3, "NORMAL", hisse="ÇIK CCC", kaynak=IKI), sat(4, "NORMAL", hisse="GERİ AL AAA", kaynak=IKI)], {})
    assert plan[GUN[3]] == ("NORMAL", frozenset({"AAA"})) and plan[GUN[4]][1] == frozenset()
    assert red == ["BBB: SIRKET_KAYNAGI_YETERSIZ", "CCC: PORTFOYDE_YOK"] and len(olay) == 2
    r = Z.yurut(P, seri(), faiz, plan)
    assert {x["kod"] for x in r["islem"]} == {"AAA"} and sum(x["adet"] for x in r["islem"]) == 0


def _girdi(xu=-3.2, br=(90, 95), us=(51, 51.1)):
    return ({"2026-12-24": {"XU100": {"degisim_yuzde": xu}}},
            {"gostergeler": {"BRENT": {"gun_sonlari": {"2026-12-23": br[0], "2026-12-24": br[1]}}, "USDTRY": {"gun_sonlari": {"2026-12-23": us[0], "2026-12-24": us[1]}}}},
            {"beklenti": [{"kod": "TP.PKAUO.S04.C.U", "son": 30.0}], "surpriz": [{"ay": "2026-11", "surpriz_puan": 0.02}, {"ay": "2026-12", "surpriz_puan": 0.5}]},
            {"kararlar": {"2026-12-24": {"politika_faizi": 36.0}}})


def test_tetik_yonleri_ve_beklenti_onceki_gunden():
    once = {"gun": "2026-12-23", "ppk_beklenti": 35.0, "tufe_ay": "2026-11"}
    o = Z.tetik_hesapla("2026-12-24", *_girdi(), once)
    assert o["durum"] == "TAMAM" and o["piyasa"]["yon"] == -1 and o["makro"] == {"yon": -1, "ppk_fark": 1.0, "tufe_surpriz": 0.5}   # 36 - 35 (30 degil)
    assert Z.tetik_hesapla("2026-12-24", *_girdi(), None)["makro"]["yon"] == 0
    assert Z.tetik_hesapla("2026-12-24", *_girdi(), dict(once, gun="2026-12-24", tufe_ay="2026-12"))["makro"]["yon"] == 0
    k = Z.tetik_hesapla("2026-12-24", *_girdi(xu=3.1), once)["piyasa"]                    # endeks yukari, petrol yukari: karisik
    assert k["yon"] == 0 and k["karisik"]
    assert Z.tetik_hesapla("2026-12-24", {}, *_girdi()[1:], once)["durum"] == "EKSIK"


def test_tetik_dondurulur(tmp_path):
    y = tmp_path / "2026-12-23.json"
    y.write_text(json.dumps({"gun": "2026-12-23", "durum": "TAMAM", "iz": 1}), encoding="utf-8")
    assert Z.tetik_yaz("2026-12-23", str(tmp_path))["iz"] == 1


def test_satir_oku_ve_rapor(tmp_path):
    y = tmp_path / "mp2.json"
    y.write_text(json.dumps({"value": {"rows": {"1": Z.SUTUN, "2": [{"date": GUN[1]}, {"dateTime": f"{GUN[1]}T21:20:00"}, "Savunma", "Askeri", None, "g", "k",
                 {"markdown": IKI}, {"number": 0.4, "shown": "40%"}, None, None]}}}, ensure_ascii=False), encoding="utf-8")
    s = Z.satir_oku(str(y))
    assert s[0]["durus"] == "SAVUNMA" and s[0]["alan"] == "ASKERİ" and s[0]["p"] == 40
    resmi = {g: {"XU100": {"son": 100 - i, "degisim_yuzde": -1}} for i, g in enumerate(GUN)}
    simdi = dt.datetime.fromisoformat(GUN[-1] + "T23:00")
    r = Z.kiyasla(P, s, seri(), UY, faiz, {GUN[1]: tet(piyasa=-1)}, resmi, simdi)
    for p in ("KANIT YOK", "Haftalık ölçüm", "Aylık ölçüm", "KARAR_YOK", "1 gün · yön isabeti 1/1", "(1/20)", "SAVUNMA | ASKERİ"):
        assert p in r[2], p
    h = Z.donemler(r[0], r[1], Z.hafta)
    assert sum(x[1] for x in h) == len(GUN) - 1 and h[0][5] is None and h[-1][5] is not None


def test_belge_kodla_ayni_ve_is_akisi():
    k = open("MODEL_PORTFOY_KURALLARI.md", encoding="utf-8").read()
    for p in ("≥ 1,0 puan", "≥ 0,5 puan", "XU100 %3, Brent %5 ya da USDTRY %1", "10 işlem günü", "en fazla 2 yeni", "SAVUNMA 0,5", "ATAK 1,5", "Yeni liste ayrı bir portföydür"):
        assert p in k, p
    assert Z.ESIK == {"ppk_puan": 1.0, "tufe_puan": 0.5, "xu100_pct": 3.0, "brent_pct": 5.0, "usdtry_pct": 1.0} and (Z.SURE, Z.AYLIK_SINIR) == (10, 2)
    w = open(".github/workflows/aday_tablosu.yml", encoding="utf-8").read()
    assert "model_portfoy_mp2.py --tetik" in w and "data/model_portfoy/mp2_tetik" in w
    assert w.index("model_portfoy_mp2.py --tetik") < w.index("name: Yayinla")
    assert "gorevler/mp2.md" in open("gorevler/golge_defter.md", encoding="utf-8").read()
    assert "model_portfoy_mp2.py" in open("gorevler/haftalik_kurul.md", encoding="utf-8").read()
