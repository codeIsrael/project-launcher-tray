from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict, Optional

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication, QMessageBox, QSystemTrayIcon, QWidget

from app.config_store import ConfigStore
from app.hotkey_manager import HotKeyManager
from app.ide_registry import merge_detected_and_custom
from app.project_launcher import launch_project
from app.paths import resource_path
from app.tray_controller import TrayController
from app.ui.project_picker_window import ProjectPickerWindow
from app.ui.setup_window import SetupWindow
from app.ui.theme import dark_stylesheet
from app.windows_startup import current_executable_for_autostart, set_autostart


class AppController(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Project Launcher")
        self.hide()

        self.config_store = ConfigStore()
        self.config: Dict = self.config_store.load()
        self.config["ides"] = merge_detected_and_custom(self.config.get("ides", []))

        self.project_picker_window: Optional[ProjectPickerWindow] = None
        self.hotkey_manager = HotKeyManager(on_hotkey=self.open_project_picker)

        self.tray = TrayController(
            parent=self,
            on_open_picker=self.open_project_picker,
            on_open_settings=self.open_settings,
            on_quit=self.quit_app,
        )

        self._ensure_setup()
        self._apply_windows_autostart()
        self._start_hotkey()
        self.tray.show()

    def _ensure_setup(self) -> None:
        needs_setup = (
            not self.config.get("first_run_done")
            or not self.config.get("projects_root")
            or not self.config.get("default_ide_id")
        )

        if needs_setup:
            self.open_settings(force=True)

    def _apply_windows_autostart(self) -> None:
        set_autostart(
            bool(self.config.get("auto_start", True)),
            current_executable_for_autostart(),
        )

    def _resolve_default_ide(self) -> Optional[Dict[str, str]]:
        default_id = self.config.get("default_ide_id", "")
        for ide in self.config.get("ides", []):
            if ide.get("id") == default_id:
                return ide
        return None

    def _open_project_with_default_ide(self, project_path: str) -> None:
        ide = self._resolve_default_ide()
        if not ide:
            QMessageBox.warning(
                self,
                "IDE não encontrada",
                "Configure novamente a IDE padrão em Configurações.",
            )
            self.open_settings(force=True)
            return

        if not Path(project_path).exists():
            QMessageBox.warning(self, "Projeto inválido", "A pasta do projeto não existe mais.")
            if self.project_picker_window:
                self.project_picker_window.reload_projects()
            return

        try:
            launch_project(ide, project_path)
        except Exception as exc:
            QMessageBox.critical(
                self,
                "Falha ao abrir projeto",
                f"Não foi possível abrir o projeto na IDE padrão.\n\n{exc}",
            )
            return

        if self.project_picker_window:
            self.project_picker_window.hide()

    def open_project_picker(self) -> None:
        projects_root = self.config.get("projects_root", "")
        if not projects_root or not Path(projects_root).exists():
            QMessageBox.warning(
                self,
                "Pasta inválida",
                "A pasta padrão de projetos é inválida. Reconfigure nas Configurações.",
            )
            self.open_settings(force=True)
            return

        if self.project_picker_window is not None:
            try:
                self.project_picker_window.projects_root = projects_root
                self.project_picker_window.reload_projects()
                self.project_picker_window.show()
                self.project_picker_window.raise_()
                self.project_picker_window.activateWindow()
                return
            except RuntimeError:
                self.project_picker_window = None

        self.project_picker_window = ProjectPickerWindow(
            projects_root=projects_root,
            on_open_project=self._open_project_with_default_ide,
            on_open_settings=self._open_settings_from_picker,
            config=self.config,
            on_config_changed=self.save_config,
            parent=self,
        )
        self.project_picker_window.destroyed.connect(self._on_project_picker_destroyed)
        self.project_picker_window.show()
        self.project_picker_window.raise_()
        self.project_picker_window.activateWindow()

    def _on_project_picker_destroyed(self) -> None:
        self.project_picker_window = None

    def open_settings(self, force: bool = False) -> bool:
        dialog = SetupWindow(self.config, self)
        if dialog.exec() != SetupWindow.Accepted:
            if force:
                self.quit_app()
            return False

        self.config["ides"] = merge_detected_and_custom(self.config.get("ides", []))
        self.config_store.save(self.config)
        self._apply_windows_autostart()
        return True

    def _open_settings_from_picker(self) -> None:
        previous_root = self.config.get("projects_root", "")
        saved = self.open_settings(force=False)
        if not saved or not self.project_picker_window:
            return

        current_root = self.config.get("projects_root", "")
        if current_root and current_root != previous_root:
            self.project_picker_window.projects_root = current_root

        self.project_picker_window.reload_projects()

    def save_config(self) -> None:
        self.config_store.save(self.config)

    def quit_app(self) -> None:
        self.hotkey_manager.stop()
        self.tray.hide()
        QApplication.instance().quit()

    def _start_hotkey(self) -> None:
        if not self.hotkey_manager.start():
            QMessageBox.warning(
                self,
                "Aviso",
                "Não foi possível registrar o atalho global (Win+Shift+Q).\nVocê pode ainda abrir o app via bandeja.",
            )


def run() -> int:
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setStyleSheet(dark_stylesheet())

    icon_file = resource_path("app/resources/icon.ico")
    if icon_file.exists():
        app.setWindowIcon(QIcon(str(icon_file)))

    if not QSystemTrayIcon.isSystemTrayAvailable():
        QMessageBox.critical(None, "Erro", "A bandeja do sistema não está disponível neste ambiente.")
        return 1

    _controller = AppController()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(run())
