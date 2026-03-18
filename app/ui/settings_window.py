from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional

from PySide6.QtWidgets import (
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

from app.ide_registry import make_custom_ide
from app.ui.theme import apply_modern_dialog_theme


class SettingsWindow(QDialog):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Adicionar IDE")
        self.setModal(True)
        self.resize(500, 210)

        self._result_ide: Optional[Dict[str, str]] = None

        self.name_input = QLineEdit()
        self.path_input = QLineEdit()
        self.name_input.setPlaceholderText("Ex.: Google Antigravity")
        self.path_input.setPlaceholderText("Ex.: C:/Program Files/IDE/ide.exe")

        browse_button = QPushButton("Procurar...")
        browse_button.clicked.connect(self._pick_executable)

        path_row = QHBoxLayout()
        path_row.addWidget(self.path_input)
        path_row.addWidget(browse_button)

        form = QFormLayout()
        form.addRow("Nome da IDE:", self.name_input)
        form.addRow("Executável:", path_row)

        buttons_row = QHBoxLayout()
        cancel_button = QPushButton("Cancelar")
        save_button = QPushButton("Salvar")
        save_button.setProperty("variant", "primary")
        cancel_button.clicked.connect(self.reject)
        save_button.clicked.connect(self._save)
        buttons_row.addStretch()
        buttons_row.addWidget(cancel_button)
        buttons_row.addWidget(save_button)

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(14)

        title = QLabel("Adicionar IDE personalizada")
        title.setProperty("role", "title")

        subtitle = QLabel("Informe o nome e o executável para abrir projetos nessa IDE.")
        subtitle.setProperty("role", "subtitle")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addLayout(form)
        layout.addLayout(buttons_row)

        self.setLayout(layout)
        apply_modern_dialog_theme(self)

    @property
    def result_ide(self) -> Optional[Dict[str, str]]:
        return self._result_ide

    def _pick_executable(self) -> None:
        selected_path, _ = QFileDialog.getOpenFileName(
            self,
            "Selecionar executável da IDE",
            str(Path.home()),
            "Executáveis (*.exe *.cmd *.bat);;Todos os arquivos (*.*)",
        )
        if selected_path:
            self.path_input.setText(selected_path)

    def _save(self) -> None:
        name = self.name_input.text().strip()
        executable = self.path_input.text().strip()

        if not name:
            QMessageBox.warning(self, "Nome obrigatório", "Informe um nome para a IDE.")
            return

        if not executable:
            QMessageBox.warning(self, "Executável obrigatório", "Informe o executável da IDE.")
            return

        if not Path(executable).exists() and not executable.lower() in {"code", "code.cmd"}:
            QMessageBox.warning(
                self,
                "Executável inválido",
                "O executável informado não foi encontrado no disco.",
            )
            return

        self._result_ide = make_custom_ide(name, executable)
        self.accept()
