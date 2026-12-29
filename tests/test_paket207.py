"""paket207: seans ici alarm sessizligi - kopru (Telegram) ve saglik_kontrol (yedek)."""
import datetime as dt
import json
import os
import shutil
import subprocess
import sys

import pytest

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KOK)
import saglik_kontrol as sk  # noqa: E402

JS = r'''
import w, { sessizlikUyari } from "KOPRU";
const kur = (son, { takvim = "", kuyruk = [], telegram = true, oku = true } = {}) => {
  const kv = new Map(), gonderi = [];
  globalThis.fetch = async (u, o) => {
    u = String(u);
    if (u.includes("api.telegram.org")) { gonderi.push(JSON.parse(o.body).text); return { ok: telegram }; }
    if (u.includes("market_calendar")) return { ok: true, text: async () => takvim };
    if (!oku) return { ok: false, status: 500 };
    return { ok: true, status: 200, json: async () => ({ sha: "x", content: btoa(JSON.stringify({ sinyal_gecmisi: son.map((z) => ({ zaman_utc: z })) })) }) };
  };
  const env = { TELEGRAM_TOKEN: "t", TELEGRAM_CHAT: "c", GITHUB_TOKEN: "g",
    OLAYLAR: { get: async (k) => kv.get(k) ?? null, put: async (k, v) => kv.set(k, v), list: async () => ({ keys: kuyruk, list_complete: true }) } };
  return { env, gonderi };
};
const T = (x) => Date.parse(x + ":00Z");
const out = {};
let k = kur(["2026-12-25T10:45:31Z", "2026-12-25T11:00:18Z"]);
out.kesinti = [];
for (const s of ["11:30", "12:30", "13:00", "13:30", "14:00", "15:00"]) out.kesinti.push(await sessizlikUyari(k.env, T("2026-12-25T" + s)));
out.metin = k.gonderi;
k = kur(["2026-12-25T11:00:18Z"]);
out.acilis = [await sessizlikUyari(k.env, T("2026-12-28T08:30")), await sessizlikUyari(k.env, T("2026-12-28T09:00"))];
const tek = async (son, z, o) => { const q = kur(son, o); return [await sessizlikUyari(q.env, T(z)), q.gonderi.length]; };
out.tatil = await tek([], "2027-01-01T12:00", { takvim: 'date: "2027-01-01"' });
out.kuyruk = await tek([], "2026-12-28T12:00", { kuyruk: [{ name: "ev:1" }] });
out.okunamadi = await tek([], "2026-12-28T12:00", { oku: false });
out.haftasonu = await tek([], "2026-12-26T12:00");
out.kapanis_sonrasi = await tek([], "2026-12-28T15:30");
out.ara_dakika = await tek([], "2026-12-28T12:02");
k = kur([], { telegram: false });
out.hata = [await sessizlikUyari(k.env, T("2026-12-28T12:00")), await sessizlikUyari(k.env, T("2026-12-28T12:30"))];
let bekle; k = kur([]);
w.scheduled({ scheduledTime: T("2026-12-28T09:00") }, k.env, { waitUntil: (p) => { bekle = p; } }); await bekle;
out.zamanlayici = k.gonderi.filter((m) => m.startsWith("ALARM SESSIZLIGI")).length;
console.log("SONUC" + JSON.stringify(out));
'''


@pytest.mark.skipif(not shutil.which("node"), reason="node yok")
def test_kopru(tmp_path):
    shutil.copy(os.path.join(KOK, "cloudflare/cloudflare_kopru.js"), tmp_path / "k.mjs")
    (tmp_path / "t.mjs").write_text(JS.replace("KOPRU", "./k.mjs"), encoding="utf-8")
    r = subprocess.run(["node", str(tmp_path / "t.mjs")], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    o = json.loads(next(s for s in r.stdout.splitlines() if s.startswith("SONUC"))[5:])
    assert o["kesinti"] == ["tamam", "tamam", "tamam", "uyari: 149 dk", "zaten uyarildi", "zaten uyarildi"]
    assert len(o["metin"]) == 1 and "2026-12-25 14:00 TR" in o["metin"][0]
    assert o["acilis"] == [None, "uyari: 120 dk"]          # 12:00 TR oncesi bakilmaz; 2 saat dolmus olamaz
    assert o["tatil"] == ["tatil", 0] and o["kuyruk"] == ["kuyrukta kayit var", 0] and o["okunamadi"] == ["okunamadi", 0]
    assert o["haftasonu"] == o["kapanis_sonrasi"] == o["ara_dakika"] == [None, 0]
    assert o["hata"] == ["gonderilemedi", "gonderilemedi"] and o["zamanlayici"] == 1


def test_kopru_txt_ayni():
    a, b = (open(os.path.join(KOK, y), encoding="utf-8").read() for y in ("cloudflare/cloudflare_kopru.js", "cloudflare_kopru_js.txt"))
    assert a == b


def test_saglik_sessizlik_dk():
    def z(x):
        return dt.datetime.fromisoformat(x + "+00:00")
    assert sk.sessizlik_dk(z("2026-12-25T15:44:00"), "2026-12-25T11:00:18Z") == 239      # 18:44 TR, kapanisa kadar
    assert sk.sessizlik_dk(z("2026-12-28T11:36:00"), "2026-12-25T11:00:18Z") == 276      # acilistan beri
    assert sk.sessizlik_dk(z("2026-12-24T11:36:00"), "2026-12-24T11:30:10Z") == 5
    assert sk.sessizlik_dk(z("2026-12-28T06:04:00"), "") is None                          # seans oncesi
    assert sk.sessizlik_dk(z("2026-12-26T11:36:00"), "") is None                          # Cumartesi
    assert sk.sessizlik_dk(z("2027-01-01T11:36:00"), "") is None                          # tatil
    assert sk.sessizlik_dk(z("2026-12-28T15:44:00"), "2026-12-28T15:11:02Z") == 0
