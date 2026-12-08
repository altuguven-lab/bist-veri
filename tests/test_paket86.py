"""paket86 (07.12.2026): model kapisi degismez hukum dosyasindan okur; kayit butunlugu silme/bozmayi yakalar; P2b kapsamli AKSIYON."""
import json
import os
import subprocess
import sys

KOK = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, KOK)

import alarm_etiket as ae  # noqa: E402
import model_kapilari as mk  # noqa: E402


def _hukum_dosyasi(tmp_path, gun=120, hukum="ILERI_TEYIT"):
    (tmp_path / "ok.md").write_text("on kayit")
    sha = mk.sha256(str(tmp_path / "ok.md"))
    os.makedirs(tmp_path / "d", exist_ok=True)
    json.dump({"hukumler": [{"bakis": 120, "hukum": hukum, "on_kayit_sha256": sha, "olcu": {"gun": gun}}]}, open(tmp_path / "d/h.json", "w"))
    # yeniden uretilen rapor farkli bir sey soylese de kapi onu okumaz
    json.dump({"guncel_olcu": {"gun": 400}, "hukumler": [{"bakis": 120, "hukum": "ILERI_RED"}]}, open(tmp_path / "d/s.json", "w"))
    return {"id": "X", "ileri_sonuc": "d/s.json", "ileri_hukum_dosya": "d/h.json", "on_kayit": "ok.md", "ileri_gecer": ["ILERI_TEYIT"]}


def test_kapi_degismez_dosyayi_okur_rapor_kopyasini_degil(tmp_path):
    m = _hukum_dosyasi(tmp_path)
    assert mk.ileri_hukum_oku(m, str(tmp_path)) == ("ILERI_TEYIT", 120, None)


def test_kapi_120_disi_seans_ve_bozuk_dosya_reddedilir(tmp_path):
    m = _hukum_dosyasi(tmp_path, gun=119)
    assert "119 seans" in mk.ileri_hukum_oku(m, str(tmp_path))[2]
    (tmp_path / "d/h.json").write_text("{bozuk")
    assert "okunamadi" in mk.ileri_hukum_oku(m, str(tmp_path))[2]
    os.remove(tmp_path / "d/h.json")
    assert "henuz yok" in mk.ileri_hukum_oku(m, str(tmp_path))[2]


def test_kayit_butunlugu_silme_ve_bozmayi_yakalar(tmp_path, monkeypatch):
    import kayit_butunluk as kb
    g = lambda *a: subprocess.run(["git", *a], cwd=tmp_path, capture_output=True, text=True, check=True)   # noqa: E731
    g("init", "-q")
    g("config", "user.email", "t@t")
    g("config", "user.name", "t")
    os.makedirs(tmp_path / "data/oran_golge")
    yol = tmp_path / "data/oran_golge/hukumler.json"
    yol.write_text(json.dumps({"hukumler": [{"bakis": 120}]}))
    g("add", ".")
    g("commit", "-qm", "1")
    yol.write_text("{bozuk")
    g("commit", "-qam", "2")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(kb, "KAPSAM", [("data/oran_golge/hukumler.json", "hukumler")])
    _, h = kb.dosya_kontrol("data/oran_golge/hukumler.json", "hukumler")
    assert h and "okunamaz" in h[0]
    os.remove(yol)
    g("commit", "-qam", "3")
    assert kb.main() == 1                                  # silinmis dosya da gecmisten bulunur


def test_aksiyon_yalniz_p2b_gecerse_karar_kosulu():
    izin, _, kk = ae.p2_hukmu({"asama_B": {"hukum": {"P2a": {"hukum": "KATKI_YOK"}, "P2b": {"hukum": "KATKI_VAR"}}}})
    assert izin and kk == ["AL", "ADAY AL", "ERKEN AL"]
    izin, _, kk = ae.p2_hukmu({"asama_B": {"hukum": {"P2a": {"hukum": "KATKI_VAR"}, "P2b": {"hukum": "KATKI_YOK"}}}})
    assert izin and kk is None
    karne = {"turler": {"G": {"hukum": "KALITELI", "yon": "YUKARI", "net_T3": {}}, "C": {"hukum": "KALITELI", "yon": "ASAGI", "net_T3": {}}}}
    T = ae.tur_etiketleri(karne, True, ["AL"])
    assert T["G"]["etiket"] == "AKSIYON" and T["G"]["aksiyon_karar_kosulu"] == ["AL"] and T["C"]["aksiyon_karar_kosulu"] is None
