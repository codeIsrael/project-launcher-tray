from __future__ import annotations

from functools import lru_cache

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont, QIcon, QPainter, QPixmap

from app.project_classifier import ProjectKind


_ICON_META: dict[ProjectKind, tuple[str, str, str]] = {
    "salesforce": ("SF", "#00A1E0", "#001A2C"),
    "python": ("PY", "#3776AB", "#111827"),
    "node": ("JS", "#43853D", "#0B1510"),
    "java": ("JV", "#E76F00", "#2A1300"),
    "dotnet": (".N", "#512BD4", "#160E3F"),
    "generic": ("PR", "#475569", "#0F172A"),
}


@lru_cache(maxsize=16)
def icon_for_project_kind(kind: ProjectKind, size: int = 18) -> QIcon:
    short, color_hex, bg_hex = _ICON_META.get(kind, _ICON_META["generic"])

    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)

    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(bg_hex))
    painter.drawRoundedRect(0, 0, size, size, 5, 5)

    painter.setBrush(QColor(color_hex))
    painter.drawRoundedRect(2, 2, size - 4, size - 4, 4, 4)

    font = QFont("Segoe UI", max(7, size // 3))
    font.setBold(True)
    painter.setFont(font)
    painter.setPen(QColor("#FFFFFF"))
    painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, short)

    painter.end()
    return QIcon(pixmap)


def label_for_project_kind(kind: ProjectKind) -> str:
    labels: dict[ProjectKind, str] = {
        "salesforce": "Salesforce",
        "python": "Python",
        "node": "Node",
        "java": "Java",
        "dotnet": ".NET",
        "generic": "Projeto",
    }
    return labels.get(kind, "Projeto")
