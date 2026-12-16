import gorus_akisi as g


def test_href_baslik_osd_tim_dhmi():
    assert g.href_baslik("https://www.osd.org.tr/saved-files%5CPDF%5C2026%5C12%5C14%5COtomotiv_Sanayii_Uretim_Bulteni-2026..11.pdf") \
        == "14 / Otomotiv_Sanayii_Uretim_Bulteni-2026..11.pdf"
    assert g.href_baslik("https://tim.org.tr/files/downloads/rakamlar/2026/11/2026-11-ulkeler-konsolide-ihracat-rakamlari.xlsx?v=1&l=4709ba") \
        == "11 / 2026-11-ulkeler-konsolide-ihracat-rakamlari.xlsx"
    assert g.href_baslik("/Lists/Istatislikler/Attachments/445/YOLCU.pdf") == "445 / YOLCU.pdf"


def test_href_basligiyla_sayfa():
    h = ('<a href="saved-files%5CPDF%5C2026%5C12%5C14%5CBulten-2026.11.pdf">OCAK-KASIM</a>'
         '<a href="saved-files%5CPDF%5C2026%5C12%5C14%5CBulten-2026.11.pdf"></a>'
         '<a href="/Lists/Istatislikler/Attachments/445/YOLCU.pdf"></a><a href="/menu">Kurumsal sayfa bağlantısı uzun</a>')
    s = g.sayfa_ayristir(h, "https://www.osd.org.tr/x", r"saved-files.*\.pdf", baslik_kaynagi="href")
    assert len(s) == 1 and s[0][0].endswith("Bulten-2026.11.pdf")
    d = g.sayfa_ayristir(h, "https://www.dhmi.gov.tr/Sayfalar/Istatistikler.aspx", "Attachments/[0-9]+/YOLCU", baslik_kaynagi="href")
    assert d == [("445 / YOLCU.pdf", "https://www.dhmi.gov.tr/Lists/Istatislikler/Attachments/445/YOLCU.pdf", None)]


def test_devre_disi_kaynak_istenmez():
    cagri = []
    k = {"ad": "TÜSİAD", "katman": "dusunce", "tur": "sayfa", "url": "https://tusiad.org/x", "aktif": False, "not": "robots 403"}
    kayit, o = g.kaynak_topla(k, {}, okuyucu=lambda u: cagri.append(u) or ("", 200), getirici=lambda u: cagri.append(u) or "")
    assert kayit["robots"] == "DEVRE_DISI" and not o and not cagri


def test_config_haber_sorgulari_ve_aktif_kaynaklar():
    import yaml
    c = yaml.safe_load(open("config/gorus_kaynaklari.yml", encoding="utf-8"))
    kapali = {k["ad"] for k in c["kaynaklar"] if k.get("aktif") is False}
    assert kapali == {"Koç Üniv. EAF", "TÜSİAD", "IMF - Türkiye", "EBRD - Türkiye", "İSO Türkiye İmalat PMI", "ODMD otomotiv pazarı"}
    adlar = {e["ad"] for e in c["ekonomistler"]}
    assert {"Koç Üniv. EAF", "TÜSİAD", "IMF", "EBRD", "İSO PMI", "ODMD"} <= adlar
