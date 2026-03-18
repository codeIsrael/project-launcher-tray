from __future__ import annotations

from typing import Callable

from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import QMenu, QStyle, QSystemTrayIcon, QWidget

from app.paths import resource_path


class TrayController:
    def __init__(
        self,
        parent: QWidget,
        on_open_picker: Callable[[], None],
        on_open_settings: Callable[[], None],
        on_quit: Callable[[], None],
    ) -> None:
        self.parent = parent
        self.on_open_picker = on_open_picker
        self.on_open_settings = on_open_settings
        self.on_quit = on_quit

        icon_file = resource_path("app/resources/icon.ico")
        if icon_file.exists():
            tray_icon = QIcon(str(icon_file))
        else:
            tray_icon = parent.style().standardIcon(QStyle.SP_DirIcon)

        self.tray = QSystemTrayIcon(tray_icon, parent)

        menu = QMenu(parent)

        open_action = QAction("Abrir seletor", parent)
        open_action.triggered.connect(self.on_open_picker)

        settings_action = QAction("Configurações", parent)
        settings_action.triggered.connect(self.on_open_settings)

        quit_action = QAction("Sair", parent)
        quit_action.triggered.connect(self.on_quit)

        menu.addAction(open_action)
        menu.addAction(settings_action)
        menu.addSeparator()
        menu.addAction(quit_action)

        self.tray.setContextMenu(menu)
        self.tray.activated.connect(self._handle_activation)

    def _handle_activation(self, reason: QSystemTrayIcon.ActivationReason) -> None:
        if reason in (
            QSystemTrayIcon.ActivationReason.Trigger,
            QSystemTrayIcon.ActivationReason.DoubleClick,
        ):
            self.on_open_picker()

    def show(self) -> None:
        self.tray.show()

    def hide(self) -> None:
        self.tray.hide()
