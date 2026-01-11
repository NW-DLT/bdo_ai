from control.gamepad import Gamepad
import time

pad = Gamepad()

print("▶ Focus BDO window")
time.sleep(3)

pad.move_forward(2)
pad.turn_left()
pad.move_forward(2)
pad.attack()
pad.turn_right()
pad.move_forward(1)

print("▶ Done")
