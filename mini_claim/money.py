"""Tiền VND: đọc, làm tròn, đồng chi trả, định dạng. Tiền luôn là Decimal (không dùng float)."""
from __future__ import annotations

import re
from decimal import ROUND_HALF_UP, Decimal

_SUFFIX = re.compile(r"(đ|vnd)$", re.IGNORECASE)
_VN_NUMBER = re.compile(r"\d{1,3}(?:\.\d{3})*(?:,\d+)?|\d+(?:,\d+)?")


def parse_amount(text: str) -> Decimal:
    """Đọc số tiền kiểu VN: '.' phân cách nghìn, ',' phân cách thập phân; bỏ khoảng trắng và hậu tố 'đ'/'VND'.

    '1.234.567' -> 1234567, '1.234.567,50' -> 1234567.50, '500.000 đ' -> 500000.
    Chuỗi không hợp lệ -> ValueError.
    """
    s = "".join(str(text).split())
    s = _SUFFIX.sub("", s)
    if not _VN_NUMBER.fullmatch(s):
        raise ValueError(f"số tiền không hợp lệ: {text!r}")
    return Decimal(s.replace(".", "").replace(",", "."))


def round_vnd(amount: Decimal, unit: int) -> Decimal:
    """Làm tròn đến bội của `unit` đồng theo ROUND_HALF_UP: round_vnd(12344.5, 1) -> 12345, round_vnd(12344, 1000) -> 12000."""
    u = Decimal(unit)
    return (Decimal(amount) / u).quantize(Decimal("1"), rounding=ROUND_HALF_UP) * u


def apply_copay(amount: Decimal, copay_percent: Decimal) -> Decimal:
    """Phần bảo hiểm trả sau đồng chi trả: amount * (100 - copay_percent) / 100."""
    return amount * (Decimal("100") - copay_percent) / Decimal("100")


def format_vnd(amount: Decimal) -> str:
    """Định dạng tiền: 1234567 -> '1.234.567 đ', 500 -> '500 đ', 123456 -> '123.456 đ'. Làm tròn đến đồng trước."""
    n = int(round_vnd(amount, unit=1))
    digits = str(abs(n))
    groups = []
    for i in range(len(digits), 0, -3):
        groups.append(digits[max(i - 3, 0):i])
    return ("-" if n < 0 else "") + ".".join(reversed(groups)) + " đ"
