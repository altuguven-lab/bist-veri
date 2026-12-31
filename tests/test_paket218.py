"""paket218: V163.4 golge kodu (metin denetimi) ve kiyasin surum/etiket ayrimi."""
import re

import golge_kiyas as gk

A = open("V163.3_BIST_IRE_FOCUS_ADAY_GOLGE.txt", encoding="utf-8").read()
B = open("V163.4_BIST_IRE_FOCUS_ADAY_GOLGE.txt", encoding="utf-8").read()
ETK = ["ETK_ELITE", "ETK_LIDER", "ETK_REAL", "ETK_TP1", "ETK_TP2", "ETK_RD", "ETK_TR", "ETK_EX"]


def _kod(s):
    return "\n".join(re.sub(r"\s*//.*$", "", x) if '"' not in x else x for x in s.splitlines() if not x.lstrip().startswith("//"))


def _dizi(s, ad):
    g = s[s.index(f"{ad} = array.from(") + len(f"{ad} = array.from("):]
    d, out, k = 1, "", 0
    while d:
        d += {"(": 1, ")": -1}.get(g[k], 0)
        out += g[k] if d else ""
        k += 1
    parca, d, son = [], 0, ""
    for c in out:
        d += {"(": 1, "[": 1, ")": -1, "]": -1}.get(c, 0)
        if c == "," and d == 0:
            parca.append(son.strip())
            son = ""
        else:
            son += c
    return parca + [son.strip()]


def test_sinyal_listeleri_hizali():
    a, k = _dizi(_kod(B), "_alAd"), _dizi(_kod(B), "_alK")
    assert len(a) == len(k) == 27 and [x.strip('"') for x in a[-8:]] == ETK
    assert a[:19] == _dizi(_kod(A), "_alAd") and k[:19] == _dizi(_kod(A), "_alK")          # mevcut alarmlar aynen
    e = dict(zip([x.strip('"') for x in a], k))
    assert e["ETK_ELITE"] == "eliteBuy" and e["ETK_TP2"] == "partialTP2Zone" and e["ETK_TR"] == "_trKosul"


def test_yalniz_beklenen_satirlar_degisti():
    a, b = set(_kod(A).splitlines()), set(_kod(B).splitlines())
    eksilen = [x for x in _kod(A).splitlines() if x not in b]
    assert len(eksilen) <= 24, eksilen
    gorsel = ("plotshape(", "        f_cell(", "_labelLcReload")
    assert len([x for x in eksilen if not x.startswith(gorsel)]) <= 14          # gorsel disi degisiklik artmadi (paket219)
    for ad in ("eliteBuy =", "realBuy =", "canAlert =", "_urgentExitAlert =", "if ((_p1Alert"):
        assert next(x for x in a if x.startswith(ad)) in b
    assert "_telBasT" not in _kod(B) and "tel_bas_utc" not in _kod(B)


def test_sayilar_ve_surum():
    assert _kod(A).count("request.security(") == _kod(B).count("request.security(")
    assert _kod(A).count("plotshape(") - 3 == _kod(B).count("plotshape(") and _kod(B).count("alert('") == 1
    assert '"schemaVersion": "v163.4-golge"' in B and "v163.3-golge\", \"carrier" not in B
    for q in (_kod(B),):
        assert q.count("(") == q.count(")") and q.count("[") == q.count("]")


def test_cikarilan_parcalar_baska_yerde_kullanilmiyor():
    b = _kod(B)
    assert "_labelLcReload" not in b and "RADAR/FOCUS" not in b
    for ad in ('"ETK_TP2"', "ELITE", '"TP2"', '"REAL"', 'f_cell(8, 1,', 'f_cell(6, 3, "OOS"'):
        assert ad in b


def _k(sinyal, bar, sv, **ek):
    return {"sinyal": sinyal, "sembol": "ENJSA", "interval": "15", "schemaVersion": sv, "eventId": f"ENJSA|15|{sinyal}|{bar}",
            "zaman_utc": bar.replace(":00Z", ":40.000Z"), **ek}


def test_kiyas_yeni_surumu_ve_etiketi_ayirir():
    rt = "acil:0/0/0/0|poz:1/0/1/0|gercek_kayip:1|gercek_bekleyen:0|poz_neden:C"
    assert gk.risk_tel(rt)["gercek_kayip"] == 1                                          # yeni alan ayristirmayi bozmaz
    canli = [_k("GUNLUK_OZET", f"2027-01-{g}T14:45:00Z", "v163.2") for g in ("04", "05")] + [_k("P3_RADAR", "2027-01-05T08:00:00Z", "v163.2")]
    eski = [_k("GUNLUK_OZET", f"2026-12-{g}T14:45:00Z", "v163.3-golge") for g in ("29", "30")]
    yeni = [_k("P4_HAZIRLIK", "2027-01-04T08:00:00Z", "v163.4-golge"), _k("P3_RADAR", "2027-01-05T08:00:00Z", "v163.4-golge"),
            _k("ETK_ELITE", "2027-01-05T08:00:00Z", "v163.4-golge"), _k("GUNLUK_OZET", "2027-01-05T14:45:00Z", "v163.4-golge", risk_tel=rt)]
    s = gk.kiyasla(canli, eski + yeni, semboller=["ENJSA"], son_gun="2027-01-05")
    assert s["golge_surum"] == "v163.4-golge" and s["golge_ilk_gun"] == "2027-01-05" and s["etiket_sayisi"] == {"ETK_ELITE": 1}
    assert s["ortak_ayni_set_orani"] == 1.0 and "v163.4-golge" in gk.md(s) and "ETK_ELITE" in gk.md(s)
