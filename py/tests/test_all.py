from finnish_validators import *

def test_ytunnus():
    assert validate_y_tunnus("0112038-9") and not validate_y_tunnus("0112038-8") and not validate_y_tunnus("x")

def test_viite():
    assert validate_viitenumero("12345 61") and not validate_viitenumero("1234562")
    assert generate_viitenumero("123456") == "1234561"

def test_iban():
    assert validate_iban_fi("FI21 1234 5600 0007 85")
    assert not validate_iban_fi("FI21 1234 5600 0007 86")
    assert not validate_iban_fi("DE89370400440532013000")

def test_hetu():
    assert validate_hetu("131052-308T") and not validate_hetu("131052-308U") and not validate_hetu("311152-308T")

def test_holidays():
    h = {x["name"]: x["date"] for x in holidays(2026)}
    assert h["Easter Sunday"] == "2026-04-05" and h["Ascension Day"] == "2026-05-14"
    assert h["Midsummer Eve"] == "2026-06-19" and h["All Saints' Day"] == "2026-10-31"
    assert {x["name"]: x["date"] for x in holidays(2027)}["Midsummer Day"] == "2027-06-26"
    assert is_holiday("2026-12-06") and not is_business_day("2026-12-06")
    assert is_business_day("2026-12-16") and not is_business_day("2026-12-19")
