import time
import vgamepad as vg

class Primitives:
    def __init__(self, pad):
        self.pad = pad

    # ===== Движение =====
    def move_forward(self, t=0, direction=None, press_only=False, release_only=False):
        self.pad.left_joystick(0, 32767)
        self.pad.update()
        time.sleep(t)
        self.pad.left_joystick(0, 0)
        self.pad.update()

    def move_back(self, t=0, direction=None, press_only=False, release_only=False):
        self.pad.left_joystick(0, -32767)
        self.pad.update()
        time.sleep(t)
        self.pad.left_joystick(0, 0)
        self.pad.update()

    # ===== Кнопки =====
    def skill_rb(self, t=0, direction=None, press_only=False, release_only=False):
        self._press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER, t, direction, press_only, release_only)

    def skill_lb(self, t=0, direction=None, press_only=False, release_only=False):
        self._press_button(vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER, t, direction, press_only, release_only)

    # ===== Внутренний универсальный метод =====
    def _press_button(self, button, t, direction, press_only, release_only):
        # выставляем джойстик
        if direction == "back":
            self.pad.left_joystick(0, -32767)
        elif direction == "forward":
            self.pad.left_joystick(0, 32767)
        self.pad.update()  # <- важное обновление перед нажатием кнопки
        time.sleep(0.02)  # <- небольшая пауза, чтобы джойстик "устоялся"

        if not release_only:
            self.pad.press_button(button)
            self.pad.update()  # <- обновление после нажатия

        if not press_only:
            time.sleep(t)
            self.pad.release_button(button)
            self.pad.update()  # <- обновление после отпускания кнопки

        # сброс джойстика
        self.pad.left_joystick(0, 0)
        self.pad.update()

