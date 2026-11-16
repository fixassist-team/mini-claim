from decimal import Decimal

import pytest

from mini_claim.money import apply_copay, format_vnd, parse_amount, round_vnd


def test_parse_thousands():
    assert parse_amount("1.234.567") == Decimal("1234567")


def test_parse_suffix_and_spaces():
    assert parse_amount("500.000 đ") == Decimal("500000")
    assert parse_amount(" 2.000.000VND ") == Decimal("2000000")


def test_parse_invalid():
    with pytest.raises(ValueError):
        parse_amount("abc")


def test_round_vnd():
    assert round_vnd(Decimal("12344.4"), 1) == Decimal("12344")
    assert round_vnd(Decimal("12344.6"), 1) == Decimal("12345")
    assert round_vnd(Decimal("12344"), 1000) == Decimal("12000")


def test_apply_copay():
    assert apply_copay(Decimal("1000000"), Decimal("20")) == Decimal("800000")
    assert apply_copay(Decimal("1000000"), Decimal("0")) == Decimal("1000000")


def test_format_vnd():
    assert format_vnd(Decimal("1234567")) == "1.234.567 đ"
    assert format_vnd(Decimal("50")) == "50 đ"
    assert format_vnd(Decimal("12345678")) == "12.345.678 đ"
