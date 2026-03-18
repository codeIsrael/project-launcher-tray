from __future__ import annotations

from pathlib import Path
from typing import Literal

ProjectKind = Literal["salesforce", "python", "node", "java", "dotnet", "generic"]


def detect_project_kind(project_path: str) -> ProjectKind:
    root = Path(project_path)
    if not root.exists() or not root.is_dir():
        return "generic"

    if _is_salesforce(root):
        return "salesforce"
    if _is_python(root):
        return "python"
    if _is_node(root):
        return "node"
    if _is_java(root):
        return "java"
    if _is_dotnet(root):
        return "dotnet"

    return "generic"


def _has_any(root: Path, names: set[str]) -> bool:
    for name in names:
        if (root / name).exists():
            return True
    return False


def _has_suffix_at_first_level(root: Path, suffixes: tuple[str, ...]) -> bool:
    try:
        for entry in root.iterdir():
            if entry.is_file() and entry.suffix.lower() in suffixes:
                return True
    except OSError:
        return False
    return False


def _is_salesforce(root: Path) -> bool:
    return _has_any(
        root,
        {
            "sfdx-project.json",
            ".forceignore",
            "force-app",
            "manifest",
        },
    )


def _is_python(root: Path) -> bool:
    if _has_any(root, {"pyproject.toml", "requirements.txt", "setup.py", "Pipfile", "poetry.lock"}):
        return True
    return _has_suffix_at_first_level(root, (".py",))


def _is_node(root: Path) -> bool:
    if _has_any(root, {"package.json", "pnpm-lock.yaml", "yarn.lock", "package-lock.json"}):
        return True
    return _has_suffix_at_first_level(root, (".js", ".ts", ".tsx", ".jsx"))


def _is_java(root: Path) -> bool:
    if _has_any(root, {"pom.xml", "build.gradle", "build.gradle.kts", "settings.gradle"}):
        return True
    return _has_suffix_at_first_level(root, (".java",))


def _is_dotnet(root: Path) -> bool:
    if _has_suffix_at_first_level(root, (".csproj", ".sln", ".fsproj", ".vbproj")):
        return True
    return _has_any(root, {"global.json", "Directory.Build.props"})
