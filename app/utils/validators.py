from __future__ import annotations

from typing import Any


def is_non_empty_string(value: Any) -> bool:
    """Return True when the value is a non-empty string."""
    return isinstance(value, str) and bool(value.strip())
