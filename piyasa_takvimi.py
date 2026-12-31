"""
PIYASA_TAKVIMI (06.08.2026) - BIST-ROS paketinden benimsenen ikinci parca
config/market_calendar.yml'i okuyup "bu tarih BIST tatili mi" sorusuna
cevap verir. Henuz HICBIR script'e BAGLANMADI (izole, test edilmis bir
parca) - kurulun "parca parca, once izole test" disipliniyle uyumlu.

31.12.2026 (paket220): yarim gunler half_days alaninda (yarim_gunler()).
"""
import datetime
import yaml


def tatil_gunleri_yukle(yol="config/market_calendar.yml"):
    """YAML'daki tum tam-gun tatillerini bir set olarak dondurur."""
    with open(yol, encoding="utf-8") as f:
        veri = yaml.safe_load(f)
    return {datetime.date.fromisoformat(h["date"]) for h in veri.get("full_day_holidays", [])}


def yarim_gunler(yol="config/market_calendar.yml"):
    """31.12 (paket220): ogleye kadar islem goren gunler."""
    with open(yol, encoding="utf-8") as f:
        veri = yaml.safe_load(f) or {}
    return {datetime.date.fromisoformat(h["gun"]) for h in veri.get("half_days") or []}


def takvim_eksik_mi(bugun, tatiller, min_gun=8):
    """1 Aralik'tan sonra gelecek yilin tatilleri girilmemisse True (bu yilin listesi her zaman denetlenir)."""
    yillar = [bugun.year] + ([bugun.year + 1] if bugun.month == 12 and bugun.day >= 15 else [])
    return [y for y in yillar if sum(t.year == y for t in tatiller) < min_gun]


def bugun_tatil_mi(tarih, tatil_seti):
    """tarih: datetime.date. Hafta sonu VEYA tam-gun resmi tatil ise True."""
    if tarih.weekday() >= 5:  # 5=Cumartesi, 6=Pazar
        return True
    return tarih in tatil_seti
