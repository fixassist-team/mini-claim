from mini_claim.eligibility import is_excluded_facility


def test_excluded_facility():
    assert is_excluded_facility("BV-X01") is True
    assert is_excluded_facility("PK-Z99") is True


def test_excluded_facility_normalized():
    assert is_excluded_facility(" bv-x01 ") is True


def test_not_excluded_facility():
    assert is_excluded_facility("BV-A01") is False
