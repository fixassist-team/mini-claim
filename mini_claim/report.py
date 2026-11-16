"""Báo cáo tóm tắt hồ sơ."""
from __future__ import annotations

from decimal import Decimal

from mini_claim.claims import Claim, total_cost
from mini_claim.eligibility import compute_payout
from mini_claim.eligibility import is_excluded_facility as excluded
from mini_claim.money import format_vnd
from mini_claim.policy import Policy


def summarize(claim: Claim, policy: Policy, used: Decimal = Decimal("0")) -> dict:
    """Tóm tắt hồ sơ: mã hồ sơ, tổng chi phí, số tiền chi trả (đã định dạng), cơ sở có bị loại không."""
    total, _ = total_cost(claim.items)
    return {
        "claim_id": claim.claim_id,
        "total": format_vnd(total),
        "payout": format_vnd(compute_payout(claim, policy, used)),
        "excluded_facility": excluded(claim.facility_id),
    }
