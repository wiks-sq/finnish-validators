"""Finnish validators: Y-tunnus, viitenumero, IBAN FI, hetu, public holidays."""
import re
from datetime import date, timedelta

__version__ = "0.1.0"
__all__ = ["validate_y_tunnus", "validate_viitenumero", "generate_viitenumero",
           "validate_iban_fi", "validate_hetu", "holidays", "is_holiday", "is_business_day"]


def validate_y_tunnus(value) -> bool:
    m = re.fullmatch(r"(\d{7})-(\d)", str(value).strip())
    if not m:
        return False
    r = sum(w * int(c) for w, c in zip([7, 9, 10, 5, 8, 4, 2], m.group(1))) % 11
    if r == 1:
        return False
    return (0 if r == 0 else 11 - r) == int(m.group(2))


def _viite_check(base: str) -> int:
    s = sum(int(c) * (7, 3, 1)[i % 3] for i, c in enumerate(reversed(base)))
    return (10 - s % 10) % 10


def validate_viitenumero(value) -> bool:
    s = re.sub(r"\s+", "", str(value))
    return bool(re.fullmatch(r"\d{4,20}", s)) and _viite_check(s[:-1]) == int(s[-1])


def generate_viitenumero(base) -> str:
    s = re.sub(r"\s+", "", str(base))
    if not re.fullmatch(r"\d{3,19}", s):
        raise ValueError("base must be 3-19 digits")
    return s + str(_viite_check(s))


def validate_iban_fi(value) -> bool:
    s = re.sub(r"\s+", "", str(value)).upper()
    if not re.fullmatch(r"FI\d{16}", s):
        return False
    r = s[4:] + s[:4]
    return int("".join(str(int(c, 36)) for c in r)) % 97 == 1


def validate_hetu(value) -> bool:
    m = re.fullmatch(r"(\d{2})(\d{2})(\d{2})([+\-ABCDEFUVWXY])(\d{3})([0-9A-Y])", str(value).strip(), re.I)
    if not m:
        return False
    dd, mm, yy, sep, ind, chk = m.groups()
    sep = sep.upper()
    century = 1800 if sep == "+" else 2000 if sep in "ABCDEF" else 1900
    try:
        date(century + int(yy), int(mm), int(dd))
    except ValueError:
        return False
    return "0123456789ABCDEFHJKLMNPRSTUVWXY"[int(dd + mm + yy + ind) % 31] == chk.upper()


def _easter(y: int) -> date:
    a, b, c = y % 19, y // 100, y % 100
    d, e, f = b // 4, b % 4, (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = (h + l - 7 * m + 114) % 31 + 1
    return date(y, month, day)


def holidays(year: int):
    """Finnish public holidays: list of dicts {date, name, name_fi}, sorted."""
    e = _easter(year)
    j = date(year, 6, 20)
    juhannus = j + timedelta(days=(5 - j.weekday()) % 7)
    o = date(year, 10, 31)
    pyha = o + timedelta(days=(5 - o.weekday()) % 7)
    items = [
        (date(year, 1, 1), "New Year's Day", "Uudenvuodenpäivä"),
        (date(year, 1, 6), "Epiphany", "Loppiainen"),
        (e - timedelta(2), "Good Friday", "Pitkäperjantai"),
        (e, "Easter Sunday", "Pääsiäispäivä"),
        (e + timedelta(1), "Easter Monday", "Toinen pääsiäispäivä"),
        (date(year, 5, 1), "May Day", "Vappu"),
        (e + timedelta(39), "Ascension Day", "Helatorstai"),
        (e + timedelta(49), "Pentecost", "Helluntaipäivä"),
        (juhannus - timedelta(1), "Midsummer Eve", "Juhannusaatto"),
        (juhannus, "Midsummer Day", "Juhannuspäivä"),
        (pyha, "All Saints' Day", "Pyhäinpäivä"),
        (date(year, 12, 6), "Independence Day", "Itsenäisyyspäivä"),
        (date(year, 12, 24), "Christmas Eve", "Jouluaatto"),
        (date(year, 12, 25), "Christmas Day", "Joulupäivä"),
        (date(year, 12, 26), "St. Stephen's Day", "Tapaninpäivä"),
    ]
    return [{"date": d.isoformat(), "name": n, "name_fi": f} for d, n, f in sorted(items)]


def _d(v) -> date:
    return v if isinstance(v, date) else date.fromisoformat(v)


def is_holiday(value) -> bool:
    d = _d(value)
    return d.isoformat() in {h["date"] for h in holidays(d.year)}


def is_business_day(value) -> bool:
    d = _d(value)
    return d.weekday() < 5 and not is_holiday(d)
