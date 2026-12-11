import json

from arastirma_defteri import deneme_ekle, kayit_say
from kayit_butunluk import yalniz_ekleme


def test_deneme_ekle_yalniz_ekleme(tmp_path):
    y = str(tmp_path / "d" / "deneme_kaydi.json")
    assert deneme_ekle(y, "X.md", {"A": "KENAR_YOK", "B": "BEKLIYOR"}, guncelleme_utc="1") == {"A": "KENAR_YOK", "B": "BEKLIYOR"}
    eski = json.load(open(y))["denemeler"]
    # ayni hukumlerle tekrar: dosyaya dokunulmaz
    assert deneme_ekle(y, "X.md", {"A": "KENAR_YOK", "B": "BEKLIYOR"}, guncelleme_utc="2") == {}
    assert json.load(open(y))["denemeler"] == eski
    # B kesinlesir, A degismez (tekrar sayilmaz), C yeni
    assert deneme_ekle(y, "X.md", {"A": "GECTI", "B": "TERS", "C": "BILGI"}, guncelleme_utc="3") == {"B": "TERS", "C": "BILGI"}
    yeni = json.load(open(y))["denemeler"]
    assert yalniz_ekleme(eski, yeni)
    assert kayit_say(yeni)[0] == 3


def test_evren_bilgisi_ve_deneme_id(tmp_path):
    from arastirma_defteri import evren_bilgisi
    e = evren_bilgisi("PIT")
    assert e["evren_turu"] == "PIT" and e["uyelik_dosyasi_sha"] and len(e["uyelik_dosyasi_sha"]) == 16
    assert evren_bilgisi("ENDEKS")["uyelik_dosyasi_sha"] is None
    y = str(tmp_path / "k.json")
    deneme_ekle(y, "X.md", {"A": "KENAR_YOK"}, guncelleme_utc="1", **e)
    x = json.load(open(y))["denemeler"][0]
    assert x["evren_turu"] == "PIT" and len(x["deneme_id"]) == 12
