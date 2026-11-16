from datetime import date
from decimal import Decimal

from mini_claim.claims import LineItem, add_diagnosis, dedupe_items, line_total, load_claim, total_cost

RAW = {"claim_id": "C1", "policy_id": "P1", "facility_id": "BV-A01", "diagnoses": ["J01"],
       "items": [{"code": "KB01", "description": "Khám bệnh", "amount": "300.000", "service_date": "2026-03-03"},
                 {"code": "XN02", "description": "Xét nghiệm máu", "amount": "1.250.000", "service_date": "2026-03-03"}]}


def test_load_claim():
    c = load_claim(RAW)
    assert c.claim_id == "C1" and c.facility_id == "BV-A01"
    assert [it.amount for it in c.items] == [Decimal("300000"), Decimal("1250000")]
    assert c.items[0].service_date == date(2026, 3, 3)
    assert c.items[0].quantity == 1


def test_line_total_single():
    assert line_total(LineItem("KB01", "Khám", Decimal("300000"), date(2026, 3, 3))) == Decimal("300000")


def test_total_cost():
    assert total_cost(load_claim(RAW).items) == (Decimal("1550000"), 2)
    assert total_cost([]) == (Decimal("0"), 0)


def test_dedupe_exact_duplicate():
    it = LineItem("KB01", "Khám", Decimal("300000"), date(2026, 3, 3))
    assert dedupe_items([it, LineItem("KB01", "Khám", Decimal("300000"), date(2026, 3, 3))]) == [it]


def test_add_diagnosis_keeps_order_no_duplicate():
    c = load_claim(RAW)
    add_diagnosis(c, "A00")
    add_diagnosis(c, "J01")
    assert c.diagnoses == ["J01", "A00"]
