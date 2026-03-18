from __future__ import annotations

import sys
from typing import Optional

try:
    import winreg
except ImportError:  # pragma: no cover
    winreg = None

RUN_KEY_PATH = r"Software\Microsoft\Windows\CurrentVersion\Run"
RUN_VALUE_NAME = "ProjectLauncherTray"


def _build_command(executable_path: str) -> str:
    return f'"{executable_path}"'


def set_autostart(enabled: bool, executable_path: str) -> None:
    if winreg is None:
        return

    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY_PATH, 0, winreg.KEY_SET_VALUE) as key:
        if enabled:
            winreg.SetValueEx(key, RUN_VALUE_NAME, 0, winreg.REG_SZ, _build_command(executable_path))
        else:
            try:
                winreg.DeleteValue(key, RUN_VALUE_NAME)
            except FileNotFoundError:
                pass


def is_autostart_enabled() -> bool:
    if winreg is None:
        return False

    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY_PATH, 0, winreg.KEY_READ) as key:
        try:
            winreg.QueryValueEx(key, RUN_VALUE_NAME)
            return True
        except FileNotFoundError:
            return False


def current_executable_for_autostart() -> str:
    return sys.executable
