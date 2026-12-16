import openpyxl

import ardisik_karar as ak
import fon_getiri as fg


def _excel(yol, tarih, satirlar):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["Rapor Bilgileri"])
    ws.append(["Dışa Aktarım Tarihi:", f"{tarih} 11:07:55"])
    ws.append(["Toplam Kayıt Sayısı:", len(satirlar)])
    ws.append([])
    ws.append(["Fon Kodu", "Fon Adı", "Şemsiye Fon Türü", "Fonun Risk Değeri", "1 Ay (%)", "3 Ay (%)", "6 Ay (%)", "Yılbaşından İtibaren (%)",
               "1 Yıl (%)", "3 Yıl (%)", "5 Yıl (%)"])
    for r in satirlar:
        ws.append(r)
    wb.save(yol)


def _fonlar(n=40, kay=0.0):
    hs = "Hisse Senedi Şemsiye Fonu"
    out = [["E1", "AK PORTFÖY BIST 30 ENDEKSİ HİSSE SENEDİ (TL) FONU", hs, 6, -0.07, -0.17, -0.15, 0.1, 0.11, 0.7, None],
           ["E2", "İŞ PORTFÖY BIST 30 ENDEKSİ HİSSE SENEDİ (TL) FONU", hs, 6, -0.07, -0.17, -0.15, 0.1, 0.11, 0.7, None]]
    for i in range(n):
        g = (i - n / 2) / 100
        out.append([f"F{i:02d}", f"{'AK' if i % 2 else 'ATA'} PORTFÖY HİSSE SENEDİ FONU {i}", hs, 6, -0.07 + g / 4, -0.17 + g / 2 + kay * g,
                    -0.15 + g, 0.0, 0.1 + g, None, None])
    out.append(["X1", "PARDUS PORTFÖY X HİSSE SENEDİ FONU", hs, 6, 0.2, -0.88, 0.1, 0, -0.999, None, None])
    return out


def test_excel_oku_ve_kesit(tmp_path):
    y = tmp_path / "a.xlsx"
    _excel(y, "16.12.2026", _fonlar())
    t, f = fg.excel_oku(str(y))
    assert t == "2026-12-16" and len(f) == 43 and abs(f[0]["a1"] + 7.0) < 1e-6
    k = fg.kesit(f)
    assert k["endeks_fonlari"] == ["E1", "E2"] and len(k["aktif"]) == 40 and k["supheli"] == ["X1"]
    assert all(len(x["dilim_fark"]) == 4 for x in k["aktif"])


def test_eslestir_91_gun():
    assert fg.eslestir(["2026-12-16", "2027-01-15", "2027-03-17", "2027-04-16"]) == [("2026-12-16", "2027-03-17"), ("2027-01-15", "2027-04-16")]


def test_kalicilik_ve_hukum(tmp_path, monkeypatch):
    monkeypatch.setattr(fg, "MIN_OLUSUM", 1)
    monkeypatch.setattr(fg, "SIM", 500)
    a = {}
    for t, kay in (("2026-12-16", 0.0), ("2027-03-17", 1.0)):
        y = tmp_path / f"{t}.xlsx"
        _excel(y, ".".join(reversed(t.split("-"))), _fonlar(kay=kay))
        tt, f = fg.excel_oku(str(y))
        a[tt] = {"fonlar": f}
    s = fg.kalicilik(a)
    assert len(s) == 1 and s[0]["fark"] > 0
    assert fg.hukum(s, True)["hukum"] == "KALICILIK_VAR" and fg.hukum(s, False)["hukum"].startswith("BILGI")


def test_ek2_taslakken_aday_plani_degismez():
    if not ak.ek1_onayli(ak.EK2):
        assert "carpan" not in ak.PLANLAR["ADAY_TABLOSU"]
