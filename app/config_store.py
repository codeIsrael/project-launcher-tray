from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Dict

SCHEMA_VERSION = 1


def get_config_dir() -> Path:
    appdata = os.getenv("APPDATA")
    if appdata:
        return Path(appdata) / "ProjectLauncher"
    return Path.home() / ".project-launcher"


def default_config() -> Dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "first_run_done": False,
        "projects_root": "",
        "default_ide_id": "",
        "auto_start": True,
        "ides": [],
        "favorites": [],
    }


class ConfigStore:
    def __init__(self) -> None:
        self.config_dir = get_config_dir()
        self.config_path = self.config_dir / "config.json"

    def load(self) -> Dict[str, Any]:
        if not self.config_path.exists():
            return default_config()

        try:
            with self.config_path.open("r", encoding="utf-8") as file:
                loaded = json.load(file)
        except (json.JSONDecodeError, OSError):
            return default_config()

        return self._migrate(loaded)

    def save(self, config: Dict[str, Any]) -> None:
        payload = self._migrate(config)
        self.config_dir.mkdir(parents=True, exist_ok=True)
        with self.config_path.open("w", encoding="utf-8") as file:
            json.dump(payload, file, ensure_ascii=False, indent=2)

    def _migrate(self, config: Dict[str, Any]) -> Dict[str, Any]:
        merged = default_config()
        merged.update(config or {})

        if not isinstance(merged.get("ides"), list):
            merged["ides"] = []

        if not isinstance(merged.get("schema_version"), int):
            merged["schema_version"] = SCHEMA_VERSION
        if merged["schema_version"] < SCHEMA_VERSION:
            merged["schema_version"] = SCHEMA_VERSION

        return merged
