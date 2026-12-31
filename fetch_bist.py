"""
BIST verisini Yahoo Finance uzerinden ceker ve data/bist_quotes.json dosyasina yazar.
GitHub Actions tarafindan periyodik olarak calistirilir (bkz. .github/workflows/update.yml).

NOT: Yahoo Finance BIST verisi genelde birkac dakika gecikmelidir, gercek anlik
(tick-by-tick) veri DEGILDIR. Gercek anlik veri icin lisansli bir veri saglayicisi
(Matriks, Foreks, araci kurum API'si) gerekir.
"""

import yfinance as yf
import json
from json_atomik_yaz import atomik_json_yaz
import datetime
import sys

# v3 (16.07.2026 ogleden sonra): 15dk intraday ucu bosalirsa GUNLUK uca
# dusen yedek mod eklendi (16.07 vakasi: ayni ortamda gunluk uc calisirken
# 15m ucu 0/30 dondu - kirilan yfinance degil Yahoo intraday ucuydu).
# Kayitlarda "kaynak_tip": "15m" | "gunluk-yedek" alani eklendi.
# v2 (16.07.2026): (a) BIST tatil gunlerinde cekim yapilmaz (bos veri
# uretmemek icin), (b) BOS SONUC KORUMASI - hic sembol cekilemezse mevcut
# dosyalarin UZERINE YAZILMAZ (15.07 vakasi: tatil kosusu 0/30 donup
# Pazartesi kapanis setini sildi). Liste saglik_kontrol.py ile es tutulur.
# 31.12 (paket220): sabit liste 2027'de yalniz 1 Ocak'i biliyordu; merkezi takvim (config/market_calendar.yml) kullanilir.
try:
    from piyasa_takvimi import tatil_gunleri_yukle
    TATIL_GUNLERI = {t.isoformat() for t in tatil_gunleri_yukle()}
except Exception as e:                                                 # noqa: BLE001
    print(f"UYARI: merkezi takvim okunamadi ({e}); tatil denetimi yapilmiyor", file=sys.stderr)
    TATIL_GUNLERI = set()

# 20.08 DUZELTME (C3, mimari inceleme): evren ARTIK BURADA TASINMIYOR.
# config/universe.yml TEK OTORITE - fetch_news.py da AYNI dosyayi okur.
# Sessiz dusme YOK: dosya eksikse universe.yukle_evren() hata verir.
# Yahoo Finance'de BIST hisseleri ".IS" sonekiyle yazilir (AKBNK -> AKBNK.IS).
from universe import yukle_evren
BIST_SEMBOLLER, ESKI_KOD_YEDEK = yukle_evren()


def fetch_one(sembol):
    """Tek sembolun verisini ceker. v3: once 15dk gun ici denenir; Yahoo
    intraday ucu bos/ariza donerse GUNLUK uca duser (son fiyat + gun OHLC
    gunlukten gelir, 15dk serisi o kosuda bos kalir). Hata olursa None doner
    (script tamamini durdurmaz, tek sembolu atlar)."""
    denenecekler = [sembol] + ([ESKI_KOD_YEDEK[sembol]] if sembol in ESKI_KOD_YEDEK else [])
    for kod in denenecekler:
        ticker_id = f"{kod}.IS"
        try:
            t = yf.Ticker(ticker_id)
            # 1) Tercih: 15dk gun ici
            hist, kaynak_tip = None, "15m"
            try:
                h15 = t.history(period="1d", interval="15m")
                if not h15.empty:
                    hist = h15
            except Exception as e:
                print(f"UYARI: {sembol} 15m ucu hata verdi ({e}), gunluge dusuluyor",
                      file=sys.stderr)
            # 2) Yedek: gunluk uc (son 5 gun, en taze satir)
            if hist is None:
                hg = t.history(period="5d", interval="1d")
                if hg.empty:
                    print(f"UYARI: {sembol} icin {ticker_id} iki ucta da bos",
                          file=sys.stderr)
                    continue
                hist, kaynak_tip = hg, "gunluk-yedek"
            son = hist.iloc[-1]
            seri = []
            if kaynak_tip == "15m":
                seri = [
                    {"t": str(ix), "a": round(float(r["Open"]), 4), "y": round(float(r["High"]), 4),
                     "d": round(float(r["Low"]), 4), "k": round(float(r["Close"]), 4), "h": int(r["Volume"])}
                    for ix, r in hist.iterrows()
                ]
            return {
                "_gun_ici_seri": seri,
                "sembol": sembol,
                "son_fiyat": round(float(son["Close"]), 4),
                "acilis": round(float(son["Open"]), 4),
                "yuksek": round(float(son["High"]), 4),
                "dusuk": round(float(son["Low"]), 4),
                "hacim": int(son["Volume"]),
                "bar_zamani": str(hist.index[-1]),
                "veri_kodu": kod,
                "kaynak_tip": kaynak_tip,
            }
        except Exception as e:
            print(f"HATA: {sembol} ({ticker_id}) cekilemedi -> {e}", file=sys.stderr)
    return None


def aday_ek_semboller(evren, kok="data/aday_tablosu/gunluk"):
    """21.12 (paket190): son aday tablosu kaydindaki ARASTIR + IZLE (en fazla 12), evren disindakiler."""
    import glob
    import json
    try:
        son = sorted(glob.glob(f"{kok}/*.json"))[-1]
        d = json.load(open(son, encoding="utf-8"))
    except Exception:                                                  # noqa: BLE001
        return []
    out = []
    for k in (d.get("arastir") or []) + (d.get("izle") or []):
        if k not in evren and k not in out:
            out.append(k)
    return out[:12]


def main():
    bugun = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).strftime("%Y-%m-%d")
    if bugun in TATIL_GUNLERI:
        print(f"BIST tatili ({bugun}) - cekim atlandi, dosyalara dokunulmadi.")
        return

    sonuclar = []
    gun_ici = {}
    for sembol in BIST_SEMBOLLER:
        veri = fetch_one(sembol)
        if veri is not None:
            gun_ici[sembol] = veri.pop("_gun_ici_seri", [])
            sonuclar.append(veri)

    # 21.12 (paket190, C1): gunun aday tablosundaki ARASTIR/IZLE hisseleri evren disindaysa yalniz gun ici seriye eklenir
    # (bist_quotes.json evreni degismez). Boylece kapsam disi adaylarin gun ici hareketi de olculur.
    aday_ek = aday_ek_semboller(set(BIST_SEMBOLLER))
    for sembol in aday_ek:
        veri = fetch_one(sembol)
        if veri is not None:
            gun_ici[sembol] = veri.pop("_gun_ici_seri", [])

    if not sonuclar:
        # BOS SONUC KORUMASI: son saglam veri setini ezme, kosuyu kirmizi bitir
        # (saglik_kontrol seans icinde bayatlamayi zaten yakalar).
        print("HATA: 0 sembol cekildi - mevcut dosyalar KORUNDU, yazilmadi.",
              file=sys.stderr)
        sys.exit(1)

    cikti = {
        "guncelleme_zamani_utc": datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).isoformat() + "Z",
        "kaynak": "Yahoo Finance (yfinance) - birkac dakika gecikmeli, ANLIK DEGIL",
        "toplam_sembol": len(BIST_SEMBOLLER),
        "basarili_cekim": len(sonuclar),
        "veriler": sonuclar,
    }

    # 20.08 DUZELTME (mimari inceleme bulgu 3): atomik yazima gecirildi -
    # kesinti anindaki yazma, YARIM dosya yerine ESKI saglam hali biraktirir.
    atomik_json_yaz("data/bist_quotes.json", cikti)

    # Gun ici 15dk serisi (Claude'un gun ici analizi icin; her kosumda yeniden yazilir)
    atomik_json_yaz("data/bist_intraday.json", {
        "guncelleme_zamani_utc": cikti["guncelleme_zamani_utc"],
        "aciklama": "Bugunun 15dk barlari. a=acilis y=yuksek d=dusuk k=kapanis h=hacim",
        "aday_ek": [k for k in aday_ek if k in gun_ici],
        "seriler": gun_ici,
    })

    print(f"Tamamlandi: {len(sonuclar)}/{len(BIST_SEMBOLLER)} sembol basariyla cekildi.")


if __name__ == "__main__":
    main()
