from datetime import date
from decimal import Decimal

from mini_claim.policy import Policy, is_within_coverage, load_policy

START, END = date(2026, 1, 1), date(2026, 12, 31)


def make_policy(**kw):
    d = dict(policy_id="P1", holder="Nguyễn Văn A", start=START, end=END,
             annual_limit=Decimal("10000000"), copay_percent=Decimal("20"))
    d.update(kw)
    return Policy(**d)


def test_within_coverage_middle():
    assert is_within_coverage(START, END, date(2026, 6, 15)) is True


def test_outside_coverage():
    assert is_within_coverage(START, END, date(2025, 12, 31)) is False
    assert is_within_coverage(START, END, date(2027, 1, 1)) is False


def test_policy_covers():
    assert make_policy().covers(date(2026, 3, 10)) is True
    assert make_policy().covers(date(2027, 3, 10)) is False


def test_load_policy():
    p = load_policy({"policy_id": "P1", "holder": "A", "start": "2026-01-01", "end": "2026-12-31",
                     "annual_limit": "10.000.000", "copay_percent": "20", "excluded_services": ["XN01"]})
    assert p.start == START and p.end == END
    assert p.annual_limit == Decimal("10000000")
    assert p.copay_percent == Decimal("20")
    assert p.excluded_services == ["XN01"]


def test_service_excluded_exact_code():
    p = make_policy(excluded_services=["XN01"])
    assert p.is_service_excluded("XN01") is True
    assert p.is_service_excluded("KB01") is False
