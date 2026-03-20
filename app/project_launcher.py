from __future__ import annotations

import os
import subprocess
from pathlib import Path
from typing import Any
from typing import Dict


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

    popen_kwargs: dict[str, Any] = {"shell": False}
    if os.name == "nt":
        startup_info = subprocess.STARTUPINFO()
        startup_info.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        startup_info.wShowWindow = 0
        popen_kwargs["startupinfo"] = startup_info
        popen_kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW

    subprocess.Popen([executable, *args], **popen_kwargs)
