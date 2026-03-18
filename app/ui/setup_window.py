from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
)

from app.ide_registry import merge_detected_and_custom
from app.ui.settings_window import SettingsWindow
from app.ui.theme import apply_modern_dialog_theme


class SetupWindow(QDialog):
    def __init__(self, config: Dict, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Configuração inicial")
        self.resize(620, 300)
        self.setModal(True)

        self._original_config = config
        self._ides: List[Dict[str, str]] = merge_detected_and_custom(config.get("ides", []))

        self.projects_root_input = QLineEdit(config.get("projects_root", ""))
        self.projects_root_input.setPlaceholderText("Ex.: C:/Users/voce/Projetos")
        self.ide_combo = QComboBox()
        self.auto_start_checkbox = QCheckBox("Iniciar com o Windows")
        self.auto_start_checkbox.setChecked(bool(config.get("auto_start", True)))

        self._refresh_ide_combo(default_id=config.get("default_ide_id", ""))

        browse_root_button = QPushButton("Procurar...")
        browse_root_button.clicked.connect(self._pick_projects_root)

        add_ide_button = QPushButton("Adicionar IDE...")
        add_ide_button.clicked.connect(self._add_custom_ide)

        projects_root_row = QHBoxLayout()
        projects_root_row.addWidget(self.projects_root_input)
        projects_root_row.addWidget(browse_root_button)

        ide_row = QHBoxLayout()
        ide_row.addWidget(self.ide_combo)
        ide_row.addWidget(add_ide_button)

        form = QFormLayout()
        form.addRow("Pasta padrão de projetos:", projects_root_row)
        form.addRow("IDE padrão:", ide_row)

        cancel_button = QPushButton("Cancelar")
        save_button = QPushButton("Salvar")
        save_button.setProperty("variant", "primary")
        cancel_button.clicked.connect(self.reject)
        save_button.clicked.connect(self._save)

        buttons_row = QHBoxLayout()
        buttons_row.addStretch()
        buttons_row.addWidget(cancel_button)
        buttons_row.addWidget(save_button)

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(14)

        title = QLabel("Configuração inicial")
        title.setProperty("role", "title")

        subtitle = QLabel("Defina a pasta padrão e a IDE usada para abrir seus projetos.")
        subtitle.setProperty("role", "subtitle")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addLayout(form)
        layout.addWidget(self.auto_start_checkbox)
        layout.addLayout(buttons_row)

        self.setLayout(layout)
        apply_modern_dialog_theme(self)

    def _refresh_ide_combo(self, default_id: str = "") -> None:
        self.ide_combo.clear()
        for ide in self._ides:
            self.ide_combo.addItem(ide["name"], ide["id"])

        if self.ide_combo.count() == 0:
            self.ide_combo.addItem("Nenhuma IDE detectada (adicione manualmente)", "")

        if default_id:
            index = self.ide_combo.findData(default_id)
            if index >= 0:
                self.ide_combo.setCurrentIndex(index)

    def _pick_projects_root(self) -> None:
        selected = QFileDialog.getExistingDirectory(
            self,
            "Selecionar pasta de projetos",
            self.projects_root_input.text().strip() or str(Path.home()),
        )
        if selected:
            self.projects_root_input.setText(selected)

    def _add_custom_ide(self) -> None:
        dialog = SettingsWindow(self)
        if dialog.exec() != QDialog.Accepted or not dialog.result_ide:
            return

        new_ide = dialog.result_ide
        self._ides = [ide for ide in self._ides if ide["id"] != new_ide["id"]]
        self._ides.append(new_ide)
        self._refresh_ide_combo(default_id=new_ide["id"])

    def _save(self) -> None:
        projects_root = self.projects_root_input.text().strip()
        if not projects_root or not Path(projects_root).exists() or not Path(projects_root).is_dir():
            QMessageBox.warning(
                self,
                "Pasta inválida",
                "Selecione uma pasta de projetos válida.",
            )
            return

        ide_id = self.ide_combo.currentData()
        if not ide_id:
            QMessageBox.warning(
                self,
                "IDE obrigatória",
                "Selecione ou adicione uma IDE antes de continuar.",
            )
            return

        self._original_config.update(
            {
                "first_run_done": True,
                "projects_root": projects_root,
                "default_ide_id": ide_id,
                "ides": self._ides,
                "auto_start": self.auto_start_checkbox.isChecked(),
            }
        )
        self.accept()
