import vgamepad as vg
import time

class Gamepad:
    def __init__(self):
        self.pad = vg.VX360Gamepad()
        time.sleep(0.1)

    # Движение вперёд
    def move_forward(self, duration=None):
        self.pad.left_joystick(x_value=0, y_value=32767)
        self.pad.update()

        if duration:
            time.sleep(duration)
            self.stop()

    def stop(self):
        self.pad.left_joystick(0, 0)
        self.pad.right_joystick(0, 0)
        self.pad.update()

    # Повороты (КАМЕРА)
    def turn_left(self, duration=0.3):
        self.pad.right_joystick(x_value=-20000, y_value=0)
        self.pad.update()
        time.sleep(duration)
        self.pad.right_joystick(0, 0)
        self.pad.update()

    def turn_right(self, duration=0.3):
        self.pad.right_joystick(x_value=20000, y_value=0)
        self.pad.update()
        time.sleep(duration)
        self.pad.right_joystick(0, 0)
        self.pad.update()

    # Основная атака (RT)
    def attack(self, duration=0.2):
        self.pad.right_trigger(value=255)
        self.pad.update()
        time.sleep(duration)
        self.pad.right_trigger(value=0)
        self.pad.update()
