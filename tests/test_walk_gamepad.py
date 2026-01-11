import time
import vgamepad as vg

print("▶ Creating virtual Xbox gamepad")
gamepad = vg.VX360Gamepad()

print("▶ Wait 3 seconds, focus BDO window")
time.sleep(3)

print("▶ Walking forward (LEFT STICK UP)")
gamepad.left_joystick(x_value=0, y_value=32767)
gamepad.update()

time.sleep(5)

print("▶ Stop")
gamepad.left_joystick(x_value=0, y_value=0)
gamepad.update()

print("▶ Done")
