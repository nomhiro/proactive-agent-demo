"""レシートの表示用の整形。金額は整数の円。"""

from __future__ import annotations


def format_yen(amount: int) -> str:
    """金額を `¥1,234` の形にする。負の金額は `-¥1,234`。"""
    sign = "-" if amount < 0 else ""
    return f"{sign}¥{abs(amount):,}"
