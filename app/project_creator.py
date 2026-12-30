from __future__ import annotations

from pathlib import Path

_INVALID_CHARS = '<>:"/\\|?*'
_RESERVED_NAMES = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{number}" for number in range(1, 10)),
    *(f"LPT{number}" for number in range(1, 10)),
}


def create_project_folder(root_folder: str, name: str) -> str:
    """Cria a pasta do projeto e retorna o caminho. Lança ValueError se o nome for inválido."""
    folder_name = name.strip()

    if not folder_name:
        raise ValueError("Informe um nome para o projeto.")
    if any(char in _INVALID_CHARS or ord(char) < 32 for char in folder_name):
        raise ValueError(f"O nome não pode conter estes caracteres: {' '.join(_INVALID_CHARS)}")
    if folder_name.startswith(".") or folder_name.endswith("."):
        raise ValueError("O nome não pode começar nem terminar com ponto.")
    if folder_name.split(".")[0].strip().upper() in _RESERVED_NAMES:
        raise ValueError(f'"{folder_name}" é um nome reservado do Windows.')

    project_path = Path(root_folder) / folder_name
    try:
        project_path.mkdir()
    except FileExistsError:
        raise ValueError(f'Já existe uma pasta ou arquivo chamado "{folder_name}".') from None

    return str(project_path)
