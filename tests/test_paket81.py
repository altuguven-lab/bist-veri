"""paket81 (04.12.2026): SPK arsivi/suzgeci, duzenleme takvimi, manipulasyon varyantlari, uygunluk kd parametresi (sentetik)."""
import datetime as dt
import os
import sys

KOK = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, KOK)
import kurum_taramasi as kt  # noqa: E402
import manipulasyon_duyarlilik as md  # noqa: E402
import spk_arsiv as sa  # noqa: E402
import spk_suzgec as sz  # noqa: E402
import test_portfoyleri as tp  # noqa: E402


def test_yil_url():
    assert sa.yil_url(2018).endswith("/gecmis-yillara-ait-bultenler/2018-yili-spk-bultenleri")
    assert sa.yil_url(2026) == "https://spk.gov.tr/spk-bultenleri/2026-yili-spk-bultenleri"


def test_bulten_no():
    assert sa.bulten_no({"baslik": "Bülten No : 2019/12 Yayımlanma", "url": "x"}) == "2019/12"
    assert sa.bulten_no({"baslik": "", "url": "https://spk.gov.tr/data/abc/2026-87-.pdf"}) == "2026/87"


def test_yaptirim_tablosu_yalniz_yaptirim_bolumleri():
    arsiv = {"2024/5": {"bulten_no": "2024/5", "tarih": "2024-02-01", "durum": "OK",
                        "karar_kodlari": {"islem_yasagi+tedbir": ["AAAA"], "halka_arz_onayi": ["BBBB"]}},
             "2025/9": {"bulten_no": "2025/9", "tarih": "2025-03-01", "durum": "OK", "karar_kodlari": {"suc_duyurusu": ["AAAA"]}},
             "2025/10": {"bulten_no": "2025/10", "tarih": "2025-03-05", "durum": "PDF_OKUNAMADI"}}
    t = sa.yaptirim_tablosu(arsiv)
    assert set(t) == {"AAAA"} and len(t["AAAA"]) == 2 and sa.ilk_yaptirim(t, "AAAA") == "2024-02-01"


def test_pay_satis_kodlari():
    metin = "Diğer\nPay Satış Bilgi Formu onaylanan\nAlarko Carrier A.Ş. (ALCAR)\nBaşka satır (THYAO)\nX\nY (GARAN)"
    kod_re = r"\(([A-ZÇĞİÖŞÜ]{4,6})\)|\b([A-Z]{4,5})\.E\b"
    assert kt.pay_satis_kodlari(metin, kod_re, {"ALCAR", "THYAO", "GARAN"}) == ["ALCAR", "THYAO"]


def test_suzgec_pencereleri():
    bugun = dt.date(2026, 12, 4)
    K = [{"bulten_no": "2026/88", "tarih": "2026-12-03", "karar_kodlari": {"islem_yasagi+tedbir": ["EPLAS"]}, "pay_satis_kodlari": ["ALCAR"]},
         {"bulten_no": "2026/10", "tarih": "2026-02-01", "karar_kodlari": {"tedbir": ["ESKI"]}, "pay_satis_kodlari": ["ESKISATIS"]},
         {"bulten_no": "2026/80", "tarih": "2026-11-01", "karar_kodlari": {"halka_arz_onayi": ["HALKA"]}, "pay_satis_kodlari": ["KASIM"]}]
    yap, sat = sz.suz(K, bugun)
    assert set(yap) == {"EPLAS"} and set(sat) == {"ALCAR"}


def test_takvim_geri_sayim(tmp_path):
    y = tmp_path / "t.yml"
    y.write_text("olaylar:\n  - {id: a, tarih: 2026-12-31, olay: x, etki: y, teyit: ikincil}\n  - {id: b, tarih: 2026-01-01, olay: x, etki: y, teyit: ikincil}\n")
    t = sz.takvim(dt.date(2026, 12, 4), str(y))
    assert len(t) == 1 and t[0]["kalan_gun"] == 27


def test_depodaki_takvim_gecerli():
    t = sz.takvim(dt.date(2026, 12, 4), os.path.join(KOK, "config/duzenleme_takvimi.yml"))
    assert {x["id"] for x in t} >= {"kredili_ozkaynak_esnekligi_bitis", "fon_portfoy_siniri_tam_uyum"}


def test_uygun_evren_kd_parametresi():
    T = {"A": {"oz_tl": 1}, "B": {"oz_tl": 1}}
    u, n = tp.uygun_evren(["A", "B"], T, hacim=None, d=dt.date(2024, 1, 31), kd={"A"})
    assert u == ["B"] and "A" in n
    u2, _ = tp.uygun_evren(["A", "B"], T, hacim=None, d=dt.date(2024, 1, 31), kd=set())
    assert u2 == ["A", "B"]


def test_haric_fonk_varyantlari():
    yap = {"X": [{"tarih": "2024-06-01"}], "Y": [{"tarih": "2019-01-01"}]}
    L = {"L1"}
    d = dt.date(2023, 1, 31)
    assert md.haric_fonk("TEMEL", yap, L)(d) == (L, set())
    assert md.haric_fonk("A_LISTESIZ", yap, L)(d) == (set(), set())
    assert md.haric_fonk("B_SPK_NOKTA", yap, L)(d) == ({"Y"}, {"Y"})            # X henuz bilinmiyor
    assert md.haric_fonk("B_SPK_NOKTA", yap, L)(dt.date(2024, 6, 28))[0] == {"X", "Y"}
    assert md.haric_fonk("C_SPK_HEPSI", yap, L)(d)[0] == {"X", "Y", "L1"}


def test_yorum_duyarlilik():
    T = {"P6_sistem": {"fark_nakit_puan": 10}, "P3_E30_sistem": {"fark_nakit_puan": 5}, "P6_tam": {"fark_nakit_puan": 8},
         "P6_tam-Evren_aylik_nw": {"t": 1.0}, "P6_tam_plasebo": {"p": 0.2}}
    A = {**T, "P6_sistem": {"fark_nakit_puan": 4}}
    B = {**T, "P6_tam-Evren_aylik_nw": {"t": 2.0}}
    C = dict(T)
    y = md.yorum({"d": {"TEMEL": T, "A_LISTESIZ": A, "B_SPK_NOKTA": B, "C_SPK_HEPSI": C}})
    v = y["varyantlar"]
    assert v["d/A_LISTESIZ"]["karar"] == "DUYARLI" and v["d/B_SPK_NOKTA"]["karar"] == "DUYARLI"
    assert v["d/C_SPK_HEPSI"]["karar"] == "SONUC_DEGISMEZ" and y["genel"] == "DUYARLI"


def test_eski_tablo_kayitlari():
    html = ('<tr><td>03.01.2019</td><td>2019 / 1</td><td><a href="/data/61e0/2019-1.pdf"><img src="pdf.png" alt=""></a></td></tr>'
            '<tr><td>10.01.2019</td><td>2019 / 2</td><td><a href="https://spk.gov.tr/data/61e0/2019-2.pdf"><img alt=""></a></td></tr>')
    k = sa.eski_tablo_kayitlari(html, "https://spk.gov.tr/spk-bultenleri/gecmis-yillara-ait-bultenler/2019-yili-spk-bultenleri")
    assert [x["baslik"] for x in k] == ["2019/1", "2019/2"]
    assert k[0]["url"] == "https://spk.gov.tr/data/61e0/2019-1.pdf" and k[0]["tarih"] == "2019-01-03" and k[1]["tarih"] == "2019-01-10"
    assert sa.bulten_no(k[0]) == "2019/1"
