from mini_claim.eligibility import is_facility_excluded


def test_excluded_facility():
    assert is_facility_excluded("BV-X01") is True
    assert is_facility_excluded("PK-Z99") is True


def test_excluded_facility_normalized():
    assert is_facility_excluded(" bv-x01 ") is True


def test_not_excluded_facility():
    assert is_facility_excluded("BV-A01") is False
