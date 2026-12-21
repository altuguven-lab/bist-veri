"""paket187 (21.12.2026): kesif sonucuna gore gorus kaynaklari acildi. Gozlem amaclidir, tavsiye degildir."""
import re

import yaml


def test_gorus_kaynaklari_gecerli():
    c = yaml.safe_load(open("config/gorus_kaynaklari.yml", encoding="utf-8"))
    ad = {k["ad"]: k for k in c["kaynaklar"]}
    for k in c["kaynaklar"]:
        assert k["tur"] in ("rss", "sayfa", "sitemap", "wpjson")
        if k["tur"] in ("sayfa", "sitemap") and k.get("aktif") is not False:
            re.compile(k["desen"])
    for a in ("IMF - Türkiye", "EBRD - Türkiye", "İSO Türkiye İmalat PMI", "ODMD otomotiv pazarı", "Türkiye Çelik Üreticileri Derneği"):
        assert ad[a].get("aktif") is not False
    for a in ("TÜSİAD", "Koç Üniv. EAF"):                 # sayfa 403: asilmaz, haber sorgusuyla izlenir
        assert ad[a]["aktif"] is False and "403" in ad[a]["not"]
    assert re.search(ad["ODMD otomotiv pazarı"]["desen"], "/web_2837_1/entitialfocus.aspx?primary_id=6167&target=c&type=25")
    assert re.search(ad["İSO Türkiye İmalat PMI"]["desen"],
                     "https://www.iso.org.tr/haberler/diger-haberler/iso-turkiye-imalat-pmi-kasim-2026-raporu-ile-turkiye-sektorel-pmi-raporu-aciklandi/")
