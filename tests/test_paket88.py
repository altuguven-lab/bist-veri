"""paket88 (08.12.2026): IP-8 / V195 gunluk kayitlari Cloudflare kopruden yazilir (Pipedream 503)."""
import os

KOK = os.path.join(os.path.dirname(__file__), "..")


def test_kopru_ip8_v195_tiplerini_kabul_eder():
    js = open(os.path.join(KOK, "cloudflare/cloudflare_kopru.js"), encoding="utf-8").read()
    for t in ("IP8_GUNLUK_SEKTOR_OZET", "V195_GUNLUK_RADAR", "IP8_REJIM_DEGISTI", "IP8_EN_GUCLU_SEKTOR_DEGISTI"):
        assert t in js
    assert "if (IP8_TIPLER.includes(body.tip)) return ip8Yaz(env, body);" in js
    # dosya yollari okuyucularla ayni kalmali
    for yol in ("data/ip8_sinyal_latest.json", "data/v195_radar_latest.json", "data/ip8_olaylar_latest.json"):
        assert yol in js
    assert 'return new Response("duz metin - yazilmadi", { status: 200 })' in js
