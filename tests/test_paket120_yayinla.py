"""Iki eszamanli yazici: ayri dosyalar korunur; ayni dosyada cakisma acik hata verir (yayinla.sh, kurul P0)."""
import os
import shutil
import subprocess

import pytest

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sh(cmd, cwd, ok=True):
    r = subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True,
                       env=dict(os.environ, YAYIN_BEKLE_TABAN="0", GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t",
                                GIT_COMMITTER_EMAIL="t@t", HOME=cwd))
    if ok:
        assert r.returncode == 0, r.stderr
    return r


@pytest.fixture
def depo(tmp_path):
    if not shutil.which("git"):
        pytest.skip("git yok")
    uzak = tmp_path / "uzak.git"
    sh(f"git init -q --bare -b main {uzak}", str(tmp_path))
    ilk = tmp_path / "ilk"
    sh(f"git clone -q {uzak} ilk", str(tmp_path))
    os.makedirs(ilk / "data", exist_ok=True)
    (ilk / "data" / "ortak.json").write_text('{"a": 1}\n')
    sh("git add -A && git commit -qm ilk && git push -q origin HEAD:main", str(ilk))
    a, b = tmp_path / "A", tmp_path / "B"
    for k in (a, b):
        sh(f"git clone -q {uzak} {k.name}", str(tmp_path))
        shutil.copy(os.path.join(KOK, "yayinla.sh"), k / "yayinla.sh")
    return a, b, uzak, tmp_path


def test_ayri_dosyalar_korunur(depo):
    a, b, uzak, t = depo
    (a / "data" / "a.json").write_text("A\n")
    (b / "data" / "b.json").write_text("B\n")
    sh('bash yayinla.sh "A" data/a.json', str(a))
    sh('bash yayinla.sh "B" data/b.json', str(b))            # B eski HEAD'de: push reddi -> rebase -> basari
    sh(f"git clone -q {uzak} kontrol", str(t))
    assert (t / "kontrol" / "data" / "a.json").read_text() == "A\n"
    assert (t / "kontrol" / "data" / "b.json").read_text() == "B\n"


def test_ayni_dosya_cakismasi_acik_hata(depo):
    a, b, uzak, t = depo
    (a / "data" / "ortak.json").write_text('{"a": 2}\n')
    (b / "data" / "ortak.json").write_text('{"a": 3}\n')
    sh('bash yayinla.sh "A" data/ortak.json', str(a))
    r = sh('bash yayinla.sh "B" data/ortak.json', str(b), ok=False)
    assert r.returncode == 3 and "CAKISMA" in r.stderr
    sh(f"git clone -q {uzak} kontrol", str(t))
    assert (t / "kontrol" / "data" / "ortak.json").read_text() == '{"a": 2}\n'   # A'nin degisikligi sessizce dusmedi
