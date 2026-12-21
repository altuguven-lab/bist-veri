"""
ROBOTS.TXT ONBELLEGI (17.12.2026, paket165). Haber/gorus botlarinin her istekten once robots.txt'e uymasi icin.
21.12 (paket185, kullanici onayi): kural RFC 9309 2.3.1'e esitlendi ve TUM okuyucular icin tektir:
  2xx -> robots.txt kurallari uygulanir; 4xx (401/403 dahil, "unavailable") -> kural yok, izinli;
  5xx / ag hatasi / zaman asimi ("unreachable") -> OKUNAMADI, istek ATILMAZ.
Kimlik her zaman durust kalir. Sayfanin KENDISI 401/403 donerse (WAF/giris) asilmaz, baska kimlikle tekrar denenmez.
(17.12-21.12 arasi 401/403 "tumu yasak" sayiliyordu; standarttan siki oldugu icin degistirildi.)
Ana makine basina robots.txt bir kez okunur (ayni calismada tekrar istek yok). Erisim korumasi asilmaz, kimlik gizlenmez.
Gozlem amaclidir, tavsiye degildir.
"""
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser

UA_KISA = "bist-veri"


class RobotsOnbellek:
    def __init__(self, ua, okuyucu=None):
        self.ua = ua
        self.okuyucu = okuyucu            # test icin: okuyucu(robots_url) -> (metin, http_kodu)
        self._host = {}                   # netloc -> (durum, aciklama, RobotFileParser|None)

    def _oku(self, rurl):
        if self.okuyucu:
            return self.okuyucu(rurl)
        try:
            with urllib.request.urlopen(urllib.request.Request(rurl, headers={"User-Agent": self.ua}), timeout=20) as f:
                ham = f.read()
                if ham[:2] == b"\x1f\x8b":            # bazi sunucular istenmeden gzip donduruyor
                    import gzip
                    ham = gzip.decompress(ham)
                return ham.decode("utf-8", errors="replace"), f.status
        except urllib.error.HTTPError as e:
            return "", e.code

    def _host_durum(self, url):
        p = urllib.parse.urlparse(url)
        if p.netloc not in self._host:
            rurl = f"{p.scheme}://{p.netloc}/robots.txt"
            try:
                metin, kod = self._oku(rurl)
                if 400 <= kod < 500:
                    self._host[p.netloc] = ("IZINLI", f"robots.txt erisilemez HTTP {kod} (RFC 9309 2.3.1.3: kural yok)", None)
                elif kod >= 500 or kod < 200:
                    self._host[p.netloc] = ("OKUNAMADI", f"robots.txt HTTP {kod}", None)
                else:
                    rp = urllib.robotparser.RobotFileParser()
                    rp.parse(metin.splitlines())
                    self._host[p.netloc] = ("KURAL", "robots.txt okundu", rp)
            except Exception as e:                                     # noqa: BLE001
                self._host[p.netloc] = ("OKUNAMADI", f"{type(e).__name__}: {str(e)[:80]}", None)
        return self._host[p.netloc]

    def izin(self, url):
        """(durum, aciklama): IZINLI | YASAK | OKUNAMADI. Yalniz IZINLI ise istek atilir."""
        durum, aciklama, rp = self._host_durum(url)
        if durum != "KURAL":
            return durum, aciklama
        ok = rp.can_fetch(UA_KISA, url) and rp.can_fetch(self.ua, url)
        return ("IZINLI", "robots.txt izin veriyor") if ok else ("YASAK", "robots.txt bu yolu yasakliyor")


# ---- 21.12 (paket185): tum okuyucular icin ortak giris ----
_ORTAK = {}


def izin(url, ua):
    """(durum, aciklama). Ayni calismada ana makine basina robots.txt bir kez okunur."""
    if ua not in _ORTAK:
        _ORTAK[ua] = RobotsOnbellek(ua)
    return _ORTAK[ua].izin(url)


def kontrol(url, ua):
    """IZINLI degilse PermissionError (istek atilmaz)."""
    durum, aciklama = izin(url, ua)
    if durum != "IZINLI":
        raise PermissionError(f"ROBOTS_{durum}: {aciklama}")
    return aciklama


def erisim_engeli(e):
    """Sayfa 401/403 donduyse True: asilmaz, tekrar denenmez."""
    return getattr(e, "code", None) in (401, 403)
