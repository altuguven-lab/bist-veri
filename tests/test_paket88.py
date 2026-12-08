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


def test_pipedream_kopyasi_kaldirildi_ve_tazelik_uyarisi_var():
    js = open(os.path.join(KOK, "cloudflare/cloudflare_kopru.js"), encoding="utf-8").read()
    assert "fetch(env.PIPEDREAM_URL" not in js
    assert "tazelikUyari(env, event.scheduledTime)" in js


def test_saglik_beklenen_tarih_islem_gunu():
    import datetime as dt
    import sys
    sys.path.insert(0, KOK)
    import saglik_kontrol as sk
    T = {"2026-12-31"}
    z = lambda s: dt.datetime.fromisoformat(s + "+00:00")       # noqa: E731
    assert sk.beklenen_tarih(z("2026-12-08T06:05"), (7, 20), T) == "2026-12-07"   # sabah: onceki islem gunu
    assert sk.beklenen_tarih(z("2026-12-08T07:25"), (7, 20), T) == "2026-12-08"   # 10:25 TR: bugun
    assert sk.beklenen_tarih(z("2026-12-07T05:00"), (7, 20), T) == "2026-12-04"   # Pazartesi sabahi: Cuma
    assert sk.beklenen_tarih(z("2027-01-01T09:00"), (7, 20), T | {"2027-01-01"}) == "2026-12-30"  # 31.12 ve 01.01 tatil


def test_pipedream_cron_tetikleri_kopruye_tasindi():
    js = open(os.path.join(KOK, "cloudflare/cloudflare_kopru.js"), encoding="utf-8").read()
    assert 'out.push("bist_veri_tetikle")' in js and 'out.push("haber_tetikle")' in js
    assert "zt:${tur}:" in js            # ayni dakikada cift tetik kilidi
