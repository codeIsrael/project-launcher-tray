from __future__ import annotations

import subprocess
from pathlib import Path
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

    subprocess.Popen([executable, *args], shell=False)
