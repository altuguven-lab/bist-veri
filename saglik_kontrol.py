"""
SAGLIK KONTROLU - Dead man's switch (v2.1)
Uc veri kanalinin canliligini denetler; ariza durumunda GitHub Issue acar
(Issue acilinca GitHub otomatik e-posta bildirimi gonderir).

Denetimler:
1. bist_quotes.json  : seans saatinde 30 dk'dan eskiyse ARIZA
2. haber_akisi.json  : 2 saatten eskiyse ARIZA (7/24 kanal)
3. tv_alerts_latest  : okunabilir/gecerli JSON mu; (29.12.2026, paket207) seansta 2 saat hic alarm yoksa ARIZA
4. kaynak_sagligi    : haber kaynagi 0 haber veriyorsa bilgi notu
5. (08.12.2026, paket89) Pipedream devre disi: kota denetimi kaldirildi. IP-8 / V195 gunluk kayitlari artik
   Cloudflare koprusunden gelir ve ISLEM GUNU takvimine gore denetlenir (beklenen kayit tarihi; 80 saatlik esik degil).
6. portfoy.json + islem_gunlugu.json : varlik + gecerli JSON + zorunlu
   alan denetimi (tazelik denetimi YOK - elle guncellenen dosyalar)
7. (11.11) kurum_kumesi.json 26 saat, alarm_karne.json 80 saat,
   viop_hisse_gunluk.json son bulten gunu 120 saatten eskiyse ARIZA

Ayni GUN ayni baslikta ACIK Issue varsa yenisi ACILMAZ (tekrar onleme).
GitHub Actions icinde GITHUB_TOKEN ve GITHUB_REPOSITORY ortam
degiskenleriyle calisir; yerelde token yoksa sadece rapor basar.
"""

import json
import os
import sys
import datetime
import urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY", "altuguven-lab/bist-veri")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

QUOTES_ESIK_DK = 40      # seans icinde fiyat dosyasi azami yasi
                         # (05.08: update.yml sikligi saatte 4->2'ye
                         # dusurulunce esik de 30->40 dk'ya genisletildi)
HABER_ESIK_SAAT = 2      # haber dosyasi azami yasi
# 08.12 (paket89): IP-8 kaydi her islem gunu 10:00 TR, V195 kaydi 18:11 TR gelir. Pay: 20 dk.
IP8_SAAT_UTC = (7, 20)
V195_SAAT_UTC = (15, 30)

SEANS_BAS, SEANS_SON = 7, 15   # UTC (10:00-18:00 TR)

# BIST tam gun kapali resmi tatiller (v2.1). Her yil basinda guncelle;
# yarim gunler (or. 28 Ekim ogleden sonra) listede DEGIL - gerekirse ekle.
# 06.08 DUZELTME: sabit-kodlanmis 4 tatilli liste (dini bayramlar
# EKSIKTI - Ramazan/Kurban) merkezi config/market_calendar.yml'e
# tasindi (piyasa_takvimi.py araciligiyla, BIST-ROS paketinden
# benimsenen parca). Dosya/fonksiyon bulunamazsa (henuz commit
# edilmemisse) ESKI 4 tatilli listeye SESSIZCE geri duser - script
# hicbir kosulda cokmez, en kotu ihtimalle eski (eksik) davranisa doner.
try:
    from piyasa_takvimi import tatil_gunleri_yukle
    TATIL_GUNLERI = {t.isoformat() for t in tatil_gunleri_yukle()}
except Exception as e:
    print(f"UYARI: merkezi takvim yuklenemedi ({e}), eski sabit listeye "
          "donuluyor", file=sys.stderr)
    TATIL_GUNLERI = {
        "2026-07-15",  # Demokrasi ve Milli Birlik Gunu
        "2026-08-30",  # Zafer Bayrami
        "2026-10-29",  # Cumhuriyet Bayrami
        "2027-01-01",  # Yilbasi
    }


try:                                                                   # 31.12 (paket220): yarim gunde ogleden sonra sessizlik ariza degildir
    from piyasa_takvimi import yarim_gunler
    YARIM_GUNLER = {t.isoformat() for t in yarim_gunler()}
except Exception:                                                      # noqa: BLE001
    YARIM_GUNLER = set()
YARIM_GUN_SON = 9            # UTC; 12:00 TR. Pay seansi 12:40 civarinda bitiyor, guvenli tarafta kalinir


def seans_son(gun):
    return YARIM_GUN_SON if gun in YARIM_GUNLER else SEANS_SON


GEREKLI_GOSTERGE = ("XU100", "USDTRY", "BRENT", "ONS_ALTIN", "SP500_VADELI", "ABD_10Y", "DOLAR_ENDEKSI")


def gosterge_arizasi(d, bugun, azami_is_gunu=2):
    """31.12 (paket220): Yahoo 30.12 aksamindan itibaren butun vadeli kodlarini (=F) bos dondurdu; petrol ve altin esikleri
    sessizce 'veri yok' oldu. Gerekli bir gostergenin son degeri azami_is_gunu'nden eskiyse ariza."""
    eski = []
    for ad in GEREKLI_GOSTERGE:
        gs = ((d.get("gostergeler") or {}).get(ad) or {}).get("gun_sonlari") or (d.get("gun_sonlari_yedek") or {}).get(ad) or {}
        son = max(gs, default=None)
        g, n = bugun, 0
        while son and g.isoformat() > son:
            n += g.weekday() < 5 and g.isoformat() not in TATIL_GUNLERI
            g -= datetime.timedelta(days=1)
        if not son or n > azami_is_gunu:
            eski.append(f"{ad} (son {son or 'yok'})")
    if not eski:
        return None
    return ("SAGLIK: KURESEL GOSTERGE", "Guncellenmeyen gosterge: " + ", ".join(eski) +
            ". data/endeks_intraday.json 'eksik' alanina ve update.yml gunlugune bakin; senaryo esikleri bu serilerle korlesir.")


def beklenen_tarih(simdi, saat_utc, tatiller):
    """08.12 (paket89): gunluk kaydin bu an itibariyla OLMASI GEREKEN en son tarihi (islem gunu takvimi).
    Bugun islem gunu ve saat_utc gecildiyse bugun; degilse bir onceki islem gunu."""
    g = simdi.date()
    gecti = (simdi.hour, simdi.minute) >= saat_utc
    if not (g.weekday() < 5 and g.isoformat() not in tatiller and gecti):
        g -= datetime.timedelta(days=1)
        while g.weekday() >= 5 or g.isoformat() in tatiller:
            g -= datetime.timedelta(days=1)
    return g.isoformat()


def simdi_utc():
    return datetime.datetime.now(datetime.timezone.utc)


SESSIZLIK_ESIK_DK = 120


def sessizlik_dk(simdi, son_iso):
    """29.12 (paket207): seansta son canli alarmdan (ya da 10:00 TR acilistan) bu yana gecen dakika. Seans sonrasi calismada
    18:00 TR esas alinir. Islem gunu degilse ya da acilistan once None."""
    g = simdi.replace(second=0, microsecond=0)
    if simdi.weekday() >= 5 or simdi.strftime("%Y-%m-%d") in TATIL_GUNLERI:
        return None
    acilis, kapanis = g.replace(hour=SEANS_BAS, minute=0), g.replace(hour=seans_son(simdi.strftime("%Y-%m-%d")), minute=0)
    if simdi < acilis:
        return None
    try:
        son = datetime.datetime.fromisoformat(str(son_iso).replace("Z", "+00:00"))
    except ValueError:
        son = acilis
    return max(0, int((min(simdi, kapanis) - max(son, acilis)).total_seconds() // 60))


def oku(yol):
    try:
        with open(yol, encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        return {"_okuma_hatasi": str(e)}


def yas_dakika(iso_zaman):
    try:
        t = datetime.datetime.fromisoformat(str(iso_zaman).replace("Z", "+00:00"))
        if t.tzinfo is None:
            t = t.replace(tzinfo=datetime.timezone.utc)
        return (simdi_utc() - t).total_seconds() / 60
    except Exception:
        return None


def seans_acik_mi():
    s = simdi_utc()
    if s.strftime("%Y-%m-%d") in TATIL_GUNLERI:
        return False
    return s.weekday() < 5 and SEANS_BAS <= s.hour < seans_son(s.strftime("%Y-%m-%d"))


def github_api(yol, method="GET", veri=None):
    if not TOKEN:
        return None
    req = urllib.request.Request(
        f"https://api.github.com{yol}",
        method=method,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "bist-saglik",
        },
        data=json.dumps(veri).encode() if veri else None,
    )
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except Exception as e:
        print(f"UYARI: GitHub API {yol} -> {e}", file=sys.stderr)
        return None


def acik_issue_var_mi(baslik_on_eki):
    sonuc = github_api(f"/repos/{REPO}/issues?state=open&labels=saglik&per_page=50")
    if not sonuc:
        return False
    return any(i.get("title", "").startswith(baslik_on_eki) for i in sonuc)


def issue_ac(baslik, govde):
    # 11.11 (Denetim 1.2): tekrar onleme artik AYNI GUN ile sinirli (tam baslik = kanal + tarih).
    # Eski kural kanal on ekine bakiyordu; 31.08'de acilip kapatilmayan iki kayit, FIYAT ve HABER
    # kanallarinda sonraki TUM ariza kayitlarini engelliyordu (izleyici fiilen sessizdi).
    if acik_issue_var_mi(baslik):
        print(f"Atlandi (acik issue var): {baslik}")
        return False
    r = github_api(f"/repos/{REPO}/issues", "POST",
                   {"title": baslik, "body": govde, "labels": ["saglik"]})
    print(f"ISSUE ACILDI: {baslik}" if r else f"ISSUE ACILAMADI: {baslik}")
    return bool(r)


def sessizlik_ariza(a):
    """(baslik, aciklama) ya da None. a: tv_alerts_latest.json icerigi."""
    # 18:11'deki gunluk ozet, ogleden sonraki kesintiyi gizlemesin diye sayilmaz.
    zaman = [k.get("zaman_utc") or "" for k in a.get("sinyal_gecmisi", []) if k.get("sinyal") != "GUNLUK_OZET"]
    sure = sessizlik_dk(simdi_utc(), max(zaman, default=""))
    if sure is None or sure < SESSIZLIK_ESIK_DK:
        return None
    return ("SAGLIK: ALARM SESSIZLIGI",
            f"Seansta {sure} dakika hicbir hisseden canli alarm gelmedi (esik {SESSIZLIK_ESIK_DK} dk). Son alarm: {max(zaman, default='-')} (UTC). "
            "TradingView > Alarmlar: 'Durduruldu' yaziyor mu? Uyelik ve canli veri aboneligi etkin mi? "
            "Yarim gun seansta dikkate almayin.")


def yalniz_sessizlik():
    """29.12 (paket208): update.yml seansta 30 dakikada bir cagirir (python saglik_kontrol.py sessizlik). Kayit YENI acildiysa 1 doner:
    is kirmizi biter, GitHub hem kayit hem basarisiz is e-postasi gonderir. Ayni gun tekrar etmez. Dosya okunamazsa susar
    (tam saglik kontrolunun isi)."""
    a = oku("data/tv_alerts_latest.json")
    ariza = None if "_okuma_hatasi" in a else sessizlik_ariza(a)
    if not ariza:
        print("Alarm sessizligi yok")
        return 0
    return int(issue_ac(f"{ariza[0]} - {simdi_utc().strftime('%d.%m.%Y')}", ariza[1] + "\n\nRunbook: FELAKET_RUNBOOK.md"))


def main():
    arizalar = []
    bilgiler = []
    bugun = simdi_utc().strftime("%Y-%m-%d %H:%M UTC")

    # 1) Fiyat kanali
    q = oku("data/bist_quotes.json")
    if "_okuma_hatasi" in q:
        arizalar.append(("SAGLIK: FIYAT kanali", f"bist_quotes.json okunamadi: {q['_okuma_hatasi']}"))
    elif seans_acik_mi():
        yas = yas_dakika(q.get("guncelleme_zamani_utc"))
        if yas is None or yas > QUOTES_ESIK_DK:
            arizalar.append(("SAGLIK: FIYAT kanali",
                             f"bist_quotes.json seans icinde {yas and round(yas)} dk'dir guncellenmiyor (esik {QUOTES_ESIK_DK} dk)."))
        if q.get("basarili_cekim", 30) < 25:
            bilgiler.append(f"Fiyat: {q.get('basarili_cekim')}/30 sembol cekilebildi - dusuk.")

    # 1b) 31.12 (paket220): kuresel gostergeler ve gelecek yilin tatil takvimi
    e = oku("data/endeks_intraday.json")
    ga = None if "_okuma_hatasi" in e else gosterge_arizasi(e, simdi_utc().date())
    if ga:
        arizalar.append(ga)
    try:
        from piyasa_takvimi import takvim_eksik_mi, tatil_gunleri_yukle as _tgy
        eksik_yil = takvim_eksik_mi(simdi_utc().date(), _tgy())
        if eksik_yil:
            arizalar.append(("SAGLIK: TATIL TAKVIMI", f"config/market_calendar.yml {eksik_yil} yilinin tatillerini icermiyor. "
                             "Kaynak: borsaistanbul.com/resmi-tatil-gunleri"))
    except Exception as ex:                                            # noqa: BLE001
        bilgiler.append(f"Tatil takvimi okunamadi: {ex}")

    # 2) Haber kanali
    h = oku("data/haber_akisi.json")
    if "_okuma_hatasi" in h:
        arizalar.append(("SAGLIK: HABER kanali", f"haber_akisi.json okunamadi: {h['_okuma_hatasi']}"))
    else:
        yas = yas_dakika(h.get("guncelleme_zamani_utc"))
        if yas is None or yas > HABER_ESIK_SAAT * 60:
            arizalar.append(("SAGLIK: HABER kanali",
                             f"haber_akisi.json {yas and round(yas)} dk'dir guncellenmiyor (esik {HABER_ESIK_SAAT} saat)."))
        saglik = h.get("kaynak_sagligi", {})
        oluler = [k for k, v in saglik.items() if v == 0 and not k.startswith("GN:")]
        if oluler:
            bilgiler.append("Sifir haber veren ana kaynaklar: " + ", ".join(oluler))

    # 3) Sinyal kanali (yapisal denetim)
    a = oku("data/tv_alerts_latest.json")
    if "_okuma_hatasi" in a:
        arizalar.append(("SAGLIK: SINYAL kanali", f"tv_alerts_latest.json okunamadi: {a['_okuma_hatasi']}"))
    else:
        # 08.12 (paket89): Pipedream kota denetimi kaldirildi (kopru Cloudflare)
        # 29.12 (paket207/208): seans ici sessizlik
        ariza = sessizlik_ariza(a)
        if ariza:
            arizalar.append(ariza)

    # 4) Portfoy ve islem gunlugu (K2): varlik + gecerlilik + zorunlu alanlar
    # 24.08 DUZELTME: islem_gunlugu.json 20.08'de olay-tabanli semaya
    # (v4, C2 karari) gecti - "islemler" yerine "olaylar". portfoy.json
    # alan adi baslangic_sermaye_tl KORUNDU (RISK_KURALLARI.md Bolum 7
    # denetim sozlesmesi) - portfoy_turet.py o adla yaziyor, anlami
    # "getiri olcum tabani"dir, muhasebe kimligi degildir (bkz.
    # portfoy.json._baslangic_sermaye_notu).
    dosya_kurallari = [
        ("data/portfoy.json", "PORTFOY",
         [("acik_pozisyonlar", list), ("baslangic_sermaye_tl", (int, float)),
          ("nakit_tl", (int, float))]),
        ("data/islem_gunlugu.json", "ISLEM GUNLUGU",
         [("olaylar", list)]),
    ]
    for yol, kanal, alanlar in dosya_kurallari:
        d = oku(yol)
        if "_okuma_hatasi" in d:
            arizalar.append((f"SAGLIK: {kanal} dosyasi",
                             f"{yol} okunamadi veya gecersiz JSON: {d['_okuma_hatasi']}\n"
                             f"Risk denetimi bu dosya olmadan kosulamaz."))
            continue
        eksik = [ad for ad, tip in alanlar
                 if ad not in d or not isinstance(d.get(ad), tip)]
        if eksik:
            arizalar.append((f"SAGLIK: {kanal} semasi",
                             f"{yol} icinde eksik/yanlis tipte alan: {', '.join(eksik)} "
                             f"(sema v2 sozlesmesi - RISK_KURALLARI.md Bolum 7)."))

    # 5) 11.11 (Denetim 1.2) EK KANALLAR: tazelik denetimi (hafta ici, tatil disi)
    simdi = simdi_utc()
    if simdi.weekday() < 5 and simdi.strftime("%Y-%m-%d") not in TATIL_GUNLERI:
        ek_kanallar = [
            # (dosya, kanal adi, zaman alani ya da None=gunler anahtari, esik saat, aciklama)
            ("data/kurum_kumesi.json", "KAP ARSIV / KURUM KUMESI", "uretim_utc", 26,
             "veri_arsivi_haber.yml calismiyor olabilir (KAP arsivi + kurum kumesi dedektoru)."),
            ("data/alarm_karne.json", "ALARM KARNESI", "uretim_utc", 80, "alarm_karne.yml calismiyor olabilir."),
            ("data/viop_hisse_gunluk.json", "VIOP", None, 120, "viop_hisse.yml yeni bulten ekleyemiyor olabilir."),
        ]
        # 12.11 (Denetim 2.6/2.7): IP-8 ve V195 gunluk kayitlari. IP-8 kaydi iki ay boyunca hic gelmedi ve
        # arsiv is akisi yesil kaldigi icin fark edilmedi. Kurulum payi: 17.11.2026'dan once denetlenmez.
        # 08.12 (paket89): 80 saatlik esik yerine islem gunu takvimi: beklenen son kayit tarihi gecmisse ARIZA.
        for yol, kanal, saat in (("data/ip8_sinyal_latest.json", "IP-8 GUNLUK OZET", IP8_SAAT_UTC),
                                 ("data/v195_radar_latest.json", "V195 GUNLUK RADAR", V195_SAAT_UTC)):
            d = oku(yol)
            son = ((d.get("son_kayit") or {}).get("tarih")) if "_okuma_hatasi" not in d else None
            bek = beklenen_tarih(simdi, saat, TATIL_GUNLERI)
            if not son or son < bek:
                arizalar.append((f"SAGLIK: {kanal} kanali",
                                 f"{yol} son kayit {son or '-'}; beklenen {bek}. Kayit Cloudflare koprusunden gelir: TradingView "
                                 f"alarminin webhook adresi kopru adresi mi, alarm aktif mi, kopru loglarinda 4xx/5xx var mi? "
                                 f"(Pipedream 08.12.2026'dan beri kullanilmiyor.)"))
        # 18.11: kurum taramasi (SPK/Takasbank/TSPB/BIST + KAP kurum bildirimleri). Kurulum payi 20.11.
        if simdi.strftime("%Y-%m-%d") >= "2026-11-20":
            ek_kanallar.append(("data/kurum_taramasi.json", "KURUM TARAMASI", "uretim_utc", 26,
                                "kurum_taramasi.yml calismiyor olabilir; brifingin kurum taramasi adimi kanitsiz kalir."))
            kt = oku("data/kurum_taramasi.json")
            if "_okuma_hatasi" not in kt:
                kotu = [k.get("kaynak") for k in kt.get("kaynaklar", []) if k.get("durum") in ("ERISILEMEDI", "KAYIT_BULUNAMADI")]
                bayat = [f"{k.get('kaynak')} ({k.get('en_son_kayit')})" for k in kt.get("kaynaklar", []) if k.get("durum") == "BAYAT"]
                if bayat:
                    bilgiler.append(f"KURUM TARAMASI: bayat kaynak {', '.join(bayat)} - sayfa adresi degismis olabilir")
                try:                                                   # 21.12 (paket184): KAP erisimi kapaliyken (17.12 karari)
                    import kap_erisim                                  # arsivin durmasi beklenen durumdur, ariza sayilmaz
                    kap_kapali = kap_erisim.kapali()
                except Exception:                                      # noqa: BLE001
                    kap_kapali = False
                if kap_kapali and (kt.get("kap") or {}).get("arsiv_durum") not in (None, "OK"):
                    bilgiler.append("KURUM TARAMASI: KAP arsivi 17.12'den beri durgun (config/kap_erisim.yml KAPALI; beklenen durum)")
                if len(kotu) >= 2 or (not kap_kapali and (kt.get("kap") or {}).get("arsiv_durum") not in (None, "OK")):
                    arizalar.append(("SAGLIK: KURUM TARAMASI kaynaklari",
                                     f"Erisilemeyen/ayristirilamayan kaynak: {', '.join(kotu) or '-'}; "
                                     f"KAP arsivi: {(kt.get('kap') or {}).get('arsiv_durum')}. "
                                     "Brifing bu kaynaklar icin 'kontrol edilemedi' yazar. Kayit: data/kurum_taramasi.md"))
        for yol, kanal, alan, esik_saat, aciklama in ek_kanallar:
            d = oku(yol)
            if "_okuma_hatasi" in d:
                arizalar.append((f"SAGLIK: {kanal} kanali", f"{yol} okunamadi: {d['_okuma_hatasi']}"))
                continue
            if alan:
                yas = yas_dakika(d.get(alan))
            else:
                gunler = sorted(d.get("gunler", {}))
                yas = yas_dakika(gunler[-1] + "T15:15:00+00:00") if gunler else None
            if yas is None or yas > esik_saat * 60:
                arizalar.append((f"SAGLIK: {kanal} kanali",
                                 f"{yol} {yas and round(yas / 60)} saattir guncellenmiyor (esik {esik_saat} saat). {aciklama}"))

    # Raporla / Issue ac
    print(f"Saglik kontrolu {bugun} | ariza: {len(arizalar)} | bilgi: {len(bilgiler)}")
    for b in bilgiler:
        print("BILGI:", b)
    for baslik, detay in arizalar:
        tam_baslik = f"{baslik} - {simdi_utc().strftime('%d.%m.%Y')}"
        issue_ac(tam_baslik, detay + f"\n\nKontrol zamani: {bugun}\nRunbook: FELAKET_RUNBOOK.md")

    # Ariza varsa job'i kirmizi bitir ki Actions listesinde de gorunsun
    sys.exit(1 if arizalar else 0)


if __name__ == "__main__":
    if sys.argv[1:] == ["sessizlik"]:
        sys.exit(yalniz_sessizlik())
    main()
