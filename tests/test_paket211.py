"""paket211: kisa vade kesfi deftere islendi; betikler derlenir ve hicbir is akisina bagli degildir."""
import glob
import os

import yaml

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_defter():
    a = {x["id"]: x for x in yaml.safe_load(open(f"{KOK}/config/arastirma_aileleri.yaml", encoding="utf-8"))["aileler"]}["ALARM_KISA_VADE"]
    assert a["deneme"] == (40 + 20 + 17 + 1 + 2 + 4) + (44 + 4 + 22 + 2 + 2) == 158
    assert a["durum"] == "KAPANDI" and a["bekleyen"] == 0


def test_betikler_derlenir_ve_zamanlanmaz():
    for y in ("alarm_gun_ici", "alarm_birkac_gun"):
        compile(open(f"{KOK}/arastirma/{y}.py", encoding="utf-8").read(), y, "exec")
        assert not any(y in open(w, encoding="utf-8").read() for w in glob.glob(f"{KOK}/.github/workflows/*.yml"))
