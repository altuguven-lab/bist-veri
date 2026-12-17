"""KAP ERISIM KAPISI (17.12.2026, paket164). kap.org.tr / kap.gov.tr adreslerine istek atan her kod buradan gecer.
config/kap_erisim.yml 'durum: KAPALI' iken istek ATILMAZ (PermissionError). Yalniz Altug karariyla ACIK yapilir."""
import os
import urllib.parse

AYAR = "config/kap_erisim.yml"
HOSTLAR = ("kap.org.tr", "kap.gov.tr")


def durum(yol=AYAR):
    try:
        import yaml
        return (yaml.safe_load(open(yol, encoding="utf-8")) or {}).get("durum", "KAPALI")
    except Exception:                                                  # noqa: BLE001  (dosya/yaml yoksa temkinli: KAPALI)
        return "KAPALI" if not os.path.exists(yol) else _ham_durum(yol)


def _ham_durum(yol):
    for s in open(yol, encoding="utf-8"):
        if s.strip().startswith("durum:"):
            return s.split(":", 1)[1].split("#")[0].strip()
    return "KAPALI"


def kap_mi(url):
    h = (urllib.parse.urlparse(url).hostname or "").lower()
    return any(h == x or h.endswith("." + x) for x in HOSTLAR)


def kapali():
    return durum() != "ACIK"


def kontrol(url):
    if kap_mi(url) and kapali():
        raise PermissionError(f"KAP_ERISIM_KAPALI: {url} (config/kap_erisim.yml; robots.txt okunamiyor, istek atilmaz)")


def durdur(ad):
    """Yalniz KAP'a istek atan betiklerin basinda: kapaliysa aciklama yazip True doner (betik 0 ile cikar)."""
    if kapali():
        print(f"{ad}: KAP_ERISIM_KAPALI - config/kap_erisim.yml durum={durum()}; KAP'a istek atilmadi. "
              "Yerine kap_liste (Excel yukleme) ve kap_ikincil (ikincil baslik) kullaniliyor.")
        return True
    return False
