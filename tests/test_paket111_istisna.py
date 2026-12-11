import json

import kayit_butunluk as K


def test_istisna_yalniz_listelenen_commit(tmp_path):
    f = tmp_path / "i.json"
    f.write_text(json.dumps({"istisnalar": [{"yol": "data/x/deneme_kaydi.json", "commit": "abcdef1234567"}]}))
    s = K.istisnalar(str(f))
    assert s == {("data/x/deneme_kaydi.json", "abcdef12")}
    assert ("data/x/deneme_kaydi.json", "99999999") not in s


def test_istisna_dosyasi_okunur():
    d = json.load(open("config/kayit_butunluk_istisna.json", encoding="utf-8"))
    assert d["onay"].startswith("Altug") and all(x.get("neden") for x in d["istisnalar"])
