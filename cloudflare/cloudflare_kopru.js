// CLOUDFLARE KOPRUSU - v1 (16.11.2026) - TradingView V163 alarmlari -> GitHub (bist-veri)
// Pipedream'in yerini alir. Neden: ucretsiz planda es zamanlilik ve uyanma gecikmesi ayari yok;
// ayni bara dusen alarmlarin bir kismi Pipedream'e hic ulasmiyordu (12-16.11: TOASO, TRALT, ASELS, SAHOL).
//
// TASARIM (iki ayri is):
//  1) KABUL (fetch): istek gelir gelmez dogrulanir, her sinyal Cloudflare KV'ye kendi anahtariyla
//     yazilir ve hemen 200 doner. Ayni bara 30 alarm dusse de hicbiri digerini beklemez.
//     Anahtar = eventId (sembol|interval|sinyal|barTime): ayni alarm iki kez gelse tek kayit kalir.
//  2) AKTARMA (scheduled, seans saatlerinde 2 dakikada bir): KV'deki kayitlari okur, depodaki
//     data/tv_alerts_latest.json'da olmayanlari ekler ve TEK commit atar. Depoya tek yazan bu oldugu
//     icin carpisma yok. Yazilamazsa kayitlar KV'de kalir (2 gun), sonraki calismada yeniden denenir.
//  3) BILDIRIM (istege bagli): karar sinyalleri (giris / cikis / stop) Telegram'a tek satir okunabilir
//     mesaj olarak gider; nihai KARAR alani her mesajda gosterilir (16.11 Baskan karari).
//     Bilgi sinyalleri (P4, P3_RADAR, SEKTOR_ROTASYONU, P3_HACIM_BEKLE, TASIMA, GUNLUK_OZET) gonderilmez.
//  4) (08.12.2026, paket89) Pipedream kopyasi KALDIRILDI; PIPEDREAM_URL kullanilmaz. Eski not: gecis haftasi
//     iki hat birlikte yazar, depo eventId ile tekillestirir. Bir hafta sonra bu degisken silinir.
//
// GEREKEN AYARLAR (Cloudflare > Worker > Settings):
//   KV baglantisi  : OLAYLAR  (bir KV namespace)
//   Gizli (Secret) : GITHUB_TOKEN  (fine-grained, yalniz altuguven-lab/bist-veri, Contents: Read and write)
//   Gizli          : WEBHOOK_KEY   (uzun rastgele metin; TradingView adresinde ?k= olarak kullanilir)
//   Istege bagli   : TELEGRAM_TOKEN, TELEGRAM_CHAT, IP8_WEBHOOK_KEY (PIPEDREAM_URL 08.12.2026'dan beri kullanilmaz; silinebilir)
//   Cron Triggers  : "*/2 5-17 * * MON-FRI", "*/10 6-7 * * SAT" ve "30 20 * * MON-FRI"  (UTC; 23.11 paket55)
// Bu dosyanin aynisi repoda cloudflare_kopru.js olarak yedeklenir. ANAHTARLAR KODDA YOKTUR.

const OWNER = "altuguven-lab";
const REPO = "bist-veri";
const PATH = "data/tv_alerts_latest.json";
// 08.12 (paket91): V163.3 ADAY GOLGE kayitlari (schemaVersion "...golge") canli dosyaya, karneye, H14'e ve P2'ye KARISMAZ;
// ayri KV oneki ("gv:") ve ayri dosya. Telegram bildirimi gitmez.
const GOLGE_PATH = "data/golge/tv_alerts_golge.json";   // canli globlarina (data/tv_alerts_*, data/arsiv/*) GIRMEZ
const GOLGE_ARSIV = "data/golge/arsiv/tvgolge";
export const golgeMi = (body) => /golge/i.test(String(body?.schemaVersion || ""));
// 11.12 (paket122; kurul P0): kopru OZ TESTI. Hafta ici 16:00 UTC'de (seans sonrasi) kopru kendi icinde sahte bir gercek-pozisyon
// risk olayi (ACIL_CIK + POZ_AZALT + risk telemetrili GUNLUK_OZET; sembol "OZTEST", schemaVersion "v163.3-test") uretir; ayni golge
// kabul yolundan (kayitlariKur -> KV) gecirir ve AYRI dosyaya yazar. Canli/golge dosyalarina, Telegram'a, karneye KARISMAZ.
const TEST_PATH = "data/golge_test/tv_alerts_test.json";
const TEST_ARSIV = "data/golge_test/arsiv/tvtest";
export const testMi = (body) => /-test$/i.test(String(body?.schemaVersion || ""));
// 19.11 (paket40): gunluk piyasa kaydi (TradingView TVC tahvil getirileri vb.) V163 sinyal dosyasindan AYRI dosyaya
const PIYASA_PATH = "data/piyasa_gunluk.json";
const PIYASA_ALANLAR = new Set(["TR02Y", "TR05Y", "TR10Y"]);
const MAX_SINYAL = 400;
// 09.12 (paket101, Asama 2 PN4): 2 gunden 7 gune. GitHub uzun sure yazilamazsa (hafta sonu + tatil) kayit KV'de kaybolmasin.
const KV_TTL_SN = 7 * 24 * 3600;
const BILGI = new Set(["P4_HAZIRLIK", "P3_RADAR", "SEKTOR_ROTASYONU", "P3_HACIM_BEKLE", "TASIMA", "GUNLUK_OZET"]);
const ETIKET = {
  STOP_KIRILDI: "STOP KIRILDI", ACIL_CIK: "ACIL CIK", POZ_AZALT: "POZ AZALT", IC_STOP: "IC STOP",
  KAR_KORU: "KAR KORU", P1_KALITELI_AL: "P1 KALITELI AL", P1_AL: "P1 AL", P2_ERKEN_AL: "P2 ERKEN AL",
  P2_DIP_DONUS: "P2 DIP DONUS", P2_DESTEK_DONUS: "P2 DESTEK DONUS", P2_ADAY: "P2 ADAY",
  P3_SKOR_AL: "P3 SKOR AL", EKLEME_ADAYI: "EKLEME ADAYI",
};
const CIKIS = new Set(["STOP_KIRILDI", "ACIL_CIK", "POZ_AZALT", "IC_STOP", "KAR_KORU"]);
// 07.12 (paket83): alarm karnesine gore etiket (alarm_etiket.py -> data/alarm_etiket.json). Zamanli tetik 30 dakikada bir
// dosyayi GitHub'dan okuyup KV'ye yazar; kabul her bildirimde KV'den okur (GitHub'a ek istek yok).
const ETIKET_YOL = "data/alarm_etiket.json";
const ETIKET_KV = "cfg:etiket";

// ---------- yardimcilar ----------
const s = (x) => String(x ?? "?");
const b64 = (metin) => {
  const bayt = new TextEncoder().encode(metin);
  let ikili = "";
  for (let i = 0; i < bayt.length; i += 0x8000) ikili += String.fromCharCode(...bayt.subarray(i, i + 0x8000));
  return btoa(ikili);
};
const b64coz = (veri) => {
  const ikili = atob(veri.replace(/\n/g, ""));
  return new TextDecoder().decode(Uint8Array.from(ikili, (c) => c.charCodeAt(0)));
};
const bekle = (ms) => new Promise((r) => setTimeout(r, ms));

export function kayitlariKur(body, simdi = new Date().toISOString()) {
  const sablon = {
    zaman_utc: simdi, sembol: s(body.symbol), interval: s(body.interval), fiyat: s(body.price),
    skor: s(body.skor), kgs: s(body.kgs), stop: s(body.stop), rejim: s(body.rejim), relvol: s(body.relvol),
    v112n: s(body.v112n), v112wr: s(body.v112wr), p3ozet: s(body.p3ozet), pozsebep: s(body.pozsebep),
    schemaVersion: s(body.schemaVersion), carrierLagBars: s(body.carrierLagBars),
    skor0: s(body.skor0), kgs0: s(body.kgs0), relvol0: s(body.relvol0), manuel_poz: s(body.manuel_poz),
    poz_kaynak: s(body.poz_kaynak), karar: s(body.karar), faktor: s(body.faktor), kopru: "cloudflare-v1",
  };
  // 08.12 (paket91): V163.3 karar barina ait ek alanlar (varsa)
  for (const a of ["bar_kapanis_utc", "stop0", "rejim0", "pozsebep0", "risk_tel", "acil_ilk_utc", "poz_ilk_utc"]) if (body[a] !== undefined) sablon[a] = s(body[a]);
  const adlar = body.signals
    ? String(body.signals).split(",").map((x) => x.trim()).filter(Boolean)
    : [s(body.signal)];
  return adlar.map((ad) => ({
    ...sablon, sinyal: ad,
    eventId: body.signals ? `${sablon.sembol}|${sablon.interval}|${ad}|${s(body.barTime)}` : s(body.eventId),
  }));
}

// et: KV'deki etiket ozeti {turler: {TUR: {etiket, hukum}}, semboller_haric: {SEMBOL: [gerekce]}} ya da null (okunamadi).
export function bildirimMetni(k, et = null) {
  const ad = ETIKET[k.sinyal];
  if (!ad || BILGI.has(k.sinyal)) return null;
  let tur = CIKIS.has(k.sinyal) ? "CIKIS/RISK" : "GIRIS";
  const karar = k.karar && k.karar !== "?" ? k.karar : "bilinmiyor";
  const celiski = (tur === "GIRIS" && karar === "PAS GEC") || (tur === "CIKIS/RISK" && /AL$/.test(karar))
    ? " (sinyal ile karar celisiyor)" : "";
  const saat = new Date(k.zaman_utc).toLocaleTimeString("tr-TR", { timeZone: "Europe/Istanbul", hour: "2-digit", minute: "2-digit" });
  let etiketSatiri = "Karne etiketi okunamadi\n";
  if (et && et.turler) {
    const t = et.turler[k.sinyal] || {};
    const etiket = t.etiket || "BILGI";
    const hukum = t.hukum || "karnede yok";
    const suz = (et.semboller_haric || {})[k.sembol];
    if (suz) {
      tur = `BILGI (${tur}; SPK suzgeci)`;
      etiketSatiri = `SPK suzgeci: ${suz.join(", ")} - gercek para disi\n`;
    } else if (etiket === "AKSIYON" && Array.isArray(t.aksiyon_karar_kosulu) && !t.aksiyon_karar_kosulu.includes(karar)) {
      // 07.12 (paket86): yalniz P2b gecmisse AKSIYON yalniz AL / ADAY AL / ERKEN AL kararli girislerde
      tur = `IZLE (${tur})`;
      etiketSatiri = `Karne: ${hukum}; portfoy kiyasi yalniz ${t.aksiyon_karar_kosulu.join("/")} kararini kapsiyor\n`;
    } else if (etiket === "AKSIYON") {
      etiketSatiri = `Karne: ${hukum} (kenar kanitli)\n`;
    } else if (etiket === "IZLE") {
      tur = `IZLE (${tur})`;
      etiketSatiri = `Karne: ${hukum} - isaret dogru, anlamli degil\n`;
    } else {
      tur = `BILGI (${tur})`;
      etiketSatiri = `Karne: ${hukum} - islem sinyali sayilmaz\n`;
    }
  }
  return `${tur} | ${ad} | ${k.sembol} ${k.interval}dk ${saat}\nFiyat ${k.fiyat} | Stop ${k.stop}\n` +
         `Karar: ${karar}${celiski} | Skor ${k.skor0 !== "?" ? k.skor0 : k.skor} | KGS ${k.kgs0 !== "?" ? k.kgs0 : k.kgs}\n` +
         etiketSatiri + `Gozlem amaclidir, tavsiye degildir.`;
}

export function etiketOzeti(d) {
  if (!d || typeof d !== "object" || !d.turler) return null;
  const turler = {};
  for (const [t, v] of Object.entries(d.turler)) turler[t] = { etiket: v.etiket, hukum: v.hukum, aksiyon_karar_kosulu: v.aksiyon_karar_kosulu || null };
  return { turler, semboller_haric: d.semboller_haric || {}, uretim_utc: d.uretim_utc || null };
}

async function etiketOku(env) {
  try {
    const v = await env.OLAYLAR.get(ETIKET_KV);
    return v ? JSON.parse(v) : null;
  } catch (e) {
    return null;
  }
}

export async function etiketTazele(env, zamanMs, zorla = false) {
  const dk = new Date(zamanMs).getUTCMinutes();
  if (!zorla && dk % 30 !== 0 && (await env.OLAYLAR.get(ETIKET_KV)) !== null) return { durum: "atlandi" };
  const m = await gh(env).oku(ETIKET_YOL);
  const oz = etiketOzeti(m?.icerik);
  if (!oz) return { durum: "dosya yok" };
  await env.OLAYLAR.put(ETIKET_KV, JSON.stringify(oz), { expirationTtl: 3 * 24 * 3600 });
  return { durum: "yazildi", tur: Object.keys(oz.turler).length };
}

// ---------- GitHub ----------
function gh(env) {
  const headers = {
    Authorization: `Bearer ${env.GITHUB_TOKEN}`, Accept: "application/vnd.github+json",
    "User-Agent": "bist-veri-cloudflare", "Content-Type": "application/json",
  };
  const url = (yol) => `https://api.github.com/repos/${OWNER}/${REPO}/contents/${yol}`;
  return {
    async oku(yol) {
      const r = await fetch(`${url(yol)}?ref=main`, { headers });
      if (r.status === 404) return null;
      if (!r.ok) throw new Error(`GitHub okuma ${r.status}`);
      const j = await r.json();
      return { sha: j.sha, icerik: JSON.parse(b64coz(j.content)) };
    },
    async yaz(yol, veri, mesaj, sha) {
      const govde = { message: mesaj, content: b64(JSON.stringify(veri, null, 2)), branch: "main" };
      if (sha) govde.sha = sha;
      const r = await fetch(url(yol), { method: "PUT", headers, body: JSON.stringify(govde) });
      if (!r.ok) throw new Error(`GitHub yazma ${r.status}`);
    },
  };
}

// ---------- 1c) IP-8 / V195 GUNLUK KAYITLARI (08.12.2026, paket88) ----------
// Pipedream (ip8_pipedream_kod_adimi.js v2) 05.12'den beri 503 donuyor; IP-8 ve V195 kayitlari 04.12'den beri yazilmiyordu.
// Ayni kurallar (sema dogrulamasi, test payload'i atlama, tarih/olay anahtariyla tekrar korumasi, ay donumu arsivi,
// yazilamazsa inbox) burada uygulanir; dosya bicimleri DEGISMEZ (okuyucular ayni kalir).
export const IP8_TIPLER = ["IP8_GUNLUK_SEKTOR_OZET", "V195_GUNLUK_RADAR", "IP8_REJIM_DEGISTI", "IP8_EN_GUCLU_SEKTOR_DEGISTI"];
const IP8_MAX_KAYIT = 500;

export function ip8Kayit(body, alinma = new Date().toISOString()) {
  if (typeof body.tarih !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(body.tarih)) return { hata: `Gecersiz tarih: ${body.tarih}` };
  if (body.tip === "IP8_GUNLUK_SEKTOR_OZET") {
    if (body.versiyon !== "0.4-P2") return { hata: `Beklenmeyen sema surumu: ${body.versiyon}` };
    if (!Array.isArray(body.sektorler) || body.sektorler.length !== 11) return { hata: "Eksik sektor payloadi" };
    if (body.test === true || body.sektorler.some((x) => x.evre === "TEST" || x.aksiyon === "TEST" || x.lider === "TESTHISSE"))
      return { atla: "test payload'i" };
    return { yol: "data/ip8_sinyal_latest.json", etiket: "IP8 gunluk sektor ozet", arsivOnEk: "ip8_sinyal",
      kaynak: "IP-8 Sektor Rotasyon Motoru (TradingView alert() -> Cloudflare)", anahtar: (k) => k.tarih,
      yeni: { alinma_zamani_utc: alinma, tarih: body.tarih, versiyon: String(body.versiyon ?? "?"), rejim: String(body.rejim ?? "?"),
        breadthYumusatilmamis: body.breadthYumusatilmamis ?? null, xuKapanis: body.xuKapanis ?? null,
        xuGunlukGetiri: body.xuGunlukGetiri ?? null, isinmaTamamMi: body.isinmaTamamMi ?? null,
        kesitselKapsam: body.kesitselKapsam ?? null, universeVersion: body.universeVersion ?? null,
        stateAgeDays: body.stateAgeDays ?? null, sektorler: body.sektorler } };
  }
  if (body.tip === "V195_GUNLUK_RADAR") {
    if (!Array.isArray(body.radar) || body.radar.length !== 30) return { hata: "Eksik radar payloadi" };
    if (body.test === true) return { atla: "test payload'i" };
    const { webhookKey, tip, ...gerisi } = body;
    return { yol: "data/v195_radar_latest.json", etiket: "V195 gunluk radar", arsivOnEk: "v195_radar",
      kaynak: "V195 CTRL KURUMSAL gunluk radar kaydi (TradingView alert() -> Cloudflare)", anahtar: (k) => k.tarih,
      yeni: { alinma_zamani_utc: alinma, ...gerisi } };
  }
  return { yol: "data/ip8_olaylar_latest.json", etiket: "IP8 olay " + body.tip.replace("IP8_", ""), arsivOnEk: "ip8_olaylar",
    kaynak: "IP-8 rejim ve en guclu sektor degisim olaylari (TradingView alert() -> Cloudflare)", anahtar: (k) => `${k.tarih}|${k.tip}`,
    yeni: { alinma_zamani_utc: alinma, tarih: body.tarih, tip: body.tip, eski: body.eski ?? null, yeni: body.yeni ?? null,
      breadth: body.breadth ?? null } };
}

export function ip8Birlestir(icerik, k, buAy) {
  let gecmis = Array.isArray(icerik?.gunluk_gecmis) ? icerik.gunluk_gecmis : [];
  const dosyaAy = icerik?.son_kayit?.tarih ? icerik.son_kayit.tarih.slice(0, 7) : buAy;
  const arsiv = dosyaAy !== buAy && gecmis.length ? { ay: dosyaAy, gun_sayisi: gecmis.length, gunler: gecmis } : null;
  if (arsiv) gecmis = [];
  gecmis = gecmis.filter((x) => k.anahtar(x) !== k.anahtar(k.yeni));
  gecmis.unshift(k.yeni);
  gecmis.sort((x, y) => String(k.anahtar(y)).localeCompare(String(k.anahtar(x))));
  gecmis = gecmis.slice(0, IP8_MAX_KAYIT);
  return { arsiv, dosya: { son_guncelleme_utc: new Date().toISOString(), kaynak: k.kaynak, kayit_sayisi: gecmis.length,
    son_kayit: gecmis[0], gunluk_gecmis: gecmis } };
}

export async function ip8Yaz(env, body) {
  if (env.IP8_WEBHOOK_KEY && body.webhookKey !== env.IP8_WEBHOOK_KEY) return new Response("yetkisiz (webhookKey)", { status: 401 });
  const k = ip8Kayit(body);
  if (k.hata) return new Response(k.hata, { status: 422 });
  if (k.atla) return new Response(`atlandi: ${k.atla}`, { status: 200 });
  const G = gh(env);
  const buAy = k.yeni.tarih.slice(0, 7);
  let sonHata = null;
  for (let deneme = 1; deneme <= 5; deneme++) {
    try {
      const m = await G.oku(k.yol);
      const { arsiv, dosya } = ip8Birlestir(m?.icerik, k, buAy);
      if (arsiv) {
        const ay = `data/arsiv/${k.arsivOnEk}_${arsiv.ay.replace("-", "_")}.json`;
        const a = await G.oku(ay).catch(() => null);
        await G.yaz(ay, arsiv, `${k.etiket} arsivi ${arsiv.ay}`, a?.sha);
      }
      await G.yaz(k.yol, dosya, `${k.etiket}: ${k.yeni.tarih}`, m?.sha);
      return new Response(`${k.etiket} yazildi: ${k.yeni.tarih}`, { status: 200 });
    } catch (e) {
      sonHata = e;
      await new Promise((r) => setTimeout(r, 300 * deneme + Math.floor(Math.random() * 300 * deneme)));
    }
  }
  try {
    await G.yaz(`data/inbox/${k.arsivOnEk}_${k.yeni.tarih}_${Math.floor(Math.random() * 1e6)}.json`, k.yeni,
      `${k.etiket} INBOX: ${k.yeni.tarih}`);
    return new Response("ana dosya yazilamadi, inbox'a birakildi", { status: 202 });
  } catch (e2) {
    return new Response(`yazilamadi: ${String(sonHata)}`, { status: 502 });
  }
}

// 09.12 (paket101): kuyruk durumu (nabiz icin). Kayit icerigi DONMEZ; yalniz sayi ve yas.
export async function kuyrukDurumu(env, simdiMs = Date.now()) {
  const out = { surum: "kopru v1", zaman_utc: new Date(simdiMs).toISOString(), kuyruk: {} };
  for (const onEk of ["ev:", "gv:", "pg:", "tv:"]) {
    let imlec, n = 0, enEski = null;
    do {
      const l = await env.OLAYLAR.list({ prefix: onEk, cursor: imlec });
      for (const k of l.keys) {
        n++;
        const z = k.metadata?.zaman_utc;
        if (z && (!enEski || z < enEski)) enEski = z;
      }
      imlec = l.list_complete ? undefined : l.cursor;
    } while (imlec);
    out.kuyruk[onEk.slice(0, 2)] = { bekleyen: n, en_eski_dk: enEski ? Math.round((simdiMs - Date.parse(enEski)) / 60000) : null };
  }
  return out;
}

// ---------- 1) KABUL ----------
async function kabul(request, env, ctx) {
  const u = new URL(request.url);
  // 09.12 (paket101, PN4): disaridan nabiz. GET ?durum=1 (gecerli anahtarla) -> KV'de bekleyen kayit sayisi ve en eskisinin yasi.
  // Anahtarsiz GET eskisi gibi yalniz surum metni doner (KV list kotasi harcanmaz).
  if (request.method === "GET" && u.searchParams.get("durum") === "1"
      && (!env.WEBHOOK_KEY || u.searchParams.get("k") === env.WEBHOOK_KEY)) {
    return new Response(JSON.stringify(await kuyrukDurumu(env)), { status: 200, headers: { "Content-Type": "application/json" } });
  }
  if (request.method !== "POST") return new Response("bist-veri kopru v1", { status: 200 });
  if (env.WEBHOOK_KEY && u.searchParams.get("k") !== env.WEBHOOK_KEY) return new Response("yetkisiz", { status: 401 });
  const ham = await request.text();
  let body;
  // 08.12 (paket88): duz metin alertcondition mesajlari (orn. "IP-8 Sektor Rotasyonu: En guclu sektor ...") bilerek yazilmaz;
  // 400 yerine 200 doner ki TradingView kaydinda hata gorunmesin (Pipedream de bunlari sessizce atliyordu).
  try { body = JSON.parse(ham); } catch (e) { return new Response("duz metin - yazilmadi", { status: 200 }); }
  if (body.kanal === "PIYASA_GUNLUK") return piyasaKabul(body, env);   // V163 akisina hic dokunmaz
  if (IP8_TIPLER.includes(body.tip)) return ip8Yaz(env, body);          // 08.12 (paket88): IP-8 / V195 gunluk kayitlari
  if (!body.schemaVersion) return new Response("schemaVersion yok - yazilmadi", { status: 200 });
  if (testMi(body)) return new Response("test semasi disaridan kabul edilmez", { status: 200 });   // 11.12 paket122
  if (golgeMi(body)) {                                                   // 08.12 (paket91): gölge sürüm ayrı yola
    const g = await golgeKabul(body, env);
    return new Response(`golge kaydedildi: ${g.length}`, { status: 200 });
  }
  const kayitlar = kayitlariKur(body);
  // ayni alarm ikinci kez gelirse (TradingView yeniden denemesi) bildirim tekrar gitmesin
  const yeniMi = await Promise.all(kayitlar.map(async (k) => (await env.OLAYLAR.get(`ev:${k.eventId}`)) === null));
  await Promise.all(kayitlar.map((k) => env.OLAYLAR.put(`ev:${k.eventId}`, "1",
    { expirationTtl: KV_TTL_SN, metadata: k })));
  const arka = [];
  if (env.TELEGRAM_TOKEN && env.TELEGRAM_CHAT) {
    const et = await etiketOku(env);
    for (const k of kayitlar.filter((_, i) => yeniMi[i])) {
      const metin = bildirimMetni(k, et);
      if (metin) arka.push(fetch(`https://api.telegram.org/bot${env.TELEGRAM_TOKEN}/sendMessage`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ chat_id: env.TELEGRAM_CHAT, text: metin }),
      }).catch(() => null));
    }
  }
  // 08.12 (paket89): Pipedream kopyasi kaldirildi (kota; 05.12'den beri 503). PIPEDREAM_URL artik kullanilmaz.
  if (arka.length) ctx.waitUntil(Promise.all(arka));
  return new Response(`kaydedildi: ${kayitlar.length}`, { status: 200 });
}

// 11.12 (paket122): golge kabul yolu tek fonksiyonda; oz test ayni fonksiyonu "tv:" on ekiyle kullanir.
export async function golgeKabul(body, env, onEk = "gv:", simdi = new Date().toISOString()) {
  const g = kayitlariKur(body, simdi);
  await Promise.all(g.map((k) => env.OLAYLAR.put(`${onEk}${k.eventId}`, "1", { expirationTtl: KV_TTL_SN, metadata: k })));
  return g;
}

export function ozTestGovdeleri(zamanMs) {
  const gun = new Date(zamanMs).toISOString().slice(0, 10);
  const bar = `${gun}T16:00:00Z`;
  const ortak = { schemaVersion: "v163.3-test", symbol: "OZTEST", interval: "15", price: "100", stop: "95", rejim: "1",
    poz_kaynak: "MANUAL", manuel_poz: "1", karar: "TEST", barTime: bar, bar_kapanis_utc: bar,
    acil_ilk_utc: `${gun}T15:45:00Z`, poz_ilk_utc: `${gun}T15:45:00Z` };
  return [
    { ...ortak, signals: "ACIL_CIK,POZ_AZALT" },
    { ...ortak, signals: "GUNLUK_OZET", risk_tel: "acil:1/1/0/0|poz:1/1/0/0|gercek_kayip:0|gercek_bekleyen:0" },
  ];
}

export async function ozTest(env, zamanMs) {
  const d = new Date(zamanMs);
  const g = d.getUTCDay();
  if (g === 0 || g === 6 || d.getUTCHours() !== 16 || d.getUTCMinutes() !== 0) return null;
  const kilit = `oztest:${d.toISOString().slice(0, 10)}`;
  if (await env.OLAYLAR.get(kilit)) return null;
  await env.OLAYLAR.put(kilit, "1", { expirationTtl: 3 * 24 * 3600 });
  const out = [];
  for (const b of ozTestGovdeleri(zamanMs)) out.push(...await golgeKabul(b, env, "tv:", d.toISOString()));
  return out.length;
}

// Test kuyrugu yalniz 16:00-16:29 UTC arasinda aktarilir (KV list kotasi her 2 dakikada harcanmasin).
export async function testAktar(env, zamanMs) {
  const d = new Date(zamanMs);
  if (d.getUTCDay() === 0 || d.getUTCDay() === 6 || d.getUTCHours() !== 16 || d.getUTCMinutes() > 29) return null;
  return aktar(env, d, "tv:", TEST_PATH, TEST_ARSIV);
}

// ---------- 1b) GUNLUK PIYASA KAYDI (paket40) ----------
// Mesaj: {"kanal":"PIYASA_GUNLUK","kaynak":"TradingView TVC","tarih":"YYYY-MM-DD","TR02Y":..,"TR05Y":..,"TR10Y":..}
// Yalniz PIYASA_ALANLAR'daki sayisal alanlar alinir; ayni gun ikinci mesaj ilkinin uzerine yazar.
export function piyasaKaydi(body, simdi = new Date().toISOString()) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(String(body.tarih || ""))) return null;
  const degerler = {};
  for (const [k, v] of Object.entries(body)) {
    if (PIYASA_ALANLAR.has(k) && typeof v === "number" && Number.isFinite(v)) degerler[k] = v;
  }
  if (!Object.keys(degerler).length) return null;
  return { tarih: body.tarih, zaman_utc: simdi, kaynak: s(body.kaynak), degerler };
}

async function piyasaKabul(body, env) {
  const k = piyasaKaydi(body);
  if (!k) return new Response("piyasa: gecersiz ya da bos", { status: 200 });
  await env.OLAYLAR.put(`pg:${k.tarih}`, "1", { expirationTtl: KV_TTL_SN, metadata: k });
  return new Response(`piyasa kaydedildi: ${k.tarih}`, { status: 200 });
}

export async function piyasaAktar(env, simdi = new Date()) {
  let imlec, bekleyen = [];
  do {
    const l = await env.OLAYLAR.list({ prefix: "pg:", cursor: imlec });
    for (const k of l.keys) if (k.metadata) bekleyen.push(k.metadata);
    imlec = l.list_complete ? undefined : l.cursor;
  } while (imlec);
  if (!bekleyen.length) return { durum: "bos" };
  const G = gh(env);
  let sonHata;
  for (let deneme = 1; deneme <= 5; deneme++) {
    try {
      const m = await G.oku(PIYASA_PATH);
      const d = m?.icerik && typeof m.icerik === "object" ? m.icerik : {};
      const seriler = d.seriler || {};
      for (const k of bekleyen) {
        for (const [ad, v] of Object.entries(k.degerler)) {
          seriler[ad] = seriler[ad] || {};
          seriler[ad][k.tarih] = v;
        }
      }
      for (const ad of Object.keys(seriler)) {             // tarih sirali, en fazla ~3 yil
        seriler[ad] = Object.fromEntries(Object.entries(seriler[ad]).sort().slice(-800));
      }
      const son = bekleyen.map((k) => k.tarih).sort().pop();
      const dosya = {
        son_guncelleme_utc: simdi.toISOString(),
        kaynak: "TradingView TVC (kullanicinin aboneligi), Pine alarmi -> Cloudflare kopru",
        not: "Gunluk kapanis getirileri (%). Salt olcum, tavsiye degildir.",
        son_tarih: son, seriler,
      };
      await G.yaz(PIYASA_PATH, dosya, `Piyasa gunluk: CF ${son}`, m?.sha);
      await Promise.all(bekleyen.map((k) => env.OLAYLAR.delete(`pg:${k.tarih}`).catch(() => null)));
      return { durum: "yazildi", gun: bekleyen.length };
    } catch (e) {
      sonHata = e;
      await bekle(500 * deneme + Math.floor(Math.random() * 500 * deneme));
    }
  }
  throw sonHata;
}

// ---------- 2) AKTARMA ----------
async function temizle(env, kayitlar, onEk = "ev:") {
  await Promise.all(kayitlar.map((k) => env.OLAYLAR.delete(`${onEk}${k.eventId}`).catch(() => null)));
}

// 08.12 (paket91): onEk/yol/arsivAd parametreli; canli icin varsayilanlar degismedi, gölge icin ("gv:", GOLGE_PATH, GOLGE_ARSIV) - gölge arsivi data/golge/arsiv/ altinda, canli globlarina girmez.
export async function aktar(env, simdi = new Date(), onEk = "ev:", yol = PATH, arsivAd = "tv_alerts") {
  // KV'deki tum bekleyen kayitlar (metadata icinde tam kayit var; ayrica okuma gerekmez)
  let imlec, bekleyen = [];
  do {
    const l = await env.OLAYLAR.list({ prefix: onEk, cursor: imlec });
    for (const k of l.keys) if (k.metadata) bekleyen.push(k.metadata);
    imlec = l.list_complete ? undefined : l.cursor;
  } while (imlec);
  if (!bekleyen.length) return { durum: "bos" };
  const G = gh(env);
  let sonHata;
  for (let deneme = 1; deneme <= 5; deneme++) {
    try {
      const m = await G.oku(yol);
      let gecmis = Array.isArray(m?.icerik?.sinyal_gecmisi) ? m.icerik.sinyal_gecmisi : [];
      let sayac = m?.icerik?.ay_sayac ?? { ay: simdi.toISOString().slice(0, 7), adet: 0 };
      const dosyaAy = (m?.icerik?.son_sinyal?.zaman_utc ?? simdi.toISOString()).slice(0, 7);
      const buAy = simdi.toISOString().slice(0, 7);
      const varolan = new Set(gecmis.map((x) => x.eventId));
      // depoda zaten olanlar ya da arsive gecmis eski ay kayitlari atlanir
      const yeniler = bekleyen.filter((k) => !varolan.has(k.eventId) && k.zaman_utc.slice(0, 7) >= dosyaAy);
      if (!yeniler.length) {
        await temizle(env, bekleyen, onEk);
        return { durum: "yeni yok", bekleyen: bekleyen.length };
      }
      if (dosyaAy !== buAy && gecmis.length) {          // ay donumu: eski ayi arsive tasi
        const arsivYol = `${arsivAd.includes("/") ? arsivAd : "data/arsiv/" + arsivAd}_${dosyaAy.replace("-", "_")}.json`;
        const a = await G.oku(arsivYol);
        const eski = Array.isArray(a?.icerik?.sinyaller) ? a.icerik.sinyaller : [];
        const birlesik = [...new Map([...eski, ...gecmis].map((x) => [x.eventId + x.zaman_utc, x])).values()];
        await G.yaz(arsivYol, { ay: dosyaAy, sinyal_sayisi: birlesik.length, sinyaller: birlesik },
                    `Sinyal arsivi ${dosyaAy}`, a?.sha);
        gecmis = gecmis.filter((x) => x.zaman_utc.slice(0, 7) === buAy);
      }
      if (sayac.ay !== buAy) sayac = { ay: buAy, adet: 0 };
      gecmis.push(...yeniler);
      sayac.adet += yeniler.length;
      gecmis.sort((x, y) => String(y.zaman_utc).localeCompare(String(x.zaman_utc)));
      gecmis = gecmis.slice(0, MAX_SINYAL);
      const semboller = [...new Set(yeniler.map((k) => k.sembol))];
      const dosya = {
        son_guncelleme_utc: simdi.toISOString(), kaynak: "TradingView Webhook (Cloudflare uzerinden)",
        sinyal_sayisi: gecmis.length, ay_sayac: sayac, son_sinyal: gecmis[0], sinyal_gecmisi: gecmis,
      };
      const ozet = semboller.length <= 4 ? semboller.join(",") : `${semboller.length} sembol`;
      await G.yaz(yol, dosya, `${onEk === "ev:" ? "TV sinyal" : onEk === "tv:" ? "KOPRU OZ TEST" : "TV GOLGE"}: CF ${yeniler.length} kayit, ${ozet}`, m?.sha);
      await temizle(env, bekleyen, onEk);      // depoya gecenler KV'den silinir (TTL yalniz emniyet)
      return { durum: "yazildi", yeni: yeniler.length };
    } catch (e) {
      sonHata = e;
      await bekle(500 * deneme + Math.floor(Math.random() * 500 * deneme));
    }
  }
  throw sonHata;   // kayitlar KV'de duruyor; sonraki calisma yeniden dener
}

// ------------------------------------------------------------------ ZAMANLI TETIK (20.11.2026)
// Neden: GitHub'in gunduz `schedule:` tetikleri bu depoda ~9 saat gecikiyor (kuresel_gosterge 06:40 UTC -> 16:01,
// makro_akim_reel 13:15 -> 21:36). Kopru zaten seans saatlerinde 2 dakikada bir calisiyor; belirli UTC dakikalarinda
// GitHub'a repository_dispatch gonderir. Ayni GITHUB_TOKEN (Contents: Read and write) yeterlidir.
// Anahtar: "SS:DD" UTC; deger: repository_dispatch event_type listesi. */2 tetigi yalniz CIFT dakikalarda calisir.
// 23.11 (paket55): GitHub'in kendi zamanlayicisi 6-9 saat geciktigi icin sabah brifingine (09:40 TR) ve
// aksam kapanisina bagli tum isler buradan tetiklenir. Anahtarlar UTC "SS:DD"; hafta ici 05-17 UTC arasi
// CIFT dakikalar (cron "*/2 5-17 * * MON-FRI"), Cumartesi 10'un katlari (cron "*/10 6-7 * * SAT").
// Ayni dakikaya en fazla 3 is konur (depoya es zamanli push carpismasini azaltmak icin).
export const ZAMANLI = {
  "05:00": ["kap_bildirim_tetikle"],                                        // 08:00 TR
  "05:20": ["kuresel_asya", "arastirma_tetikle", "tcmb_yayin_tetikle"],   // 08:20 TR, sabah brifinginden once
  "05:30": ["bilanco_tetikle"],                                             // 08:30 TR
  "05:42": ["kap_ikincil_tetikle"],                                         // 08:42 TR (18.12 paket179: KAP ikincil baslik taramasi)
  "06:00": ["sabah_veri_tetikle"],                                          // 09:00 TR (sektor + VIOP)
  "06:02": ["kap_pdf_tetikle"],                                            // 09:02 TR (26.11 paket60: KAP PDF ozetleri, sabah brifinginden once)
  "06:04": ["risk_saglik_tetikle"],                                         // 09:04 TR, seans oncesi
  "06:10": ["h6_golge_tetikle"],                                            // 09:10 TR
  "06:16": ["aciga_satis_tetikle"],                                         // 09:16 TR, onceki gun yakalama
  "06:20": ["gunluk_gozlem_tetikle", "kopru_sessizlik_tetikle"],            // 09:20 TR
  "06:24": ["viop_hisse_tetikle"],                                          // 09:24 TR, onceki gun yakalama
  "07:00": ["tcmb_evds_tetikle"],                                           // 10:00 TR
  "07:20": ["tcmb_yayin_tetikle", "yabanci_oran_tetikle"],                  // 10:20 TR, TCMB 10:00 yayinlari
  "09:20": ["kuresel_avrupa"],                                              // 12:20 TR (24.11 paket58: acilistan >1 saat sonra; Yahoo ilk dakikalarda bos)
  "09:42": ["kap_ikincil_tetikle"],                                         // 12:42 TR (paket179), ogle brifinginden once
  "09:50": ["arastirma_tetikle"],                                           // 12:50 TR, ogle brifinginden once
  "09:56": ["kap_pdf_tetikle"],                                            // 12:56 TR, ogle brifinginden once
  "10:18": ["tv_arsiv_tetikle"],                                            // 13:18 TR
  "11:36": ["risk_saglik_tetikle"],                                         // 14:36 TR
  "11:50": ["tcmb_yayin_tetikle"],                                          // 14:50 TR, TCMB 14:30 yayinlari
  "13:16": ["makro_tetikle"],                                               // 16:16 TR, EVDS
  "14:20": ["tcmb_yayin_tetikle"],                                          // 17:20 TR
  "14:50": ["kuresel_amerika"],                                             // 17:50 TR (24.11 paket58: kis saatinde ABD 14:30 UTC acilir)
  "15:20": ["bist_resmi_tetikle", "seans_kapanisi_tetikle"],                // 18:20 TR, kapanis sonrasi (ilk okuma)
  "15:26": ["dusuk_teyit_tetikle"],                                         // 18:26 TR
  "15:30": ["kopru_sessizlik_tetikle"],                                     // 18:30 TR
  "15:42": ["kap_ikincil_tetikle"],                                         // 18:42 TR (paket179), kapanis sonrasi
  "15:44": ["risk_saglik_tetikle"],                                         // 18:44 TR, ertesi gunun gun-basi referansi
  "15:50": ["arastirma_tetikle"],                                           // 18:50 TR
  "15:56": ["kap_pdf_tetikle"],                                            // 18:56 TR, aksam kurum taramasindan sonra
  "16:18": ["tv_arsiv_tetikle"],                                            // 19:18 TR
  "16:20": ["veri_arsivi_tetikle"],                                         // 19:20 TR
  "16:30": ["bist_resmi_tetikle", "ip8_arsiv_tetikle"],                     // 19:30 TR, kesinlesmis kapanis
  "16:32": ["sqz_tetikle"],                                                 // 19:32 TR
  "16:34": ["viop_hisse_tetikle"],                                          // 19:34 TR
  "16:40": ["alarm_karne_tetikle"],                                         // 19:40 TR
  "16:42": ["aciga_satis_tetikle"],                                         // 19:42 TR
  "16:46": ["golge_oztest_tetikle"],                                        // 19:46 TR (11.12 paket122: kopru oz testi kontrolu)
  "16:50": ["kopru_sessizlik_tetikle"],                                     // 19:50 TR
  "16:56": ["aksam_denetim_tetikle"],                                       // 19:56 TR (01.12 paket65: aksam denetimi betigi)
  "17:10": ["h5_filtre_tetikle"],                                           // 20:10 TR
  "17:30": ["konsensus_tetikle"],                                           // 20:30 TR
  "17:36": ["aday_tablosu_tetikle"],                                        // 20:36 TR (14.12 paket131: GitHub 11.12 kosusunu 15 saat geciktirdi)
};
// Yalniz Cuma (hafta ici tablosuna EK)
export const ZAMANLI_CUMA = {
  "15:22": ["hafta_kapanisi_tetikle"],                                      // 18:22 TR
  "17:32": ["schumpeter_tetikle"],                                          // 20:32 TR
};
// Cumartesi (Cuma verisinin Yahoo gecikmesiyle tamamlanmasi)
export const ZAMANLI_CMT = {
  "06:20": ["aciga_satis_tetikle", "kopru_sessizlik_tetikle"],              // 09:20 TR
  "06:40": ["viop_hisse_tetikle"],                                          // 09:40 TR
  "07:20": ["veri_arsivi_tetikle"],                                         // 10:20 TR
  "07:40": ["alarm_karne_tetikle"],                                         // 10:40 TR
  "07:50": ["piyasa_dongusu_tetikle"],                                      // 10:50 TR
};

// 08.12 (paket90): Pipedream'in cron tetikleri de buraya tasindi. Pipedream 05.12'den beri calismadigi icin:
//   bist_veri_tetikle (fiyat, update.yml)  : hafta ici 07-15 UTC her saatin 04 ve 34. dakikasi (eski Pipedream ritmi)
//   haber_tetikle (haber + KAP arsivi + kurum taramasi): HER GUN 2 saatte bir, 44. dakika (Pipedream :43'tu; cift dakika gerekir)
// Hafta ici 05-17 UTC disindaki haber tetikleri icin Cloudflare'de ek cron gerekir: "44 */2 * * *" (Triggers > Cron).
export function periyodikOlaylar(zamanMs) {
  const d = new Date(zamanMs);
  const g = d.getUTCDay(), h = d.getUTCHours(), m = d.getUTCMinutes();
  const out = [];
  if (g >= 1 && g <= 5 && h >= 7 && h <= 15 && (m === 4 || m === 34)) out.push("bist_veri_tetikle");
  if (h % 2 === 0 && m === 44) out.push("haber_tetikle");
  return out;
}

export function zamanliOlaylar(zamanMs) {
  const d = new Date(zamanMs);
  const g = d.getUTCDay();                       // 0 Pazar ... 6 Cumartesi
  const anahtar = `${String(d.getUTCHours()).padStart(2, "0")}:${String(d.getUTCMinutes()).padStart(2, "0")}`;
  const per = periyodikOlaylar(zamanMs);
  if (g === 0) return per;
  if (g === 6) return [...(ZAMANLI_CMT[anahtar] || []), ...per];
  return [...(ZAMANLI[anahtar] || []), ...(g === 5 ? (ZAMANLI_CUMA[anahtar] || []) : []), ...per];
}

export async function zamanliTetik(env, zamanMs) {
  const olaylar = zamanliOlaylar(zamanMs);
  const sonuc = [];
  for (const tur of olaylar) {
    // 08.12 (paket90): ayni dakikada iki cron tetigi (*/2 ve "44 */2") ayni isi iki kez gondermesin
    const kilit = `zt:${tur}:${Math.floor(zamanMs / 60000)}`;
    if (env.OLAYLAR && (await env.OLAYLAR.get(kilit))) { sonuc.push(`${tur}:tekrar`); continue; }
    if (env.OLAYLAR) await env.OLAYLAR.put(kilit, "1", { expirationTtl: 600 });
    const r = await fetch(`https://api.github.com/repos/${OWNER}/${REPO}/dispatches`, {
      method: "POST",
      headers: { Authorization: `Bearer ${env.GITHUB_TOKEN}`, Accept: "application/vnd.github+json",
                 "User-Agent": "bist-veri-cloudflare", "Content-Type": "application/json" },
      body: JSON.stringify({ event_type: tur, client_payload: { kaynak: "cloudflare-zamanli", utc: new Date(zamanMs).toISOString() } }),
    });
    sonuc.push(`${tur}:${r.status}`);   // 204 = kabul
    if (r.status !== 204) console.log(`zamanli tetik hata ${tur} ${r.status}`);
  }
  if (sonuc.length) console.log("zamanli tetik", sonuc.join(" "));
  return sonuc;
}

// ---------- TAZELIK UYARISI (08.12.2026, paket89) ----------
// IP-8 (10:00 TR) ve V195 (18:11 TR) gunluk kayitlari gelmezse Telegram'a GUNDE BIR KEZ uyari. GitHub Issue (saglik_kontrol.py)
// e-postasi gozden kacabiliyor (04-08.12 arasi kayitlar boyle kayboldu). Tatiller config/market_calendar.yml'den okunur.
export const TAZELIK = { "07:30": ["data/ip8_sinyal_latest.json", "IP-8 gunluk sektor ozeti"],
                         "15:40": ["data/v195_radar_latest.json", "V195 gunluk radar"] };

export function trTarih(zamanMs) {
  return new Date(zamanMs + 3 * 3600 * 1000).toISOString().slice(0, 10);
}

export async function tazelikUyari(env, zamanMs) {
  const d = new Date(zamanMs);
  const anahtar = `${String(d.getUTCHours()).padStart(2, "0")}:${String(d.getUTCMinutes()).padStart(2, "0")}`;
  const is = TAZELIK[anahtar];
  if (!is || d.getUTCDay() === 0 || d.getUTCDay() === 6 || !env.TELEGRAM_TOKEN || !env.TELEGRAM_CHAT) return null;
  const bugun = trTarih(zamanMs);
  const kv = `uyari:${is[0]}:${bugun}`;
  if (await env.OLAYLAR.get(kv)) return "zaten uyarildi";
  try {
    const r = await fetch(`https://api.github.com/repos/${OWNER}/${REPO}/contents/config/market_calendar.yml?ref=main`,
      { headers: { Authorization: `Bearer ${env.GITHUB_TOKEN}`, Accept: "application/vnd.github.raw", "User-Agent": "bist-veri-cloudflare" } });
    if (r.ok && (await r.text()).includes(bugun)) return "tatil";
  } catch (e) { /* takvim okunamazsa denetime devam */ }
  const m = await gh(env).oku(is[0]).catch(() => null);
  const son = m?.icerik?.son_kayit?.tarih || null;
  if (son === bugun) return "tamam";
  await env.OLAYLAR.put(kv, "1", { expirationTtl: 2 * 24 * 3600 });
  await fetch(`https://api.telegram.org/bot${env.TELEGRAM_TOKEN}/sendMessage`, {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ chat_id: env.TELEGRAM_CHAT, text: `VERI UYARISI | ${is[1]} bugun (${bugun}) gelmedi. Son kayit: ${son || "-"}.\n` +
      `TradingView alarmi aktif mi ve webhook adresi Cloudflare kopru adresi mi? (Pipedream kullanilmiyor.)` }),
  }).catch(() => null);
  return `uyari: son ${son}`;
}

// 09.12 (paket102, PN4): KV kuyrugu takilirsa (GitHub'a yazilamiyor) Telegram'a GUNDE BIR KEZ uyari. Disaridan adres/anahtar
// gerektirmez (GitHub Secret KOPRU_URL'nin yerine). Seans saatlerinde 30 dakikada bir (KV list kotasi: gunde ~51 islem).
export const KUYRUK_ESIK_DK = 20;
export async function kuyrukUyari(env, zamanMs) {
  const d = new Date(zamanMs);
  const h = d.getUTCHours(), m = d.getUTCMinutes(), g = d.getUTCDay();
  if (m % 30 !== 0 || h < 7 || h > 15 || g === 0 || g === 6 || !env.TELEGRAM_TOKEN || !env.TELEGRAM_CHAT) return null;
  const durum = await kuyrukDurumu(env, zamanMs);
  const bugun = trTarih(zamanMs);
  const adlar = { ev: "canli sinyal", gv: "golge sinyal", pg: "piyasa gunluk", tv: "kopru oz testi" };
  const out = [];
  for (const [k, v] of Object.entries(durum.kuyruk)) {
    if (v.en_eski_dk === null || v.en_eski_dk <= KUYRUK_ESIK_DK) continue;
    const kv = `uyari:kuyruk:${k}:${bugun}`;
    if (await env.OLAYLAR.get(kv)) continue;
    await env.OLAYLAR.put(kv, "1", { expirationTtl: 2 * 24 * 3600 });
    await fetch(`https://api.telegram.org/bot${env.TELEGRAM_TOKEN}/sendMessage`, {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ chat_id: env.TELEGRAM_CHAT, text: `HAT UYARISI | ${adlar[k]}: ${v.bekleyen} kayit kopruda bekliyor, ` +
        `en eskisi ${v.en_eski_dk} dk. Kayitlar kaybolmadi (KV'de 7 gun) ama GitHub'a yazilamiyor: GitHub belirteci/izni kontrol edilmeli.` }),
    }).catch(() => null);
    out.push(k);
  }
  return out;
}

// 29.12 (paket207): SEANS ICI SESSIZLIK. 25.12 14:00'te TradingView butun alarmlari durdurdu, 28.12'ye kadar fark edilmedi.
// Seansta (10:00-18:00 TR) 30 dakikada bir bakar: 2 saattir hicbir hisseden canli alarm gelmediyse Telegram'a uyari.
// Ayni kesinti icin bir kez uyarir. Depo okunamazsa ya da kayit kuyrukta bekliyorsa uyarmaz (kuyrukUyari'nin isi).
export const SESSIZLIK_ESIK_DK = 120;
export function sessizlikDk(zamanMs, sonIso) {
  const d = new Date(zamanMs);
  const acilis = Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate(), 7, 0);
  const son = Date.parse(sonIso || "");
  return Math.floor((zamanMs - Math.max(acilis, Number.isFinite(son) ? son : 0)) / 60000);
}
export async function sessizlikUyari(env, zamanMs) {
  const d = new Date(zamanMs);
  const dk = d.getUTCHours() * 60 + d.getUTCMinutes(), g = d.getUTCDay();
  if (dk % 30 !== 0 || dk < 9 * 60 || dk > 15 * 60 || g === 0 || g === 6 || !env.TELEGRAM_TOKEN || !env.TELEGRAM_CHAT) return null;
  const m = await gh(env).oku(PATH).catch(() => null);
  if (!m?.icerik) return "okunamadi";
  const son = (m.icerik.sinyal_gecmisi || []).map((k) => k.zaman_utc || "").sort().pop() || "";
  const sure = sessizlikDk(zamanMs, son);
  if (sure < SESSIZLIK_ESIK_DK) return "tamam";
  const bugun = trTarih(zamanMs);
  const kv = `uyari:sessiz:${bugun}:${son}`;
  if (await env.OLAYLAR.get(kv)) return "zaten uyarildi";
  try {
    const r = await fetch(`https://api.github.com/repos/${OWNER}/${REPO}/contents/config/market_calendar.yml?ref=main`,
      { headers: { Authorization: `Bearer ${env.GITHUB_TOKEN}`, Accept: "application/vnd.github.raw", "User-Agent": "bist-veri-cloudflare" } });
    if (r.ok && (await r.text()).includes(bugun)) return "tatil";
  } catch (e) { /* takvim okunamazsa denetime devam */ }
  if ((await env.OLAYLAR.list({ prefix: "ev:" })).keys.length) return "kuyrukta kayit var";
  const sonTr = son ? new Date(Date.parse(son) + 3 * 3600 * 1000).toISOString().slice(0, 16).replace("T", " ") : "-";
  const y = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_TOKEN}/sendMessage`, {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ chat_id: env.TELEGRAM_CHAT, text: `ALARM SESSIZLIGI | Seansta ${sure} dakikadir hicbir hisseden alarm gelmedi. ` +
      `Son alarm: ${sonTr} TR.\nTradingView > Alarmlar: "Durduruldu" yaziyor mu? Uyelik ve canli veri aboneligi etkin mi? ` +
      `(Yarim gun seansta bu uyariyi dikkate almayin.)` }),
  }).catch(() => null);
  if (!y?.ok) return "gonderilemedi";                                     // kilit yazilmaz; 30 dk sonra yeniden denenir
  await env.OLAYLAR.put(kv, "1", { expirationTtl: 2 * 24 * 3600 });
  return `uyari: ${sure} dk`;
}

export default {
  fetch: (request, env, ctx) => kabul(request, env, ctx),
  // iki aktarma birbirinden bagimsiz: biri hata verirse digeri yine calisir
  // aktarmalar ve zamanli tetik birbirinden bagimsiz: biri hata verirse digerleri yine calisir
  scheduled: (event, env, ctx) => ctx.waitUntil(Promise.allSettled([
    aktar(env), aktar(env, new Date(), "gv:", GOLGE_PATH, GOLGE_ARSIV), piyasaAktar(env), zamanliTetik(env, event.scheduledTime), etiketTazele(env, event.scheduledTime),
    tazelikUyari(env, event.scheduledTime), kuyrukUyari(env, event.scheduledTime), sessizlikUyari(env, event.scheduledTime),
    ozTest(env, event.scheduledTime), testAktar(env, event.scheduledTime)])),
};
