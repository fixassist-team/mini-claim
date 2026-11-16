"""Hợp đồng bảo hiểm: thời hạn hiệu lực, hạn mức năm, đồng chi trả, dịch vụ loại trừ."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal

from mini_claim.money import parse_amount


def _norm_code(code: str) -> str:
    return "".join(code.split()).upper()


def is_within_coverage(start: date, end: date, service_date: date) -> bool:
    """Ngày dịch vụ nằm trong thời hạn hợp đồng: start <= service_date <= end (tính cả hai đầu)."""
    return start <= service_date <= end


@dataclass
class Policy:
    policy_id: str
    holder: str
    start: date
    end: date
    annual_limit: Decimal          # hạn mức năm
    copay_percent: Decimal         # % đồng chi trả, vd Decimal("20")
    excluded_services: list[str] = field(default_factory=list)

    def covers(self, service_date: date) -> bool:
        """Hợp đồng có hiệu lực vào ngày service_date không."""
        return is_within_coverage(self.start, self.end, service_date)

    def is_service_excluded(self, code: str) -> bool:
        """Mã dịch vụ có bị loại trừ không (không phân biệt hoa/thường, bỏ khoảng trắng)."""
        key = _norm_code(code)
        return any(_norm_code(c) == key for c in self.excluded_services)


def load_policy(d: dict) -> Policy:
    """Tạo Policy từ dict JSON: ngày dạng ISO, tiền qua parse_amount, thiếu excluded_services -> []."""
    return Policy(
        policy_id=d["policy_id"],
        holder=d["holder"],
        start=date.fromisoformat(d["start"]),
        end=date.fromisoformat(d["end"]),
        annual_limit=parse_amount(d["annual_limit"]),
        copay_percent=Decimal(str(d.get("copay_percent", "0"))),
        excluded_services=list(d.get("excluded_services", [])),
    )
