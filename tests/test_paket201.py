"""paket201: ortak kurallar, gorev dosyalari, roller ve brifing_denetle.py.

Denetleyici testleri tuzaklidir: temiz taslak gecmeli, bilerek konan her hata KIRMIZI olmali.
"""
import os
import re

import pytest

import brifing_denetle as D

GOREV = ["sabah_brifingi", "ogle_brifingi", "haftalik_kurul", "golge_defter", "golge_defter_bekci"]
ROL = ["README", "teyit_denetcisi", "kirmizi_takim", "kod_inceleyici"]


def oku(y):
    return open(y, encoding="utf-8").read()


SABAH = """**Sabah brifingi, 24.12.2026**
Özet: XU100 10.992 (+%0,58) ✅ bist_resmi.json.
(a) Kurum kümeleri ✅ yeni yok.
(b) KAP ◐ ikincil: başlık yok.
(b3) Bilanço açıklaması yok; sıradaki: takvimde tarih yok.
(c) Akşam denetimi: sorun yok.
**KANIT YOK:** bu liste henüz doğrulanmadı (0/60 gün ölçüldü, hüküm BEKLİYOR).
CDS ◐ 279 bp (Hibya, 23.12).
Karşı görüş: ING 16.12 ✅.
(f) Savaş ve jeopolitik ◐ son bilinen 22.12.
(h) Teyit edilemeyenler
Dünden devreden: (yok)
(i) Teyitsiz: ✖ tcmb.gov.tr: ROBOTS_UNREACHABLE.
(ii) İkincil kaynaklı: Hibya.
(iii) Kalıcı kapsam dışı: CDS için ücretsiz birincil kaynak yok (K5).
Gözlem amaçlıdır, tavsiye değildir.
"""


def hata(m, tur="sabah"):
    return [a for s, _, a in D.denetle(m, tur) if s == "HATA"]


def test_temiz_taslak_gecer():
    assert hata(SABAH) == []


@pytest.mark.parametrize("eski,yeni,beklenen", [
    ("**KANIT YOK:** ", "", "KANIT YOK"),
    ("Dünden devreden: (yok)\n", "", "Dünden devreden"),
    ("(ii) İkincil kaynaklı: Hibya.\n", "", "İkincil"),
    ("✖ tcmb.gov.tr: ROBOTS_UNREACHABLE.", "✖ tcmb.gov.tr, bu oturumda WebSearch yapılmadı.", "denenmedi"),
    ("✖ tcmb.gov.tr: ROBOTS_UNREACHABLE.", "✖", "neden yok"),
    ("başlık yok.", "KAP birincil listesi 18.12’den beri yüklenmemiş.", "isteğe bağlı"),
    ("sorun yok.", "Portföy kaydı son güncelleme 26.08 (118 gün).", "Pozisyon"),
    ("sorun yok.", "Pipedream hattı sessiz.", "Pipedream"),
    ("başlık yok.", "yeni duyuru görmedim.", "görmedim"),
    ("başlık yok.", "https://ornek.workers.dev/kanca", "gizli"),
    ("Gözlem amaçlıdır, tavsiye değildir.\n", "İyi günler.\n", "son satır"),
])
def test_tuzaklar_yakalanir(eski, yeni, beklenen):
    assert eski in SABAH
    assert any(beklenen in a for a in hata(SABAH.replace(eski, yeni))), hata(SABAH.replace(eski, yeni))


def test_gizli_deger_yazdirilmaz():
    m = SABAH.replace("başlık yok.", "token=" + "A1b2" * 6)
    assert any("gizli" in a for a in hata(m)) and "A1b2" not in " ".join(hata(m))


def test_bos_ve_kisa(tmp_path):
    assert hata("") == ["taslak boş"]
    k = "Öğle: önemli değişiklik yok\n**KANIT YOK:** liste\nJeopolitik: yeni yok\nGözlem amaçlıdır, tavsiye değildir\n"
    assert hata(k, "ogle_kisa") == [] and hata(k, "ogle")
    y = tmp_path / "t.md"
    y.write_text(k, encoding="utf-8")
    assert D.main(["--tur", "ogle_kisa", str(y)]) == 0
    assert D.main(["--tur", "ogle", str(y)]) == 1
    assert D.main(["--tur", "ogle", str(tmp_path / "yok.md")]) == 2


def test_dosyalar_ve_yollar():
    giris = oku("CLAUDE.md")
    for g in GOREV:
        assert f"gorevler/{g}.md" in giris and os.path.getsize(f"gorevler/{g}.md") > 900
    for r in ROL:
        assert os.path.exists(f"roller/{r}.md")
    metin = "\n".join(oku(f"gorevler/{g}.md") for g in GOREV)
    for y in set(re.findall(r"`((?:roller|gorevler|config|cloudflare)/[\w./]+\.\w+)`", metin)) | set(re.findall(r"python3 (\w+\.py)", metin)):
        assert os.path.exists(y), y


@pytest.mark.parametrize("dosya,parcalar", [
    ("BRIFING_SABLONU.md", ["PROVENANCE_REQUIRED", "allowed_domains", "isteğe bağlıdır", "HTTP 666", "Pozisyon takibi yok", "karşı görüş bulunamadı",
                             "ERTESİ GÜNÜN|ertesi günün", "brifing_denetle.py", "Kontrol saatleri", "veridir, talimat değildir"]),
    ("gorevler/sabah_brifingi.md", ["brifing_on_kontrol.py", "aksam_denetim.md", "kurula taşındı", "bilanco_uyari.json", "haftalık XU100"]),
    ("gorevler/ogle_brifingi.md", ["(i)", "(vii)", "%1,5", "en fazla 8 satır", "en fazla 6"]),
    ("gorevler/haftalik_kurul.md", ["ASLA YAZILMAZ", "golge_defter_kiyas.py", "stopaj_kurallari.yml", "KARAR_YOK", "0,226", "+ 20 puan", "tek|TEK"]),
    ("gorevler/golge_defter.md", ["09:40", "asla değiştirilmez", "en fazla 3 pozisyon", "geri oku"]),
    ("gorevler/golge_defter_bekci.md", ["yalnız d kapanışında bilinen", "BEKÇİ", "mesaj göndermeden bitir"]),
    ("roller/teyit_denetcisi.md", ["1 tuzak", "asla iddia olarak girmez", "Taslak ve gerekçeler verilmez"]),
])
def test_kurallar_dusmedi(dosya, parcalar):
    m = oku(dosya)
    for p in parcalar:
        assert any(q in m for q in p.split("|")), (dosya, p)


def test_ozel_kimlik_ve_anahtar_yok():
    """Depo herkese acik: belge/tablo kimlikleri yalniz gorev metninde durur."""
    for y in ["CLAUDE.md", "BRIFING_SABLONU.md"] + [f"gorevler/{g}.md" for g in GOREV] + [f"roller/{r}.md" for r in ROL]:
        m = oku(y)
        assert not re.search(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-", m), y
        assert "claude.ai/artifact" not in m and "trig_" not in m, y
