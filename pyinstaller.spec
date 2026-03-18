# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path

project_root = Path(__file__).resolve().parent
icon_path = project_root / "app" / "resources" / "icon.ico"

block_cipher = None

added_files = []
if icon_path.exists():
    added_files.append((str(icon_path), "app/resources"))

app = Analysis(
    ["app/main.py"],
    pathex=[str(project_root)],
    binaries=[],
    datas=added_files,
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)
pyz = PYZ(app.pure, app.zipped_data, cipher=block_cipher)

exe_kwargs = {
    "name": "ProjectLauncherTray",
    "debug": False,
    "bootloader_ignore_signals": False,
    "strip": False,
    "upx": True,
    "console": False,
    "disable_windowed_traceback": False,
    "argv_emulation": False,
    "target_arch": None,
    "codesign_identity": None,
    "entitlements_file": None,
}

if icon_path.exists():
    exe_kwargs["icon"] = str(icon_path)

exe = EXE(
    pyz,
    app.scripts,
    app.binaries,
    app.zipfiles,
    app.datas,
    [],
    **exe_kwargs,
)
