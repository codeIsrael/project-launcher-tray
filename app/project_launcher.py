from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path
from typing import Any
from typing import Dict


_BATCH_SUFFIXES = (".cmd", ".bat")
_BATCH_UNSAFE_CHARS = '&|<>^%!"\r\n'


def _clean_environment() -> dict[str, str]:
    """Ambiente sem os rastros do PyInstaller, que quebrariam programas abertos a partir da IDE."""
    env = {
        name: value
        for name, value in os.environ.items()
        if not name.upper().startswith(("_PYI_", "_MEIPASS"))
    }

    bundle_dir = getattr(sys, "_MEIPASS", None)
    if not bundle_dir:
        return env

    prefix = os.path.normcase(bundle_dir)
    cleaned: dict[str, str] = {}
    for name, value in env.items():
        if prefix not in os.path.normcase(value):
            cleaned[name] = value
            continue
        parts = [
            part
            for part in value.split(os.pathsep)
            if not os.path.normcase(part).startswith(prefix)
        ]
        if parts:
            cleaned[name] = os.pathsep.join(parts)
    return cleaned


def _set_dll_directory(path: str | None) -> None:
    if os.name == "nt" and getattr(sys, "frozen", False):
        import ctypes

        ctypes.windll.kernel32.SetDllDirectoryW(path)


def launch_project(ide: Dict[str, str], project_path: str) -> None:
    executable = ide.get("path", "").strip()
    args_template = ide.get("args_template", "{project_path}").strip() or "{project_path}"

    if not executable:
        raise ValueError("IDE sem executável configurado.")

    project = str(Path(project_path))
    argument_value = args_template.format(project_path=project)

    if argument_value == project:
        args = [project]
    else:
        args = [argument_value]

    is_batch = executable.rstrip(" .").lower().endswith(_BATCH_SUFFIXES)
    if is_batch and any(char in _BATCH_UNSAFE_CHARS for char in argument_value):
        raise ValueError(
            "O caminho do projeto contém caracteres que não são seguros para uma IDE "
            "aberta por script .cmd ou .bat (& | < > ^ % !).\n"
            "Renomeie a pasta ou configure o executável .exe da IDE."
        )

    popen_kwargs: dict[str, Any] = {"shell": False, "env": _clean_environment()}
    if os.name == "nt" and is_batch:
        startup_info = subprocess.STARTUPINFO()
        startup_info.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        startup_info.wShowWindow = 0
        popen_kwargs["startupinfo"] = startup_info
        popen_kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW

    # A IDE herdaria a pasta temporária do app na busca de DLLs e a manteria em uso.
    _set_dll_directory(None)
    try:
        subprocess.Popen([executable, *args], **popen_kwargs)
    finally:
        _set_dll_directory(getattr(sys, "_MEIPASS", None))
