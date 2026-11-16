"""Hồ sơ bồi thường: dòng chi phí, chẩn đoán, tổng tiền, loại dòng trùng."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal

from mini_claim.money import parse_amount, round_vnd


@dataclass
class LineItem:
    code: str
    description: str
    amount: Decimal                # đơn giá
    service_date: date
    quantity: int = 1


@dataclass
class Claim:
    claim_id: str
    policy_id: str
    facility_id: str
    items: list[LineItem]
    diagnoses: list[str] = field(default_factory=list)


def _load_item(d: dict) -> LineItem:
    return LineItem(
        code=d["code"],
        description=d.get("description", ""),
        amount=parse_amount(d["amount"]),
        service_date=date.fromisoformat(d["service_date"]),
        quantity=int(d.get("quantity", 1)),
    )


def load_claim(d: dict) -> Claim:
    """Tạo Claim từ dict JSON: tiền qua parse_amount; thiếu diagnoses -> một list mới, rỗng."""
    return Claim(
        claim_id=d["claim_id"],
        policy_id=d["policy_id"],
        facility_id=d["facility_id"],
        items=[_load_item(it) for it in d.get("items", [])],
        diagnoses=list(d.get("diagnoses", [])),
    )


def add_diagnosis(claim: Claim, code: str) -> None:
    """Thêm mã chẩn đoán nếu chưa có, giữ thứ tự xuất hiện."""
    if code not in claim.diagnoses:
        claim.diagnoses.append(code)


def line_total(item: LineItem) -> Decimal:
    """Thành tiền một dòng: đơn giá x số lượng, làm tròn đến đồng."""
    return round_vnd(item.amount * item.quantity)


def total_cost(items: list[LineItem]) -> tuple[Decimal, int]:
    """Tổng thành tiền các dòng và số dòng: (total, n_items)."""
    return sum((line_total(it) for it in items), Decimal("0")), len(items)


def dedupe_items(items: list[LineItem]) -> list[LineItem]:
    """Bỏ dòng trùng HOÀN TOÀN (code, service_date, amount, quantity); giữ dòng đầu và thứ tự."""
    seen = set()
    out = []
    for it in items:
        key = (it.code, it.service_date, it.amount, it.quantity)
        if key not in seen:
            seen.add(key)
            out.append(it)
    return out
