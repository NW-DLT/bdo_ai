import vgamepad as vg
import time

print("▶ Creating virtual gamepad...")
gp = vg.VX360Gamepad()
print("▶ Gamepad created")

print("▶ KEEP THIS WINDOW OPEN")
print("▶ Now open joy.cpl in Windows")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("▶ Exit")
