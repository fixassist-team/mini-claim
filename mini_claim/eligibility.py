"""Xét chi trả: cơ sở y tế bị loại, thời hạn, dịch vụ loại trừ, đồng chi trả, hạn mức năm."""
from __future__ import annotations

from decimal import Decimal

from mini_claim.claims import Claim, dedupe_items, total_cost
from mini_claim.money import apply_copay, round_vnd
from mini_claim.policy import Policy, is_within_coverage

EXCLUDED_FACILITIES = {"BV-X01", "PK-Z99"}


def is_excluded_facility(facility_id: str) -> bool:
    """Cơ sở y tế có nằm trong danh sách loại trừ không (không phân biệt hoa/thường, bỏ khoảng trắng)."""
    return "".join(facility_id.split()).upper() in EXCLUDED_FACILITIES


def compute_payout(claim: Claim, policy: Policy, used: Decimal = Decimal("0")) -> Decimal:
    """Số tiền bảo hiểm chi trả cho hồ sơ. `used`: phần hạn mức năm đã dùng trước hồ sơ này.

    1. Cơ sở y tế bị loại -> 0.
    2. Lấy dedupe_items(claim.items), giữ dòng có ngày dịch vụ trong thời hạn hợp đồng và mã dịch vụ không bị loại trừ.
    3. covered = total_cost(các dòng đó); after_copay = apply_copay(covered, policy.copay_percent).
    4. remaining = max(policy.annual_limit - used, 0).
    5. Trả round_vnd(min(after_copay, remaining)).
    """
    if is_excluded_facility(claim.facility_id):
        return Decimal("0")
    items = [
        it for it in dedupe_items(claim.items)
        if is_within_coverage(policy.start, policy.end, it.service_date)
        and not policy.is_service_excluded(it.code)
    ]
    covered = total_cost(items)
    after_copay = apply_copay(covered, policy.copay_percent)
    remaining = max(policy.annual_limit - used, Decimal("0"))
    return round_vnd(min(after_copay, remaining), unit=1)
