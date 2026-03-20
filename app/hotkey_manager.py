from __future__ import annotations

from typing import Callable, Optional, Set

from pynput import keyboard


class HotKeyManager:
    def __init__(self, on_hotkey: Callable[[], None]) -> None:
        self.on_hotkey = on_hotkey
        self.listener: Optional[keyboard.Listener] = None
        self._hotkey_pressed = False
        self.pressed_keys: Set[str] = set()

    def start(self) -> bool:
        try:
            def on_press(key: keyboard.Key) -> None:
                try:
                    key_name = self._get_key_name(key)
                    if key_name:
                        self.pressed_keys.add(key_name)

                    if self._is_hotkey_combo():
                        if not self._hotkey_pressed:
                            self._hotkey_pressed = True
                            self.on_hotkey()
                except Exception:
                    pass

            def on_release(key: keyboard.Key) -> None:
                try:
                    key_name = self._get_key_name(key)
                    if key_name:
                        self.pressed_keys.discard(key_name)
                    self._hotkey_pressed = False
                except Exception:
                    pass

            self.listener = keyboard.Listener(on_press=on_press, on_release=on_release)
            self.listener.start()
            return True
        except Exception:
            return False

    def stop(self) -> None:
        if self.listener:
            self.listener.stop()
            self.listener = None
        self.pressed_keys.clear()

    @staticmethod
    def _get_key_name(key: keyboard.Key) -> Optional[str]:
        try:
            if hasattr(key, "char"):
                return key.char.lower() if key.char else None
            if isinstance(key, keyboard.Key):
                name = key.name
                if name == "cmd":
                    return "win"
                return name
            return None
        except Exception:
            return None

    def _is_hotkey_combo(self) -> bool:
        return "win" in self.pressed_keys and "shift" in self.pressed_keys and "q" in self.pressed_keys
