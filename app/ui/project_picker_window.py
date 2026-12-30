from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any, Callable, Dict, List

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QInputDialog,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPushButton,
    QStyle,
    QToolButton,
    QVBoxLayout,
)

from app.project_classifier import detect_project_kind
from app.project_creator import create_project_folder
from app.project_scanner import list_first_level_projects
from app.ui.project_icons import icon_for_project_kind, label_for_project_kind
from app.ui.theme import apply_modern_dialog_theme


class ProjectPickerWindow(QDialog):
    def __init__(
        self,
        projects_root: str,
        on_open_project: Callable[[str], None],
        on_open_settings: Callable[[], None],
        config: Dict[str, Any],
        on_config_changed: Callable[[], None] | None = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle("Selecionar projeto")
        self.resize(620, 480)

        self.projects_root = projects_root
        self.on_open_project = on_open_project
        self.on_open_settings = on_open_settings
        self.config = config
        self.on_config_changed = on_config_changed or (lambda: None)
        self.favorites: List[str] = config.get("favorites", [])
        self.all_projects: List[str] = []

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Buscar projeto...")
        self.search_input.textChanged.connect(self._filter_projects)

        self.list_widget = QListWidget()
        self.list_widget.itemDoubleClicked.connect(self._open_selected)
        self.list_widget.itemClicked.connect(self._on_item_clicked)

        self.reload_button = QPushButton("Atualizar")
        self.reload_button.clicked.connect(self.reload_projects)

        new_project_button = QPushButton("Novo projeto")
        new_project_button.setToolTip("Criar uma pasta de projeto na pasta base")
        new_project_button.clicked.connect(self._create_project)

        cancel_button = QPushButton("Fechar")
        cancel_button.clicked.connect(self.hide)

        open_button = QPushButton("OK")
        open_button.setProperty("variant", "primary")
        open_button.clicked.connect(self._open_selected)

        button_row = QHBoxLayout()
        button_row.addWidget(self.reload_button)
        button_row.addWidget(new_project_button)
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
        layout.addWidget(self.search_input)
        layout.addWidget(self.list_widget)
        layout.addLayout(button_row)

        self.setLayout(layout)
        apply_modern_dialog_theme(self)
        self.reload_projects()

    def reload_projects(self) -> None:
        self.list_widget.clear()
        self.all_projects = list_first_level_projects(self.projects_root)

        if not self.all_projects:
            self.list_widget.addItem("Nenhum projeto encontrado nesta pasta")
            self.list_widget.setEnabled(False)
            return

        self.list_widget.setEnabled(True)
        self._filter_projects("")

    def _create_project(self) -> None:
        name = ""
        while True:
            name, accepted = QInputDialog.getText(
                self, "Novo projeto", "Nome do projeto:", QLineEdit.EchoMode.Normal, name
            )
            if not accepted:
                return

            try:
                project_path = create_project_folder(self.projects_root, name)
                break
            except (ValueError, OSError) as exc:
                QMessageBox.warning(self, "Não foi possível criar o projeto", str(exc))

        self.search_input.clear()
        self.reload_projects()
        self._select_project(project_path)

    def _select_project(self, project_path: str) -> None:
        for row in range(self.list_widget.count()):
            item = self.list_widget.item(row)
            if item.data(256) == project_path:
                self.list_widget.setCurrentItem(item)
                self.list_widget.scrollToItem(item)
                self.list_widget.setFocus()
                return

    def _filter_projects(self, search_text: str) -> None:
        self.list_widget.clear()
        search_lower = search_text.lower()

        favorites_sorted = sorted(
            self.all_projects,
            key=lambda p: (not self._is_favorite(p), Path(p).name.lower()),
        )

        for project_path in favorites_sorted:
            project_kind = detect_project_kind(project_path)
            project_name = Path(project_path).name
            kind_label = label_for_project_kind(project_kind)

            if search_lower and not (
                search_lower in project_name.lower() or search_lower in kind_label.lower()
            ):
                continue

            is_fav = self._is_favorite(project_path)
            star = "★ " if is_fav else "☆ "
            item_text = f"{star}{project_name}  •  {kind_label}"

            item = QListWidgetItem(item_text)
            item.setIcon(icon_for_project_kind(project_kind))
            item.setData(256, project_path)

            self.list_widget.addItem(item)

    def _is_favorite(self, project_path: str) -> bool:
        project_id = self._get_project_id(project_path)
        return project_id in self.favorites

    def _toggle_favorite(self, project_path: str) -> None:
        project_id = self._get_project_id(project_path)
        if project_id in self.favorites:
            self.favorites.remove(project_id)
        else:
            self.favorites.append(project_id)

        self.config["favorites"] = self.favorites
        self.on_config_changed()
        current_search = self.search_input.text()
        self._filter_projects(current_search)

    @staticmethod
    def _get_project_id(project_path: str) -> str:
        return hashlib.md5(project_path.lower().encode()).hexdigest()

    def _on_item_clicked(self, item: QListWidgetItem) -> None:
        from PySide6.QtGui import QGuiApplication

        if item.text() == "Nenhum projeto encontrado nesta pasta":
            return

        project_path = item.data(256)
        if not project_path:
            return

        if QGuiApplication.queryKeyboardModifiers() == Qt.KeyboardModifier.ControlModifier:
            self._toggle_favorite(project_path)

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
