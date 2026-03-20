from __future__ import annotations

from typing import Callable, Optional

from pynput import keyboard


class HotKeyManager:
    def __init__(self, on_hotkey: Callable[[], None]) -> None:
        self.on_hotkey = on_hotkey
        self.listener: Optional[keyboard.Listener] = None
        self._hotkey_pressed = False

    def start(self) -> bool:
        try:
            def on_press(key: keyboard.Key) -> None:
                try:
                    if self._is_hotkey_combo(key):
                        if not self._hotkey_pressed:
                            self._hotkey_pressed = True
                            self.on_hotkey()
                except Exception:
                    pass

            def on_release(key: keyboard.Key) -> None:
                try:
                    if self._is_hotkey_combo(key):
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

    def _is_hotkey_combo(self, key: keyboard.Key) -> bool:
        try:
            current_keys = self.listener._current_keys if self.listener else set()
            is_win_pressed = keyboard.Key.cmd in current_keys or keyboard.Key.cmd_r in current_keys
            is_shift_pressed = keyboard.Key.shift in current_keys or keyboard.Key.shift_r in current_keys
            is_q_pressed = key == keyboard.KeyCode.from_char("q") or key == keyboard.KeyCode.from_char("Q")

            return is_win_pressed and is_shift_pressed and is_q_pressed
        except Exception:
            return False
