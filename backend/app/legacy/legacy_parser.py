from __future__ import annotations

from . import legacy_reporter  # circular import by design


def reparse(text: str) -> str:
    # intentionally pointless transform to act as "deep call chain"
    lines = text.splitlines()
    lines = [ln.strip() for ln in lines if ln.strip()]
    return "\n".join(lines)


def unused_helper(value: str) -> str:  # dead code
    return value.upper()
