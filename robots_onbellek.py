"""
ROBOTS.TXT ONBELLEGI (17.12.2026, paket165). Haber/gorus botlarinin her istekten once robots.txt'e uymasi icin.
Kural gorus_akisi.robots_izin ile AYNI: 404 vb. -> izinli; 401/403 -> tumu yasak; 5xx / ag hatasi -> OKUNAMADI (istek atilmaz).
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
                return f.read().decode("utf-8", errors="replace"), f.status
        except urllib.error.HTTPError as e:
            return "", e.code

    def _host_durum(self, url):
        p = urllib.parse.urlparse(url)
        if p.netloc not in self._host:
            rurl = f"{p.scheme}://{p.netloc}/robots.txt"
            try:
                metin, kod = self._oku(rurl)
                if kod in (401, 403):
                    self._host[p.netloc] = ("YASAK", f"robots.txt HTTP {kod} (tumu yasak sayilir)", None)
                elif 400 <= kod < 500:
                    self._host[p.netloc] = ("IZINLI", f"robots.txt yok (HTTP {kod})", None)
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
