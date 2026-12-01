"""Kopru sessizlik kontrolu (01.12.2026).

Son "TV sinyal:" commit'inden bu yana gecen sureyi DUVAR SAATI ile degil,
ISLEM GUNU SAATI ile olcer: hafta sonu ve config/market_calendar.yml'deki tam
gun tatiller sayilmaz. Boylece Cuma 18:11'deki son sinyalden Pazartesi 09:21'e
kadar gecen 63 saat, 15 islem-gunu saati olarak sayilir ve yanlis alarm cikmaz.

Kullanim: python3 kopru_sessizlik_kontrol.py [esik_saat]   (varsayilan 48)
Cikis kodu: 0 = normal, 1 = sessiz ya da hic sinyal yok.
"""
import datetime as dt
import re
import subprocess
import sys

TR = dt.timezone(dt.timedelta(hours=3))


def tatiller(yol="config/market_calendar.yml"):
    try:
        metin = open(yol, encoding="utf-8").read()
    except OSError:
        return set()
    return {m.group(1) for m in re.finditer(r'date:\s*"?(\d{4}-\d{2}-\d{2})', metin)}


def islem_gunu_mu(gun, tatil):
    return gun.weekday() < 5 and gun.isoformat() not in tatil


def islem_saati_farki(bas, son, tatil):
    """bas..son arasinda islem gunlerine (TR saatiyle) dusen sure, saat cinsinden."""
    bas, son = bas.astimezone(TR), son.astimezone(TR)
    toplam = dt.timedelta()
    imlec = bas
    while imlec < son:
        gun_sonu = dt.datetime.combine(imlec.date() + dt.timedelta(days=1), dt.time(0), TR)
        parca_son = min(gun_sonu, son)
        if islem_gunu_mu(imlec.date(), tatil):
            toplam += parca_son - imlec
        imlec = parca_son
    return toplam.total_seconds() / 3600


def main():
    esik = float(sys.argv[1]) if len(sys.argv) > 1 else 48.0
    cikti = subprocess.run(["git", "log", "--all", "--grep=^TV sinyal:", "-1", "--format=%ct"],
                           capture_output=True, text=True).stdout.strip()
    if not cikti:
        print("::error::Repo'da HIC 'TV sinyal:' commit'i bulunamadi - kopru hic calismamis olabilir.")
        return 1
    son_commit = dt.datetime.fromtimestamp(int(cikti), dt.timezone.utc)
    simdi = dt.datetime.now(dt.timezone.utc)
    duvar = (simdi - son_commit).total_seconds() / 3600
    islem = islem_saati_farki(son_commit, simdi, tatiller())
    okunakli = son_commit.strftime("%Y-%m-%d %H:%M UTC")
    print(f"Son TV sinyal commit'i: {okunakli} ({duvar:.0f} saat once; islem gunu saati {islem:.0f}, esik {esik:.0f})")
    if islem > esik:
        print(f"::error::KOPRU SESSIZ GORUNUYOR - son sinyal commit'i {okunakli}, islem gunu saati {islem:.0f} > esik {esik:.0f}. "
              "TradingView alarmlarini (ozellikle webhook checkbox'larini) kontrol et.")
        return 1
    print("Kopru normal calisiyor.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
