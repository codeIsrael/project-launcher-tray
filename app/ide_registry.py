from __future__ import annotations

import os
import shutil
from pathlib import Path
from typing import Dict, List


def _normalize(path_value: str) -> str:
    return str(Path(path_value).expanduser())


def _vscode_candidates() -> List[str]:
    local_app = os.getenv("LOCALAPPDATA", "")
    program_files = os.getenv("ProgramFiles", "")
    program_files_x86 = os.getenv("ProgramFiles(x86)", "")

    cli_path = shutil.which("code") or shutil.which("code.cmd")

    # Code.exe vem antes do code.cmd: scripts passam pelo cmd.exe, que interpreta
    # caracteres como "&" no caminho do projeto.
    candidates = [
        str(Path(cli_path).parent.parent / "Code.exe") if cli_path else None,
        rf"{local_app}\Programs\Microsoft VS Code\Code.exe" if local_app else None,
        rf"{program_files}\Microsoft VS Code\Code.exe" if program_files else None,
        rf"{program_files_x86}\Microsoft VS Code\Code.exe" if program_files_x86 else None,
        cli_path,
    ]

    return [candidate for candidate in candidates if candidate]


def detect_known_ides() -> List[Dict[str, str]]:
    ides: List[Dict[str, str]] = []
    seen_paths = set()

    for candidate in _vscode_candidates():
        normalized = _normalize(candidate)
        if normalized in seen_paths:
            continue

        if normalized.lower().endswith("code") or normalized.lower().endswith("code.cmd"):
            exists = True
        else:
            exists = Path(normalized).exists()

        if exists:
            ides.append(
                {
                    "id": "vscode",
                    "name": "VS Code",
                    "path": normalized,
                    "args_template": "{project_path}",
                }
            )
            seen_paths.add(normalized)
            break

    return ides


def merge_detected_and_custom(existing_ides: List[Dict[str, str]]) -> List[Dict[str, str]]:
    result: List[Dict[str, str]] = []
    ids = set()

    for ide in detect_known_ides() + (existing_ides or []):
        ide_id = ide.get("id", "").strip()
        ide_name = ide.get("name", "").strip()
        ide_path = ide.get("path", "").strip()
        args_template = ide.get("args_template", "{project_path}").strip() or "{project_path}"

        if not ide_id or not ide_name or not ide_path:
            continue
        if ide_id in ids:
            continue

        result.append(
            {
                "id": ide_id,
                "name": ide_name,
                "path": ide_path,
                "args_template": args_template,
            }
        )
        ids.add(ide_id)

    return result


def make_custom_ide(name: str, executable_path: str) -> Dict[str, str]:
    safe_name = name.strip()
    ide_id = "custom_" + "".join(
        character.lower() if character.isalnum() else "_" for character in safe_name
    ).strip("_")

    if not ide_id or ide_id == "custom_":
        ide_id = "custom_ide"

    return {
        "id": ide_id,
        "name": safe_name,
        "path": _normalize(executable_path.strip()),
        "args_template": "{project_path}",
    }
