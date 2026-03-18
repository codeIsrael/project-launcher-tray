from __future__ import annotations

from pathlib import Path
from typing import Callable, List

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPushButton,
    QStyle,
    QToolButton,
    QVBoxLayout,
)

from app.project_classifier import detect_project_kind
from app.project_scanner import list_first_level_projects
from app.ui.project_icons import icon_for_project_kind, label_for_project_kind
from app.ui.theme import apply_modern_dialog_theme


class ProjectPickerWindow(QDialog):
    def __init__(
        self,
        projects_root: str,
        on_open_project: Callable[[str], None],
        on_open_settings: Callable[[], None],
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle("Selecionar projeto")
        self.resize(620, 480)

        self.projects_root = projects_root
        self.on_open_project = on_open_project
        self.on_open_settings = on_open_settings

        self.list_widget = QListWidget()
        self.list_widget.itemDoubleClicked.connect(self._open_selected)

        self.reload_button = QPushButton("Atualizar")
        self.reload_button.clicked.connect(self.reload_projects)

        cancel_button = QPushButton("Fechar")
        cancel_button.clicked.connect(self.hide)

        open_button = QPushButton("OK")
        open_button.setProperty("variant", "primary")
        open_button.clicked.connect(self._open_selected)

        button_row = QHBoxLayout()
        button_row.addWidget(self.reload_button)
        button_row.addStretch()
        button_row.addWidget(cancel_button)
        button_row.addWidget(open_button)

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(12)

        title = QLabel("Selecione um projeto")
        title.setProperty("role", "title")

        settings_button = QToolButton()
        settings_button.setToolTip("Configurar pasta padrão e IDE")
        settings_icon = QIcon.fromTheme("settings")
        if settings_icon.isNull():
            settings_icon = self.style().standardIcon(QStyle.StandardPixmap.SP_FileDialogDetailedView)
        settings_button.setIcon(settings_icon)
        settings_button.setAutoRaise(True)
        settings_button.clicked.connect(self._open_settings)

        header_row = QHBoxLayout()
        header_row.addWidget(title)
        header_row.addStretch()
        header_row.addWidget(settings_button)

        subtitle = QLabel("Escolha uma subpasta para abrir na IDE padrão.")
        subtitle.setProperty("role", "subtitle")

        root_label = QLabel(f"Pasta base: {self.projects_root}")
        root_label.setProperty("role", "subtitle")

        layout.addLayout(header_row)
        layout.addWidget(subtitle)
        layout.addWidget(root_label)
        layout.addWidget(self.list_widget)
        layout.addLayout(button_row)

        self.setLayout(layout)
        apply_modern_dialog_theme(self)
        self.reload_projects()

    def reload_projects(self) -> None:
        self.list_widget.clear()
        projects = list_first_level_projects(self.projects_root)

        if not projects:
            self.list_widget.addItem("Nenhum projeto encontrado nesta pasta")
            self.list_widget.setEnabled(False)
            return

        self.list_widget.setEnabled(True)
        for project_path in projects:
            project_kind = detect_project_kind(project_path)
            project_name = Path(project_path).name
            item = QListWidgetItem(f"{project_name}  •  {label_for_project_kind(project_kind)}")
            item.setIcon(icon_for_project_kind(project_kind))
            item.setData(256, project_path)
            self.list_widget.addItem(item)

    def _open_selected(self) -> None:
        item = self.list_widget.currentItem()
        if not item:
            QMessageBox.information(self, "Seleção", "Selecione um projeto primeiro.")
            return

        project_path = item.data(256)
        if not project_path:
            return

        self.on_open_project(project_path)

    def _open_settings(self) -> None:
        self.on_open_settings()
