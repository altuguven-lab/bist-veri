import wf_denetim as W


def test_kapsar_glob():
    assert not W.kapsar("data/ma*_tarama.json", "data/makro_akim_reel.json")
    assert not W.kapsar("data/ma*_tarama.json", "data/manipulasyon")
    assert W.kapsar("data/ma*_tarama.json", "data/ma610_tarama.json")
    assert W.kapsar("data/denetim/hafta_*", "data/denetim")
    assert W.kapsar("data/arsiv", "data/arsiv/tv_alerts_*.json")
    assert not W.kapsar("data/denetim/hafta_*", "data/denetim/haber_teshis.json")
    assert W.kapsar("data/a", "data/a/b.json") and not W.kapsar("data/a", "data/ab.json")


def test_yollar_dongu_ve_yayinla():
    m = 'run: |\n  for y in data/a/x.json data/b; do [ -e "$y" ] && git add "$y"; done; true   # yorum\n'
    assert W.yollar(m) == {"data/a/x.json", "data/b"}
    assert W.yollar('run: bash yayinla.sh "M [skip ci]" data/p/a.json data/p/a.md\n') == {"data/p/a.json", "data/p/a.md"}
