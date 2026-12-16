# 16.12.2026 (paket152): testler resmi bakis kaydina (data/ardisik) yazmasin.
import pytest


@pytest.fixture(autouse=True)
def _ardisik_kayit_gecici(tmp_path, monkeypatch):
    try:
        import ardisik_karar
        monkeypatch.setattr(ardisik_karar, "KAYIT_KOK", str(tmp_path / "ardisik"))
    except Exception:                                                  # noqa: BLE001
        pass
    yield
