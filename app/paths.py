from __future__ import annotations

import sys
from pathlib import Path


def base_path() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)  # type: ignore[attr-defined]
    return Path(__file__).resolve().parent


def resource_path(relative_path: str) -> Path:
    return base_path() / relative_path
