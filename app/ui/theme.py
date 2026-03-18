from __future__ import annotations

from PySide6.QtWidgets import QDialog


def dark_stylesheet() -> str:
    return """
        QDialog {
            background-color: #0b1220;
        }

        QLabel {
            color: #cbd5e1;
            font-size: 13px;
        }

        QLabel[role="title"] {
            font-size: 17px;
            font-weight: 600;
            color: #f8fafc;
        }

        QLabel[role="subtitle"] {
            color: #94a3b8;
            font-size: 12px;
        }

        QLineEdit, QComboBox, QListWidget {
            background: #0f172a;
            border: 1px solid #334155;
            border-radius: 8px;
            padding: 8px 10px;
            font-size: 13px;
            color: #e2e8f0;
            selection-background-color: #1d4ed8;
            selection-color: #f8fafc;
        }

        QLineEdit:focus, QComboBox:focus, QListWidget:focus {
            border: 1px solid #3b82f6;
        }

        QListWidget {
            padding: 6px;
        }

        QListWidget::item {
            border-radius: 6px;
            padding: 8px 10px;
            margin: 2px 0;
        }

        QListWidget::item:selected {
            background: #1e40af;
            color: #f8fafc;
        }

        QPushButton {
            background: #0f172a;
            color: #e2e8f0;
            border: 1px solid #334155;
            border-radius: 8px;
            padding: 8px 14px;
            font-size: 13px;
            min-height: 18px;
        }

        QPushButton:hover {
            background: #1e293b;
        }

        QPushButton:pressed {
            background: #334155;
        }

        QPushButton[variant="primary"] {
            background: #2563eb;
            color: #ffffff;
            border: 1px solid #2563eb;
        }

        QPushButton[variant="primary"]:hover {
            background: #1d4ed8;
            border: 1px solid #1d4ed8;
        }

        QPushButton[variant="primary"]:pressed {
            background: #1e40af;
            border: 1px solid #1e40af;
        }

        QCheckBox {
            color: #cbd5e1;
            spacing: 8px;
            font-size: 13px;
        }

        QCheckBox::indicator {
            width: 16px;
            height: 16px;
            border-radius: 3px;
            border: 1px solid #475569;
            background: #0f172a;
        }

        QCheckBox::indicator:checked {
            background: #2563eb;
            border: 1px solid #2563eb;
        }

        QComboBox::drop-down {
            border: none;
            width: 22px;
        }

        QComboBox QAbstractItemView {
            background: #0f172a;
            border: 1px solid #334155;
            color: #e2e8f0;
            selection-background-color: #1e40af;
        }

        QMenu {
            background-color: #0f172a;
            color: #e2e8f0;
            border: 1px solid #334155;
            padding: 4px;
        }

        QMenu::item {
            padding: 7px 16px;
            border-radius: 6px;
        }

        QMenu::item:selected {
            background-color: #1e40af;
            color: #f8fafc;
        }
        """


def apply_modern_dialog_theme(dialog: QDialog) -> None:
    dialog.setStyleSheet(dark_stylesheet())
