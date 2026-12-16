import json

import ardisik_karar as ak
import golge_kiyas as gk
import aday_tablosu as A


def _k(sm, zaman, bar, tel, **kw):
    return {"sembol": sm, "zaman_utc": zaman, "bar_kapanis_utc": bar, "sinyal": "X", "risk_tel": tel,
            "eventId": f"{sm}|15|X|{bar}", "manuel_poz": "1", "poz_kaynak": "MANUAL", **kw}


def test_kayip_olayi_bekleyenden_kayba_tek_satir():
    g = [_k("TRALT", "2026-12-15T07:31Z", "2026-12-15T07:30:00Z", "acil:0/0/0/0|poz:0/0/0/0|gercek_kayip:0|gercek_bekleyen:0"),
         _k("TRALT", "2026-12-15T08:16Z", "2026-12-15T08:15:00Z", "acil:1/1/0/0|poz:1/0/0/1|gercek_kayip:0|gercek_bekleyen:1",
            acil_ilk_utc="2026-12-15T08:15:00Z", poz_ilk_utc="2026-12-15T08:15:00Z"),
         _k("TRALT", "2026-12-15T13:31Z", "2026-12-15T13:30:00Z", "acil:1/1/0/0|poz:1/0/1/0|gercek_kayip:1|gercek_bekleyen:0",
            acil_ilk_utc="2026-12-15T08:15:00Z", poz_ilk_utc="2026-12-15T08:15:00Z")]
    o = gk.kayip_olaylari(g, {}, ["TRALT"])
    assert len(o) == 1
    x = o[0]
    assert x["durum"] == "KAYIP" and x["olay"] == ["POZ_AZALT"] and x["ilk_teyitli_bar_utc"] == {"POZ_AZALT": "2026-12-15T08:15:00Z"}
    assert x["kayip_goruldugu_bar_utc"] == "2026-12-15T13:30:00Z" and x["ayni_bar_acil_ve_poz"] and x["test_amacli_manuel_poz"]
    assert not x["onceki_seanstan_tasindi"] and x["gonderilmeme_nedeni"].startswith("KAYITTA_YOK")


def test_kayip_olayi_onceki_seanstan_tasinan():
    g = [_k("ASELS", "2026-12-16T07:31Z", "2026-12-16T07:30:00Z", "acil:0/0/1/0|poz:0/0/0/0|gercek_kayip:1|gercek_bekleyen:0",
            acil_ilk_utc="2026-12-15T14:45:00Z")]
    x = gk.kayip_olaylari(g)[0]
    assert x["olay"] == ["ACIL_CIK"] and x["onceki_seanstan_tasindi"]


def test_resmi_bakis_kaydi_sabit_ve_atlanan(tmp_path):
    kok = str(tmp_path)
    x = [1.0] * 20                                          # z_fn sabit 20 -> ilk resmi bakista (15) erken gecis
    # 16.12 (paket158d): z 5 -> 20; EK2 onayliyken aday ilk esigi 7,63 (kalibrasyon), test esikten bagimsiz olmali
    r = ak.kayitli_karar("ADAY_TABLOSU", 20.0, 16, ek_kosul=True, gozlem=x, z_fn=lambda o: 20.0, ek_fn=lambda o: True,
                         kok=kok, onay=True, tarihler=[f"g{i}" for i in range(1, 21)])
    satir = [json.loads(s) for s in open(f"{kok}/ADAY_TABLOSU.jsonl")]
    assert [s["bakis_n"] for s in satir] == [15] and satir[0]["kaynak"] == "yeniden_kuruldu" and satir[0]["veri_kesimi"] == "g15"
    assert satir[0]["durum"] == "ERKEN_GECTI" and r["durum"] == "ERKEN_GECTI" and r["sabit"]
    # sonraki calisma z dusse de hukum sabit, yeni satir yok
    r2 = ak.kayitli_karar("ADAY_TABLOSU", 0.1, 20, gozlem=[0.0] * 20, z_fn=lambda o: 0.1, kok=kok, onay=True)
    assert r2["durum"] == "ERKEN_GECTI" and r2["sabit"] and r2["guncel_bilgi"]["z"] == 0.1 and r2["yeni_kayit"] == []


def test_atlanan_bakista_ek_kosul_hesaplanamazsa_erken_gecis_yok(tmp_path):
    r = ak.kayitli_karar("ADAY_TABLOSU", 0.5, 16, gozlem=[1.0] * 16, z_fn=lambda o: 9.0, ek_fn=lambda o: None, kok=str(tmp_path), onay=True)
    s = json.loads(open(f"{tmp_path}/ADAY_TABLOSU.jsonl").readline())
    assert s["durum"] == "DEVAM" and s["ek_kosul"] is False and "hesaplanamadi" in s["ek_not"]


def test_atlanan_bakis_yeniden_kurulamazsa_isaretlenir(tmp_path):
    ak.kayitli_karar("ADAY_TABLOSU", 1.0, 21, kok=str(tmp_path), onay=True)
    d = [json.loads(s)["durum"] for s in open(f"{tmp_path}/ADAY_TABLOSU.jsonl")]
    assert d == ["KACIRILDI_YENIDEN_KURULAMADI"] * 2       # 15 ve 20 kacirildi; gozlem yok -> yeniden kurulamadi diye isaretlenir


def test_kol_bazinda_ayri_kayit(tmp_path):
    for kol in ("P2a", "P2b"):
        ak.kayitli_karar("P2", 0.2, 40, ek_kosul=False, kol=kol, gozlem=[0.1] * 40, z_fn=lambda o: 0.2, kok=str(tmp_path), onay=True)
    assert {json.loads(s)["kol"] for s in open(f"{tmp_path}/P2.jsonl")} == {"P2a", "P2b"}


def test_onaysizken_kayit_yok(tmp_path):
    ak.kayitli_karar("ADAY_TABLOSU", 5.0, 15, gozlem=[1.0] * 15, kok=str(tmp_path), onay=False)
    assert not (tmp_path / "ADAY_TABLOSU.jsonl").exists()


def test_yayin_zamani_commitle(tmp_path):
    yol = str(tmp_path / "yz.json")
    yz = A.yayin_zamanlari(["2026-12-15", "2026-12-16"], yol=yol,
                           bul=lambda p: {"x/2026-12-15.json": "2026-12-16T07:05"}.get(p.replace("data/aday_tablosu/gunluk", "x")))
    assert yz == {"2026-12-15": "2026-12-16T07:05"}
    k = {"gun": "2026-12-15", "uretim_utc": "2026-12-15T17:37", "yayin": "ZAMANINDA"}
    assert A.yayin_durumu(k) == "ZAMANINDA" and A.yayin_durumu(k, yz) == "GEC_YAYIN"   # uretim zamaninda ama commit acilistan sonra
