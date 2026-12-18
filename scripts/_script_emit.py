"""Shared JSON stdout helpers for greedy-token script tier primitives."""

from __future__ import annotations

import json
import sys
from typing import Any


def emit(result: dict[str, Any], *, exit_code: int | None = None) -> None:
    """Print JSON summary and exit. 0=ok, 1=failed, 2=usage/validation."""
    print(json.dumps(result, ensure_ascii=False))
    if exit_code is not None:
        sys.exit(exit_code)
    if not result.get("ok", False):
        sys.exit(1)
    sys.exit(0)


def usage_error(message: str) -> None:
    print(message, file=sys.stderr)
    emit({"ok": False, "error": message}, exit_code=2)
