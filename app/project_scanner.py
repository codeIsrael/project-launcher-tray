from __future__ import annotations

from pathlib import Path
from typing import List


def list_first_level_projects(root_folder: str) -> List[str]:
    if not root_folder:
        return []

    root = Path(root_folder)
    if not root.exists() or not root.is_dir():
        return []

    folders = [
        str(item)
        for item in root.iterdir()
        if item.is_dir() and not item.name.startswith(".")
    ]

    return sorted(folders, key=lambda folder: folder.lower())
