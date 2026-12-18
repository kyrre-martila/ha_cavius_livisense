"""Privacy-limited schema identifiers for diagnostics and logging."""
from __future__ import annotations

import re
from typing import Any

REDACTED = "**REDACTED**"
# Conservative schema identifiers only. Numbers are excluded because serials,
# UUIDs and opaque tokens cannot reliably be distinguished from model codes.
_IDENTIFIER = re.compile(r"[A-Za-z][A-Za-z_-]{0,63}\Z")
_SENSITIVE = re.compile(
    r"serial|token|password|secret|email|address|credential|uuid|id$|name$", re.I
)


def safe_identifier(value: Any) -> str | None:
    if value is None:
        return None
    if not isinstance(value, str) or not _IDENTIFIER.fullmatch(value):
        return REDACTED
    if _SENSITIVE.search(value):
        return REDACTED
    return value
