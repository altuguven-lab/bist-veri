"""paket184 (21.12.2026): kurul 19.12 sonrasi - saglik KAP KAPALI, hak kullanimi kap_liste kaynagi (K2), MS yon celiskisi (Y3),
arastirma akisi robots.txt kontrolu."""
import json


def test_hak_kullanimi_kap_listesinden(tmp_path, monkeypatch):
    import hak_kullanimi as H
    monkeypatch.setattr(H, "YAHOO", str(tmp_path / "yok.json"))    # paket201: canli veri dosyasi testi etkilemesin
    kok = tmp_path / "liste"
    kok.mkdir()
    (kok / "2026-12.jsonl").write_text("\n".join([json.dumps(x, ensure_ascii=False) for x in [
        {"tarih": "2026-12-22T09:01", "kod": "TCELL", "sirket": "BORSA İSTANBUL A.Ş.", "konu": "BISTECH Pay Piyasası Alım Satım Sistemi Duyurusu",
         "ozet": "Hak Kullanımı"},
        {"tarih": "2026-12-22T09:02", "kod": "BUCIM", "sirket": "BORSA İSTANBUL A.Ş.", "konu": "BISTECH Pay Piyasası Alım Satım Sistemi Duyurusu",
         "ozet": "Devam Eden Yeni Pay Alma Hakkı"},
        {"tarih": "2026-12-23T10:00", "kod": "ASELS", "sirket": "ASELSAN", "konu": "Özel Durum Açıklaması (Genel)", "ozet": "hak kullanımı"}]]) + "\n", encoding="utf-8")
    g = H.liste_gunleri(kok=str(kok))
    assert dict(g) == {"TCELL": {"2026-12-22"}}                          # yalniz Borsa Istanbul + "Hak Kullanimi"
    gunler, son = H.kapsam(kok_arsiv=str(tmp_path / "yok"), kok_liste=str(kok))
    assert gunler == {"2026-12-22", "2026-12-23"} and son == "2026-12-23"


def test_ms_yon_celiskisi():
    import arastirma_akisi as AA
    g = {"kurum": "Morgan Stanley", "tarih": "2026-12-14", "semboller": ["GARAN"], "hedef_tl": 184.5, "kurumun_belirttigi_onceki_hedef": 145.0}
    h = {"kaynak": "Google News", "kurum": "Morgan Stanley", "tarih": "2026-12-15", "semboller": [],
         "baslik": "BIST 100 geriledi: Morgan Stanley bankalarda hedef düşürdü", "link": "x"}
    yc = AA.yon_celiskisi(g, [g, h])
    assert yc and yc["haber_yonu"] == "ASAGI"
    assert AA.yon_celiskisi(g, [dict(h, tarih="2026-12-25")]) is None     # +/-3 gun disi
    assert AA.yon_celiskisi(g, [dict(h, baslik="Morgan Stanley bankalarda hedef yükseltti")]) is None
    assert AA.yon_celiskisi(g, [dict(h, semboller=["AKBNK"])]) is None    # baska sembol


def test_arastirma_akisi_robots_yasakta_istek_atmaz(monkeypatch):
    import arastirma_akisi as AA
    import robots_onbellek as R
    monkeypatch.setattr(AA, "_ROBOTS", R.RobotsOnbellek(AA.UA, okuyucu=lambda u: ("User-agent: *\nDisallow: /rss/\n", 200)))
    istek = []
    import types
    sahte = types.SimpleNamespace(parse=lambda *a, **k: istek.append(a) or types.SimpleNamespace(entries=[], bozo=0))
    monkeypatch.setattr(AA, "feedparser", sahte)
    import pytest
    with pytest.raises(RuntimeError, match="ROBOTS"):
        AA.haber([], {"haber_sorgulari": ["x"]})
    assert istek == [] and "news.google.com" in AA.ROBOTS_DURUM


def test_saglik_kap_kapaliyken_ariza_saymaz():
    t = open("saglik_kontrol.py", encoding="utf-8").read()
    assert "kap_erisim.kapali()" in t and "not kap_kapali" in t


def test_pine_politika_ailesi_kayitli():
    t = open("config/arastirma_aileleri.yaml", encoding="utf-8").read()
    assert "ON_KAYIT_PINE_POLITIKA.md" in t and "ON_KAYIT_FTA_EK1.md" in t


# ---- 21.12 ek: BIST100 uyelik listesi (cift gzip), durust kimlik, siki robots ----
def test_bist_liste_cift_gzip_cozulur(tmp_path, monkeypatch):
    import gzip
    import bist100_uyelik_geri as bg
    html = ('<td headers="view-field-announcement-date-table-column">19.12.2026</td><td headers="view-title-table-column">'
            '<a href="https://www.kap.org.tr/tr/Bildirim/1713970">BIST Pay Endeksleri Dönemsel Değişiklikleri</a></td>'
            '<td headers="view-field-announcement-type-id-table-column">Endeks İçeriklerinde Yapılan Dönemsel Değişiklikler</td>')
    monkeypatch.setattr(bg, "HAM", str(tmp_path))
    with gzip.open(tmp_path / "liste_x.html.gz", "wb") as f:
        f.write(gzip.compress(html.encode()))                                # sunucunun gzip'i + onbellek gzip'i
    h, e = bg.indir("https://www.borsaistanbul.com/x", "liste_x")
    L = bg.liste_ayristir(h)
    assert e is None and len(L) == 1 and bg.ceyrek_bul(L[0]) == "2027Q1" and 15665 in bg.BIST_ADAY["2027Q1"]


def test_tarayici_taklidi_yok_ve_robots_okunamazsa_istek_yok(monkeypatch):
    import veri_arsivi as V
    import robots_onbellek as R
    import endeks_duyuru_kesif as E
    for ua in (V.TARAYICI["User-Agent"], E.UA["User-Agent"]):
        assert "bist-veri" in ua and "Chrome/" not in ua and "Safari/" not in ua
    monkeypatch.setattr(V, "_ROBOTS", R.RobotsOnbellek("x", okuyucu=lambda u: ("", 503)))
    assert V.izinli("https://www.borsaistanbul.com/endeksler") is False                    # okunamadi -> istek yok
    monkeypatch.setattr(V, "_ROBOTS", R.RobotsOnbellek("x", okuyucu=lambda u: ("", 404)))
    assert V.izinli("https://www.borsaistanbul.com/endeksler") is True                     # robots yok -> serbest
